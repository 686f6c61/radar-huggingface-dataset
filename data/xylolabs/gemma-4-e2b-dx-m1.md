# Xylolabs/Gemma-4-E2B-DX-M1

## Resumen

Gemma-4-E2B-DX-M1 es un paquete de grafos compilados en formato DXNN v9 con cuantizacion INT8, derivado de google/gemma-4-E2B-it y publicado por Xylolabs. No es un modelo entrenado desde cero, sino una compilacion optimizada del decodificador de texto del modelo base para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El repositorio ocupa 8,4 GB e incluye 334 grafos compilados (243 de decodificacion y 91 de prefill batcheado con S = 16), junto con un paquete de runtime en host que contiene embeddings en BF16, escalas en FP32 y el tokenizer.

La relevancia de este artefacto es que demuestra la portabilidad de un modelo de lenguaje de la familia Gemma 4 a hardware de inferencia en el borde (edge NPU). Segun los datos del autor, el modelo completo reside en 2,68 GiB de LPDDR5 del DX-M1 (68,4 % de los 3,92 GiB disponibles) y alcanza 12,02 tokens por segundo en decodificacion y 483,2 ms de TTFT con prefill batcheado de 128 tokens. La arquitectura del modelo base es un transformer de 35 capas con atencion de ventana deslizante y atencion global con KV compartida desde la capa 15, anchura oculta de 1536, FFN de 6144 y vocabulario de 262.144 tokens.

