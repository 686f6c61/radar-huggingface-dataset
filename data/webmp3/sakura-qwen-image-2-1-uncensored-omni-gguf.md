# webmp3/Sakura-Qwen-Image-2.1-Uncensored-Omni-GGUF

## Resumen

Sakura-Qwen-Image-2.1-Uncensored-Omni-GGUF es un repositorio de cuantizaciones en formato GGUF derivadas de Qwen-Image-2.1 Uncensored Omni v0.2, un modelo de difusión para generación y edición de imágenes desarrollado por ChatR Labs como fine-tune de Qwen-Image-2.1. El repositorio, publicado por el usuario webmp3 bajo la licencia qwen-research, empaqueta el modelo de imagen en seis niveles de cuantización junto con el codificador de texto, el VAE y un adaptador LoRA de 8 pasos orientado a inferencia rápida en hardware de consumo.

El modelo resuelve dos tareas principales: text-to-image (generación de imágenes a partir de descripciones textuales, incluyendo texto renderizado en la imagen, como carteles con títulos) e image-to-image (edición de imágenes existentes mediante instrucciones en lenguaje natural). Su rasgo diferencial es la ausencia de filtros de prompt y de salida, lo que permite contenido sin moderación, a cambio de restricciones legales estrictas de uso no comercial y solo para adultos.

Con 8.190.735.360 parámetros en los metadatos del Hub y un tamaño total de repositorio de 46,0 GB, el interés actual radica en que ofrece un flujo completo (modelo de difusión + Qwen3-VL-8B como codificador de texto + VAE + LoRA turbo) ejecutable localmente con stable-diffusion.cpp o ComfyUI, con opciones que caben desde 8 GB de VRAM mediante offload a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para imagenes (Qwen-Image-2.1) con codificador de texto multimodal Qwen3-VL-8B-Instruct; detalle interno de la arquitectura de difusion no disponible |
| Parametros totales | 8.190.735.360 (metadatos del Hub; incluye el conjunto del modelo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K; cuantizacion con imatrix; codificador de texto en Q4_K_M; VAE en bf16 |
| Idiomas soportados | No disponibles (los prompts de ejemplo estan en ingles; la model card incluye README en chino) |
| Licencia | qwen-research (etiqueta "other"); uso no comercial, solo investigacion y evaluacion, solo para adultos |
| Formato de pesos | GGUF (modelo de difusion y LLM/llm_vision); VAE en safetensors bf16; adaptador LoRA en fp32 |

## Arquitectura y entrenamiento

El modelo base es Qwen-Image-2.1 de Qwen, un modelo de difusion condicionado por texto y por imagen; sobre el, ChatR Labs aplico un fine-tune ("Uncensored Omni" v0.2) que elimina los filtros de prompt y de salida y anade capacidad de edicion de imagenes. El repositorio Sakura redistribuye ese fine-tune en GGUF, con seis tamanos de archivo (de 2,6 GiB para Q2_K a 7,2 GiB para Q8_0 en el modelo de imagen) y con el resto de componentes necesarios: codificador de texto Qwen3-VL-8B-Instruct en Q4_K_M (con proyector multimodal mmproj en BF16 para edicion), VAE qwen_image_2.1_vae_bf16.safetensors y el adaptador LoRA chatrlabs-omni-turbo-v0.2-8step-fp32, que reduce la generacion a 8 pasos con cfg-scale 1.0.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO en el fine-tune. El repositorio destaca el uso de cuantizacion con imatrix para preservar calidad en los niveles bajos. Sin el adaptador LoRA, la model card recomienda 35 pasos con cfg-scale 5.0 y prompt negativo consistente en un unico espacio, lo que implica aproximadamente nueve veces mas pasadas. La generacion usa el muestreador er_sde con planificador simple y exige dimensiones divisibles por 32.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts largos y detallados; la model card muestra ejemplos de ilustracion fantastica, key visuals de anime, fotografia de fauna, pintura ukiyo-e y carteles con texto legible en la imagen.
- Renderizado de texto dentro de la imagen (titulos y esloganes en carteles, segun el ejemplo "EMBER CROWN").
- Edicion de imagenes (image-to-image) mediante instrucciones en lenguaje natural, usando el proyector multimodal Qwen3-VL-8B-Instruct-mmproj-BF16 y el flag `-r` con la imagen de entrada; el ejemplo de la model card describe cambiar el color de una pared.
- Generacion acelerada en 8 pasos mediante el adaptador LoRA turbo de ChatR Labs, o generacion clasica en 35 pasos sin adaptador.
- Sin filtros de prompt ni de salida (modelo "uncensored"), lo que permite contenido para adultos.
- Modo conversacional indicado en las etiquetas del repositorio (pipeline text-to-image).
- Integracion con stable-diffusion.cpp (sd-cli) y ComfyUI; las etiquetas incluyen "endpoints_compatible".
- No se documentan capacidades de video, audio, tool calling ni agentes, ni datos de soporte multilingue.

## Casos de uso

- Creacion de concept art y storyboards: el modelo genera ilustraciones detalladas a partir de descripciones largas (ciudad flotante, mecha en ciudad inundada, festival de farolillos) en 8 pasos con el adaptador LoRA, adecuado para iterar rapidamente sobre ideas visuales en estudios pequenos.
- Diseno de carteles y portadas con texto integrado: los ejemplos muestran titulos renderizados en carteles de pelicula; con 1024x1024 y el adaptador turbo se pueden producir borradores de portada sin herramientas externas de tipografia.
- Edicion local de imagenes en flujos creativos: con el proyector multimodal se puede pedir "cambia la pared verde oscura a rojo brillante" y aplicar cambios sobre una imagen de entrada, util para retoque conceptual sin entrenar modelos adicionales.
- Investigacion sobre modelos sin censura y seguridad de sistemas generativos: la ausencia de filtros permite estudiar comportamiento ante prompts adversarios y calibrar sistemas de moderacion externos, dentro del marco de licencia de investigacion.
- Prototipado en estaciones de trabajo con GPU de consumo: las cuantizaciones Q2_K a Q5_K_M con `--offload-to-cpu` caben en tarjetas de 8 GB (RTX 4060, RX 7600), lo que facilita experimentacion local y privada sin enviar prompts a servicios en la nube.
- Despliegue en ComfyUI para pipelines de generacion por lotes: los archivos GGUF se cargan en ComfyUI junto con el LLM, VAE y LoRA, integrandose en grafos de nodos que pueden encadenar generacion, edicion y postproceso.
- Generacion en entornos aislados y sin conexion: al ser pesos locales con licencia de investigacion, es apto para laboratorios que necesitan procesar material sensible sin salida de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de rendimiento que aporta la model card son de memoria: ChatR Labs midio aproximadamente 8 GB de VRAM para su archivo Q5_K_M a 768x1152 en una RTX 5090. No se reportan latencias, throughput ni metricas FID o CLIP.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tabla del autor, calculada a partir de tamanos de archivo con codificador de texto de 4 bits y 3 GiB para el modelo de imagen, no medida):
  - `Q8_0` (7,2 GiB de modelo): 12 GB con carga secuencial por partes (`--offload-to-cpu`); 16 GB con todo en la tarjeta.
  - `Q6_K` (5,6 GiB): 12 GB con offload; 16 GB todo en tarjeta.
  - `Q5_K_M` (4,9 GiB): 8 GB con offload; 16 GB todo en tarjeta.
  - `Q4_K_M` (4,2 GiB): 8 GB con offload; 16 GB todo en tarjeta.
  - `Q3_K_M` (3,3 GiB): 8 GB con offload; 12 GB todo en tarjeta.
  - `Q2_K` (2,6 GiB): 8 GB con offload; 12 GB todo en tarjeta.
