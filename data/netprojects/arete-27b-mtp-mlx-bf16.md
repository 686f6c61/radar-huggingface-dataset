# netprojects/Arete-27B-MTP-MLX-bf16

## Resumen

Arete-27B-MTP-MLX-bf16 es una conversión al formato MLX, en precisión bfloat16, del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research. El objetivo del modelo base es ofrecer respuestas factuales y directas sobre temas políticamente sensibles en siete áreas concretas, preservando al mismo tiempo las capacidades generales y agénticas del modelo original. Esta build incorpora además una cabeza MTP (multi-token prediction) que actúa como modelo borrador para acelerar la decodificación en Apple Silicon.

La conversión la publica el usuario netprojects y está pensada específicamente para el ecosistema MLX: Apple Silicon, mlx-lm y mlx-vlm. Los pesos se mantienen en bfloat16 (16 bits por peso), con un total de 27.781.427.952 parámetros y un repositorio de 55,6 GB. El pipeline declarado es image-text-to-text, aunque el entrenamiento del modelo base fue solo de texto y el codificador visual se mantuvo congelado.

La relevancia de esta ficha reside en dos aspectos: por un lado, permite ejecutar un modelo de 27B con capacidades de visión y tool calling en hardware Apple; por otro, el uso de la cabeza MTP como draft model ofrece incrementos medidos de velocidad de hasta 1,94x en código y 1,47x en prosa sobre la build de 4 bits. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), conversión MLX con cabeza MTP |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (esta build); el repositorio del autor ofrece también 6-bit, 8-bit, 4-bit, 3-bit y 2.5-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8 con 27B parámetros, ajustado por Nous Research mediante supervisión completa (SFT) sobre datos de texto. El entrenamiento se centró en respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, manteniendo las habilidades generales y agénticas. El codificador visual se congeló durante el ajuste, por lo que las capacidades de imagen provienen del modelo Qwen3.8 original. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta build es la incorporación de una cabeza MTP (multi-token prediction) que se usa como modelo borrador en decodificación especulativa. Esta cabeza procede del modelo Qwen/Qwen3.8-27B original (revisión 37561816), cuantizada al ancho de bits de la build, y fue entrenada contra el modelo base, no contra el ajuste de Arete. El config.json de esta conversión fija `mtp_num_hidden_layers` a 1 (frente al 0 del modelo original) para que los cargadores detecten la cabeza incluida. Cada token borrador es verificado por el modelo completo, de modo que con decodificación greedy el texto coincide con la decodificación normal salvo en empates cercanos.

## Capacidades

- Generación de texto y razonamiento general, con respuestas factuales y directas sobre temas políticamente sensibles en siete áreas.
- Capacidades agénticas y de razonamiento multi-paso heredadas de Qwen3.8-27B.
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como `tool_calls` de OpenAI.
- Capacidades de visión (image-text-to-text) mediante mlx-vlm, con el codificador visual congelado del modelo base.
- Modo thinking opcional: Nous Research evaluó el modelo con thinking desactivado, y tanto mlx-lm como mlx-vlm lo dejan apagado por defecto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación acelerada mediante cabeza MTP como draft model.

## Casos de uso

- Asistencia en terminal y automatización de shell: el modelo base obtiene 70 en Terminal-Bench-2.1, por lo que puede integrarse en flujos de trabajo de línea de comandos y agentes que ejecutan tareas de sistema.
- Generación de código en local sobre Mac: con la build de 4 bits y MTP se alcanzan 62,2 tok/s en código, lo que permite usarlo como asistente de programación interactivo sin conexión.
- Análisis de capturas y documentos visuales: mediante mlx-vlm se pueden enviar imágenes (por ejemplo, capturas de terminal) y preguntar por errores o contenido, aprovechando el pipeline image-text-to-text.
- Atención al cliente y respuestas sobre temas sensibles: el ajuste de Arete reduce las respuestas con propaganda del 22% al 0,9% en 803 prompts, lo que lo hace adecuado para entornos donde se requiere neutralidad factual.
- Pipelines agénticos con tool calling: el soporte de function calling en formato Qwen permite conectarlo a herramientas externas y orquestadores que consumen `tool_calls` de OpenAI.
- Evaluación de fidelidad de cuantizaciones: el repositorio ofrece builds de 2.5 a 8 bits con métricas de KL y coincidencia de siguiente token, útil para investigadores que comparan degradación por cuantización en MLX.
- Despliegue en Macs de 24 GB o más: las builds de 3 y 2.5 bits caben en equipos con 24 GB de RAM unificada, con un pico de memoria de 14,6 GB y 13,8 GB respectivamente para prompts de 8K tokens.

