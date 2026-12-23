# RhyanBarrett/X-MACE-foundations

## Resumen

X-MACE foundations es una familia de potenciales de machine learning (MLIP) para estados excitados de moleculas organicas, publicada por Rhyan Barrett (con S. Wesely y J. Westermayr) y distribuida bajo licencia MIT. Los modelos parten del foundation model de estado fundamental MACE-POLAR-1-S y se ajustan con LoRA y repulsion de nucleo ZBL sobre varios conjuntos de datos de estados excitados simultaneamente, con una "cabeza" (head) por conjunto de datos y nivel de teoria. Cada modelo devuelve energias y fuerzas de S0 y de los estados singletes excitados mas bajos, lo que permite calcular energias de excitacion, optimizar geometrias en estados excitados y ejecutar dinamica no adiabatica (surface hopping con SHARC).

Lo relevante es que se trata de un modelo especifico de dominio (quimica cuantica) y no de un LLM: la libreria es `mace`, el repo ocupa 0.1 GB y el checkpoint principal tiene 8.192.075 parametros en float32 (33 MB). Se ofrecen dos arquitecturas de lectura distintas, `AutoencoderExcitedMACE` y `LEHExcitedMACE`, con tres cabezas cada una (ADC(2)/def2-SVP con 6 estados, TD-wB97X-D/6-31G* con 4 estados y ADC(2)/def2-TZVP con 6 estados) y soporte para los elementos H, C, N, O, F, P, S, Cl, Br e I.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MACE (equivariant message passing) con backbone PolarMACE (MACE-POLAR-1-S) y lectura de estados excitados (autoencoder o Hamiltoniano de excitacion local) |
| Parametros totales | 8.192.075 (float32, 33 MB) |
| Parametros activos | no disponible (no es MoE; se usa LoRA durante el ajuste) |
| Longitud de contexto | no aplica (modelo atomistico; radio de corte 6.0 A) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no aplica (modelo de quimica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.model` (formato nativo de MACE, cargado con `ExcitedMACECalculator`) |
| Elementos soportados | H, C, N, O, F, P, S, Cl, Br, I |
| Estados predichos | S0 y singletes excitados (4 o 6 segun la cabeza) |
| Libreria | `mace` (con `graph_longrange` para el backbone POLAR) |

## Arquitectura y entrenamiento

Los modelos son potenciales interatomicos de machine learning basados en MACE, una red de paso de mensajes equivariante, montados sobre el backbone PolarMACE derivado de MACE-POLAR-1-S. Sobre ese backbone se aplica un ajuste fino con LoRA y repulsion de nucleo ZBL, y se anaden cabezas especificas por nivel de teoria. Existen dos variantes de lectura: `AutoencoderExcitedMACE`, que decodifica una matriz pequena a partir de un vector latente a nivel de molecula de modo que las energias son sus autovalores (estados ordenados y cruces suaves), y `LEHExcitedMACE`, que construye las energias de excitacion como un Hamiltoniano de excitacion local a partir de contribuciones de atomos y pares de atomos (size-consistent, adecuado para moleculas grandes y sistemas separados).

Los datos de entrenamiento provienen de tres conjuntos: ADC(2)/def2-SVP con 175.471 frames de entrenamiento y 13.390 de validacion (6 estados); TD-wB97X-D/6-31G* del conjunto LEH-MACE de Friederich 2026 con 150.882 frames de entrenamiento y 3.894 de validacion (4 estados); y ADC(2)/def2-TZVP sobre cromoforos de proteinas fluorescentes de Barrett, Wesely y Westermayr con 50.580 frames de entrenamiento y 778 de validacion (6 estados). No se menciona RLHF ni DPO (no aplica); el ajuste es supervisado sobre energias y fuerzas de referencia.

## Capacidades

- Prediccion de energias y fuerzas de S0 y de los estados singletes excitados mas bajos (4 o 6 estados segun la cabeza).
- Calculo de energias de excitacion a partir de las diferencias entre estados.
- Optimizacion de geometrias en estados excitados.
- Dinamica no adiabatica mediante surface hopping con SHARC (las acoplamientos no adiabaticos se estiman a partir de las energias, no se predicen directamente).
- Ajuste fino adicional sobre datos propios con `mace_run_train --foundation_model=...`.
- Salida de fuerzas por estado con forma `[n_atoms, n_states, 3]` en eV/A.
- Soporte para moleculas de capa cerrada y neutras con los elementos H, C, N, O, F, P, S, Cl, Br, I.
- No dispone de tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo numerico de dominio cientifico.

## Casos de uso

- Cribado de cromoforos de proteinas fluorescentes: el modelo permite calcular energias de excitacion y fuerzas de S0 y estados excitados sobre miles de geometrias, lo que hace viable explorar variantes de cromoforo sin recurrir a TD-DFT o ADC(2) en cada paso.
- Dinamica no adiabatica con SHARC: al proporcionar energias y fuerzas de varios estados con cruces suaves, se puede integrar en simulaciones de surface hopping para estudiar relajacion y transferencia de energia en moleculas organicas.
- Optimizacion de geometrias en estados excitados: las fuerzas por estado permiten relajar estructuras en S1 o estados superiores, por ejemplo para localizar minimos y puntos de cruce conoide.
- Ajuste fino sobre moleculas propias: el checkpoint sirve como punto de partida para reentrenar con `mace_run_train` sobre nuevos conjuntos, manteniendo el backbone PolarMACE y adaptando las cabezas al numero de estados deseado.
- Estudio de sistemas con varias moleculas: la variante `LEHExcitedMACE` es size-consistent, de modo que moleculas separadas devuelven los espectros combinados de cada una, util para agregados o entornos disolventes simplificados.
- Analisis de estados superiores en moleculas grandes: la lectura LEH construye las excitaciones a partir de piezas locales, lo que facilita escalar a sistemas mayores que los del entrenamiento.
- Generacion de datos sinteticos para entrenar modelos mas rapidos: las predicciones del modelo pueden usarse como etiquetas aproximadas para destilar potenciales mas ligeros.

## Benchmarks y rendimiento

Errores de test al final del entrenamiento para `xmace-ae-threehead-v1.model` (energias en meV, fuerzas en meV/A):

| Configuracion | MAE E (meV) | MAE E (meV/atomo) | MAE F (meV/A) | MAE F relativo (%) |
|---|---|---|---|---|
| adc2_Default_adc2 | 126.0 | 4.1 | 224.1 | 36.06 |
| tddft_Default_tddft | 208.7 | 11.2 | 295.0 | 32.70 |
| tzvp_Default_tzvp | 138.1 | 4.1 | 212.9 | 29.20 |

Los errores de acoplamientos no adiabaticos (NACs), acoplamientos espin-orbita (SOCs) y dipolos figuran como N/A en la tabla publicada.

## Requisitos de hardware

- VRAM estimada: muy baja; el checkpoint ocupa 33 MB en float32 y la inferencia se ejecuta en GPU o CPU sin problemas.
- GPU recomendadas: cualquier GPU con CUDA; el model card usa `device="cuda"` en el ejemplo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con CUDA (el cuello de botella es el numero de atomos y frames, no el modelo).
- Opciones de despliegue: libreria `mace` con `ExcitedMACECalculator`, `graph_longrange` para el backbone POLAR y `huggingface_hub` para la descarga; integracion con SHARC mediante `model_file` y `head` en `MACE.template`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-MACE foundations (este) | 8.192.075 | no aplica (corte 6.0 A) | MAE E 126-209 meV; MAE F 213-295 meV/A | MIT | Hugging Face |
| MACE-POLAR-1-S | no disponible | no disponible | no disponible | no disponible | usado como backbone |
| LEH-MACE (Friederich 2026) | no disponible | no disponible | no disponible | no disponible | dataset en Zenodo (CC BY 4.0) |
| ADC(2) / TD-DFT de referencia | no aplica | no aplica | referencia de los datos | no aplica | metodos cuanticos |

No se dispone de comparativas numericas con otros potenciales de estados excitados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo moleculas de capa cerrada y neutras con los elementos H, C, N, O, F, P, S, Cl, Br e I.
- Solo estados singletes; no cubre tripletes ni estados de espin abierto.
- No predice acoplamientos no adiabaticos: en SHARC se estiman a partir de las energias.
- La precision esta limitada por los metodos de referencia (ADC(2), TD-DFT), no por datos experimentales.
- Para ajuste fino conviene usar el mismo numero de estados que la cabeza de partida; con otro numero solo se transfiere el backbone.
- La variante de autoencoder esta recomendada para moleculas individuales similares a las de entrenamiento; para moleculas grandes o varias moleculas se recomienda LEH.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor pide citar los articulos asociados.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RhyanBarrett/X-MACE-foundations
- Repositorio X-MACE: https://github.com/rhyan10/X-MACE
- Articulo principal: https://arxiv.org/abs/2604.12699
- LEH-MACE: https://arxiv.org/abs/2611.11019
- Otras referencias citadas: https://arxiv.org/abs/2602.19411 y https://arxiv.org/abs/2502.12870
- Dataset LEH-MACE (Zenodo): https://doi.org/10.5281/zenodo.24042143
