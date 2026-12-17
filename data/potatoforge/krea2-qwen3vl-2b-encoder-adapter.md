# PotatoForge/krea2-qwen3vl-2b-encoder-adapter

## Resumen

`PotatoForge/krea2-qwen3vl-2b-encoder-adapter` es un adaptador experimental de proyección de características que permite sustituir el codificador de texto Qwen3-VL-4B original de Krea 2 por el modelo más pequeño Qwen3-VL-2B. Lo desarrolla el usuario PotatoForge (con código fuente y nodo de ComfyUI en el repositorio `bakapotatolord/krea2-smaller-encoder`) y se publica bajo la Krea 2 Community License. No es un modelo generativo ni un LoRA: es una regresión ridge estandarizada y ponderada por tokens, una por cada capa del 4B que Krea 2 lee, entrenada con ambos codificadores congelados y sin tocar el modelo de difusión.

El objetivo es reducir el coste de almacenamiento y de cómputo del pipeline de texto a imagen: el codificador 4B original ocupa 4,86 GB en INT8 ConvRot (4,05 GB en versión solo texto), mientras que el 2B solo texto más este adaptador suma 1,87 GB, con un fichero de adaptador de unos 126 MB. El adaptador se entrenó con un corpus de 6.007 prompts (inglés, chino, etiquetas y reescrituras estructuradas) y, en 836 prompts de test retenidos, alcanza una similitud coseno de 0,931 y una L2 relativa de 0,364 frente a las características del 4B INT8 medidas tras `txtfusion` y `txtmlp`.