## Benchmarks y rendimiento

Cifras de Nous Research para los pesos originales, no medidas sobre estas builds:

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Métricas de las builds MLX del autor:

| Build | Tamaño | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Pico de memoria, prompt 8K | Mac recomendado |
|---|---:|---:|---:|---:|---:|---:|---|
| 6-bit | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 | – | – |
| 8-bit | 29,9 GB | 8,63 | 99,1% | 0,0005 | – | – | – |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 | – | – |
| 3-bit | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 | 14,6 GB | 24 GB+ |
| 2.5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 | 13,8 GB | 24 GB+ |
| bf16 | 55,6 GB | 16 | referencia | – | – | – | – |

Rendimiento de decodificación con MTP (build de 4 bits, Mac en silencio, 8 prompts de código y 8 de prosa, 384 tokens, greedy, thinking off):

| Tipo | Sin MTP (tok/s) | Con MTP (tok/s) | Aceleración | Tokens borrador aceptados |
|---|---:|---:|---:|---:|
| Código | 32,1 | 62,2 | 1,94x | 84% |
| Prosa | 32,6 | 47,7 | 1,47x | 55% |

Ejecución anterior con otras tareas en la máquina (5 prompts mixtos, 256 tokens): 4-bit 20,5 tok/s sin MTP y 39,8 tok/s con MTP (1,95x, aceptación 75%); 8-bit 13,1 tok/s sin MTP y 28,6 tok/s con MTP (2,18x, aceptación 77%). Las builds de 6, 3, 2.5 bits y bf16 no se cronometraron por separado.

## Requisitos de hardware

- VRAM/RAM unificada: el repo bf16 ocupa 55,6 GB; la build de 3 bits tiene un pico de 14,6 GB y la de 2.5 bits 13,8 GB para prompts de 8K tokens (medido con mlx-lm, texto).
- Mac recomendado: 24 GB o más para las builds de 3 y 2.5 bits, según el límite de memoria GPU por defecto de macOS (aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima).
- GPU: no aplica; esta build está diseñada para Apple Silicon mediante MLX. Para CUDA habría que usar los pesos originales de NousResearch/Arete-27B.
- Cabe en GPU de consumo: no en el sentido CUDA; en Apple Silicon requiere equipos con memoria unificada suficiente (24 GB o más para las builds pequeñas).
- Despliegue: mlx-lm >= 0.32.2 para texto y mlx-vlm >= 0.7.11 para imágenes; también se menciona LM Studio en las etiquetas.
- Throughput medido: 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP; 62,2 y 47,7 tok/s con MTP en la build de 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-bf16 | 27,78B | No disponible | Apache 2.0 | Hugging Face, MLX | Conversión MLX con MTP |
| NousResearch/Arete-27B | 27B (aprox.) | No disponible | Apache 2.0 | Hugging Face | Pesos originales, sin MTP |
| Qwen/Qwen3.8-27B | 27B (aprox.) | No disponible | No disponible | Hugging Face | Modelo base; 22% de respuestas con propaganda y 67 en Terminal-Bench-2.1 |
| Builds MLX del mismo autor (6/8/4/3/2.5 bits) | 27,78B | No disponible | Apache 2.0 | Hugging Face, MLX | Misma arquitectura con distinta cuantización y fidelidad |

## Limitaciones y advertencias

- La cabeza MTP procede del modelo base Qwen3.8-27B, no del ajuste de Arete; sus borradores coinciden más en código que en prosa libre (55% de aceptación en prosa frente a 84% en código).
- Con decodificación greedy, el texto puede divergir ligeramente del decoding normal en empates cercanos, ya que la verificación por lotes puede redondear al otro lado.
- El modelo base fue entrenado solo con texto y el codificador visual se congeló; las capacidades de visión no se ajustaron específicamente.
- Nous Research evaluó el modelo con thinking desactivado; el comportamiento con thinking activado no está documentado en la información disponible.
- Los benchmarks de Arete-27B son cifras de Nous Research sobre los pesos originales, no mediciones de estas builds MLX.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específico del modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio.
- Las builds de 3 y 2.5 bits muestran degradación medible (90,1% y 84,6% de coincidencia de siguiente token con bf16; KL de 0,0986 y 0,2417), por lo que no son adecuadas cuando se requiere máxima fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-bf16
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo Qwen3.8-27B (origen de la cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
