# wyrmdt/Qwen4-35B-A2B-3B-Asymmetric-Prefill-Adapter

## Resumen

Qwen4-35B-A2B-3B-Asymmetric-Prefill-Adapter es un adaptador "sidecar" en formato GGUF publicado por wyrmdt sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es emular una arquitectura asimétrica de prefill y decode —en la línea de DeepSeek 4.1— reduciendo los parámetros activos durante la fase de prefill de 3.0B a 2.001B, mientras mantiene intactos los pesos de decode. El resultado declarado es un ahorro del 78.8% en evaluaciones de expertos enrutados (68 de 320 slots activos en 40 capas) con un supuesto de calidad pendiente de validación formal.

El adaptador se apoya en el checkpoint base Qwen/Qwen4-35B-A3B y requiere un fork modificado del motor de inferencia (llama.cpp o RustingStrata, rama `asymmetry-studies`) para funcionar. Se entrenó mediante auto-destilación durante 200 pasos (2.048M tokens) con longitudes de secuencia de 2K a 4K, usando los datasets ultrachat_200k, Magicoder-OSS-Instruct-75K y fineweb-edu.

La relevancia práctica del proyecto es experimental: demuestra que es viable aplicar "cirugía de pesos" sobre un MoE para separar el coste de prefill y decode, con ganancias de velocidad de prefill del 20-35% en llama.cpp sobre AMD Radeon RX 9070 XT. No obstante, se trata de una prueba de concepto con benchmarks downstream pendientes y con un número de descargas nulo en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (GatedDeltaNet + Qwen Sparse Attention, Hyper-Connections, tablas Engram/PLE); adaptador asimétrico prefill/decode |
| Parametros totales | No verificado (el recuento de la etiqueta del modelo no está verificado; el repo pesa 0.5 GB por ser adaptador GGUF) |
| Parametros activos | 2.001B en prefill y 3.0B en decode (según el autor) |
| Longitud de contexto | Hasta 128K+ evaluado en pruebas de velocidad del autor; retención en contexto largo sin benchmark exhaustivo |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en GGUF; requiere el base Qwen/Qwen4-35B-A3B en cualquier cuantización para GGUF o BF16/INT8 para PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sidecar); requiere checkpoint base Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador actúa sobre la arquitectura MoE del modelo base realizando una "cirugía de pesos" para reducir los expertos enrutados activos durante el prefill: de 68/320 slots activos a un subconjunto menor que reduce los parámetros activos de 3.0B a 2.001B, manteniendo los pesos de decode bit-idénticos al base (`torch.equal(h_teacher, h_decode) == True`). Los routers de decode (`k=8`), expertos compartidos base, capas de atención (GatedDeltaNet y Qwen Sparse Attention), Hyper-Connections y tablas Engram/PLE se mantienen sin cambios.

El entrenamiento se realizó por auto-destilación (self-distillation) durante 200 pasos, 2.048M tokens, con longitudes de secuencia de 2K-4K. Los datasets citados son HuggingFaceH4/ultrachat_200k, ise-uiuc/Magicoder-OSS-Instruct-75K y HuggingFaceFW/fineweb-edu. El autor declara que la columna vertebral (backbone) quedó congelada por falta de cómputo, y reconoce que en futuros intentos de cirugía a 2B encode/2B decode podría no mantener la calidad sin post-entrenamiento completo.

## Capacidades

