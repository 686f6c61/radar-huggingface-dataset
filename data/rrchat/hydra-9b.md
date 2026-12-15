# rrchat/Hydra-9B

## Resumen

Hydra-9B es un modelo multimodal de 9.653 millones de parámetros desarrollado por la organización rrchat dentro de su línea RR-Gen2. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, orientado a respuestas directas y de baja latencia, así como a tool calling, en inglés y ruso. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y se distribuye en formato transformers con pesos fusionados completos, además de una variante GGUF con mmproj para despliegue en llama.cpp.

La propuesta diferencial de Hydra-9B no es superar a su modelo base en benchmarks brutos, sino reducir drásticamente la latencia de extremo a extremo. Según el autor, en hardware idéntico (RTX 3060 12GB, cuantización Q5_K_M, con las etiquetas think desactivadas) completa evaluaciones entre 1,5 y 3,5 veces más rápido que Qwen3.5-9B, manteniendo el rendimiento en tool calling (86,67% en BFCL-V4). Está pensado para routers de peticiones, agentes locales con MCP y asistentes interactivos donde la latencia de respuesta es prioritaria.

El modelo tiene licencia Apache 2.0, lo que facilita su uso comercial y su integración en producción. Su contexto de trabajo recomendado en las evaluaciones publicadas es de 16.384 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B; detalles internos no disponibles |
| Parámetros totales | 9.653.104.368 (aproximadamente 9,65B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones se realizaron con `-c 16384` (16.384 tokens) |
| Tipos de cuantización | GGUF (Q5_K_M, Q8_0 KV-cache en las evaluaciones); pesos completos en bfloat16 en el repo principal |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF + mmproj en repo separado |

## Arquitectura y entrenamiento

Hydra-9B es un ajuste fino del modelo Qwen/Qwen3.5-9B, un modelo multimodal de la familia Qwen3.5 que procesa texto e imagen. La model card no detalla la arquitectura interna (número de capas, atención, mecanismo de visión), por lo que esos datos se consideran no disponibles. El repositorio contiene los pesos fusionados completos en formato transformers, listos para cargar con `AutoModelForImageTextToText` y `AutoProcessor`.

El entrenamiento se orientó explícitamente a respuestas directas y concisas, sin cadenas largas de razonamiento. Según el autor, los modelos RR-Gen2 sacrifican puntuaciones brutas en benchmarks frente a sus bases a cambio de latencia: incluso con las etiquetas think desactivadas, los modelos base siguen emitiendo derivaciones paso a paso y chocan con los límites de longitud de salida, mientras que Hydra-9B responde de inmediato. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor menciona el uso de Unsloth en el flujo de trabajo (etiqueta `unsloth`).

## Capacidades

- Generación de texto e instrucciones conversacionales en inglés y ruso.
- Comprensión de imágenes (entrada image-text-to-text, etiquetas `vision` y `vlm`).
- Razonamiento, código y matemáticas (etiquetas `code` y `math`), con respuestas directas sin cadenas de razonamiento largas.
- Tool calling y function calling, con soporte explícito de MCP (Model Context Protocol); el autor reporta 86,67% en BFCL-V4, igualando al modelo base.
- Uso como router de peticiones (`router`, `direct-response`).
- Optimización para inferencia de baja latencia (`low-latency`, `fast-inference`).
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat (etiquetas think).
- Multimodalidad: procesamiento conjunto de texto e imagen mediante `AutoProcessor` y `AutoModelForImageTextToText`.

## Casos de uso

- Router de peticiones en producción: el modelo puede clasificar y enrutar consultas entrantes hacia modelos especializados, aprovechando su baja latencia (hasta 3,5 veces más rápido que Qwen3.5-9B en las evaluaciones del autor) para no añadir cuello de botella en la cadena de inferencia.
- Agentes locales con MCP y tool calling: su soporte de function calling (86,67% en BFCL-V4) y su formato GGUF permiten desplegar agentes que ejecutan herramientas locales en una RTX 3060 12GB con cuantización Q5_K_M.
- Asistentes interactivos de baja latencia: en chats en tiempo real donde el usuario espera respuestas inmediatas, el modelo responde sin derivaciones largas, evitando los límites de longitud de salida que afectan a los modelos base.
- Atención al cliente bilingüe inglés-ruso: su soporte nativo de ambos idiomas permite gestionar conversaciones multi-turno en esos mercados sin modelos adicionales.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede resumir capturas, diagramas o documentos escaneados junto con texto, por ejemplo para extraer información de facturas o informes.
- Evaluación rápida de código y matemáticas: en pipelines de CI/CD o revisiones automáticas donde la velocidad importa más que la puntuación máxima, el modelo responde en fracciones del tiempo del base (8,6 veces más rápido en MMLU-Redux y 3,3 veces en LiveCodeBench v6 según el autor).

## Benchmarks y rendimiento

Los datos publicados por el autor comparan tiempos de ejecución (no puntuaciones completas, salvo BFCL-V4) en RTX 3060 12GB, Q5_K_M, KV-cache Q8_0, contexto 16.384, `enable_thinking=False` y `temp=0.2`:

| Benchmark | Hydra-9B | Qwen3.5-9B (base) | Mejora |
|---|---|---|---|
| Tiempo total de evaluación | 64,0 min | 224,5 min | 3,5× más rápido |
| MMLU-Redux | 2,5 min | 21,3 min | 8,6× más rápido |
| GPQA Diamond | 4,0 min | 60,6 min | 15,1× más rápido |
| LiveCodeBench v6 | 11,5 min | 38,0 min | 3,3× más rápido |
| BFCL-V4 (tool calling) | 86,67% | 86,67% | Igual |

El autor indica que, en puntuaciones brutas, los modelos RR-Gen2 quedan por detrás de sus bases (con la excepción de Argus-12B en GPQA Diamond, 68,33% frente a 65,0%). No se publican en la información disponible las puntuaciones absolutas de Hydra-9B en MMLU-Redux, GPQA Diamond ni LiveCodeBench v6, solo los tiempos de ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos completos en bfloat16 (9,65B parámetros) se necesitan aproximadamente 19-20 GB de VRAM, más el overhead de KV-cache y el procesador de visión. En cuantización Q5_K_M (formato GGUF) el requisito baja a unos 6-7 GB, lo que permite ejecutarlo en GPUs de 12 GB.
- GPU recomendadas: el autor evaluó en una RTX 3060 12GB con Q5_K_M, lo que confirma que cabe en GPUs de consumo de 12 GB. Para pesos completos en bfloat16 se recomienda una GPU de 24 GB o superior (RTX 3090/4090, A5000) o una A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB o superiores usando la variante GGUF cuantizada.
- Opciones de despliegue: transformers (pesos safetensors, `AutoModelForImageTextToText`), llama.cpp y Ollama mediante el repo GGUF con mmproj (`rrchat/Hydra-9B-GGUF`). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no se publican valores absolutos de tokens por segundo; sí se reportan tiempos totales de evaluación (64,0 min frente a 224,5 min del base en el conjunto de benchmarks evaluado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-9B | 9,65B | 16.384 (en evaluaciones) | BFCL-V4 86,67%; 3,5× más rápido que Qwen3.5-9B | Apache 2.0 | Hugging Face (transformers + GGUF) |
| Qwen3.5-9B (base) | ~9B | No disponible | Referencia del ajuste; mismo BFCL-V4 (86,67%) | No disponible en la información | Hugging Face |
| Argus-12B (RR-Gen2) | 12B | No disponible | GPQA Diamond 68,33% vs 65,0% del base; 1,7× más rápido que Gemma 4 12B-it | No disponible | Hugging Face (organización rrchat) |
| Styx-2B (RR-Gen2) | 2B | No disponible | 3,2× más rápido que MiniCPM5-2B | No disponible | Hugging Face (organización rrchat) |

Los modelos Argus-12B y Styx-2B pertenecen a la misma línea RR-Gen2 y comparten la filosofía de priorizar latencia sobre puntuación bruta. No se dispone de datos de otros modelos multimodales comparables de 9B en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce que, en puntuaciones brutas de benchmarks, los modelos RR-Gen2 quedan por detrás de sus modelos base; el valor está en la latencia, no en la precisión máxima.
- Solo soporta inglés y ruso de forma declarada; el rendimiento en otros idiomas no está documentado.
- El contexto de trabajo documentado en las evaluaciones es de 16.384 tokens; no se especifica la longitud máxima nativa del modelo.
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de fidelidad; al estar optimizado para respuestas directas sin razonamiento extendido, puede omitir matices en tareas complejas.
- No se detallan sesgos conocidos ni la composición del dataset de ajuste fino, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, cuyos términos no se detallan en la información disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento fuera de las cifras del autor.
- Las evaluaciones se realizaron con `enable_thinking=False`; el comportamiento con razonamiento activado no está documentado (el autor anuncia una variante RR-Gen2-Thinking "próximamente").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrchat/Hydra-9B
- Variante GGUF + mmproj: https://huggingface.co/rrchat/Hydra-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Organización rrchat: https://huggingface.co/rrchat
