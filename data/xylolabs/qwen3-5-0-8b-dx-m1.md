# Xylolabs/Qwen3.5-0.8B-DX-M1

## Resumen

Qwen3.5-0.8B-DX-M1 es una compilación cuantizada a INT8 del modelo Qwen/Qwen3.5-0.8B (commit `2fc06364715b`), publicada por Xylolabs para su ejecución sobre aceleradores NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. No se trata de un modelo entrenado desde cero, sino de un paquete de grafos DXNN v9 precompilados (224 grafos: 128 de decodificación y 96 de prefill por lotes con S=16) más un pack de runtime de host en C++20 que ejecuta las operaciones no soportadas por la NPU (embeddings, normas, RoPE, actualizaciones de estado Gated DeltaNet, atención y argmax).

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida de 24 capas: 18 capas Gated DeltaNet (atención lineal con estado recurrente) y 6 capas de atención completa con compuerta. La compilación ocupa 1,18 GiB de LPDDR5 en la NPU (el 30,1 % de los 3,92 GiB disponibles en una tarjeta DX-M1 M.2) y alcanza 33,01 tokens/s de decodificación con un TTFT de 462,2 ms para un prompt de 128 tokens, lo que la hace relevante para despliegues de inferencia en el borde (edge) con presupuesto energético y de memoria muy ajustados.

La relevancia actual radica en que demuestra un flujo completo de cuantización y compilación para NPUs de borde con paridad numérica verificada frente a FP32 (0,00984 de KL en WikiText-2 y 93,76 % de coincidencia top-1), algo poco habitual en el ecosistema de aceleradores especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas Gated DeltaNet + 6 capas de atención completa con compuerta (24 capas en total) |
| Parametros totales | 0,8B (según el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de quickstart usa `--ctx 320`) |
| Tipos de cuantizacion | INT8 en pesos de proyecciones lineales y LM-head (DXNN v9); embeddings en BF16; normas, RoPE, escalas y parámetros DeltaNet en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos `.dxnn` compilados (224 archivos) + pack de host (`embed.bf16`, `host.f32`, `scales.f32`, `scales_prefill.f32`, `dims.txt`, `dims.json`, `graphs.txt`, `prefill.txt`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B combina dos mecanismos de atención en una arquitectura híbrida de 24 capas: 18 capas Gated DeltaNet, un mecanismo de atención lineal con actualizaciones de estado recurrentes que reduce el coste computacional frente a la atención cuadrática, y 6 capas de atención completa con compuerta. Esta mezcla permite manejar secuencias largas con un coste de memoria y cómputo menor que un transformer denso equivalente.

La compilación de Xylolabs no modifica los pesos del modelo base, sino que los cuantiza a INT8 para las proyecciones lineales de las 24 capas y para los 32 fragmentos (shards) del LM-head con pesos atados (tied). Los embeddings de tokens se mantienen en BF16 y las operaciones sensibles a la precisión (normas, convoluciones causales, parámetros de decaimiento de DeltaNet, tablas RoPE y escalas de entrada/salida) permanecen en FP32. El runtime de host está escrito en C++20 y ejecuta las operaciones que la NPU no cubre, mientras que los 224 grafos DXNN se ejecutan como una única partición NPU (`NPU 1 / CPU 0`). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que esos datos corresponden al modelo base y no se detallan en la model card proporcionada.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (el ejemplo de quickstart usa 128 tokens de salida greedy).
- Razonamiento con etiquetas think: el prompt de ejemplo incluye etiquetas think vacías, lo que indica que el modelo base soporta un modo de razonamiento explícito.
- Prefill por lotes con S=16 (96 grafos de prefill) y decodificación token a token (128 grafos de decodificación).
- Ejecución en NPU DEEPX DX-M1 con residencia completa en LPDDR5 (1,18 GiB con prefill; 0,71 GiB solo con decodificación).
- Paridad numérica verificada frente a FP32: 0,00984 KL y 93,76 % top-1 en WikiText-2; 0,00814 KL y 96,31 % top-1 en un conjunto de 8 prompts de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en el borde con presupuesto de memoria reducido: el modelo reside en 1,18 GiB de LPDDR5 en una tarjeta DX-M1 M.2, lo que permite desplegar un LLM de 0,8B en dispositivos con menos de 4 GiB de memoria y sin GPU dedicada, por ejemplo en cámaras inteligentes, pasarelas industriales o equipos de robótica.
- Asistentes locales de baja latencia: con 33,01 tokens/s de decodificación y un TTFT de 462,2 ms para 128 tokens, es adecuado para aplicaciones interactivas en las que el usuario espera respuestas en menos de un segundo tras enviar la consulta.
- Procesamiento de prompts por lotes en dispositivos de borde: los 96 grafos de prefill con S=16 permiten procesar lotes de 16 secuencias en paralelo, útil para clasificación de texto, extracción de entidades o resumen en pipelines de ingesta de datos en el borde.
- Razonamiento ligero con etiquetas think: el modo de razonamiento del modelo base permite tareas de cadena de pensamiento en dominios acotados (por ejemplo, resolución de problemas aritméticos o lógicos sencillos) sin requerir un modelo de mayor tamaño.
- Prototipado de pipelines NPU: el paquete incluye manifiesto con dimensiones por grafo, metadatos de calibración y hashes SHA-256, lo que facilita la verificación de integridad y la reproducibilidad en entornos de desarrollo con `dx-open-runtime`.
- Evaluación comparativa de cuantización: los datos de paridad FP32 (KL, top-1, PPL) permiten usar este paquete como referencia para medir el impacto de la cuantización INT8 en NPUs especializadas frente a ejecuciones en GPU o CPU.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de la compilación facilita su integración en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

Los datos siguientes están medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5, host Ryzen 5 9600X) con `dx_open_vlm` (`EXEC_BATCH`) sobre `dxm1-open 3.1.0` (`exec_abi=3`), prompt de 128 tokens, 128 tokens de salida greedy y mediana de 10 ejecuciones.

