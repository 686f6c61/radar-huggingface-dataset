# oteam/grnade-v0.3.2-5state-multi

## Resumen

gRNAde v0.3.2 (variante `5state-multi`) es un modelo de diseño inverso de ARN (*RNA inverse folding*) que predice secuencias de nucleotidos compatibles con una o varias conformaciones tridimensionales de backbone. Lo desarrolla el equipo OFoldX (`oteam`) como implementacion no oficial del metodo gRNAde descrito en el paper de Joshi et al. (arXiv:2305.14749), con una actualizacion posterior publicada en bioRxiv (2025). El problema que resuelve es el inverso al plegamiento: dada una estructura 3D de ARN (o un conjunto de conformaciones alineadas), genera secuencias candidatas que deberian adoptar esa geometria y la estructura secundaria especificada.

El modelo emplea un codificador de perceptron vectorial geometrico (GVP) sobre una representacion de backbone de tres beads (P, C4' y N1/N9) y un decodificador autorregresivo de nucleotidos. En esta variante v0.3.2 el grafo se construye con vecinos mas cercanos en 3D, con codificaciones posicionales de distancia y de desplazamiento a lo largo del backbone, sin aristas explicitas de pares de bases. El checkpoint tiene 2.157.052 parametros (aproximadamente 2,16 M) y se distribuye en formato safetensors bajo licencia AGPL-3.0.

Su relevancia radica en que condiciona el diseño a cinco estados conformacionales simultaneos (prefijo `5state`) y admite el modo `multi`, pensado para RNAs cuya funcion depende de cambios conformacionales (riboswitches, aptameros). Es un modelo muy pequeno (2,16 M de parametros, 0,009 GFLOPs por forward en la entrada sintetica de ejemplo), lo que permite ejecutarlo en CPU o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (perceptron vectorial geometrico) multi-conformacion + decodificador autorregresivo de nucleotidos |
| Parametros totales | 2.157.052 (2,16 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el alcance depende de la cadena de ARN y del grafo de vecinos 3D) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo biologico; salida en alfabeto de nucleotidos A, C, G, U) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Parametros de arquitectura adicionales (segun la model card):

| Componente | Valor |
|---|---|
| Bloques de codificador | 4 |
| Bloques de decodificador | 4 |
| Tamano escalar / vectorial de nodo | 128 / 16 |
| Tamano escalar / vectorial de arista | 64 / 4 |
| Canales de entrada de arista (v0.3.2) | 131 |
| FLOPs (forward, entrada sintetica de ejemplo) | 0,009006 G |
| MACs (forward, entrada sintetica de ejemplo) | 0,004482 G |

## Arquitectura y entrenamiento

