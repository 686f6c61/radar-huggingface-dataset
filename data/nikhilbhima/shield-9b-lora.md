# nikhilbhima/Shield-9B-LoRA

## Resumen

Shield-9B-LoRA es un adaptador LoRA de PEFT que, aplicado sobre el modelo base Qwen/Qwen3.5-9B, implementa Shield 9B: un modelo especializado en detectar ataques de *address poisoning* en pagos pendientes de USDT o USDC sobre Ethereum y explicar su veredicto en una sola frase. Lo desarrolla el usuario nikhilbhima y se publica bajo licencia Apache 2.0, con el adaptador como único artefacto (unos 0,3 GB en el repositorio).

El adaptador tiene rango 32 y alpha 64, sin dropout, y se aplica a 128 módulos del modelo base: las tres proyecciones MLP en las 32 capas y las proyecciones q, k, v y o en las 8 capas de atención completa. Los 24 bloques de atención lineal (linear attention) del modelo base no se adaptan. Se entrenó durante 2 pasadas sobre 68.274 tarjetas de ejemplo, con tasa de aprendizaje 1e-4, batch de 8 y hasta 4.096 tokens por tarjeta.

Su relevancia radica en que aborda un vector de fraude concreto en stablecoins (la sustitución silenciosa de direcciones por variantes visualmente similares) mediante un modelo pequeño, desplegable en local y con salida determinista (decodificación greedy, modo de razonamiento desactivado), lo que encaja con flujos de verificación previos a la firma de una transacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B (transformer híbrido con atención completa y atención lineal) |
| Parametros totales | No disponible (el adaptador pesa unos 233 MB; el modelo base Qwen3.5-9B tiene 9B parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usó tarjetas de hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible en el adaptador; existe una build 4-bit en el repo principal Shield-9B y una versión GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-9B, un transformer híbrido que combina 8 capas de atención completa con 24 bloques de atención lineal. La adaptación LoRA (rango 32, alpha 64, sin dropout) cubre 128 módulos: las tres proyecciones MLP en las 32 capas y las proyecciones q, k, v y o únicamente en las 8 capas de atención completa; los 24 bloques de atención lineal quedan sin adaptar. El adaptador ocupa unos 233 MB.

El entrenamiento consistió en 2 pasadas sobre 68.274 tarjetas, con tasa de aprendizaje 1e-4, batch de 8 y hasta 4.096 tokens por tarjeta, ejecutado en una GPU en la nube. No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento posteriores. La inferencia prevista usa decodificación greedy, el chat template incluido en el repositorio (que fija un system prompt de una línea y mantiene desactivado el modo de razonamiento) y una tarjeta como mensaje de usuario.

## Capacidades

- Clasificación de pagos pendientes de USDT o USDC en Ethereum para detectar *address poisoning*.
- Explicación del veredicto en una sola frase, orientada a un usuario final.
- Generación de texto conversacional en inglés (pipeline text-generation).
- Entrada estructurada por "tarjetas" de pago, construibles con `scripts/check_payment.py --card-only` del repositorio principal.
- Modo de razonamiento desactivado por diseño en el chat template, con salida determinista mediante decodificación greedy.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Verificación previa a la firma en wallets: antes de que el usuario firme una transferencia de USDT o USDC, la wallet construye una tarjeta con los datos del pago pendiente y la pasa a Shield 9B; el modelo responde si hay indicios de address poisoning y lo explica en una frase, lo que permite mostrar una advertencia clara sin exigir al usuario interpretar direcciones hexadecimales.
- Integración en el backend de un exchange o custodio: el servicio construye tarjetas para los retiros pendientes y consulta al modelo como una capa adicional de control antes de liberar la transacción, aprovechando que el adaptador puede servirse con transformers o vLLM sobre el modelo base.
- Auditoría y monitorización de flujos sospechosos: un equipo de seguridad puede procesar lotes de pagos históricos o pendientes y usar la explicación de una frase como señal para triaje manual, reduciendo el volumen de alertas que llegan a un analista.
- Educación y concienciación de usuarios: la salida en una frase permite mostrarla en interfaces de aprendizaje o simuladores de fraude, explicando por qué una dirección concreta resulta sospechosa.
- Evaluación reproducible en investigación: el repositorio principal incluye exámenes y las respuestas de cada modelo, de modo que un investigador puede reproducir el adaptador sobre su propia copia de Qwen3.5-9B y comparar resultados con las builds 4-bit y GGUF.
- Despliegue local en escritorio: con la build GGUF (LM Studio, Ollama, llama.cpp) o la build para Mac del repositorio principal, un usuario puede ejecutar la comprobación de pagos en su propia máquina sin enviar datos a un servicio externo.
- Prototipado rápido de asistentes de seguridad cripto: al ser un adaptador LoRA de 233 MB, se puede cargar y descargar sobre el modelo base en un entorno de desarrollo para iterar sobre prompts y tarjetas sin duplicar el peso completo del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA por sí solo no es inferible: requiere cargar Qwen/Qwen3.5-9B (9B parámetros) y fusionarlo con `merge_and_unload()` o servirlo con PEFT.
- VRAM estimada para el modelo fusionado en bfloat16: no disponible de forma explícita en la información proporcionada; por el tamaño de 9B parámetros en bf16, el orden de magnitud habitual ronda los 18-20 GB, pero no se confirma en la model card.
- Build 4-bit disponible en el repositorio principal Shield-9B, generada con `mlx_lm.convert -q` a partir de la salida de `merge_adapter.py`; no se indican requisitos de VRAM concretos.
- Build GGUF disponible en nikhilbhima/Shield-9B-GGUF para LM Studio, Ollama y llama.cpp; no se detallan cuantizaciones ni VRAM.
- En Apple Silicon: `merge_adapter.py` fusiona el adaptador en Qwen3.5-9B shard a shard sin PyTorch, y la model card indica que funciona en Mac con 24 GB o más de memoria unificada.
- Opciones de despliegue documentadas: transformers con PEFT, vLLM, y las builds GGUF (LM Studio, Ollama, llama.cpp) y MLX (Mac).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3.5-9B (9B parámetros, Apache 2.0) y convive con las builds del mismo autor Shield-9B (modelo fusionado, con build 4-bit para Mac) y Shield-9B-GGUF (para LM Studio, Ollama y llama.cpp), que comparten la misma tarea de detección de address poisoning pero difieren en formato y facilidad de despliegue. No se han encontrado en la información disponible otros modelos especializados en address poisoning con los que comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: sin fusionarlo con Qwen/Qwen3.5-9B o cargarlo con PEFT no produce inferencia.
- Solo cubre pagos pendientes de USDT o USDC en Ethereum; no se documenta soporte para otras cadenas, otros tokens ni otras tareas de seguridad.
- Idioma limitado al inglés.
- La salida está pensada para ser una única frase con decodificación greedy y modo de razonamiento desactivado; desviarse de ese formato (otro chat template, sampling, razonamiento activado) puede degradar la calidad de la respuesta.
- No se han publicado benchmarks ni métricas de precisión, falsos positivos o falsos negativos, por lo que no hay evidencia cuantitativa de su fiabilidad en producción.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de un modelo de lenguaje, sus explicaciones no deben tomarse como prueba forense definitiva.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B también es Apache 2.0 según la model card (Copyright 2026 Alibaba Cloud); conviene verificar los términos del modelo base antes de desplegar.
- El repositorio tiene muy poca tracción (31 descargas, 0 likes en el momento de la consulta) y fue creado y actualizado en diciembre de 2026, por lo que la validación comunitaria es mínima.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio principal Shield 9B (scripts, tarjetas de ejemplo, exámenes, build 4-bit para Mac): https://huggingface.co/nikhilbhima/Shield-9B
- Tarjetas de ejemplo: https://huggingface.co/nikhilbhima/Shield-9B/tree/main/examples
- Build GGUF (LM Studio, Ollama, llama.cpp): https://huggingface.co/nikhilbhima/Shield-9B-GGUF
