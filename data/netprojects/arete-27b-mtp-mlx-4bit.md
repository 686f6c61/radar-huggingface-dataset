# netprojects/Arete-27B-MTP-MLX-4bit

## Resumen

Arete-27B-MTP-MLX-4bit es una conversión a formato MLX con cuantización de 4 bits del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research. El objetivo del ajuste es ofrecer respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, preservando al mismo tiempo las capacidades generales y agénticas del modelo base. Esta build concreta la publica el usuario netprojects y está pensada para ejecución local en Apple Silicon mediante las librerías mlx-lm y mlx-vlm.

El modelo tiene 27.781.427.952 parámetros totales (unos 27,8 mil millones) y es multimodal de tipo image-text-to-text: incorpora una torre de visión que en esta build se mantiene en bfloat16, mientras que el modelo de lenguaje se cuantiza a 4 bits con cuantización afín y tamaño de grupo 64. El repositorio ocupa 16,3 GB. La build incluye además una cabeza MTP (multi-token prediction) procedente del modelo base Qwen3.8-27B, que actúa como modelo borrador para decodificación especulativa y acelera la generación.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 28 mil millones de parámetros con capacidades de visión, tool calling y razonamiento en un Mac con memoria unificada relativamente modesta, a costa de una fidelidad del 95,5% en el siguiente token respecto a bf16 y una divergencia KL de 0,0232. El autor advierte de que existe una build más reciente (Arete-27B-LayerFit-MLX-4bit) y que esta se mantiene en línea por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con torre de visión, convertido a MLX; cabeza MTP adicional para decodificación especulativa |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, grupo 64 (modelo de lenguaje); torre de visión en bfloat16; cabeza MTP cuantizada al ancho de la build |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal con codificador de visión y modelo de lenguaje. Nous Research realizó un ajuste fino supervisado completo sobre Qwen3.8-27B para mejorar la factualidad y reducir la propaganda en respuestas sobre temas políticamente sensibles en siete áreas, manteniendo las habilidades generales y agénticas. Los datos de entrenamiento son exclusivamente de texto y el codificador de visión se congeló durante el ajuste, por lo que las capacidades visuales provienen íntegramente del modelo base. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de esta build es la incorporación de una cabeza MTP (multi-token prediction) que actúa como modelo borrador para decodificación especulativa. Dado que Arete-27B no incluye cabeza MTP propia, el autor utiliza la cabeza sin cambios de Qwen/Qwen3.8-27B (revisión 37561816), cuantizada al ancho de bits de la build. Como esa cabeza se entrenó contra el modelo base y no contra el ajuste fino, su tasa de aceptación es mayor en código (84%) que en prosa libre (55%). El config.json de esta build fija mtp_num_hidden_layers a 1 (el original lo fija a 0) para que los cargadores detecten la cabeza incluida.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) activable o desactivable mediante el chat template.
- Respuestas factuales y directas sobre temas políticamente sensibles, con reducción declarada de propaganda del 22% al 0,9% en 803 prompts según Nous Research.
- Generación de código y capacidades agénticas: la build supera las pruebas de tool call, coding (3/3), thinking (2/2) y visión según la tabla del autor.
- Soporte de tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como `tool_calls` compatibles con OpenAI.
- Capacidades de visión: entrada image-text-to-text mediante mlx-vlm, con la torre de visión en bfloat16.
- Decodificación especulativa mediante cabeza MTP, con aceleración de 1,94x en código y 1,47x en prosa en las pruebas del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de terminal y depuración de errores: con mlx-vlm se puede pasar una captura de pantalla de una terminal y preguntar qué error muestra, combinando visión y razonamiento en local sin enviar datos a la nube.
- Generación de código en local para desarrolladores con Mac: la build supera las pruebas de coding (3/3) y la cabeza MTP acelera la decodificación en código hasta 62,2 tok/s, lo que la hace adecuada para autocompletado y generación de funciones en editores.
- Automatización agéntica con tool calling: el formato XML de Qwen se traduce a `tool_calls` de OpenAI en el servidor de mlx-lm, lo que permite integrar el modelo en pipelines de agentes que invocan funciones externas.
- Análisis de documentación técnica y capturas: al aceptar image-text-to-text, puede procesar diagramas, tablas o interfaces para responder preguntas sobre su contenido en un flujo local.
- Respuestas sobre temas sensibles con menor sesgo propagandístico: el ajuste de Nous Research reduce la propaganda al 0,9% en 803 prompts, lo que lo hace útil en entornos donde se requiere neutralidad factual.
- Prototipado y experimentación en Apple Silicon: con 16,3 GB de pesos y licencia Apache 2.0, es adecuado para investigadores que quieran evaluar un modelo de 27B multimodal en un Mac sin infraestructura de GPU dedicada.
- Evaluación comparativa de cuantizaciones: la tabla del autor con fidelidad de siguiente token, KL y GSM8K permite elegir entre builds de 2,5, 3, 4, 6 y 8 bits según la memoria disponible.

