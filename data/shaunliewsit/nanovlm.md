# shaunliewsit/nanoVLM

## Resumen

nanoVLM es un modelo de vision-lenguaje (VLM) minimalista y ligero, publicado por el usuario shaunliewsit en Hugging Face y derivado del proyecto nanoVLM de Hugging Face (repositorio `huggingface/nanoVLM`). Su objetivo es servir como plataforma de investigacion y experimentacion: toda la arquitectura y la logica de entrenamiento caben en unas 750 lineas de PyTorch puro, lo que facilita modificarlo, entrenarlo desde cero y estudiar su comportamiento.

El modelo combina un codificador de imagen ViT de tipo SigLIP-B/16-224-85M (85 millones de parametros) con un modelo de lenguaje causal ligero, SmolLM2-135M, lo que da un total de 222 millones de parametros segun la model card. Los metadatos del Hub, sin embargo, reportan 460.114.016 parametros en los pesos completos, una discrepancia que conviene verificar antes de usarlo. El pipeline declarado es `image-text-to-text` y la licencia es MIT.

Es relevante ahora por su caracter didactico y su bajo coste computacional: permite experimentar con tecnicas de alineacion vision-lenguaje, cuantizacion y despliegue en hardware modesto sin depender de modelos cerrados de gran escala. No obstante, la ficha refleja informacion muy limitada del autor (sin datos de entrenamiento, benchmarks ni idiomas declarados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador ViT SigLIP-B/16-224-85M + LM causal SmolLM2-135M |
| Parametros totales | 222M segun model card; 460.114.016 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un VLM de tipo encoder-decoder acoplado: un codificador visual basado en Vision Transformer, concretamente SigLIP-B/16-224-85M (parche de 16x16, resolucion de entrada 224x224, 85M de parametros), proyecta las representaciones de imagen a un espacio compatible con el modelo de lenguaje, SmolLM2-135M, que genera la respuesta de texto de forma causal. El pipeline es `image-text-to-text` y la libreria declarada es `nanovlm`, lo que implica que la carga del modelo requiere el repositorio de codigo del proyecto en lugar de `transformers` estandar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card solo indica que el modelo esta disenado para entrenamiento y experimentacion eficientes, con toda la logica en unas 750 lineas de PyTorch. Tampoco se documenta si los pesos corresponden al modelo base `lusxvr/nanoVLM-222M` o a un fine-tuning propio del autor.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos sobre contenido visual.
- Razonamiento multimodal basico, limitado por el tamano del LM subyacente (135M).
- Capacidades de codigo y matematicas: no documentadas; previsiblemente muy limitadas por el tamano del modelo de lenguaje.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas no estan declarados en la model card.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Prototipado de investigacion en VLMs: el modelo sirve como base para experimentar con tecnicas de alineacion vision-lenguaje, porque su codigo cabe en unas 750 lineas y se puede modificar en horas. Es adecuado para validar ideas antes de escalar a modelos mayores.
- Educacion y formacion: permite estudiar de forma practica como se conecta un codificador ViT con un LM causal, con un coste de computo bajo y sin dependencias propietarias.
- Clasificacion y etiquetado asistido de imagenes: para tareas simples de descripcion o categorizacion visual en entornos de bajo recurso, donde no se necesita precision de estado del arte.
- Pruebas de cuantizacion y despliegue: al ser un modelo de 222M (o ~460M segun metadatos), es util como banco de pruebas para medir el impacto de cuantizaciones en tareas de vision-lenguaje.
- Generacion de descripciones para accesibilidad en prototipos: puede generar texto alternativo aproximado para imagenes en demos internas, siempre con revision humana.
- Evaluacion comparativa de pipelines: sirve como linea base ligera en benchmarks internos de VLMs para contrastar con modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP16/BF16 para el modelo de 222M (los pesos ocupan ~0,44 GB); si se confirman los 460M de los metadatos, ~0,9-1,2 GB en FP16. La VRAM real dependera del tamano del lote y de la resolucion de imagen (224x224).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2-4 GB de VRAM.
- Opciones de despliegue: la model card indica usar la libreria `nanovlm` y el repositorio `huggingface/nanoVLM`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanoVLM (este) | 222M (model card) / ~460M (metadatos) | No disponible | MIT | Hugging Face (libreria nanovlm) |
| SmolVLM-256M (Hugging Face) | ~256M | No disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| PaliGemma-3B | ~3B | No disponible en esta ficha | Gemma license | Hugging Face, transformers |

La comparativa es orientativa: SmolVLM-256M es el referente mas cercano por tamano y proposito educativo, mientras que PaliGemma-3B representa una alternativa de mayor escala. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el LM de SmolLM2-135M y el codificador SigLIP, es previsible que arrastre sesgos de sus datos de entrenamiento, pero no hay informacion especifica.
- Riesgo de alucinacion: alto en relacion con modelos mayores, dado el reducido tamano del LM (135M) y la ausencia de datos de alineacion documentados.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados; no debe asumirse un buen rendimiento multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las licencias de los componentes subyacentes (SigLIP y SmolLM2) antes de produccion.
- Discrepancia en el numero de parametros: la model card declara 222M y los metadatos del Hub 460.114.016; hay que verificar que pesos se estan cargando realmente.
- Dependencia de codigo externo: requiere la libreria `nanovlm` y el repositorio `huggingface/nanoVLM`, no es un modelo estandar de `transformers`.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un modelo de investigacion sin validacion comunitaria.
- No apto para produccion sin evaluacion previa: sin benchmarks publicados ni documentacion de entrenamiento, no se recomienda su uso en aplicaciones criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shaunliewsit/nanoVLM
- Modelo base citado en la model card: https://huggingface.co/lusxvr/nanoVLM-222M
- Repositorio de codigo: https://github.com/huggingface/nanoVLM
- Especificacion de model cards de Hugging Face: https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
- Guia de model cards: https://huggingface.co/docs/hub/model-cards
