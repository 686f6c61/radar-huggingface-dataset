# zooai/zen-designer-235b-a22b-thinking

## Resumen

Zen Designer 235B-A22B Thinking es un modelo multimodal de vision-lenguaje especializado en razonamiento de diseno, desarrollado por Hanzo AI y Zoo Labs Foundation dentro de la suite Zen LM. La variante "Thinking" de este repositorio (distribucion Zoo Labs Foundation Edition, derivada por fine-tuning del checkpoint canonico `zenlm/zen-designer-235b-a22b-thinking`) esta orientada a razonamiento paso a paso sobre interfaces y planificacion visual mediante una plantilla de razonamiento dedicada, con etiquetas think. Frente a la variante Instruct, que genera disenos directamente, esta version produce una traza de razonamiento explicita antes de la respuesta.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 235.670.022.896 parametros totales y 22.000 millones de parametros activos por token (denominacion A22B), y se distribuye en formato safetensors para la libreria transformers. El repositorio ocupa 471,3 GB y esta publicado bajo licencia Apache-2.0, con soporte de idiomas ingles y chino. Su tarea declarada en el Hub es visual-question-answering, e incluye cuantizaciones GGUF publicadas en un repositorio hermano.

Su relevancia actual radica en que combina un modelo de escala 235B con activacion dispersa (22B activos), lo que reduce el coste de inferencia respecto a un denso equivalente, y anade un modo de razonamiento explicito orientado a tareas de diseno y critica de layouts, un nicho poco cubierto por los VLM generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal; detalles internos de capas y atencion no disponibles |
| Parametros totales | 235.670.022.896 |
| Parametros activos | 22.000 millones (segun la denominacion A22B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (repositorio hermano `zenlm/zen-designer-gguf`); safetensors en precision completa; niveles concretos de cuantizacion no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modalidad / pipeline | Visual-question-answering (image-text-to-text) |
| Modelo base | `zenlm/zen-designer-235b-a22b-thinking` (relacion: finetune) |
| Tamano del repositorio | 471,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con arquitectura de mezcla de expertos (MoE), con 235.670.022.896 parametros totales y 22.000 millones activos por token. La model card lo describe como el checkpoint de razonamiento de diseno de la suite Zen LM, configurado con una plantilla de razonamiento dedicada que activa un modo de pensamiento paso a paso (etiquetas think) antes de emitir la respuesta final.

Este repositorio (`zooai/zen-designer-235b-a22b-thinking`) es la Zoo Labs Foundation Edition, una distribucion derivada mediante fine-tuning del checkpoint canonico `zenlm/zen-designer-235b-a22b-thinking`, orientada a investigacion abierta y evolucion federada en `zoo.network`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal en tareas de diseno y planificacion visual.
- Modo de razonamiento explicito (thinking mode) con traza paso a paso antes de la respuesta, mediante plantilla de razonamiento dedicada.
- Preguntas y respuestas visuales (visual-question-answering) y razonamiento visual.
- Critica de layouts e interfaces y planificacion visual compleja.
- Interpretacion de imagenes y texto combinados (image-text-to-text).
- Soporte multilingue limitado a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo thinking permite razonamiento multi-paso, pero no se documenta soporte de agentes ni tool calling.
- Capacidades de audio o generacion de imagen: no disponibles.

## Casos de uso

- Revision automatizada de interfaces: el modelo analiza capturas de pantalla y produce una critica razonada de jerarquia visual, espaciado y consistencia, aprovechando su modo thinking para justificar cada observacion.
- Planificacion de layouts antes de maquetar: dado un brief y referencias visuales, el modelo genera un plan de diseno paso a paso (estructura, componentes, jerarquia) que el equipo puede revisar antes de implementar.
- Asistentes de diseno en herramientas internas: integrado como servicio de visual-question-answering en un editor o panel de revision, responde preguntas sobre imagenes y mockups en ingles o chino.
- Analisis de accesibilidad y consistencia en catalogos de imagenes: evaluacion por lotes de capturas o assets para detectar problemas de contraste, alineacion o coherencia de componentes, clasificando cada caso con razonamiento explicito.
- Generacion de documentacion de diseno: a partir de imagenes de producto o interfaces, redactar descripciones tecnicas y especificaciones de componentes para equipos de desarrollo.
- Investigacion academica en modelos MoE multimodales: al publicarse bajo Apache-2.0 con pesos safetensors, sirve de base para experimentos de fine-tuning y estudio de razonamiento visual en entornos de investigacion.
- Prototipado asistido por vision en flujos de diseno: el modelo interpreta bocetos o wireframes y sugiere mejoras estructurales con justificacion, util en fases tempranas de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): el repositorio safetensors ocupa 471,3 GB, por lo que la carga completa requiere un nodo multi-GPU del orden de 8 GPU de 80 GB o similar.
- Con cuantizacion GGUF (repositorio `zenlm/zen-designer-gguf`): reduce el requisito segun el nivel de cuantizacion elegido; los niveles concretos y su VRAM asociada no estan disponibles.
- GPU recomendadas para el checkpoint completo: A100 80 GB, H100 80 GB (varias unidades en paralelo); no cabe en GPU de consumo en precision completa.
- GPU de consumo (RTX 4090 y similares): solo viable con cuantizacion GGUF agresiva, siempre que el runtime y la arquitectura MoE lo permitan; no disponible confirmacion de niveles que quepan en 24 GB.
- Opciones de despliegue: transformers (runtime declarado en la model card); llama.cpp/Ollama mediante los GGUF del repositorio hermano; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Designer 235B-A22B Thinking (este) | 235B totales / 22B activos | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (este repo y checkpoint canonico) |
| Zen Designer 235B-A22B Instruct | 235B / 22B activos (misma familia) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (`zenlm/zen-designer-235b-a22b-instruct`) |
| Zen Designer 235B-A22B GGUF | 235B / 22B activos (misma familia) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (`zenlm/zen-designer-gguf`) |
| Otros VLM de escala comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes de la misma familia documentadas en la model card, ya que no se proporciona informacion sobre modelos competidores de la misma categoria y escala.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos en ingles y chino, previsible desequilibrio linguistica y cultural.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo multimodal, puede inventar detalles visuales no presentes en la imagen, especialmente en descripciones de diseno.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta soportado oficialmente.
- Longitud de contexto: no disponible, lo que impide planificar tareas con entradas largas (muchas imagenes o documentos extensos) sin validacion previa.
- Licencia Apache-2.0: permite uso comercial con obligaciones de atribucion y preservacion de avisos; revisar `LICENSE` y `NOTICE` del repositorio.
- Es una edicion derivada por fine-tuning (Zoo Labs Foundation Edition), no el checkpoint canonico; para produccion conviene comparar con `zenlm/zen-designer-235b-a22b-thinking`.
- El modo thinking introduce latencia adicional al generar la traza de razonamiento antes de responder.
- Requisitos de memoria muy elevados en precision completa (471,3 GB de pesos): el despliegue practico exige cuantizacion GGUF o infraestructura multi-GPU.
- El repositorio registra 0 descargas y 0 likes y se creo el 2027-01-01, por lo que no existe validacion comunitaria del rendimiento.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zooai/zen-designer-235b-a22b-thinking
- Checkpoint canonico: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Variante Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red Zoo: https://zoo.network
