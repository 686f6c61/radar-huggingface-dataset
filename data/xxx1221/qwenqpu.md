# xxx1221/QwenQPU

## Resumen

QwenQPU es un modelo derivado de Qwen3.5-4B-Qwenputer que incorpora un simulador de circuitos cuanticos compilado directamente en los pesos de cuatro capas estandar de Qwen3.5 mediante programacion en el espacio de pesos (weight-space programming, WSP). Lo desarrollan Xi Zhao, Jianhong Lv, Xuejun Zhang, Qisen Wu, Xiangxu Mu, Jingbo Wang, Ximo Wang y Yunlong Yu, y el checkpoint publicado bajo el identificador `xxx1221/QwenQPU` deriva de `divagr1925/Qwen3.5-4B-Qwenputer`.

El modelo permite que Qwen lea una pregunta, emita un circuito cuantico y, a lo largo de sucesivas llamadas de forward, almacene amplitudes complejas en la memoria Gated DeltaNet de esas cuatro capas, aplique compuertas H, X, T y CNOT y devuelva probabilidades de medida. Los pesos de esas capas se fijan por compilacion, sin entrenamiento por gradiente. El checkpoint r5 en la raiz del repositorio contiene 29 shards safetensors en FP32, 36 capas, 483 tensores y un payload de pesos de 36.671.706.112 bytes (unos 36,7 GB).

Su relevancia radica en que demuestra que un LLM puede alojar un registro cuantico interno verificable: en el benchmark de 48 tareas emparejadas de circuitos, el modelo base solo resuelve 4/48 (8,3 %) mientras QwenQPU resuelve 48/48 (100 %), con un error absoluto maximo de 1,42e-5 en las 96 probabilidades devueltas. El repositorio acumula 27 descargas y 2 likes, y la licencia es de terminos especificos por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con memorias Gated DeltaNet y cuatro capas adicionales que actuan como QPU compilada (weight-space programming) |
| Parametros totales | 9.167.926.528 segun metadatos del Hub; el checkpoint r5 tiene 36 capas y 483 tensores |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | component-specific-terms (other), con terminos por componente en el enlace del repositorio |
| Formato de pesos | safetensors (29 shards FP32 en la raiz), mas ficheros de configuracion, indice y tokenizador de 333.702 tokens |

## Arquitectura y entrenamiento

El checkpoint r5 parte de Qwen3.5 y anade cuatro capas estandar que contienen una red de puertas cuanticas con pesos fijos. Esas cuatro capas ejecutan un simulador de vector de estado: almacenan las amplitudes complejas en la memoria Gated DeltaNet, aplican las compuertas H, X, T (matrices reales fijas sobre pares de amplitudes) y CNOT (mediante mascara de control) y devuelven probabilidades de medida al final de la evolucion. El modelo anfitrion parsea instrucciones, suministra numeros aleatorios, agrega conteos y gestiona la generacion de lenguaje; el registro cuantico y el estado del decodificador de lenguaje son independientes.

Los pesos de estas capas no se obtienen por entrenamiento con gradiente, sino por compilacion mediante weight-space programming: el compilador fija sus valores de forma determinista. Los pesos de lenguaje provienen sin cambios de `divagr1925/Qwen3.5-4B-Qwenputer` en la revision `2d9068508f2b680badb7abcded96fdd107e9ba5d`, con 43 capas y tamano oculto 3968 en la release anterior; la release r5 reporta 36 capas y el layout del protocolo compact-addressed-v7 se documenta en `protocol-token-layout.json`. La release historica incluia ademas `QwenQPU.bundle.json` con `quantum_gates.json` (48 coeficientes FP32 H/X/T), configuracion y codigo Python de runtime, y sigue recuperable en la revision `78dfa7bcc58f6a66da3ba78a5b86aa5eb917aadf`. No se documenta RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto y razonamiento con Qwen3.5 como base.
- Simulacion de circuitos cuanticos en el espacio de pesos: compuertas H, X, T y CNOT sobre vectores de estado complejos.
- Evolucion del estado cuantico a lo largo de llamadas sucesivas de forward (state evolution en Gated DeltaNet) y muestreo terminal de medidas.
- Devolucion de probabilidades de eventos cuanticos y conteos de medidas al modelo de lenguaje.
- Verificacion de fidelidad: infidelidad normalizada por debajo de 7.1e-12 frente a simulacion independiente.
- Modificacion controlada de amplitudes almacenadas: invertir el signo de una amplitud antes de la ultima compuerta H desplaza la probabilidad de salida de 14,64 % a 85,36 %, en linea con la prediccion.
- Ejecucion de ejemplos completos de referencia: 0,1464464664 para el evento H-T-H (referencia 0,1464466094) y 0,5 en cada extremo de un GHZ de seis qubits.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en programacion en el espacio de pesos: usar QwenQPU como banco de pruebas para estudiar como un LLM aloja un registro cuantico y como un cambio puntual en una amplitud altera la estadistica de salida, explotando el experimento de interferencia de un qubit documentado.
- Validacion cruzada de simuladores cuanticos: comparar el estado complejo interno del modelo con un simulador externo como Qiskit; el articulo reporta infidelidad normalizada inferior a 7.1e-12, lo que lo hace apto para pruebas de consistencia.
- Prototipos de flujos de generacion de circuitos cuanticos: el modelo lee un enunciado en lenguaje natural, emite el circuito y devuelve las probabilidades de los eventos solicitados en una sola cadena de llamadas al modelo.
- Docencia y demos interactivas de mecanica cuantica: con compuertas H, X, T y CNOT y soporte para circuitos de varios qubits (ejemplo GHZ de seis qubits con probabilidad 0,5 en cada extremo), sirve para ilustrar interferencia y entrelazamiento de forma reproducible.
- Harness de evaluacion de tareas cuanticas: el conjunto de 48 tareas emparejadas con umbral de tolerancia 5e-5 sobre probabilidades y limite de 16.384 predicciones por tarea se puede reutilizar como referencia para evaluar futuras variantes del modelo.
- Demostracion de reprogramabilidad funcional sin reentrenamiento: el compilador fija pesos sin gradiente; un investigador puede reemplazar la red de puertas fijada y reprobar el comportamiento sin reentrenar el modelo de lenguaje, siempre que respete la licencia por componentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 48 tareas emparejadas de circuitos, con tolerancia de 5e-5 frente a Qiskit y limite de 16.384 predicciones por tarea:

