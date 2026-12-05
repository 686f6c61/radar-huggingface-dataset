# netprojects/SenseNova-6.8-Code2Video-MLX-bf16

## Resumen

SenseNova 6.8 Code2Video es un modelo agéntico de 27.356.728.560 parámetros (aproximadamente 27B) desarrollado por SenseTime (SenseNova) y afinado a partir de Qwen3.8-27B. Su propósito es la creación de vídeo programático: el modelo planifica una pieza audiovisual, escribe las escenas como código, las renderiza con las herramientas de la skill `code-video`, inspecciona los fotogramas resultantes y revisa su propio trabajo en turnos sucesivos. Está pensado para motion design, explainers, tipografía cinética y visualización de datos generados íntegramente mediante código.

La ficha que nos ocupa no es el checkpoint original, sino una conversión a MLX en precisión bf16 publicada por NetProjects (Internet Projects Ltd), no afiliada a SenseTime ni a Alibaba Cloud. Esta build conserva los pesos completos bf16 y sirve como referencia de paridad para las variantes cuantizadas del mismo autor (4-bit, 6-bit y 8-bit). El repositorio ocupa 54,7 GB y está etiquetado con licencia Apache-2.0.

Su relevancia actual radica en dos factores: por un lado, demuestra un flujo agéntico multimodal (texto, imagen y código) orientado a una tarea de producción concreta como es la generación de vídeo por código; por otro, ofrece una ruta de ejecución local en Apple Silicon mediante `mlx-vlm`, con servidor compatible con la API de OpenAI y soporte de tool calling, lo que facilita integrarlo en arneses de agentes sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5/Qwen3.8, con rope scaling YaRN (factor 2) |
| Parametros totales | 27.356.728.560 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | contexto largo con YaRN factor 2; verificado recuperación exacta de un dato en un prompt de 65.586 tokens en la build 8-bit |
| Tipos de cuantizacion | bf16 (esta build); el autor publica además 8-bit, 6-bit y 4-bit en MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx`); repo de 54,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de aproximadamente 27B parámetros, construido sobre Qwen3.8-27B mediante fine-tuning por parte de SenseTime. Acepta entradas de texto e imagen (pipeline `image-text-to-text`), lo que le permite revisar fotogramas renderizados como parte del bucle agéntico. La configuración original incluye rope scaling YaRN con factor 2, que la conversión MLX preserva, de modo que el comportamiento en contextos largos se mantiene respecto al modelo original. El checkpoint upstream se distribuye sin cabeza de predicción multi-token (MTP), y estas builds tampoco la incorporan.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La información proporcionada tampoco especifica innovaciones de decodificación especulativa. La particularidad técnica más destacable es el enfoque agéntico: el modelo emite bloques `<tool_call>` al estilo Qwen3, invoca herramientas de renderizado de la skill `code-video`, observa los resultados visuales y itera. La conversión a MLX fue validada por NetProjects mediante comparación de NLL y paridad de siguiente token frente a bf16 sobre trayectorias reales de producción.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a tareas de planificación audiovisual.
- Generación de código: escribe escenas y animaciones como programas ejecutables.
- Comprensión de imágenes: describe y evalúa fotogramas renderizados para decidir revisiones.
- Tool calling / function calling: emite bloques `<tool_call>` bien formados con función y argumentos correctos.
- Flujo agéntico multi-paso: planifica, escribe código, renderiza, inspecciona y corrige de forma iterativa.
- Contexto largo: recuperación fiable de información en prompts de decenas de miles de tokens (verificado a 65.586 tokens en la build 8-bit).
- Despliegue local en Apple Silicon mediante `mlx-vlm` y servidor compatible con la API de OpenAI (`mlx_vlm.server`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito, visión avanzada o audio: no disponible.

## Casos de uso

- Motion design programático: el modelo planifica una pieza breve (por ejemplo, una intro de tipografía cinética de 10 segundos), escribe las escenas como código y las renderiza con la skill `code-video`, revisando los fotogramas sucesivamente.
- Explainers y vídeos educativos: a partir de un guion o de datos, genera animaciones explicativas en código, lo que facilita su versionado y reproducción determinista en pipelines.
- Visualización de datos animada: convierte series de datos en animaciones y gráficos generados por código, con control preciso de timing y colores mediante el bucle de revisión.
- Revisión automática de renders: se le pasa un fotograma como imagen y el modelo propone cambios de maquetación, tipografía o color, actuando como crítico visual dentro del flujo.
- Agente local para herramientas de creación: desplegado con `mlx_vlm.server`, expone una API compatible con OpenAI y tool calls, de modo que un arnés de agente en local puede orquestar la generación y el renderizado sin salir del equipo.
- Prototipado rápido en Apple Silicon: investigadores y desarrolladores pueden probar el flujo completo en un MacBook Pro de gama alta (validado en M5 Max de 128 GB) antes de escalar a infraestructura mayor.
- Automatización de contenido de marca: generación de intros, lower-thirds y transiciones parametrizadas por código, integrables en un pipeline de publicación con revisión humana previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card incluye únicamente métricas de paridad de la conversión MLX frente a bf16, no benchmarks de capacidad:

| Build | Tamano | Mismo siguiente token que bf16 (turnos de agente) | NLL vs bf16 (turnos de agente) | Mismo siguiente token (12 prompts fijos) |
|---|---|---|---|---|
| bf16 (esta) | 54,7 GB | referencia | referencia | referencia |
| 8-bit | 29,5 GB | 98,3% | −0,001 | 99,1% |
| 6-bit | 22,8 GB | 96,8% | ±0,000 | 98,7% |
| 4-bit | 16,1 GB | 91,7% | +0,032 | 97,3% |

Las métricas de agente se calcularon sobre 20 turnos de asistente de las trayectorias de producción publicadas por SenseNova (`trajectories/all.openai.jsonl`), con plantilla de chat, esquemas de herramientas y hasta 16K tokens de contexto por turno (10.406 tokens puntuados). Las pruebas se realizaron en un MacBook Pro M5 Max de 128 GB con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.

## Requisitos de hardware

- VRAM/unified memory: la build bf16 ocupa 54,7 GB en disco y requiere del orden de esa cifra de memoria unificada para cargarse; en la práctica necesita un equipo con 64 GB o más, y el autor validó en un M5 Max de 128 GB.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max de 128 GB validado); no se proporcionan requisitos para GPU NVIDIA.
- Consumer GPU: esta build bf16 no cabe en GPUs de consumo con 24 GB; para esas capacidades el autor recomienda las builds 6-bit (22,8 GB) u 8-bit (29,5 GB), y la 4-bit (16,1 GB) como opción mínima.
- Opciones de despliegue: `mlx-vlm` (generación con texto e imagen) y `mlx_vlm.server` como endpoint compatible con OpenAI con tool calls; etiquetado también para LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova 6.8 Code2Video (esta build MLX bf16) | 27,36B | largo con YaRN factor 2 (verificado 65.586 tokens) | Agéntico multimodal para vídeo por código | Apache-2.0 | Hugging Face (MLX) |
| SenseNova 6.8 Code2Video (original) | 27,36B | mismo | mismo | Apache-2.0 | Hugging Face |
| SenseNova-Loop-9B-Preview (MLX) | 9B | no disponible | Modelo SenseNova en MLX del mismo autor | no disponible | Hugging Face |
| Qwen3.8-27B (base del fine-tuning) | 27B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |

No se dispone de benchmarks comparativos de capacidad entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.8-27B y de datos de SenseTime, pueden heredarse sesgos de esos orígenes.
- Riesgo de alucinación: el modelo escribe código y describe imágenes; puede generar código que no renderice como espera o descripciones de fotogramas inexactas, por lo que se recomienda ejecutar en un sandbox y revisar los renders antes de publicar.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto largo depende del rope scaling YaRN factor 2 y solo se verificó la recuperación exacta a 65.586 tokens en la build 8-bit.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el texto de `LICENSE` y el `NOTICE` que acredita a SenseTime SenseNova y Alibaba Cloud.
- Advertencia de producción: esta build es una conversión no oficial de NetProjects, no afiliada a SenseTime ni Alibaba Cloud; para cargas de trabajo agénticas el autor recomienda 6-bit u 8-bit por su paridad con bf16, y señala que la 4-bit deriva más en turnos largos.
- Sin cabeza MTP: el checkpoint upstream no la incluye, por lo que no hay decodificación especulativa multi-token disponible.
- No se han publicado benchmarks de capacidad, lo que dificulta comparar su rendimiento con alternativas antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-bf16
- Modelo base original: https://huggingface.co/sensenova/SenseNova-6.8-Code2Video
- Build 6-bit recomendada: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-4bit
- SenseNova-Loop-9B-Preview MLX: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Repositorio GitHub con skill, guías y prompts: https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