## Benchmarks y rendimiento

Cifras de Nous Research para los pesos originales (no medidas de estas builds):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Puntuación factual (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Medidas de las builds del autor:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens | Mac recomendado |
|---|---:|---:|---:|---:|---:|---:|---|
| 6-bit (recomendada) | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 | – | – |
| 8-bit | 29,9 GB | 8,63 | 99,1% | 0,0005 | – | – | – |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 | – | – |
| 3-bit | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 | 14,6 GB | 24 GB+ |
| 2,5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 | 13,8 GB | 24 GB+ |

Rendimiento de decodificación de la build de 4 bits (Mac en silencio, 20 de noviembre de 2026, 8 prompts de código y 8 de prosa, 384 tokens, greedy, thinking off):

| Modo | tok/s sin MTP | tok/s con MTP | Aceleración | Aceptación de borradores |
|---|---:|---:|---:|---:|
| Código | 32,1 | 62,2 | 1,94x | 84% |
| Prosa | 32,6 | 47,7 | 1,47x | 55% |

Ejecución anterior con otras tareas en la máquina (5 prompts mixtos, 256 tokens): 4-bit 20,5 tok/s sin MTP y 39,8 tok/s con MTP (1,95x, aceptación 75%); 8-bit 13,1 tok/s sin MTP y 28,6 tok/s con MTP (2,18x, aceptación 77%). Las builds de 6, 3 y 2,5 bits y bf16 no se cronometraron por separado.

## Requisitos de hardware

- VRAM/memoria: 16,3 GB de pesos en disco para la build de 4 bits; la memoria pico medida para un prompt de 8K tokens es de 14,6 GB en la build de 3 bits y 13,8 GB en la de 2,5 bits (no se publica la de 4 bits, pero será superior).
- Mac recomendado: 24 GB o más para las builds de 3 y 2,5 bits según la tabla del autor; para 4 bits se requiere más memoria que la indicada para 3 bits, aunque el dato exacto no está disponible.
- GPU: la build está pensada para Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 24 GB o más para las builds pequeñas; para 4 bits se necesita una cantidad superior no especificada.
- Despliegue: mlx-lm >= 0.32.2 para texto y mlx-vlm >= 0.7.11 para imágenes; también se menciona compatibilidad con LM Studio en las etiquetas.
- Throughput: 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP; 62,2 y 47,7 tok/s con MTP en un Mac en silencio con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-4bit | 27,78B | no disponible | Apache 2.0 | Hugging Face (MLX) | Build de 4 bits con MTP; 95,5% de fidelidad vs bf16 |
| NousResearch/Arete-27B | 27B (aprox.) | no disponible | Apache 2.0 | Hugging Face | Pesos originales en bf16; referencia de calidad |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | no disponible | Hugging Face | Modelo base; fuente de la cabeza MTP |
| netprojects/Arete-27B-MTP-MLX-6bit | 27,78B | no disponible | Apache 2.0 | Hugging Face (MLX) | Build recomendada por el autor: 98,7% de fidelidad, 23,1 GB |

## Limitaciones y advertencias

- La cabeza MTP proviene del modelo base Qwen3.8-27B y no se entrenó contra Arete-27B, por lo que su tasa de aceptación cae al 55% en prosa libre frente al 84% en código.
- La fidelidad de siguiente token respecto a bf16 es del 95,5% y la divergencia KL de 0,0232, lo que implica una degradación medible frente a los pesos originales.
- Los datos de entrenamiento del ajuste fino son solo de texto y el codificador de visión se congeló, por lo que las capacidades visuales no se adaptaron al ajuste de factualidad.
- El autor advierte de que existe una build más reciente (Arete-27B-LayerFit-MLX-4bit) y que esta se mantiene solo por compatibilidad.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto en la documentación proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; las cifras de factualidad (2,98 frente a 2,32) son medias de Nous Research sobre los pesos originales, no sobre esta build.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen3.8-27B y de los pesos originales de Nous Research.
- El rendimiento medido corresponde a un Mac en silencio con decodificación greedy y thinking off; con otras configuraciones de muestreo o mayor contexto los valores pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo base de Qwen (fuente de la cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits recomendada: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Build más reciente LayerFit: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