- Generación de texto en pipeline text-generation (capacidades detalladas heredadas del modelo base, no documentadas específicamente en la ficha).
- Emulación de prefill asimétrico: ejecuta una menor fracción de expertos enrutados en la fase de prompt y los expertos completos en la fase de decode.
- Compatibilidad con cuantizaciones del modelo base (cualquier cuantización GGUF para inferencia sidecar, o BF16/INT8 en PyTorch).
- Soporte de contexto largo hasta 128K en pruebas de скорость (no validado exhaustivamente en retención).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servidores de inferencia con hardware de consumo (VRAM + DDR5) y MoE descargado a CPU: el adaptador reduce el coste de prompt-processing, que domina la latencia en este tipo de despliegues; el autor reporta hasta 2.0× de aceleración en prefill con RustingStrata en Vulkan.
- Evaluación de técnicas de cirugía de pesos y destilación asimétrica: útil para investigadores que study cómo separar los cómputos de prefill y decode en arquitecturas MoE sin reentrenar el backbone.
- Investigación sobre arquitecturas asimétricas tipo DeepSeek: base experimental para probar si la reducción de expertos enrutados en prefill mantiene la calidad en tareas downstream.
- Despliegues de baja concurrencia con prompts largos: el prefill es el cuello de botella, y la reducción de 68 a menos slots activos (78.8% menos evaluaciones) reduce el tiempo de prefill 19-35% en llama.cpp.
- Bancos de pruebas de motores de inferencia GGUF: sirve como referencia para validar motores modificados (fork `asymmetry-studies` de llama.cpp y de RustingStrata).
- Prototipos de chat y generación asistida en entornos académicos con presupuesto de GPU limitado: siempre que se acepte la falta de benchmarks formales de calidad.

## Benchmarks y rendimiento

El autor publica únicamente benchmarks de velocidad de inferencia (sin benchmarks de calidad downstream). Resultados en AMD Radeon RX 9070 XT:

### llama.cpp (ROCm HIP, `-ncmoe 20`, KV q8_0, MTP=2)

| Contexto | Prefill base | Prefill A2B | Diff prefill | Decode base | Decode A2B | Diff tiempo total |
|---|---|---|---|---|---|---|
| 2K (~2.285 tok) | 375.1 tok/s | 506.4 tok/s | 1.35× | 57.8 tok/s | 55.0 tok/s | 1.24× |
| 8K (~8.393 tok) | 398.1 tok/s | 527.4 tok/s | 1.32× | 47.0 tok/s | 49.0 tok/s | 1.29× |
| 16K (~17.210 tok) | 392.4 tok/s | 508.4 tok/s | 1.30× | 45.5 tok/s | 42.3 tok/s | 1.27× |
| 32K (~32.930 tok) | 368.1 tok/s | 460.9 tok/s | 1.25× | 53.0 tok/s | 49.8 tok/s | 1.24× |
| 64K (~63.755 tok) | 330.2 tok/s | 411.3 tok/s | 1.25× | 45.5 tok/s | 45.1 tok/s | 1.24× |
| 128K (~131.469 tok) | 272.3 tok/s | 323.0 tok/s | 1.19× | 34.8 tok/s | 31.8 tok/s | 1.19× |

### RustingStrata (Vulkan, KV q8, MTP=2)

| Contexto | Prefill base | Prefill A2B | Diff prefill | Decode base | Decode A2B | Diff tiempo total |
|---|---|---|---|---|---|---|
| 2.426 tok | 577.0 tok/s | 2.040,3 tok/s | 3.54× | 91.5 tok/s | 108.7 tok/s | 1.26× |
| 4.152 tok | 1.108,4 tok/s | 2.751,6 tok/s | 2.48× | 101.9 tok/s | 101.0 tok/s | 1.91× |
| 14.789 tok | 1.125,3 tok/s | 2.571,7 tok/s | 2.29× | 112.4 tok/s | 118.7 tok/s | 1.91× |
| 33.660 tok | 1.158,7 tok/s | 1.873,4 tok/s | 1.62× | 116.8 tok/s | 114.7 tok/s | 1.55× |
| 66.205 tok | 1.008,9 tok/s | 1.229,5 tok/s | 1.22× | 131.4 tok/s | 127.0 tok/s | 1.19× |
| 131.072 tok | 649.2 tok/s | 700.4 tok/s | 1.08× | 91.3 tok/s | 72.2 tok/s | 1.08× |

