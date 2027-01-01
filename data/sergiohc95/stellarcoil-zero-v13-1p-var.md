# SergioHC95/stellarcoil-zero-v13-1p-var

## Resumen

StellarCoil-Zero-v13-1p-Var es un solver fisico-algebraico empaquetado como modelo ONNX (0,70 MiB) para la generacion de conjuntos de bobinas (coilsets) en stellarators, dentro del benchmark CoilStellaration. Lo desarrolla el autor SergioHC95 y cubre las dos pistas del benchmark, `fixed_shape` y `variable_shape`, en las 17 celdas `(NFP, Nc)` con `NFP ∈ {2, 3, 4, 5}`.

No es un modelo neuronal: se trata de un resolvedor puro de 1 parametro escalar algebraico (`official == recursive == 1`, 0 nodos Constant, 0 operaciones de cuantizacion INT8), por lo que no se ha entrenado ningun peso sobre ningun split. Combina inicializacion analitica de bobinas envolventes, paridad de frontera alineada con DESC (`q < 0`, `m` impar), reparametrizacion de longitud de arco por Newton algebraico, SQP con active-set y Dual-Woodbury (`com.microsoft::Inverse`) y un fallback final condicionado por `If`.

Su relevancia radica en que resuelve el problema de generacion de coilsets con factibilidad estricta superior al 99,8 % en `val_test` sin exposicion al split `eval` oficial, y con un coste de inferencia de centenares de milisegundos en x86_64. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Solver algebraico-analitico (Biot-Savart / Dual-Woodbury SQP con active-set), empaquetado en grafo ONNX |
| Parametros totales | 1 (escalar algebraico; `official == recursive == 1`, 0 nodos Constant) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 0 operaciones de cuantizacion INT8; pesos en el grafo ONNX original |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 0,70 MiB, SHA-256 prefijo `cf95cb48`) |

## Arquitectura y entrenamiento

El modelo no sigue una arquitectura transformer ni MoE: es un solver fisico-algebraico implementado como grafo ONNX. La cadena de calculo incluye inicializacion analitica de bobinas envolventes con pesos cero, paridad de frontera compatible con DESC para `q < 0` y orden `m` impar, reparametrizacion de longitud de arco mediante Newton algebraico con umbral, SQP con active-set que prioriza las restricciones violadas usando Dual-Woodbury (operador `com.microsoft::Inverse`), desplazamiento adaptativo de plano de corte y un fallback final condicionado por un nodo `If`.

No hay entrenamiento neuronal: la higiene de evaluacion indicada por el autor (`no_eval_training`) senala que el diseno se verifico unicamente sobre `val_dev` y `val_test` del dataset `proxima-fusion/coilstellaration` (split `train`), con exposicion nula al split `eval` oficial. El dataset asociado es el de CoilStellaration, y la referencia academica es Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation* (arXiv:2611.12689).

## Capacidades

- Generacion de coilsets para stellarators en las dos pistas del benchmark (`fixed_shape` y `variable_shape`).
- Cobertura de las 17 celdas `(NFP, Nc)` con `NFP ∈ {2, 3, 4, 5}`.
- Resolucion algebraica de Biot-Savart con active-set y SQP, con prioridad sobre restricciones violadas.
- Reparametrizacion de longitud de arco por Newton algebraico con umbral.
- Fallback condicional (`If`) para casos residuales.
- Compatibilidad con el evaluador oficial DESC `metrics_utils_v2` a nivel de Tier 2.
- Inferencia ejecutable en ONNX Runtime (el uso de `com.microsoft::Inverse` apunta a operadores contrib de ONNX Runtime).
- No se describen capacidades de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Generacion de coilsets para stellarators en produccion de diseno: el modelo resuelve las 17 celdas del benchmark y devuelve configuraciones factibles, con factibilidad estricta del 99,85 %-99,87 % en `val_test`, lo que permite filtrar candidatos antes de pasar a simulaciones de mayor fidelidad.
- Evaluacion comparativa en CoilStellaration: puede integrarse como linea base algebraica frente a solvers neuronales o basados en optimizacion, dado que usa exactamente la metrica oficial DESC `metrics_utils_v2` a nivel de Tier 2.
- Automatizacion de pipelines de diseno iterativo: con 589-699 ms por inferencia en x86_64 (proyectado a 313-372 ms en HF), es viable ejecutar muchas propuestas dentro de un bucle de barrido por `(NFP, Nc)`.
- Verificacion de factibilidad previa a optimizacion de alto coste: la verificacion de factibilidad estricta (`L = 1,0000`, `q > 0 = 1,0000`) permite descartar propuestas inviables antes de lanzar codigos como DESC o simulaciones de equilibrio.
- Despliegue ligero en entornos sin GPU: al ser un ONNX de 0,70 MiB y de 1 parametro, se puede ejecutar en contenedores CPU y en notebooks sin requerir aceleracion.
- Estudio de robustez frente a pistas de forma: la doble cobertura `fixed_shape` y `variable_shape` permite analizar diferencias de comportamiento entre restricciones de forma fija y variable con el mismo solver.
- Reproducibilidad de resultados publicados: al no depender de pesos entrenados, el solver es determinista dado el grafo ONNX y las entradas, lo que facilita replicar tablas de evaluacion en nuevos entornos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `val_test` completo (evaluador oficial DESC `metrics_utils_v2`, Tier 2):

