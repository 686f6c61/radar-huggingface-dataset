# Tempore6sine9anima/Pony_Diffusion_V6_XL

## Resumen

Pony Diffusion V6 XL es un ajuste fino (finetune) del modelo base SDXL orientado a la generación de imágenes de personajes antropomórficos, ferales y humanoides, con capacidad tanto para contenido SFW como NSFW. Lo desarrolla el equipo de PurpleSmartAI (publicado originalmente en Civitai) y esta ficha concreta corresponde a una redistribución alojada en Hugging Face bajo el identificador Tempore6sine9anima/Pony_Diffusion_V6_XL, que empaqueta los pesos en formato diffusers y Safetensors.

El modelo resuelve el problema de la generación de personajes consistentes en estilos anime, cartoon, furry y pony mediante un sistema de etiquetas de calidad y de selección de fuente (score_9 a score_4, source_pony, source_furry, source_cartoon, source_anime, y ratings safe/questionable/explicit). Frente a SDXL base, incorpora un entrenamiento con prompts en lenguaje natural y etiquetas, lo que le permite entender descripciones extensas además de tags sueltos.

Es relevante ahora porque la model card reporta un entrenamiento sobre aproximadamente 2,6 millones de imágenes con un equilibrio 1:1 entre dominios y entre ratings, y porque la licencia del modelo original (Fair AI Public License 1.0-SD modificada) restringe la inferencia monetizada, un punto crítico para cualquiera que quiera desplegarlo en producción. La arquitectura subyacente es la de SDXL (UNet con VAE y doble text encoder), con resolución nativa de 1024 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (UNet + VAE + doble text encoder CLIP), finetune de text-to-image |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en Safetensors; el ecosistema SDXL admite fp16, fp32 y GGUF en herramientas de terceros) |
| Idiomas soportados | no disponibles (los prompts se procesan con los text encoders CLIP de SDXL, predominantemente ingles) |
| Licencia | cdla-permissive-2.0 segun los tags de Hugging Face; la model card declara Fair AI Public License 1.0-SD modificada (ver advertencias) |
| Formato de pesos | Safetensors (repositorio diffusers, 7,3 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune de SDXL, es decir, mantiene la arquitectura de difusion latente de Stable Diffusion XL: un UNet que opera en el espacio latente del VAE, condicionado por dos text encoders CLIP. La model card no detalla cambios estructurales respecto a SDXL; la innovacion esta en los datos y el esquema de etiquetado. Se entreno sobre aproximadamente 2,6 millones de imagenes seleccionadas por preferencia estetica del autor, con una proporcion cercana a 1:1 entre los dominios anime, cartoon, furry y pony, y tambien 1:1 entre los ratings safe, questionable y explicit. Alrededor del 50 % de las imagenes se anotaron con captions detalladas de alta calidad, lo que explica su buena respuesta a lenguaje natural.

Como decisiones tecnicas destacables: se eliminaron los nombres de artistas y se filtro el dataset segun un programa de opt-in/opt-out; se excluyo contenido explicito con personajes menores de edad. El modelo requiere clip skip 2 (o -2) para evitar resultados de baja calidad. La plantilla de prompt recomendada es la cadena completa score_9 a score_4 seguida de la descripcion, y el autor indica que la version corta (solo score_9) tiene un efecto mucho mas debil en esta version XL. La configuracion de muestreo sugerida es Euler a con 25 pasos a 1024 px, sin prompt negativo en la mayoria de casos.

## Capacidades

- Generacion de imagenes text-to-image a 1024 px (y otras resoluciones soportadas por SDXL).
- Comprension de prompts en lenguaje natural ademas de etiquetas sueltas, gracias al entrenamiento mixto con captions y tags.
- Control de estilo y fuente mediante etiquetas: source_pony, source_furry, source_cartoon, source_anime.
- Control de contenido mediante ratings: rating_safe, rating_questionable, rating_explicit.
- Reconocimiento de una amplia variedad de personajes y franquicias populares y obscuras.
- Generacion tanto de contenido SFW como NSFW (con los filtros de entrenamiento indicados).
- Estilos diversos: retrato, escena, antropomorfo, feral y humanoide.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Ilustracion de personajes antropomorficos para proyectos creativos: el modelo genera retratos y escenas de personajes furry, pony o humanoides con control de estilo mediante source_furry o source_pony, adecuado para encargos de arte conceptual.
- Creacion de avatares y arte de comunidad: con prompts cortos y la plantilla de score, se obtienen retratos consistentes para foros, Discord o redes, aprovechando su reconocimiento de personajes conocidos.
- Prototipado de assets para videojuegos o narrativa visual: generar variaciones de personajes y escenas a 1024 px para iterar sobre direccion de arte antes de producir assets finales.
- Generacion de ilustraciones para publicaciones no monetizadas: blogs personales, fanzines o portafolios sin inferencia de pago, dentro de los limites de la licencia.
- Exploracion estilistica y experimentacion con LoRAs: al ser un finetune SDXL, sirve como base para entrenar o aplicar adaptadores LoRA sobre estilos concretos.
- Investigacion sobre sesgos y filtrado en modelos generativos: su esquema explicito de ratings y su filtrado de contenido permiten estudiar como se comporta el modelo ante distintas etiquetas de contenido.
- Creacion de datasets sinteticos de personajes para tareas de vision por computador, siempre que el uso no implique monetizacion de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para SDXL en fp16 se suele requerir en torno a 8-10 GB de VRAM, y el repositorio ocupa 7,3 GB en disco.
- GPU recomendadas: no especificadas en la informacion; por el tamano del modelo, tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) son adecuadas, y A100/H100 para despliegue por lotes.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12 GB o mas en fp16; no confirmado en la informacion proporcionada.
- Opciones de despliegue: la libreria indicada es diffusers; tambien es compatible con el ecosistema SDXL (ComfyUI, Automatic1111, Forge) y con runners de Stable Diffusion, aunque no se confirma en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony Diffusion V6 XL (esta ficha) | no disponible | no aplica | SDXL finetune para antropomorfo/feral/anime | cdla-permissive-2.0 (tags) / Fair AI Public License 1.0-SD modificada (model card) | Hugging Face, Civitai |
| SDXL base | no disponible | no aplica | text-to-image generalista | CreativeML Open RAIL++-M | Hugging Face, Stability AI |
| Pony Diffusion V5.5 | no disponible | no aplica | version anterior del mismo linaje | Fair AI Public License 1.0-SD | Civitai |