Benchmarks downstream (MMLU-Pro, LiveCodeBench, RULER): no disponibles; el autor indica que están planificados. Las métricas publicadas son divergencia KL teacher-student y acuerdo Top-1 de token (valores no incluidos en la información proporcionada). En GPU de centro de datos con VRAM completa se espera una ganancia modesta (~1.15×-1.25×), según el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por sí solo; requiere el checkpoint base Qwen/Qwen4-35B-A3B (tamaño de pesos del base no especificado en la ficha).
- GPU recomendadas: el autor reporta resultados en AMD Radeon RX 9070 XT con ROCm HIP y con Vulkan; en GPUs de centro de datos (A100, H100) la ganancia esperada es moderada (~1.15×-1.25×) porque los expertos enrutados representan ~36% de los FLOPs de proyección activos.
- Hardware de consumo: requisito de `-ncmoe 20` (descarga de 20 capas a CPU) en llama.cpp, indicando que no cabe completo en VRAM de 16 GB típica; el base soporta cualquier cuantización GGUF, pero el tamaño concreto no se detalla.
- Opciones de despliegue: llama.cpp (fork `asymmetry-studies` de joelAVS) y RustingStrata (fork `asymmetry-studies` de joelAVS); soporte en PyTorch con BF16/INT8. No se menciona vLLM, Ollama ni TGI.
- Latencia y throughput: ver tablas de benchmarks arriba; prefill entre 323 y 2.751,6 tok/s según motor y contexto; decode entre ~32 y ~131 tok/s.

## Comparativa con modelos similares

No se dispone de datos del modelo base Qwen/Qwen4-35B-A3B en la información proporcionada para realizar una comparativa cuantitativa. Como referencia estructural, el adaptador se compara implícitamente con:

| Modelo | Relación | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | Modelo del que deriva | Hasta 128K+ (pruebas del autor) | No disponible | Requerido para ejecutar el adaptador |
| DeepSeek 4.1 | Arquitectura asimétrica inspiradora | No disponible | No disponible | Referencia conceptual |
| Adaptador A2B (este) | Variante asimétrica | Hasta 128K+ | Apache-2.0 | 0 descargas, 0 likes |

Comparativa detallada de parámetros, rendimiento y benchmarks: no disponible.

## Limitaciones y advertencias

- Horizonte de entrenamiento corto: destilado solo 200 pasos (2.048M tokens) con secuencias de 2K-4K; no se ha validado exhaustivamente la retención de información en contexto largo (32K-128K+) bajo el estado recurrente de GatedDeltaNet.
- Backbone congelado: el autor carece de cómputo para un post-entrenamiento completo; futuros intentos de cirugía 2B encode / 2B decode podrían degradar la calidad.
- Sin benchmarks downstream formales: MMLU-Pro, LiveCodeBench y RULER están pendientes; solo existen métricas de divergencia KL y acuerdo Top-1.
- Requiere forks específicos de los motores: no funciona en llama.cpp estándar ni en RustingStrata upstream; dependencia de la rama `asymmetry-studies` de joelAVS.
- Ganancia limitada en GPU de centro de datos: solo ~1.15×-1.25×, ya que los expertos enrutados pesan ~36% de los FLOPs activos.
- Riesgo de alucinación y sesgos: no evaluados; no hay información sobre sesgos específicos.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe fuera del modelo base.
- Estado experimental: 0 descargas y 0 likes en el momento de la consulta; proyecto en fase de prueba de concepto.
- Licencia Apache-2.0: permisiva para uso comercial, pero el uso en producción está condicionado por la falta de benchmarks de calidad y por la dependencia de motores modificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wyrmdt/Qwen4-35B-A2B-3B-Asymmetric-Prefill-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork llama.cpp (rama asymmetry-studies): https://github.com/joelAVS/llama.cpp/tree/asymmetry-studies
- Fork RustingStrata (rama asymmetry-studies): https://github.com/joelAVS/RustingStrata/tree/asymmetry-studies