- GPU recomendadas por nivel: RTX 4060 o RX 7600 (8 GB) para Q2_K a Q5_K_M con offload; RTX 3060 12 GB o RTX 4070 (12 GB) para Q6_K y Q8_0 con offload, y para Q2_K/Q3_K_M completos; RTX 4060 Ti 16 GB o RX 7800 XT (16 GB) para todas las cuantizaciones completas. ChatR Labs midio 8 GB para Q5_K_M a 768x1152 en la RTX 5090.
- Cabe en GPU de consumo: si, desde 8 GB con offload a CPU; imagenes de aproximadamente 1 megapixel. Imagenes mayores y edicion de imagen requieren mas memoria.
- Opciones de despliegue: stable-diffusion.cpp (probado con `master-1352-400a530`, mediante `sd-cli` y los flags `--diffusion-model`, `--llm`, `--vae`, `--lora-model-dir`, `--llm_vision`, `-r`, `--offload-to-cpu`), ComfyUI, y nodos compatibles con GGUF para Qwen-Image. Las etiquetas indican compatibilidad con endpoints.
- Rendimiento: 8 pasos con el adaptador LoRA y cfg-scale 1.0, o 35 pasos sin adaptador (unas nueve veces mas pasadas). Muestreador er_sde, planificador simple, dimensiones divisibles por 32. No se reportan latencias ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Qwen-Image-2.1-Uncensored-Omni-GGUF (este) | 8.190.735.360 (metadatos) | No disponible | Si (via mmproj Qwen3-VL) | qwen-research (no comercial, solo adultos) | GGUF en Hugging Face |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized (base) | No disponible | No disponible | Si | qwen-research | Pesos cuantizados en Hugging Face |
| Qwen/Qwen-Image-2.1 | No disponible | No disponible | No disponible | No disponible (el modelo base de Qwen) | Hugging Face |
| stable-diffusion.cpp (framework de ejecucion, no modelo) | No aplica | No aplica | Via `-r` y llm_vision | Codigo abierto (ver repo) | GitHub Releases |

No se dispone de datos de benchmarks ni de modelos alternativos comparables en la informacion proporcionada; la comparativa se limita a relaciones de procedencia y licencia.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial, de investigacion o evaluacion. No es apta para produccion comercial sin autorizacion expresa.
- Solo para adultos y marcada como "not-for-all-audiences": el modelo no tiene filtro de prompt ni de salida; el usuario es responsable del contenido generado. No se deben crear imagenes sexuales o degradantes de personas reales sin su consentimiento, y nunca de menores.
- Riesgo de alucinacion visual y errores de renderizado de texto o anatomia propios de los modelos de difusion; la model card no ofrece tasas ni evaluaciones.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad multilingue de los prompts.
- Edicion de imagen y resoluciones grandes consumen mas memoria que la generacion a 1 megapixel; las cifras de VRAM son estimaciones calculadas, no medidas, salvo la medicion de ChatR Labs en RTX 5090.
- Sin el adaptador LoRA, la inferencia requiere 35 pasos y el prompt negativo debe ser exactamente un espacio; omitirlo o cambiarlo altera la calidad.
- Las dimensiones de generacion deben ser divisibles por 32.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria publica.
- Requiere codificador de texto Qwen3-VL-8B-Instruct adicional (no incluido como unico archivo) y VAE en safetensors; un despliegue incompleto falla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Uncensored-Omni-GGUF
- Modelo base cuantizado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Qwen-Image-2.1 (modelo original): https://huggingface.co/Qwen/Qwen-Image-2.1
- stable-diffusion.cpp (releases): https://github.com/leejet/stable-diffusion.cpp/releases
- README en chino dentro del repositorio: README_zh.md
- Licencia: LICENSE (en el repositorio)