| Familia de tarea | Qwen (solo lenguaje) | QwenQPU |
|---|---:|---:|
| No-Clifford (36 tareas) | 2/36 | 36/36 |
| Controles Clifford (12 tareas) | 2/12 | 12/12 |
| Total (48 tareas) | 4/48 (8,3 %) | 48/48 (100 %) |

- Error absoluto maximo en las 96 probabilidades de evento devueltas por QwenQPU: 1.42e-5.
- Ejemplo H-T-H: 0,1464464664 frente a referencia 0,1464466094.
- GHZ de seis qubits: 0,5 en cada extremo.
- Infidelidad normalizada frente a simulacion independiente: inferior a 7.1e-12.
- Un simulador externo Qiskit resolvio las mismas 48 peticiones con menor latencia.
- No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de lenguaje en la informacion disponible.

## Requisitos de hardware

- Checkpoint FP32 de 36,7 GB de payload en los pesos (29 shards safetensors); el repo completo ocupa 55,5 GB.
- La carga de ejemplo usa `AutoModelForCausalLM.from_pretrained(..., dtype=torch.float32)` con Transformers 5.19.0, por lo que se necesita memoria suficiente para el checkpoint FP32 en el dispositivo elegido.
- VRAM estimada para inferencia: no disponible de forma especifica; el peso FP32 (36,7 GB) no cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en precision completa.
- GPU recomendadas: no disponibles; por tamano, el uso en FP32 encaja en GPUs de centro de datos como A100 80 GB o H100, pero no se documenta ninguna configuracion validada.
- Opciones de despliegue: Transformers con `trust_remote_code=False`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; solo se indica que Qiskit externo resuelve las mismas tareas con menor latencia que QwenQPU.
- Para la release historica se documenta ademas un script `install_qwenqpu.py` que despliega el runtime Python `QwenQPU-runtime/` junto al checkpoint de lenguaje.

## Comparativa con modelos similares

No se dispone de benchmarks publicados de modelos comparables en la misma tarea (simulacion cuantica embebida en los pesos de un LLM). Como referencia interna, la model card solo contrasta el mismo modelo base de lenguaje sin capas QPU:

| Sistema | Parametros | Contexto | Tareas cuanticas resueltas (48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwenQPU (r5, FP32) | 9.167.926.528 | no disponible | 48/48 (100 %) | component-specific-terms | Hugging Face, 27 descargas |
| Qwen3.5 base (solo lenguaje) | no disponible | no disponible | 4/48 (8,3 %) | no disponible | no disponible |
| Qiskit (simulador clasico externo) | no aplica | no aplica | 48/48 con menor latencia | no disponible | herramienta externa |

## Limitaciones y advertencias

- El checkpoint se distribuye en FP32 (36,7 GB de pesos), lo que descarta su ejecucion en GPUs de consumo estandar en precision completa.
- La licencia es `component-specific-terms` (other); hay que revisar `LICENSES.md` antes de cualquier uso comercial o redistribucion.
- Los terminos de la libreria y el codigo del runtime difieren entre la release r5 y la historica; la documentacion advierte de que el runtime compuesto y su instalador pertenecen a la release historica, no al checkpoint r5 por defecto.
- Idiomas soportados no disponibles; no se deben asumir capacidades multilingues certificadas.
- La longitud de contexto no esta documentada.
- Riesgo de alucinacion: no se documenta un estudio especifico; si se documenta que el modelo base de lenguaje (sin capas QPU) solo resuelve 4/48 tareas cuanticas, por lo que las respuestas sin verificacion contra el estado interno pueden ser erroneas.
- El benchmark exige una tolerancia estricta (5e-5) y un limite de 16.384 predicciones por tarea; fuera de esas condiciones no hay garantia de correctitud.
- El registro cuantico y el estado del decodificador de lenguaje son independientes: no se asume coherencia automatica entre la salida en lenguaje del modelo y el estado cuantico interno.
- Se requiere Transformers 5.19.0 y el layout de protocolo compact-addressed-v7 documentado en `protocol-token-layout.json`; otras versiones pueden no cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/xxx1221/QwenQPU
- Modelo base: https://huggingface.co/divagr1925/Qwen3.5-4B-Qwenputer
- Repositorio y demo: https://github.com/xi-zhao/QwenQPU
- Paper (PDF): https://github.com/xi-zhao/OpenQuantum-papers/blob/main/outputs/qwenqpu/paper/main.pdf
- Arquitectura: https://github.com/xi-zhao/QwenQPU/blob/main/docs/ARCHITECTURE.md
- Capas anadidas y compilacion: https://github.com/xi-zhao/QwenQPU/blob/main/docs/ADDED_LAYERS.md
- Benchmark (release historica): https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK.md
- Benchmark de capas anadidas (tareas y puntuacion): https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK_ADDED_LAYERS.md
- Manifiesto de pesos y hashes: https://github.com/xi-zhao/QwenQPU/blob/main/evidence/added-layers/weight-manifest.json
- Licencias por componente: https://github.com/xi-zhao/QwenQPU/blob/main/docs/LICENSES.md