La comparacion cuantitativa con SDXL base u otras variantes no esta disponible en la informacion proporcionada; la model card solo menciona que V6 XL mejora frente a V5.5 en calidad y en el esquema de etiquetas, sin cifras.

## Limitaciones y advertencias

- La licencia es ambigua entre fuentes: los tags de Hugging Face indican cdla-permissive-2.0, mientras que la model card declara Fair AI Public License 1.0-SD modificada. Esta discrepancia debe resolverse antes de cualquier uso.
- La licencia original prohibe ejecutar inferencia en sitios o aplicaciones que permitan cualquier forma de monetizacion (inferencia de pago, tiers mas rapidos), y esto se extiende a modelos derivados y merges. El uso comercial requiere contacto con contact@purplesmart.ai; se ha concedido permiso explicito solo a Civitai y Hugging Face.
- El modelo puede generar contenido NSFW; no es apto para aplicaciones orientadas a menores ni para entornos sin moderacion.
- Riesgo de alucinacion visual: puede generar firmas pseudo-aleatorias dificiles de eliminar incluso con prompts negativos, segun reconoce el autor (problema de entrenamiento que se corregiria en versiones futuras).
- Requiere clip skip 2 (o -2); sin esta configuracion la calidad cae notablemente.
- La plantilla de prompt es opinionada: la cadena completa de score es necesaria para la maxima calidad, y el autor advierte que score_9 solo tiene efecto mucho mas debil en esta version.
- Sesgos de dominio: entrenado con preferencias esteticas personales del autor y con predominio de contenido antropomorfo/anime; puede rendir peor en fotografia realista o dominios no cubiertos.
- No es un modelo de lenguaje: no soporta razonamiento textual, tool calling ni agentes; cualquier uso conversacional queda fuera de su alcance.
- Idiomas: los text encoders CLIP de SDXL estan orientados al ingles; el rendimiento con prompts en castellano no esta garantizado ni documentado.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Tempore6sine9anima/Pony_Diffusion_V6_XL
- Modelo base en Hugging Face: https://huggingface.co/Bakanayatsu/Pony-Diffusion-V6-XL-for-Anime
- Repositorio original en Civitai: https://civitai.com/models/257749
- Perfil del autor original en Civitai: https://civitai.com/user/PurpleSmartAI
- Licencia Fair AI Public License 1.0-SD: https://freedevproject.org/faipl-1.0-sd/
