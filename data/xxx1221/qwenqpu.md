# xxx1221/QwenQPU

## Resumen

QwenQPU es un modelo derivado de Qwen3.5-4B-Qwenputer que incorpora un modulo de simulacion cuantica de pesos fijos dentro del grafo de un transformer. Lo desarrolla el usuario xxx1221 (con codigo asociado en el repositorio xi-zhao/QwenQPU) y su proposito es que el modelo de lenguaje pueda generar circuitos cuanticos y obtener las probabilidades de evento correspondientes de forma numerica, sin delegar en un simulador externo. El checkpoint publicado en el repositorio raiz es la revision r5, con 36 capas, 483 tensores y un payload de pesos de 36.671.706.112 bytes en FP32, sobre un tokenizer de 333.702 tokens.

El problema que aborda es concreto: los modelos de lenguaje solos fallan al calcular amplitudes y probabilidades de circuitos cuanticos. Segun la model card, Qwen sin el modulo acierta 4 de 48 tareas emparejadas de circuito (8,3%), mientras que QwenQPU acierta 48 de 48 (100%), con un error absoluto maximo de 1,42e-5 sobre las 96 probabilidades de evento devueltas frente a referencias independientes de Qiskit.

Es relevante ahora porque ejemplifica un patron hibrido poco habitual: en lugar de pedir al modelo que razone la mecanica cuantica en tokens, se anaden capas estandar que ejecutan la evolucion del vector de estado y la lectura de probabilidades, manteniendo intacto el forward estandar de `Qwen3_5ForCausalLM`. El resultado es un modelo de aproximadamente 9.170 millones de parametros segun los safetensors, con licencia de terminos especificos por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (clase `Qwen3_5ForCausalLM`) con cuatro capas estandar anadidas para simulacion cuantica (almacenamiento de amplitudes, ejecucion H/X/T/CNOT, lectura de probabilidad de evento) |
| Parametros totales | 9.167.926.528 (safetensors); el checkpoint r5 declara 36 capas, 483 tensores y 36.671.706.112 bytes de pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint publicado es FP32 |
| Idiomas soportados | no disponible |
| Licencia | component-specific-terms (`other`), con terminos por componente en docs/LICENSES.md |
| Formato de pesos | safetensors (29 shards FP32 en la raiz r5; 8 shards en la release compuesta anterior) |

## Arquitectura y entrenamiento

La arquitectura parte de `divagr1925/Qwen3.5-4B-Qwenputer` (revision 2d9068508f2b680badb7abcded96fdd107e9ba5d), un checkpoint de 43 capas y hidden size 3968 que incluye parametros compilados de CPU. QwenQPU retiene 32 capas de lenguaje heredadas y anade cuatro capas estandar de Qwen: una para almacenamiento de amplitudes, otra para ejecucion de compuertas H/X/T/CNOT, y las restantes para la lectura de probabilidad de evento. El forward utilizado es el stock de `Qwen3_5ForCausalLM`, sin `trust_remote_code`.

El modulo cuantico no se entrena de forma diferenciable en el flujo publicado: las compuertas H, X y T son matrices reales fijas que actuan sobre pares de amplitudes complejas, y CNOT aplica una X controlada mediante mascara de control. Los coeficientes son constantes construidas y se almacenan con sus valores FP32 exactos en JSON junto al runtime. La misma red pequena de compuertas se aplica en distintas posiciones del vector de estado, actualizando una compuerta cada vez. El host analiza instrucciones, aporta numeros aleatorios, agrega conteos y planifica la generacion de lenguaje; el registro cuantico y el estado del decodificador de lenguaje permanecen separados. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni fases de RLHF o DPO para el componente de lenguaje.

## Capacidades

- Generacion de texto y razonamiento propios del checkpoint base Qwen3.5-4B-Qwenputer (32 capas de lenguaje heredadas).
- Generacion de circuitos cuanticos a partir de instrucciones en lenguaje natural y traduccion a secuencias de compuertas.
- Ejecucion de circuitos con compuertas H, X, T y CNOT sobre vectores de estado, con muestreo de resultados de medida.
- Devolucion de probabilidades de evento numericas con precision declarada de 5e-5 frente a referencias de Qiskit.
- Ejemplo verificado de GHZ de seis qubits: 0,5 para cada extremo del estado GHZ.
- Ejemplo verificado de H-T-H: 0,1464464664 frente a referencia 0,1464466094.
- Dialogo lenguaje-a-circuito-a-conteos mediante el ejemplo `qwen_local.py`, con presupuesto de generacion acumulado de hasta 16.384 tokens.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de circuitos cuanticos en pipelines de investigacion: el modelo recibe la descripcion del circuito, lo ejecuta en las capas anadidas y devuelve probabilidades de evento comparables con Qiskit, lo que permite validar disenos antes de lanzarlos en hardware real.
- Docencia de mecanica cuantica: un alumno plantea un circuito en lenguaje natural y obtiene tanto la secuencia de compuertas como las probabilidades de los estados finales, con trazabilidad del resultado numerico.
- Generacion asistida de experimentos GHZ: el modelo construye el circuito de entrelazamiento y devuelve los conteos de los extremos, util para preparar guiones de laboratorio con parametros ajustados.
- Prototipado de algoritmos con compuertas no Clifford: las tareas con compuertas T, que el modelo de lenguaje solo resuelve en 2 de 36 casos, pasan a 36 de 36 con el modulo, lo que lo hace util para explorar circuitos con fase.
- Auditoria de resultados cuanticos: dado un conjunto de conteos o probabilidades observadas, el modelo puede recalcular la referencia simulada y senalar discrepancias por encima de umbrales configurables.
- Integracion en herramientas de desarrollo: al conservar el forward estandar de Qwen3.5, el checkpoint puede cargarse con Transformers 5.19.0 sin codigo remoto, lo que facilita envolverlo en servicios internos de simulacion bajo demanda.
- Reproducibilidad de experimentos: la release incluye manifiesto de pesos y hashes, de modo que un equipo puede fijar la revision y verificar que las probabilidades obtenidas corresponden al checkpoint declarado.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 48 tareas emparejadas de circuito, con ambas condiciones usando los mismos pesos de lenguaje y un techo de 16.384 predicciones por tarea:

| Familia de tarea | Qwen (solo lenguaje) | QwenQPU |
|---|---:|---:|
| No Clifford (36 tareas) | 2/36 | 36/36 |
| Controles Clifford (12 tareas) | 2/12 | 12/12 |
| Total (48 tareas) | 4/48 (8,3%) | 48/48 (100%) |

Criterio de exito: ambas probabilidades de evento solicitadas debian caer dentro de 5e-5 de los valores de referencia independientes de Qiskit. Sobre las 96 probabilidades de evento devueltas por QwenQPU, el error absoluto maximo fue 1,42e-5. No se han publicado resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El checkpoint raiz r5 es FP32 con 36.671.706.112 bytes de pesos, por lo que la inferencia completa requiere memoria suficiente para el checkpoint en FP32; la model card indica explicitamente "sufficient memory for the FP32 checkpoint".
- Las ejecuciones originales documentadas se realizaron en A100 de 80 GB con PyTorch 2.6.0+cu124 y Transformers 5.19.0.
- No se documentan requisitos de VRAM para cuantizaciones alternativas; no disponible.
- No se confirma que el modelo quepa en GPU de consumo (RTX 4090 u otras) en su formato publicado.
- Opciones de despliegue: carga directa con Transformers 5.19.0 (`AutoModelForCausalLM`, `trust_remote_code=False`); para la release compuesta anterior, instalador `install_qwenqpu.py` y runtime `QwenQPU-runtime/`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque cuantico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwenQPU | 9.167.926.528 | no disponible | Capas anadidas con compuertas fijas y lectura de probabilidad | component-specific-terms | Hugging Face (revision r5 y revision anterior 78dfa7b) |
| Qwen3.5-4B-Qwenputer (base) | no disponible en la informacion | no disponible | Ninguno; solo lenguaje | no disponible | Hugging Face |
| Qwen solo lenguaje (misma base, sin modulo) | mismos pesos de lenguaje | no disponible | Ninguno; 4/48 en el benchmark de circuitos | no disponible | Uso interno en el benchmark declarado |

No se dispone de informacion sobre otros modelos de la misma categoria (LLM con simulador cuantico integrado) para una comparativa adicional; no disponible.

## Limitaciones y advertencias

- El benchmark de 48 tareas es de alcance limitado: familias no Clifford y controles Clifford, sin datos publicados sobre escalado a mas qubits o profundidades mayores.
- El limite de 16.384 predicciones por tarea condiciona el exito; no se documenta el comportamiento fuera de ese presupuesto.
- El modulo cuantico usa coeficientes fijos y no se entrena de forma diferenciable, por lo que no mejora con fine-tuning convencional del componente de lenguaje.
- El checkpoint publicado es FP32 y de gran tamano, lo que restringe el despliegue a hardware con memoria amplia.
- La licencia es de terminos especificos por componente, con implicaciones para uso comercial que deben revisarse en docs/LICENSES.md antes de produccion.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue del componente de lenguaje.
- Riesgo de alucinacion en la generacion de circuitos: el modulo corrige el calculo numerico, pero la fase de traduccion de lenguaje a circuito depende del modelo base.
- El repositorio de Hugging Face referenciado en la model card (xi-zhao/QwenQPU) difiere del ID publicado (xxx1221/QwenQPU); conviene verificar la correspondencia de artefactos y hashes antes de desplegar.
- La release compuesta anterior y la r5 tienen layouts distintos; el codigo de runtime antiguo no aplica al checkpoint raiz actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxx1221/QwenQPU
- Modelo base: https://huggingface.co/divagr1925/Qwen3.5-4B-Qwenputer
- Paper (PDF): https://github.com/xi-zhao/OpenQuantum-papers/blob/main/outputs/qwenqpu/paper/main.pdf
- Codigo y demo: https://github.com/xi-zhao/QwenQPU
- Instrucciones de build y capas anadidas: https://github.com/xi-zhao/QwenQPU/blob/main/docs/ADDED_LAYERS.md
- Manifiesto de pesos y hashes: https://github.com/xi-zhao/QwenQPU/blob/main/evidence/added-layers/weight-manifest.json
- Tareas y puntuacion del benchmark: https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK_ADDED_LAYERS.md
- Arquitectura: https://github.com/xi-zhao/QwenQPU/blob/main/docs/ARCHITECTURE.md
- Benchmark de la release anterior: https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK.md
- Licencias por componente: https://github.com/xi-zhao/QwenQPU/blob/main/docs/LICENSES.md
