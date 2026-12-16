# Xylolabs/Llama-3.2-3B-Instruct-DEEPX

## Resumen

Llama-3.2-3B-Instruct-DEEPX es un empaquetado cuantizado en INT8 del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por Xylolabs y compilado en formato DXNN v9 para su ejecución en el acelerador NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión orientada al despliegue en hardware de borde (edge NPU), con pesos cuantizados a 8 bits y grafos precompilados para inferencia en el chip.

El interés práctico del paquete reside en que permite ejecutar un modelo de 3.000 millones de parámetros de la familia Llama 3.2 en un módulo M.2 de bajo consumo (DX-M1) con un footprint de 3,00 GiB en decodificación y 5,64 GiB cuando se añade prefill con S = 16, ofreciendo 10,05 tokens/s de decodificación y 1.080,8 ms de tiempo hasta el primer token en las condiciones medidas por el autor.

El repositorio ocupa 8,3 GB y se distribuye bajo la licencia Llama 3.2 Community License, con la librería dxrt como dependencia de ejecución. Es un proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct); empaquetado como grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 3B (modelo base: meta-llama/Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea --ctx 512 y --max-new 128 |
| Tipos de cuantizacion | INT8 (pesos cuantizados, empaquetado DXNN v9) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Llama 3.2 Community License (con Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | Pack DXNN v9 (directorio pack/, graphs/, prefill_s16/); no safetensors ni GGUF |
| Libreria de ejecucion | dxrt (dx-open-runtime) |
| Hardware objetivo | DEEPX DX-M1 (modulo M.2) |
| Commit del modelo base | 0cb88a4f764b |
| Tamano del repositorio | 8,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct de Meta, un transformer decoder-only con atención causal estándar y 3.000 millones de parámetros, afinado por instrucciones por Meta. Xylolabs no ha entrenado el modelo: ha realizado una cuantización a INT8 y una compilación a grafos DXNN v9 específicos para la NPU DX-M1, con un pack de pesos y grafos separados para decodificación y para prefill (S = 16).

No se dispone de información sobre el proceso de cuantización (calibración, algoritmo, capas excluidas) más allá de la referencia al repositorio tensix-bfp-gptq en los enlaces de la model card, ni sobre datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineamiento (RLHF/DPO) aplicadas en el modelo base. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal en este empaquetado.

## Capacidades

- Generación de texto en inglés y otros idiomas soportados por Llama 3.2 (la model card no detalla la lista de idiomas).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruct de Llama 3.2 3B.
- Generación de código y matemáticas básicas, dentro de las capacidades del modelo base de 3B.
- Ejecución en NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime (binario dx_open_llm).
- Modo de prefill opcional con grafo dedicado (prefill_s16) para reducir el tiempo hasta el primer token.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde sin GPU: el paquete está compilado para DX-M1 y permite ejecutar un modelo de 3B en un módulo M.2 con 3,00 GiB de footprint en decodificación, adecuado para equipos embebidos, cámaras inteligentes o gateways industriales con restricciones de consumo.
- Asistentes locales de texto en kioscos o terminales: con 10,05 tokens/s de decodificación y 1.080,8 ms de TTFT, es viable para respuestas cortas en interfaces de atención en punto de venta o mostradores.
- Clasificación y resumen de documentos en el borde: el modelo puede procesar entradas de hasta 512 tokens (según el ejemplo de uso) para resumir tickets, correos o informes antes de enviarlos a un servidor.
- Generación de borradores de código en entornos aislados: al ejecutarse localmente en NPU, permite autocompletado o generación de fragmentos sin enviar código a la nube.
- Procesamiento de lenguaje natural en redes industriales air-gapped: al no requerir conexión externa, encaja en entornos con requisitos de confidencialidad donde no se permite el acceso a APIs en la nube.
- Prototipado de pipelines de IA en hardware DEEPX: el repositorio incluye grafos y pack listos para usar con dx_open_llm, lo que facilita validar latencias y calidad (WikiText-2 KL 0,03548; Chat KL 0,01206) antes de integrar el modelo en un producto.
- Evaluación de cuantización INT8 en NPU: útil para investigadores que comparan la degradación de calidad frente al modelo base en FP16/BF16 usando las métricas KL y answer check (24/33) publicadas.

## Benchmarks y rendimiento

Datos publicados por el autor en DEEPX DX-M1 M.2 (dx_open_llm, dxm1-open 3.2.2, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 3,00 GiB decode / 5,64 GiB con prefill S = 16 |
| TTFT | 1.080,8 ms |
| Decodificacion | 10,05 tok/s (99,49 ms/tok) |
| WikiText-2 KL | 0,03548 (92,9 %) |
| Chat KL | 0,01206 (97,5 %) |
| Answer check | 24/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas KL y answer check son específicas del empaquetado y miden la fidelidad respecto al modelo base, no el rendimiento absoluto de la tarea.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1 en formato módulo M.2; no se documenta ejecución en GPU ni CPU.
- Footprint de memoria: 3,00 GiB en decodificación y 5,64 GiB con prefill S = 16 (según el autor).
- No cabe en GPU de consumo: el paquete está compilado para DXNN v9 y depende de dxrt; no se distribuyen pesos en safetensors ni GGUF para usar con llama.cpp, vLLM, Ollama o TGI.
- Despliegue: exclusivamente mediante dx-open-runtime (binario dx_open_llm, compilado con Cargo/Rust) en el commit c0595df1a3b64ea366f1dc179c3c0d321cd18400.
- Latencia y throughput medidos: TTFT de 1.080,8 ms y 10,05 tok/s en decodificación con 128 tokens de entrada y 128 de salida en modo greedy.
- El ejemplo de uso emplea --threads 6, --ctx 512, --max-new 128 y las banderas --fast y --fast-math.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-DEEPX | 3B | No disponible | DXNN v9 INT8 / NPU DX-M1 | Llama 3.2 Community License | Hugging Face (Xylolabs) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (según model card de Meta) | Safetensors / GPU, CPU | Llama 3.2 Community License | Hugging Face (Meta) |
| Llama-3.2-3B-Instruct cuantizado GGUF (comunidad) | 3B | 128K | GGUF Q4/Q8 / llama.cpp | Llama 3.2 Community License | Hugging Face (múltiples autores) |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF es el backend de ejecución: DEEPX solo funciona en la NPU DX-M1 con dxrt, mientras que el modelo base y los GGUF se ejecutan en GPU o CPU con stacks estándar. No se dispone de comparativas de rendimiento con otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware DEEPX DX-M1 y del runtime dxrt: no es portable a GPU, CPU ni a otros aceleradores sin reconversión.
- Los pesos están cuantizados a INT8, lo que introduce una degradación medible frente al modelo base (WikiText-2 KL 0,03548; Chat KL 0,01206; answer check 24/33).
- Ventana de contexto efectiva limitada en el ejemplo de uso a 512 tokens; no se documenta el máximo soportado por el empaquetado.
- No se documentan idiomas soportados ni evaluación multilingüe en el paquete.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: existen restricciones de uso comercial y de redistribución que deben revisarse antes de producción.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni soporte contrastado.
- Riesgo de alucinación inherente a un modelo de 3B, no mitigado en este empaquetado.
- No se documenta soporte de tool calling, agentes ni visión; no asumir estas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct (commit 0cb88a4f764b)
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime (commit c0595df1a3b64ea366f1dc179c3c0d321cd18400)
- Repositorio tensix-bfp-gptq (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: archivo LICENSE en el repositorio del modelo
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Benchmarks y manifiesto: BENCHMARKS.md y MANIFEST.json en el repositorio del modelo