Es relevante porque demuestra una vía práctica de destilar el espacio de condicionamiento de un codificador grande en uno pequeño mediante proyección lineal por capas, sin reentrenar el modelo de difusión, algo útil para despliegues en ComfyUI con VRAM y disco limitados. La contrapartida es que la calidad de imagen no está garantizada al nivel del 4B y el proyecto es explícitamente experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección de características (regresión ridge estandarizada ponderada por tokens, una por capa del codificador 4B) sobre Qwen3-VL-2B como codificador de texto de Krea 2 |
| Parametros totales | No disponible (el adaptador pesa ~126 MB en safetensors; el codificador 2B base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los prompts de más de 640 tokens no se han evaluado) |
| Tipos de cuantizacion | INT8 ConvRot para los codificadores (4B y 2B solo texto); otras cuantizaciones no evaluadas |
| Idiomas soportados | No disponible (el corpus de entrenamiento incluye inglés y chino) |
| Licencia | krea-2-community-license (enlace: https://www.krea.ai/krea-2-licensing) |
| Formato de pesos | safetensors (`krea_qwen3vl_2b_to_4b_adapter.safetensors`, SHA-256 `89fcbe861e317877a8aaaccaf4f76bab771f0ffbdda4503bd708373c29ccb644`) |

## Arquitectura y entrenamiento

El adaptador es una proyección lineal por capas: para cada capa del Qwen3-VL-4B que Krea 2 consume, se ajusta una regresión ridge estandarizada y ponderada por tokens que transforma las características del Qwen3-VL-2B al espacio del 4B. Durante el ajuste ambos codificadores permanecen congelados y el modelo de difusión de Krea 2 no se entrena en ningún momento. La evaluación de la fidelidad de características se realiza tras las capas `txtfusion` y `txtmlp` de Krea 2, comparando contra el 4B en INT8.

El corpus de ajuste y evaluación contiene 6.007 prompts: 4.160 de entrenamiento (2.246 SFW y 1.914 adulto/NSFW), 926 de validación (496 SFW, 430 adulto) y 921 de test (488 SFW, 433 adulto). Las fuentes incluyen DOCCI (descripciones largas), ROVI (prompts de estilo layout y estructurados), InternVL-SA-1B-Caption (subtítulos en chino), JoyCaption (subtítulos largos, mayoritariamente adulto) y `jtatman/stable-diffusion-prompts-stats-full-uncensored` (etiquetas cortas). Parte del texto se filtró, submuestreó y reescribió con un modelo de lenguaje local. Las categorías SFW/adulto se basan en etiquetas de origen y cribado textual, sin verificación independiente. El autor describe el desarrollo como "vibe coded-ish", con asistencia de IA en investigación, implementación y experimentos, revisada manualmente.

## Capacidades

- Proyección de características del codificador Qwen3-VL-2B al espacio de condicionamiento del Qwen3-VL-4B de Krea 2.
- Sustitución del codificador de texto en el pipeline de texto a imagen de Krea 2 Turbo, reduciendo el almacenamiento del codificador de 4,86 GB a 1,87 GB (2B solo texto + adaptador).
- Integración con ComfyUI mediante el nodo `Krea 2 Smaller Encoder Adapter` (flujo Load CLIP -> Adapter -> CLIP Text Encode -> KSampler).
- Soporte de prompts en inglés y chino, etiquetas cortas y prompts estructurados o de layout, según la composición del corpus.
- No es un modelo de generación de texto ni de visión: no tiene tool calling, agentes, modo de razonamiento ni capacidades multimodales propias más allá de ser un codificador de texto.
- No soporta LoRAs de codificador de texto creados para el 4B.

## Casos de uso

- Despliegue de Krea 2 en equipos con disco y VRAM limitados: sustituir el codificador 4B por el 2B más el adaptador reduce el peso del codificador en unos 3 GB, lo que facilita ejecutar el pipeline completo en GPUs de consumo con cuantización INT8 ConvRot.
- Flujos de trabajo en ComfyUI: el nodo incluido en el repositorio permite cambiar el codificador sin reescribir el grafo, seleccionando el 2B en Load CLIP con tipo `krea2` y encadenando el adaptador antes de CLIP Text Encode.
- Experimentación e investigación sobre destilación de codificadores: el método de regresión ridge por capas con codificadores congelados sirve como referencia reproducible para proyectar espacios de condicionamiento entre modelos de distinta escala.
- Prototipado rápido de prompts en inglés y chino: el adaptador se entrenó con subtítulos en ambos idiomas y con prompts estructurados, por lo que es adecuado para iterar descripciones largas y layouts en entornos de pruebas.
- Evaluación comparativa de calidad de imagen: el repositorio incluye pares de imágenes con el mismo prompt, semilla y ajustes (Krea 2 Turbo INT8 ConvRot, 696 x 1048, 8 pasos, Euler/simple, CFG 1) para comparar 4B frente a 2B proyectado en casos seleccionados.
- Reducción de huella en pipelines de generación por lotes: al disminuir el tamaño del codificador y mantener el modelo de difusión sin cambios, se puede reutilizar la misma configuración de Krea 2 Turbo cambiando solo la etapa de codificación de texto.

## Benchmarks y rendimiento

Evaluación de fidelidad de características en 836 prompts de test retenidos (921 de test menos casi duplicados de entrenamiento), medida tras `txtfusion` y `txtmlp` de Krea 2 frente al 4B en INT8, sobre tokens de prompt:

| Metrica | Valor |
|---|---|
| L2 relativa (menor es mejor) | 0,364 |
| Similitud coseno (mayor es mejor) | 0,931 |

Estas métricas miden la proximidad de las características proyectadas a las del 4B y no son puntuaciones de calidad de imagen. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ahorro de almacenamiento del codificador es de 4,86 GB (4B INT8 ConvRot) a 1,87 GB (2B solo texto + adaptador), lo que reduce también la memoria necesaria para cargar el codificador.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado explícitamente; el recorte de ~3 GB en el codificador facilita el despliegue en GPUs con menos memoria, pero no se indican modelos concretos.
- Opciones de despliegue: ComfyUI con el nodo `krea2-smaller-encoder` (clonado en `ComfyUI/custom_nodes/`), codificador 2B solo texto en `ComfyUI/models/text_encoders/` y adaptador en `ComfyUI/models/krea2_encoder_adapters/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del codificador | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B (codificador original de Krea 2) | 4B | No disponible | Referencia de calidad; 4,86 GB en INT8 ConvRot (4,05 GB solo texto) | krea-2-community-license | Incluido con Krea 2 |
| Qwen3-VL-2B + este adaptador | 2B + adaptador de ~126 MB | No disponible (prompts >640 tokens no evaluados) | Similitud coseno 0,931 y L2 relativa 0,364 frente al 4B en 836 prompts de test | krea-2-community-license | Hugging Face y GitHub |
| Qwen3-VL-2B solo texto (sin adaptador) | 2B | No disponible | No compatible directamente con el espacio de condicionamiento del 4B sin proyección | No disponible | Hugging Face (`PotatoForge/qwen3-vl-2b-int8-convrot`) |

No se dispone de comparativas con otros adaptadores de codificador de texto para Krea 2 en la información proporcionada.

## Limitaciones y advertencias

- El texto renderizado en las imágenes es el punto más débil, especialmente la señalización en chino.
- Los detalles pueden diferir respecto al 4B en prompts complejos; la calidad igual al codificador original no está garantizada.
- Solo admite prompts de texto; los LoRAs de codificador de texto hechos para el 4B no son compatibles.
- Se incluyeron prompts para adultos en el ajuste y en la evaluación de características, pero la calidad de generación de imágenes para adultos no se ha evaluado visualmente.
- No se han evaluado prompts de más de 640 tokens, CFG más altos ni otras cuantizaciones distintas de INT8 ConvRot.
- Las métricas publicadas (L2 relativa y similitud coseno) miden fidelidad de características, no calidad de imagen.
- Las categorías SFW/adulto del corpus se basan en etiquetas de origen y cribado textual, sin verificación independiente.
- La licencia krea-2-community-license impone restricciones de uso comercial que deben consultarse en https://www.krea.ai/krea-2-licensing antes de desplegar en producción.
- El proyecto es experimental y su desarrollo se describe como "vibe coded-ish", con asistencia de IA revisada por el autor.
- El adaptador no es un modelo independiente: requiere Krea 2, el codificador Qwen3-VL-2B y el nodo de ComfyUI para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/krea2-qwen3vl-2b-encoder-adapter
- Repositorio GitHub (nodo ComfyUI, código y instrucciones): https://github.com/bakapotatolord/krea2-smaller-encoder
- Release del adaptador: https://github.com/bakapotatolord/krea2-smaller-encoder/releases/tag/adapter-4160-train
- Comparación de imágenes en el README de GitHub: https://github.com/bakapotatolord/krea2-smaller-encoder#image-comparison
- Codificador 2B solo texto INT8 ConvRot: https://huggingface.co/PotatoForge/qwen3-vl-2b-int8-convrot/resolve/main/qwen3vl_2b_int8_convrot_text_only.safetensors?download=true
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: https://www.krea.ai/krea-2-licensing
- Dataset DOCCI: https://huggingface.co/datasets/google/docci
- Dataset ROVI: https://huggingface.co/datasets/CHang/ROVI
- Dataset InternVL-SA-1B-Caption: https://huggingface.co/datasets/OpenGVLab/InternVL-SA-1B-Caption
- Dataset JoyCaption: https://huggingface.co/datasets/fancyfeast/joy-captioning-20250408a
- Dataset de prompts de Stable Diffusion: https://huggingface.co/datasets/jtatman/stable-diffusion-prompts-stats-full-uncensored