| Metrica | Valor |
|---|---|
| Grafos compilados | 128 decode + 96 prefill (S=16); 224/224 en `NPU 1 / CPU 0` (`dx-com 2.5.1`) |
| Memoria residente en DX-M1 | 0,71 GiB solo decode; 1,18 GiB con prefill (30,1 % de 3,92 GiB LPDDR5) |
| Tiempo de carga del modelo | 648 ms (con grafos de prefill) |
| TTFT con prefill por lotes (128 tokens) | 462,2 ms (`dxm1-open 3.0.0`); 518,6 ms (`dxm1-open 3.1.0`) |
| Throughput de decodificación | 33,01 tokens/s (30,29 ms por token TPOT, 3,03 ms de matemáticas en host) |
| Paridad WikiText-2 FP32 (4.088 filas) | 0,00984 KL; 93,76 % (3.833/4.088) top-1; 25,45 PPL |
| Paridad chat FP32 (8 prompts, 298 filas) | 0,00814 KL; 96,31 % (287/298) top-1; 4,47 PPL |
| Verificación de respuestas greedy (33 ítems) | 21/33 correctas frente a 22/33 en BF16 (0 regresiones, 0 roturas) |
| Paridad del decodificador FP32 en host (C++20 vs PyTorch) | 194/194 top-1; coseno medio 0,9999999999993 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,71 GiB de LPDDR5 en la NPU solo para decodificación; 1,18 GiB con grafos de prefill por lotes.
- GPU recomendadas: no aplica; el paquete está compilado exclusivamente para NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5).
- Cabe en consumer GPU: no, los grafos `.dxnn` son específicos de la NPU DX-M1 y no se ejecutan en GPU convencionales.
- Opciones de despliegue: `dx-open-runtime` (C++20, compilación con CMake y `-DDX_OPEN_NATIVE=ON`) sobre Linux de 64 bits con `/dev/dxrt0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TTFT de 462,2 ms (128 tokens, `dxm1-open 3.0.0`) o 518,6 ms (`dxm1-open 3.1.0`); TPOT de 30,29 ms (33,01 tokens/s); tiempo de carga de 648 ms.
- Requisitos de host: procesador x86-64 (el benchmark usa Ryzen 5 9600X), 6 hilos en el ejemplo de quickstart (`--threads 6`), y las operaciones de embeddings, normas, RoPE, estado DeltaNet, atención y argmax se ejecutan en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-DX-M1 (este) | 0,8B | No disponible | Apache 2.0 | Hugging Face (repo de 1,8 GB) | Compilación INT8 para NPU DX-M1; 33,01 tok/s en DX-M1 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache 2.0 | Hugging Face | Modelo original en BF16/FP32; requiere GPU o CPU |
| Alternativas de 0,8B en formato GGUF | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto, rendimiento o licencia. Los únicos datos comparables son los del modelo base Qwen/Qwen3.5-0.8B, del que esta compilación deriva.

## Limitaciones y advertencias

- Dependencia de hardware específico: los grafos `.dxnn` solo se ejecutan en NPU DEEPX DX-M1 con firmware 2.7.6 y el runtime `dx-open-runtime`; no son portables a GPU, CPU ni otras NPUs.
- Precisión reducida: la cuantización INT8 introduce una pérdida de paridad frente a FP32 (0,00984 KL en WikiText-2, 93,76 % top-1), y en la verificación greedy de 33 ítems el modelo acierta 21 frente a 22 del BF16.
- Contexto limitado en el ejemplo: el quickstart usa `--ctx 320`, lo que sugiere que la ventana práctica en esta compilación puede ser reducida; no se especifica la longitud máxima soportada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación para esta compilación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de modificación de Jiyong Youn (Xylolabs Inc.) y el archivo NOTICE.
- Repositorio sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- El paquete incluye 224 grafos y un pack de host; la integración requiere compilar el runtime en C++20, lo que añade complejidad operativa frente a un despliegue con llama.cpp o vLLM.
- No se detallan datos de entrenamiento, dataset ni proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información proporcionada)
- Manifiesto: MANIFEST (referenciado en la model card, sin URL directa en la información proporcionada)
- Datos cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/ (referenciado en la model card)