| Pista (`val_test`, `n`) | Factibilidad estricta | Puntuacion media | Native `x86_64` `2T` → Proj. HF | Dual Gate-5 Est. (`< 14 400 s`) |
|---|---:|---:|---|---|
| `variable_shape` (7 951) | 0,9987 (7 941 / 7 951; 12/17 celdas al 100 %; `L = 1,0000`; `q > 0 = 1,0000`) | 0,99991 | 699 ms → ~372 ms | 10 462 s (2,91 h) |
| `fixed_shape` (2 743) | 0,9985 (2 739 / 2 743) | 0,99998 | 589 ms → ~313 ms | Incluido en el estimado anterior |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: negligible; el grafo ONNX ocupa 0,70 MiB y no almacena pesos neuronales, por lo que no requiere GPU dedicada para la inferencia basica.
- GPU recomendadas: no se especifican en la informacion disponible; el autor reporta tiempos de referencia en CPU x86_64 con `2T`. Cualquier GPU compatible con ONNX Runtime (por ejemplo, A100, H100 o RTX 4090) puede ejecutar el grafo, pero no se publican cifras concretas por GPU.
- Si cabe en consumer GPU: si; el cuello de botella sera el numero de operadores algebraicos, no la memoria. No hay datos especificos sobre rendimiento en RTX 4090 en la informacion disponible.
- Opciones de despliegue: ONNX Runtime; el uso de `com.microsoft::Inverse` implica que conviene un runtime con operadores contrib de ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este solver.
- Latencia y throughput estimados: native `x86_64` `2T` con 699 ms en `variable_shape` y 589 ms en `fixed_shape`; proyeccion HF de ~372 ms y ~313 ms respectivamente. Tiempo total estimado del Dual Gate-5: 10 462 s (2,91 h) para el umbral `< 14 400 s`.

## Comparativa con modelos similares

| Modelo / linea base | Parametros | Contexto | Rendimiento en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-Zero-v13-1p-Var | 1 (solver algebraico ONNX) | No disponible | Factibilidad 0,9987 en `variable_shape` y 0,9985 en `fixed_shape`; puntuacion media 0,99991 y 0,99998 | Apache 2.0 | Hugging Face |
| Solvers de referencia del CoilStellaration Benchmark | No disponible | No disponible | No disponible | No disponible | `proxima-fusion/coilstellaration-bench` (Space en Hugging Face) |
| Solvers neuronales comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados numericos de modelos competidores de la misma categoria.

## Limitaciones y advertencias

- Al no ser un modelo neuronal, no tiene capacidades de lenguajes naturales, codigo, vision ni agentes; su uso esta limitado al dominio de coilsets de stellarators.
- El autor declara no haber entrenado pesos, por lo que la validacion se limita a `val_dev` y `val_test` del split `train` del dataset; no se reporta verificacion sobre el split `eval` oficial.
- La factibilidad estricta es inferior al 100 %: 10 fallos en `variable_shape` (7 941 / 7 951) y 4 en `fixed_shape` (2 739 / 2 743). En produccion conviene filtrar casos no factibles antes de pasar a simulacion de mayor fidelidad.
- Hay 5 de las 17 celdas `(NFP, Nc)` que no alcanzan el 100 % de factibilidad en `variable_shape` (`12/17` celdas al 100 %).
- El Dual Gate-5 estimado es de 10 462 s, por debajo del umbral de 14 400 s, pero con margen reducido; una ejecucion completa puede acercarse a los limites del evaluador.
- El operador `com.microsoft::Inverse` requiere un runtime ONNX con operadores contrib; no es portable a cualquier backend ONNX estandar sin soporte.
- No se han publicado datos de latencia en GPU ni de rendimiento bajo distintos backends de ONNX Runtime.
- Riesgo de sesgo sobre el dataset: los resultados proceden de un dataset concreto (`proxima-fusion/coilstellaration`) y de las configuraciones `NFP ∈ {2, 3, 4, 5}`; no se ha demostrado generalizacion a otros rangos.
- El repo no tiene descargas ni likes en el momento de la consulta y el pipeline no esta declarado, lo que limita el soporte comunitario y la madurez de uso.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-zero-v13-1p-var
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Benchmark (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Paper: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*, arXiv:2611.12689 (https://arxiv.org/abs/2611.12689)
