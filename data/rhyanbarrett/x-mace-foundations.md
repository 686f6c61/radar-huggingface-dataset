# RhyanBarrett/X-MACE-foundations

## Resumen

X-MACE foundations es una coleccion de modelos de potencial de machine learning (MLIP) para estados excitados electronicos de moleculas organicas, publicada por RhyanBarrett (en colaboracion con S. Wesely y J. Westermayr, Universidad de Leipzig) bajo el framework X-MACE. Los modelos parten del foundation model de estado fundamental MACE-POLAR-1-S y se ajustan con LoRA y repulsion de nucleo ZBL sobre varios conjuntos de datos de estados excitados de forma simultanea, con una "cabeza" por conjunto de datos y nivel de teoria.

Cada modelo devuelve energias y fuerzas de S0 y de los estados singlete excitados mas bajos, lo que permite calcular energias de excitacion, optimizar geometrias en estados excitados y ejecutar dinamica no adiabatica mediante surface hopping con SHARC. Es relevante porque ofrece un unico checkpoint transferible para varios niveles de teoria (ADC(2)/def2-SVP, ADC(2)/def2-TZVP y TD-omegaB97X-D/6-31G*) con solo 8,2 millones de parametros y 33 MB en float32.

La arquitectura se basa en un backbone PolarMACE con una lectura de autoencoder (variante `AutoencoderExcitedMACE` o `LEHExcitedMACE`) en la que las energias de los estados se obtienen como autovalores de una matriz pequena decodificada a partir de un vector latente a nivel de molecula, lo que mantiene los estados ordenados y suaviza los cruces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PolarMACE backbone con lectura de autoencoder para estados excitados (clase `AutoencoderExcitedMACE` / `LEHExcitedMACE`); cutoff de 6,0 A |
| Parametros totales | 8.192.075 (float32, 33 MB) |
| Parametros activos | no disponible (no es MoE; se usa LoRA sobre MACE-POLAR-1-S) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre grafos moleculares) |
| Tipos de cuantizacion | no disponible (checkpoints en float32) |
| Idiomas soportados | no disponibles (no aplica: modelo numerico sobre estructuras moleculares) |
| Licencia | Academic Software License (uso academico no comercial, `license: other`) |
| Formato de pesos | `.model` (formato nativo MACE); tamanos de repo 0,1 GB |

Checkpoints incluidos en el repositorio:

| Fichero | Clase | Cabezas (estados) | Foundation | Elementos |
|---|---|---|---|---|
| `xmace-ae-threehead-v1.model` | `AutoencoderExcitedMACE` | `adc2` (6), `tddft` (4), `tzvp` (6) | polar-1-s | H C N O F P S Cl Br I |
| `xmace-leh-threehead-v1.model` | `LEHExcitedMACE` | `adc2` (6), `tddft` (4), `tzvp` (6) | polar-1-s | H C N O F P S Cl Br I |
| `xmace-ae-twohead-v1.model` | `AutoencoderExcitedMACE` | `adc2` (6), `tddft` (4) | polar-1-s | H C N O F P S Cl Br I |

## Arquitectura y entrenamiento

Los modelos son MACE (equivariant message passing neural network) con backbone PolarMACE, derivado del foundation model de estado fundamental MACE-POLAR-1-S, y repulsion de nucleo ZBL. La adaptacion a estados excitados se hace con una lectura de autoencoder: un vector latente a nivel de molecula se decodifica en una matriz pequena cuyos autovalores son las energias de los estados electronicos. Este diseno garantiza que los estados aparezcan ordenados y que los cruces entre superficies sean suaves, algo critico para dinamica no adiabatica. El ajuste se realiza con LoRA sobre el backbone congelado y con una cabeza por conjunto de datos y nivel de teoria.

Datos de entrenamiento por cabeza:

