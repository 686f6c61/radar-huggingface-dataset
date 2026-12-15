# rrchat/Argus-12B

## Resumen

Argus-12B es un modelo multimodal de 12.000 millones de parámetros desarrollado por rrchat, perteneciente a la línea RR-Gen2. Se trata de un fine-tuning de `google/gemma-4-12B-it` en el que se han congelado los pesos de visión (`vision_tower` y `multi_modal_projector`), orientado a respuestas directas y de baja latencia en inglés y ruso. El repositorio contiene los pesos fusionados completos en formato `transformers` y existe una versión cuantizada en GGUF con su `mmproj`.

El modelo no busca maximizar las puntuaciones brutas de benchmarks, sino reducir la latencia de extremo a extremo: según el autor, completa evaluaciones entre 1,5 y 3 veces más rápido que su modelo base en el mismo hardware (RTX 3060 de 12 GB, cuantización Q5_K_M, `enable_thinking=False`), porque responde de forma inmediata en lugar de emitir cadenas de razonamiento extensas. Su público objetivo son routers de peticiones, agentes locales con MCP y tool calling, y asistentes multimodales interactivos.

La relevancia de este lanzamiento radica en su enfoque: sacrificar rendimiento en algunas tareas de razonamiento a cambio de latencia y concisión, manteniendo capacidades multimodales y de llamada a funciones. El autor indica que una variante con modo de razonamiento (RR-Gen2-Thinking) está prevista para cargas donde la precisión en matemáticas y código prime sobre la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `google/gemma-4-12B-it`, pipeline `image-text-to-text`) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluación se realizó con `-c 16384`) |
| Tipos de cuantizacion | GGUF (`Q5_K_M` usado en benchmarks); pesos completos en safetensors; KV-cache `Q8_0` en las pruebas |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (repo `rrchat/Argus-12B-GGUF`) |

## Arquitectura y entrenamiento

Argus-12B parte del modelo multimodal `google/gemma-4-12B-it`, cuyo pipeline es `image-text-to-text`. El autor indica que el fine-tuning se realizó manteniendo congelados los pesos del `vision_tower` y del `multi_modal_projector`, de modo que la torre de visión conserva el comportamiento del modelo base mientras se adapta el componente de lenguaje para respuestas directas y concisas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; el autor menciona el uso de herramientas como Unsloth (tag `unsloth`).

La innovación destacable no es arquitectónica sino de comportamiento: los modelos RR-Gen2 están ajustados para responder sin cadenas de razonamiento largas. El autor señala que, incluso con el modo de pensamiento desactivado, el modelo base tiende a emitir derivaciones paso a paso y a agotar los límites de longitud de salida, mientras que Argus-12B responde de inmediato. Esto produce las mejoras de latencia reportadas (1,7× global frente a Gemma 4 12B-it, 3,5× en LiveCodeBench v6, 2,1× en MMLU-Redux y 1,6× en GPQA Diamond), así como un mejor resultado en GPQA Diamond (68,33 % frente a 65,0 %). No se dispone de información sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia específicas del modelo.

## Capacidades

- Generación de texto y razonamiento de respuesta directa, sin cadenas de razonamiento extensas por defecto.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, capacidades de VLM).
- Soporte de tool calling y function calling, con integración MCP (Model Context Protocol).
- Uso como router de peticiones y en agentes locales con llamadas a herramientas.
- Capacidades de código y matemáticas, con rendimiento destacado en GPQA Diamond y LiveCodeBench v6 según los datos del autor.
- Soporte multilingüe bilingüe: inglés y ruso.
- Modo de pensamiento configurable (`enable_thinking`), evaluado con el modo desactivado.
- Instrucciones conversacionales y seguimiento de instrucciones orientado a respuestas concisas.

## Casos de uso

- **Router de peticiones de baja latencia:** el modelo puede clasificar y enrutar solicitudes entrantes hacia modelos especializados; su diseño para respuestas directas y su latencia reducida (1,7× más rápido que el base en las pruebas del autor) lo hacen adecuado para esta primera capa de un sistema multi-modelo.
- **Agentes locales con MCP y tool calling:** con soporte de function calling y MCP, puede ejecutar bucles de agente en máquinas con GPU de consumo; el autor lo posiciona explícitamente para agentes locales.
- **Asistente multimodal interactivo:** al combinar entrada de imagen y texto con respuestas inmediatas, sirve para asistentes de escritorio o chat donde la latencia percibida es crítica.
- **Atención al cliente automatizada en inglés y ruso:** el soporte bilingüe y el estilo conversacional directo permiten gestionar conversaciones multi-turno sin derivaciones largas; la ventana de contexto exacta no está documentada, aunque las pruebas se hicieron con 16 384 tokens.
- **Generación de código en producción:** integrable en pipelines de CI/CD como asistente de código rápido; en LiveCodeBench v6 completa la evaluación 3,5× más rápido que el base, aunque el autor advierte que las puntuaciones brutas quedan por detrás del base en la mayoría de benchmarks.
- **Resolución de preguntas científicas y técnicas:** con un 68,33 % en GPQA Diamond (superior al 65,0 % del base), es útil en asistentes de dominio técnico donde se prioriza una respuesta correcta y rápida sobre una derivación extensa.
- **Procesamiento de documentos con imagen:** la torre de visión congelada del base permite extraer información de capturas, diagramas o documentos escaneados en flujos de automatización.