La licencia declarada es Apache 2.0, heredada de google/gemma-4-E2B-it, y el autor indica modificaciones por Jiyong Youn (Xylolabs Inc.). El uso esta restringido en la practica a plataformas con una tarjeta DEEPX DX-M1 y firmware 2.7.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 35 capas con atencion de ventana deslizante y atencion global con KV compartida desde la capa 15; anchura oculta 1536, FFN 6144 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa --ctx 320) |
| Tipos de cuantizacion | INT8 en pesos de proyecciones lineales y LM-head (DXNN v9, I/O FP32); embeddings en BF16; RMSNorm, RoPE y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos .dxnn compilados (DXNN v9) mas paquete de runtime en host (embed.bf16, ple.bf16, host.f32, scales.f32, scales_prefill.f32, tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it es un transformer autoregresivo de 35 capas con atencion hibrida: capas de ventana deslizante combinadas con capas de atencion global que comparten KV desde la capa 15. La anchura oculta es de 1536 y la FFN de 6144, con proyecciones de embedding por capa (PLE, per-layer embeddings) y un LM-head atado de vocabulario 262.144. El modelo incluye etiquetas think en su formato de conversacion, segun se observa en el prompt de ejemplo del quickstart.

Sobre esta base, Xylolabs ha compilado el decodificador de texto a grafos DXNN v9 con cuantizacion INT8 en todas las proyecciones lineales y en los fragmentos del LM-head, manteniendo los embeddings en BF16 y las normas, tablas RoPE y escalas en FP32. Los 334 grafos (243 de decodificacion y 91 de prefill con S = 16) se ejecutan como una unica particion NPU (NPU 1 / CPU 0) residente en 2,68 GiB de LPDDR5. El host ejecuta en C++20 los embeddings de token, los embeddings por capa, RMSNorm, RoPE, atencion con KV compartida, softcap y argmax. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (el ejemplo del quickstart usa --max-new 64).
- Razonamiento con modo de pensamiento: el formato de prompt incluye etiquetas think.
- Prefill batcheado con S = 16 para reducir el tiempo hasta el primer token.
- Ejecucion de todas las proyecciones lineales y del LM-head en la NPU DX-M1, con el resto de operaciones en el host.
- Soporte de contexto configurable en tiempo de ejecucion (--ctx), con 320 tokens en el ejemplo documentado.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling y uso de agentes: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el paquete cubre solo el decodificador de texto.

## Casos de uso

- Inferencia de LLM en el borde con NPU DEEPX DX-M1: el paquete permite ejecutar un modelo de la familia Gemma 4 en una tarjeta M.2 de bajo consumo (3,92 GiB de LPDDR5) sin GPU, con 12,02 tokens por segundo en decodificacion y 2,68 GiB de memoria residente.
- Asistentes conversacionales embebidos en dispositivos: el runtime incluye tokenizer y formato de prompt con etiquetas think, adecuado para turnos de usuario y modelo en entornos sin conexion a la nube.
- Prototipado de pipelines de IA en el borde: el repositorio separa grafos (.dxnn), manifiesto con dimensiones y calibracion, y digests SHA-256, lo que facilita la integracion en sistemas de despliegue reproducibles.
- Evaluacion de cuantizacion INT8 frente a FP32: el autor publica datos de paridad (KL de 0,07926 en WikiText-2 y 89,41 % de top-1) que permiten medir la perdida de calidad al portar el modelo a NPU.
- Investigacion sobre atencion con KV compartida y ventana deslizante: el paquete expone la ejecucion de 35 capas con atencion hibrida y KV compartida desde la capa 15, util para estudiar el comportamiento de estas arquitecturas en hardware especializado.
- Benchmarking de runtimes alternativos: los datos de TTFT (483,2 ms con S = 16 frente a 747 ms de la referencia del fabricante) sirven como linea base para comparar implementaciones de runtime sobre DX-M1.
- Despliegue de bajo consumo en entornos industriales o de automocion: la ejecucion como particion unica NPU 1 / CPU 0 con 2,14 GiB en modo solo decodificacion encaja en presupuestos de memoria y latencia acotados.

## Benchmarks y rendimiento

Datos medidos por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5, host Ryzen 5 9600X) con dx_open_vlm (EXEC_BATCH) sobre dxm1-open 3.1.0 (exec_abi=3), prompt de 128 tokens, 128 tokens greedy de salida, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Grafos compilados | 243 decode + 91 prefill (S = 16); 334/334 en NPU 1 / CPU 0 (dx-com 2.5.1) |
| Memoria residente en DX-M1 | 2,14 GiB solo decode; 2,68 GiB con prefill batcheado (68,4 % de 3,92 GiB) |
| Tiempo de carga del modelo | 1.611 ms (con grafos de prefill) |
| TTFT con prefill batcheado (128 tokens) | 483,2 ms (S = 16; 1,55x mas rapido que la referencia del fabricante v0.4.3, 747 ms) |
| Throughput de decodificacion | 12,02 tokens/s solo decode (83,20 ms por token TPOT, 4,50 ms de calculo en host); 11,93 tokens/s con prefill cargado |
| Paridad FP32 en WikiText-2 (4.088 filas) | KL 0,07926; top-1 89,41 % (3.655/4.088); PPL 264,62 |
| Paridad FP32 en chat de 8 prompts (270 filas) | KL 0,03073; top-1 93,33 % (252/270); PPL 109,24 |
| Comprobacion greedy de 33 items | 30/33 correctas frente a 30/33 en BF16 (0 regresiones, 0 rotas) |
| Paridad del decodificador FP32 en host frente a PyTorch | 173/173 top-1; coseno medio 0,999999987 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: tarjeta DEEPX DX-M1 (dispositivo /dev/dxrt0, firmware 2.7.6) con 3,92 GiB de LPDDR5; el modelo ocupa 2,14 GiB en modo solo decodificacion y 2,68 GiB con prefill batcheado.
- Host: Linux de 64 bits con el runtime dx-open-runtime compilado en C++20 (CMake con DX_OPEN_NATIVE=ON); el ejemplo usa 6 hilos de CPU y un Ryzen 5 9600X.
- VRAM en GPU: no aplica; el paquete esta compilado para DXNN v9 y no se distribuyen pesos en safetensors ni GGUF para GPU.
- GPU consumer: no compatible; no hay soporte documentado para CUDA, ROCm ni Metal.
- Opciones de despliegue: dx_open_vlm del repositorio dx-open-runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 83,20 ms por token TPOT en decodificacion, 12,02 tokens/s, TTFT de 483,2 ms con prefill S = 16 y carga del modelo de 1.611 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-DX-M1 (Xylolabs) | no disponible (base E2B) | no disponible | 12,02 tokens/s en DX-M1; top-1 89,41 % frente a FP32 en WikiText-2 | Apache 2.0 | Hugging Face, requiere DX-M1 y dx-open-runtime |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Referencia del fabricante v0.4.3 (DEEPX) | no disponible | no disponible | TTFT de 747 ms con prefill de 128 tokens | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria en parametros, contexto o benchmarks estandar.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo funciona con una tarjeta DEEPX DX-M1 y firmware 2.7.6; no es ejecutable en GPU ni CPU convencionales.
- Cobertura parcial del modelo: solo se compila el decodificador de texto; no se incluyen vision, audio ni otras modalidades del modelo base.
- Cuantizacion INT8: la paridad frente a FP32 no es exacta (KL de 0,07926 en WikiText-2 y 89,41 % de top-1), por lo que puede haber degradacion en tareas sensibles a la precision.
- Contexto: no se documenta la longitud maxima de contexto del modelo base ni del paquete; el ejemplo usa --ctx 320, lo que sugiere ventanas cortas en el modo documentado.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible.
- Licencia: Apache 2.0 heredada de google/gemma-4-E2B-it, con modificaciones de Xylolabs; conviene revisar NOTICE y los terminos del modelo base antes de uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este paquete cuantizado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (14 de diciembre de 2026), por lo que no hay validacion externa de la comunidad.
- El prompt de ejemplo incluye etiquetas think; el comportamiento del modelo con y sin modo de pensamiento no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Gemma-4-E2B-DX-M1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del autor: https://huggingface.co/Xylolabs/Gemma-4-E2B-DX-M1/blob/main/BENCHMARKS.md
- Manifiesto: https://huggingface.co/Xylolabs/Gemma-4-E2B-DX-M1/blob/main/MANIFEST
- Datos entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