gRNAde procesa la estructura de ARN como un grafo geometrico. Cada nucleotido se representa con tres beads de backbone (P, C4' y N1/N9). El codificador GVP combina informacion escalar y vectorial invariante a rotaciones y traslaciones; en la variante v0.3.2 el grafo utiliza aristas de vecinos mas cercanos en 3D con codificaciones posicionales de distancia y de desplazamiento sobre el backbone, y elimina las aristas explicitas de pares de bases y pseudoknots que si usaba el grafo de la v1. En las variantes multi-estado (como esta `5state-multi`), el codificador agrega una o varias conformaciones alineadas de la misma secuencia antes de predecir las identidades de los nucleotidos, de modo que la primera conformacion es el objetivo de diseño y las siguientes aportan contexto estructural.

El decodificador es autorregresivo y genera la secuencia nucleotido a nucleotido condicionada por las representaciones del codificador. El tamaño de muestra se controla con `num_candidates` y `temperature` en la API de inferencia. No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si se aplicaron etapas de RLHF o DPO (no aplicables a un modelo de diseño biologico). Las innovaciones tecnicas destacables son la agregacion de hasta cinco estados conformacionales en un unico diseño y el uso de un grafo de vecinos 3D con codificaciones posicionales de backbone-offset en lugar de aristas de pares de bases.

## Capacidades

- Diseño inverso de ARN: predice secuencias de nucleotidos compatibles con un backbone 3D de ARN.
- Condicionamiento por estructura secundaria: acepta una cadena de notacion *dot-bracket* (por ejemplo `((((....))))`) como restriccion de pares de bases.
- Diseño multi-conformacion: permite condicionar un unico diseño sobre un conjunto de conformaciones alineadas (en la variante `5state`, hasta cinco estados).
- Generacion de multiples candidatos: parametro `num_candidates` para muestrear varias secuencias.
- Control de diversidad mediante temperatura de muestreo (`temperature`).
- Generacion de puntuaciones por secuencia: cada candidato devuelto incluye *named sequence scores* en los registros de resultado.
- Soporte de estructuras con varias instancias de ARN mediante seleccion de cadena (`instance_id`).
- Entrada en formato mmCIF de estructura macromolecular.

## Casos de uso

- Diseño de riboswitches y aptameros conformacionalmente sensibles: el modo `multi`/`5state` permite diseñar una secuencia que sea compatible con varios estados del ARN, por ejemplo una conformacion abierta y su ligada.
- Diseno de RNAs sinteticos a partir de estructuras experimentales: dada una estructura resuelta en mmCIF, generar secuencias candidatas que reproduzcan el plegamiento observado.
- Ingenieria de ARN con restricciones de estructura secundaria: imposicion de un patron dot-bracket concreto para fijar la topologia de pares de bases al tiempo que se optimiza el encaje 3D.
- Analisis estructural de RNAs flexibles: usar una conformacion como objetivo y el resto como contexto para evaluar la compatibilidad secuencial con el ensemble.
- Generacion de secuencias para cribado experimental: la generacion de multiples candidatos con temperatura ajustable permite producir bibliotecas de variantes para validacion in vitro.
- Integracion en pipelines computacionales de biologia estructural: el modelo se ejecuta como pipeline de la libreria `ofoldx` con API Python sencilla, adecuado para su inclusion en flujos automatizados.
- Prototipado y docencia: con 2,16 M de parametros cabe en cualquier equipo, lo que facilita su uso en entornos de formacion o desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint tiene 2.157.052 parametros, menos de 10 MB en safetensors: la inferencia cabe en cualquier CPU y en cualquier GPU de consumo.
- VRAM estimada: inferior a 1 GB para el modelo en precision estandar; el consumo real vendra sobre todo de la estructura y del grafo.
- GPUs recomendadas: cualquiera; modelos con menos de 4 GB de VRAM (RTX 3060, RTX 4060, GPUs integradas no, pero si CPU moderna) son suficientes.
- Opciones de despliegue: libreria `ofoldx` con `ofoldx.pipeline("design", model=...)`; no se documentan soporte para vLLM, llama.cpp u Ollama (no aplican a un modelo de GNN biologico).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo enlaza a otras variantes de gRNAde (v1, `1state`, `2state`, `3state`, `5state` en modos `all`, `das` y `multi`), pero no aporta datos comparativos de rendimiento frente a otros modelos de diseño inverso de ARN.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo que publico gRNAde (Joshi y colaboradores) no escribio esta model card; la API de `ofoldx` puede diferir del repositorio oficial `chaitjo/geometric-rna-design`.
- Licencia AGPL-3.0: cualquier uso en servicio o producto puede exigir la publicacion del codigo derivado y de las modificaciones; revisar implicaciones antes de uso comercial.
- Sin benchmarks publicados: no hay evidencia documentada del rendimiento relativo de esta variante frente a las demas.
- No se documentan datos de entrenamiento (numero de tokens, composicion, procedencia), lo que impide evaluar sesgos del dataset.
- Riesgo de alucinacion estructural: el modelo genera secuencias plausibles, no validadas experimentalmente; es necesario verificarlas con herramientas de prediccion de plegamiento y, en ultimo termino, con experimentos.
- Las conformaciones de entrada deben contener la misma secuencia y estar alineadas; de lo contrario el condicionamiento multi-estado no es valido.
- No hay informacion sobre el rango de longitud de cadena admitido ni limites computacionales explicitos (no disponibles).
- El modelo es de dominio especifico (RNA), no generalista; no vierte soporte de tool calling, agentes ni idiomas naturales.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Variante base: https://huggingface.co/oteam/grnade
- Variante ODesign: https://huggingface.co/oteam/grnade-odesign
- Variantes v0.3.2: https://huggingface.co/oteam/grnade-v0.3.2-1state-all, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-3state-multi, https://huggingface.co/oteam/grnade-v0.3.2-5state-all, https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Codigo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Paper gRNAde: https://arxiv.org/abs/2305.14749
- Paper bioRxiv 2025: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Sitio de ofoldx: https://ofoldx.valtech.ai/
- DOI del modelo: https://doi.org/10.57967/hf/7962