## Benchmarks y rendimiento

Evaluados en RTX 3060 de 12 GB, cuantización `Q5_K_M`, KV-cache `Q8_0`, `-c 16384`, `enable_thinking=False`, `temp=0.2`. El autor no publica la tabla completa de puntuaciones en el texto de la model card (remite a una imagen), por lo que solo se recogen los datos numéricos disponibles:

| Benchmark | Argus-12B | Gemma 4 12B-it (base) | Nota |
|---|---|---|---|
| GPQA Diamond | 68,33 % | 65,0 % | 1,6× más rápido (19,4m vs 31,9m) |
| BFCL-V4 | 80,0 % | 80,0 % (empate) | no disponible tiempo |
| Vision Check | 8/8 | 8/8 (empate) | no disponible tiempo |
| LiveCodeBench v6 | no disponible | no disponible | 3,5× más rápido (15,5m vs 54,5m) |
| MMLU-Redux | no disponible | no disponible | 2,1× más rápido (9,7m vs 20,5m) |
| Tiempo total de evaluación | 123,3m | 212,1m | 1,7× más rápido global |

El autor advierte que, en puntuaciones brutas, los modelos RR-Gen2 quedan por detrás de sus bases salvo en GPQA Diamond, y que la mejora principal es de latencia. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K con valores numéricos.

## Requisitos de hardware

- **VRAM estimada:** con 11,96 mil millones de parámetros, en bfloat16 los pesos ocupan aproximadamente 24 GB; en cuantización GGUF Q5_K_M, alrededor de 8-9 GB de pesos más KV-cache y overhead.
- **GPU recomendadas:** el autor evaluó en una RTX 3060 de 12 GB con Q5_K_M, lo que confirma que cabe en GPU de consumo de 12 GB en cuantización. Para bfloat16 se requiere una GPU de 24 GB o superior (RTX 3090/4090, A5000) o reparto entre varias.
- **Cabe en GPU de consumo:** sí, en cuantizaciones GGUF (Q5_K_M o inferiores) en tarjetas de 12 GB como la RTX 3060.
- **Opciones de despliegue:** `transformers` con `AutoModelForImageTextToText` y `device_map="auto"` (ejemplo oficial en la model card); llama.cpp/Ollama mediante el repo GGUF con `mmproj`; no se mencionan vLLM ni TGI en la información disponible.
- **Latencia y throughput:** en las pruebas del autor, 123,3 minutos totales frente a 212,1 minutos del base en el mismo hardware y configuración; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus-12B | 11,96B | no disponible (evaluado a 16 384) | GPQA Diamond 68,33 %; 1,7× más rápido que su base | apache-2.0 | HF: rrchat/Argus-12B y GGUF |
| google/gemma-4-12B-it | 12B (aprox.) | no disponible | GPQA Diamond 65,0 %; BFCL-V4 80,0 %; Vision 8/8 | no disponible en la información | HF: google/gemma-4-12B-it |
| Hydra-9B (RR-Gen2) | 9B (aprox.) | no disponible | 3,5× más rápido que Qwen3.5-9B en evaluación global | no disponible | línea RR-Gen2 de rrchat |
| Styx-2B (RR-Gen2) | 2B (aprox.) | no disponible | 3,2× más rápido que MiniCPM5-2B en evaluación global | no disponible | línea RR-Gen2 de rrchat |

La comparativa natural de Argus-12B es su propio modelo base, Gemma 4 12B-it: misma arquitectura y capacidades multimodales, pero Argus prioriza latencia y concisión. Los otros modelos RR-Gen2 (Hydra-9B, Styx-2B) comparten la misma filosofía en tamaños menores. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- **Rendimiento bruto inferior al base:** el propio autor reconoce que las puntuaciones de benchmarks de RR-Gen2 quedan por detrás de sus modelos base, salvo en GPQA Diamond; no es adecuado para tareas donde prime la precisión máxima sobre la latencia.
- **Sin modo de razonamiento largo:** al estar ajustado para respuestas directas, puede perder precisión en problemas complejos de matemáticas o código que requieran derivaciones extensas; el autor remite a la futura versión RR-Gen2-Thinking para esos casos.
- **Riesgo de alucinación:** no se aportan datos específicos, pero al tratarse de un fine-tuning para respuestas concisas sin cadenas de verificación, el riesgo de respuestas erróneas y confiadas debe considerarse en producción.
- **Sesgos:** no se documentan sesgos conocidos en la información disponible.
- **Idiomas:** solo inglés y ruso; no hay soporte declarado para castellano ni otros idiomas.
- **Visión congelada:** la torre de visión y el proyector multimodal no se reentrenaron, por lo que las capacidades visuales son las del modelo base.
- **Licencia:** apache-2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-12B-it` antes de desplegar.
- **Contexto:** la longitud máxima de contexto no está documentada; las evaluaciones se realizaron con 16 384 tokens, por lo que no debe asumirse una ventana mayor sin verificación.
- **Madurez:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; es un lanzamiento muy reciente sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrchat/Argus-12B
- Versión GGUF: https://huggingface.co/rrchat/Argus-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Organización: https://huggingface.co/rrchat
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