| Cabeza | Nivel de teoria | Estados | Train / valid | Origen |
|---|---|---|---|---|
| `adc2` | ADC(2)/def2-SVP | 6 | 175.471 / 13.390 | Pendiente de publicacion con el articulo |
| `tddft` | TD-omegaB97X-D/6-31G* | 4 | 150.882 / 3.894 | LEH-MACE (doi:10.5281/zenodo.24042143, CC BY 4.0) |
| `tzvp` | ADC(2)/def2-TZVP | 6 | 50.580 / 778 | Cromoforos de proteinas fluorescentes (arXiv:2604.12699) |

No se documenta en la informacion disponible el numero total de tokens, la composicion exacta de moleculas ni si hubo RLHF/DPO (no aplica a un modelo de potencial). El repo ocupa 0,1 GB e incluye los tres checkpoints en un unico artefacto.

## Capacidades

- Prediccion de energias y fuerzas de S0 y de los estados singlete excitados mas bajos (hasta 6 estados en las cabezas `adc2` y `tzvp`, 4 en `tddft`).
- Calculo de energias de excitacion a partir de la diferencia entre estados.
- Optimizacion de geometrias en estados excitados.
- Dinamica no adiabatica mediante surface hopping (SHARC); las acopladuras no adiabaticas se estiman a partir de las energias, no se predicen de forma explicita.
- Punto de partida para fine-tuning con `mace_run_train --foundation_model=...` sobre moleculas propias.
- Soporte de multiples niveles de teoria en un mismo checkpoint mediante seleccion de cabeza (`head=`) en `ExcitedMACECalculator`.
- Integracion con ASE (`atoms.calc`, `get_property("energies", ...)`, `get_property("forces_states", ...)`).
- No soporta tool calling, agentes, vision ni capacidades linguisticas: es un modelo numerico de potencial.

## Casos de uso

- Simulacion de dinamica no adiabatica de cromoforos: se ejecuta SHARC con `model_file` y `head` en `MACE.template` para propagar trayectorias electronicas y nucleares; la lectura de autoencoder evita discontinuidades en los cruces, lo que es adecuado para dinámica acoplada.
- Cribado de cromoforos de proteinas fluorescentes: la cabeza `tzvp` se entreno sobre cromoforos de proteinas fluorescentes (50.580 frames) y permite estimar energias de excitacion y geometrias de estado excitado de candidatos antes de recurrir a ADC(2)/def2-TZVP completo.
- Optimizacion de geometrias en estado excitado: `get_property` devuelve energias y fuerzas por estado; combinado con optimizadores de ASE, permite relajar moleculas organicas en S1 a un coste muy inferior al de la referencia.
- Fine-tuning a datos propios: el checkpoint se carga con `--foundation_model` en `mace_run_train`; si se mantiene el mismo numero de estados que la cabeza de partida se conservan todos los pesos, y si no, se transfiere solo el backbone.
- Evaluacion de estados excitados en pipelines quimicos reproducibles: al ser un `.model` de 33 MB, se integra en entornos de contenedor con GPU para ejecucion en lote (`device="cuda"`).
- Generacion de conjuntos de partida para validar con metodos cuanticos: se emplea la prediccion como filtro previo para seleccionar geometrias o moleculas candidatas a calculo ADC(2) o TD-DFT.
- Docencia e investigación metodologica: al estar bajo licencia academica no comercial y acompanarse de articulo, sirve para reproducir experimentos de estados excitados sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card reporta errores de test al final del entrenamiento (energias en meV, fuerzas en meV/A):

| Configuracion | MAE E (meV) | MAE E/atom (meV) | MAE F (meV/A) | Rel. F MAE % |
|---|---|---|---|---|
| `adc2_Default_adc2` | 126,0 | 4,1 | 224,1 | 36,06 |
| `tddft_Default_tddft` | 208,7 | 11,2 | 295,0 | 32,70 |
| `tzvp_Default_tzvp` | 138,1 | 4,1 | 212,9 | 29,20 |

No se reportan metricas de NAC (acoplamientos no adiabaticos), SOC (acoplamientos espin-orbita) ni dipolos (N/A en las tres configuraciones).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el checkpoint pesa 33 MB en float32 y el modelo tiene 8,2 millones de parametros. La memoria real la marca el tamano del grafo molecular y el numero de estados, no el modelo.
- GPU recomendadas: no se especifican en la model card; el codigo admite `device="cuda"` y `device="cpu"`. Cualquier GPU NVIDIA con CUDA es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente cualquier GPU con CUDA (e incluso CPU para moleculas pequenas y evaluaciones puntuales).
- Opciones de despliegue: biblioteca `mace` con `ExcitedMACECalculator` (instalacion `pip install git+https://github.com/rhyan10/X-MACE.git` mas `graph_longrange` y `huggingface_hub`), integracion ASE, SHARC y `mace_run_train` para fine-tuning. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-MACE foundations (este modelo) | 8.192.075 | No aplica (grafos moleculares) | MAE E 4,1-11,2 meV/atom; MAE F 213-295 meV/A en test | Academic Software License (no comercial) | Hugging Face, repo de 0,1 GB |
| MACE-POLAR-1-S | no disponible | no disponible | no disponible | Academic Software License | Foundation model de partida |
| Otros MLIP de estado excitado (p. ej. SpookyNet-Excited, SchNet-Excited, DeepPot-SE) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No hay datos de comparacion publicados en la informacion disponible para construir una tabla con numeros; los modelos citados como backbone (MACE-POLAR-1-S) son la referencia directa, pero sin metricas en esta informacion.

## Limitaciones y advertencias

- Solo moleculas de capa cerrada, neutras y con los elementos H, C, N, O, F, P, S, Cl, Br, I.
- Solo estados singlete; no hay tripletes ni estados de espin superior.
- No predice acoplamientos no adiabaticos (en SHARC se estiman a partir de las energias).
- La precision es la de los metodos de referencia (ADC(2), TD-DFT), no la de experimento.
- No disponible informacion sobre sesgos, alucinacion (no aplica a un modelo numerico) ni sobre el comportamiento fuera de la distribucion de entrenamiento.
- Licencia academica no comercial (Academic Software License, enlace en GitHub de ASL); no se permite uso comercial sin licencia expresa.
- La cabeza `adc2` usa un conjunto de datos aun no publicado (pendiente con el articulo), por lo que su reproducibilidad es limitada.
- Los checkpoints `xmace-ae-*` y `xmace-leh-*` comparten cabezas y datos pero difieren en la clase de lectura (`AutoencoderExcitedMACE` frente a `LEHExcitedMACE`); usar la clase adecuada en cada caso.
- Artefacto con 0 descargas y 1 like en el momento de la consulta: disponibilidad practica baja y sin validacion externa documentada.
- Repo con fecha de creacion 2026-12-23; conviene verificar la version del paquete `graph_longrange` al instalar.
- No se documenta comportamiento bajo condiciones de alta densidad de estados ni para moleculas cargadas.

## Enlaces

- Hugging Face: https://huggingface.co/RhyanBarrett/X-MACE-foundations
- Repositorio X-MACE: https://github.com/rhyan10/X-MACE
- Licencia (ASL): https://github.com/gabor1/ASL
- Articulo principal: https://arxiv.org/abs/2604.12699 (R. Barrett, S. Wesely, J. Westermayr, *Transferable excited-state dynamics enable screening of fluorescent protein chromophores*, 2026)
- LEH-MACE (Friederich): https://arxiv.org/abs/2611.11019
- Conjunto LEH-MACE: https://doi.org/10.5281/zenodo.24042143
- Referencias adicionales listadas en tags de la model card (sin titulo en la informacion disponible): https://arxiv.org/abs/2502.12870 y https://arxiv.org/abs/2602.19411
