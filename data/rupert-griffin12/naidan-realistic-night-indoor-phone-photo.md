# Rupert-Griffin12/Naidan-Realistic-Night-Indoor-Phone-Photo

## Resumen

Naidan-Realistic-Night-Indoor-Phone-Photo es un LoRA de difusión para generación de imágenes de texto que reproduce la estética de una fotografía tomada con móvil de noche en el interior de una vivienda: luz cálida de lámparas pequeñas, mezcla con luz azul fría de pantallas, ventanas negras, ruido visible y luces altas ligeramente quemadas. Lo publica el usuario Rupert-Griffin12 dentro de su serie "Naidan" de adaptadores de cámara y realismo, y se distribuye en dos variantes de pesos independientes orientadas a los checkpoints Krea 2 y MOSS Image.

Técnicamente es un LoRA (rank no especificado) empaquetado en dos ficheros safetensors de 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), con la palabra de activación `nightindoorphoto` y un patrón de prompt muy definido: primero persona y habitación, después la fuente de luz. El repositorio completo ocupa 0,4 GB.

Su relevancia es acotada pero concreta: cubre un nicho de fotorrealismo nocturno doméstico ("snapshot" de móvil) que los checkpoints base suelen resolver con iluminación demasiado limpia o de estudio. La licencia es mitnc-1.0, una licencia personalizada con nombre propio, por lo que conviene revisar el texto antes de usarlo comercialmente. El modelo es reciente (publicado el 29 de diciembre de 2026) y tiene una adopción todavía muy baja (25 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusión text-to-image (checkpoints Krea 2 y MOSS Image); librería `diffusion-single-file` |
| Parametros totales | No disponible (adaptador LoRA; rango y parámetros no declarados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo de imagen; resolución de salida no especificada) |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors (bf16 implícito en los checkpoints de prueba) |
| Idiomas soportados | zh, en (prompts en chino e inglés) |
| Licencia | mitnc-1.0 (declarada como `other` en metadatos) |
| Formato de pesos | safetensors (dos versiones: `nightindoorphoto_krea2--v3510283.safetensors` de 234,7 MB y `nightindoorphoto_moss--v3510316.safetensors` de 148,7 MB) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA para modelos de difusión (pipeline `text-to-image`), no de un modelo base. El autor publica dos versiones del adaptador entrenadas para arquitecturas de checkpoint distintas: Krea 2 (fichero de 234,7 MB) y MOSS Image (148,7 MB). El rango del LoRA, el módulo objetivo y los hiperparámetros de entrenamiento no están documentados en la model card.

El conjunto de entrenamiento se describe como 100 fotografías caseras de tipo "candid": dormitorios, cocinas, salones, baños, pasillos y habitaciones de hotel, con una, dos o tres personas, además de habitaciones vacías. No se indica el número de pasos de entrenamiento, la resolución de las imágenes ni si hubo aumentos de datos. La intención declarada es capturar la textura de una foto de móvil nocturna: grano, luces altas quemadas, ventanas negras con reflejos del interior y contraste entre luz cálida y luz azul fría de pantallas.

## Capacidades

- Generación de imágenes fotorrealistas de interiores domésticos nocturnos a partir de texto (text-to-image).
- Aplicación de la estética de "foto de móvil" en interiores: ruido visible, luces altas ligeramente sobrexpuestas y ventanas completamente negras con reflejos.
- Reproducción de esquemas de iluminación mixtos: una o dos lámparas cálidas combinadas con luz azul fría de portátil o televisión.
- Soporte de escenas con una, dos o tres personas, personas individuales en primer plano o habitaciones vacías.
- Funciona especialmente bien con un único foco principal y el resto de la escena hundido en oscuridad (efecto cinematográfico descrito por el autor).
- Control de la composición lumínica mediante prompt: el autor documenta el orden obligatorio de indicaciones (palabra de activación, persona, fuente de luz).
- Compatible con ComfyUI y con el ecosistema de ficheros de difusión sueltos (`diffusion-single-file`); se indica que algunas muestras públicas se generaron apilando otros LoRA adicionales.
- Prompts en chino e inglés.
- El autor recomienda explícitamente no incluir "flash" en el prompt.

## Casos de uso

- Generación de imágenes de referencia para dirección de arte y moodboards: el modelo reproduce la estética exacta de una foto de móvil nocturna en un piso, útil para previsualizar escenas de interior antes de un rodaje o de una producción.
- Ilustración de ficción y narrativa: escenas cotidianas nocturnas (alguien mirando el móvil al borde de la cama, una cocina con la luz de la nevera) con un aspecto de instantánea amateur que evita el aire de render de estudio.
- Diseño de contenido para redes y publicidad de estilo "auténtico": marcas que buscan una estética descuidada y creíble en lugar de una fotografía publicitaria pulida.
- Datos sintéticos para entrenamiento de modelos de visión: la variabilidad de ruido, luz mixta y ventanas negras permite generar un conjunto de imágenes para probar detectores y modelos de mejora de imagen en condiciones de baja luminosidad y alto ISO, siempre que la licencia lo permita.
- Pruebas de robustez de pipelines de upscaling y denoising: al introducir de forma deliberada grano y luces altas quemadas, sirve para evaluar cómo se comportan modelos de restauración facial e upscaling con entradas degradadas de forma realista.
- Flujos de trabajo en ComfyUI para variaciones de una escena: con la palabra de activación `nightindoorphoto` y prompts en el orden documentado (persona → fuente de luz) se pueden generar múltiples variantes de una misma habitación cambiando la iluminación.
- Prototipado de escenarios para videojuegos con ambientación contemporánea: generación rápida de fondos de interior nocturno para menús, cartas o fondos de interfaz con un aspecto fotográfico.
- Estudios de cinematografía lumínica: comparar la respuesta del modelo con clave única (una lámpara, resto en negro) frente a esquemas de luz cálida y fría divididas sirve para explorar decisiones de iluminación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas automáticas (FID, CLIP score, evaluaciones humanas); únicamente documenta los ajustes de muestreo usados en las imágenes de ejemplo:

| Version | Checkpoint de prueba | Fuerza de LoRA | Steps | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1 | 35 | 3 | er_sde · simple |

## Requisitos de hardware

- No hay requisitos oficiales publicados; el adaptador en sí pesa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image), pero el hardware depende por completo del checkpoint base sobre el que se aplique.
- El LoRA no puede ejecutarse de forma aislada: necesita un checkpoint de difusión compatible (Krea 2 o MOSS Image) que sí ocupa el grueso de la VRAM. Los tamaños y arquitecturas de esos checkpoints no están documentados en la información disponible.
- GPU de referencia no disponibles para estos dos checkpoints; en términos generales, un modelo de difusión fotorrealista de 1-2 parámetros en bf16 exige aproximadamente 12-24 GB de VRAM para inferencia tipica, pero este dato no procede de la model card y debe verificarse con el checkpoint concreto.
- Los ajustes de ejemplo apuntan a un uso orientado a baja latencia en Krea 2 (8 pasos, CFG 1) y a más pasos en MOSS Image (35 pasos, CFG 3), lo que implica un coste de inferencia notablemente mayor en el segundo caso.
- Despliegue: ComfyUI (indicado en los tags), y por el formato de fichero suelto, cualquier cargador de LoRA para difusión compatible con safetensors. No hay datos de integración con vLLM, llama.cpp, Ollama o TGI, herramientas no aplicables a modelos de difusión.
- No se proporcionan cifras de latencia ni de rendimiento.

## Comparativa con modelos similares

No hay datos comparativos en la información disponible. Como referencia interna del propio autor, la serie Naidan incluye un adaptador relacionado ("Casual Candid & Ultra Realistic Phone Snap") y el modelo card enlaza una sección de "Related works", pero no se ofrecen números de parámetros, contexto ni rendimiento de ninguno de ellos.

| Modelo | Tipo | Parametros | Licencia | Comentario |
|---|---|---|---|---|
| Naidan-Realistic-Night-Indoor-Phone-Photo | LoRA de difusión (text-to-image) | no disponible | mitnc-1.0 | No disponible para comparación cuantitativa |
| Naidan-Casual Candid & Ultra Realistic Phone Snap | LoRA de difusión | no disponible | no disponible | Relacionado, del mismo autor; sin datos |
| Checkpoints base Krea 2 / MOSS Image | Modelos de difusión | no disponible | no disponible | Requeridos para ejecutar el LoRA; sin ficha propia consultada |

## Limitaciones y advertencias

- Adopción mínima: 25 descargas y 1 like en el momento de la consulta; no hay evidencia de comunidad ni de validación independiente.
- Sin métricas objetivas: no existen benchmarks ni evaluaciones cuantitativas publicadas que respalden la calidad del ajuste.
- Entrenamiento con solo 100 imágenes: riesgo de sobreajuste a composiciones, peinados, ropa o distribuciones demográficas concretas del conjunto de entrenamiento.
- Sesgos probables derivados de las indicaciones de ejemplo, que retratan personajes chinos en interiores de país del este asiático; los sesgos de género, etnia y edad no han sido evaluados.
- La ficha recomienda no escribir "flash": el modelo puede no comportarse bien con esquemas de luz diferentes al documentado (exteriores, luz diurna, luz de estudio).
- El orden del prompt es rígido según el autor (palabra de activación → persona → fuente de luz); prompts fuera de ese patrón pueden degradar el resultado.
- Licencia mitnc-1.0, una licencia personalizada: hay que leer el texto completo antes de cualquier uso comercial o de redistribución; los metadatos declaran `license: other`.
- No hay información sobre restricciones de contenido ni sobre políticas de filtrado del modelo, aunque el nombre de uno de los checkpoints de prueba documentados sugiere un ecosistema orientado a contenido para adultos.
- Compatibilidad restringida: los dos ficheros están entrenados para checkpoints concretos (Krea 2 y MOSS Image); aplicarlos sobre otras familias de modelos probablemente no funcione.
- No se especifican resoluciones de entrenamiento, por lo que no se puede garantizar un aspecto consistente fuera de las proporciones usadas en las imágenes de ejemplo.
- Tamaño del repositorio: 0,4 GB, de los cuales los pesos del LoRA son solo una fracción; el resto del espacio no está detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Realistic-Night-Indoor-Phone-Photo
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Realistic-Night-Indoor-Phone-Photo/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Realistic-Night-Indoor-Phone-Photo/blob/main/SHA256SUMS.txt
- Pesos Krea 2 (v3510283): https://huggingface.co/Rupert-Griffin12/Naidan-Realistic-Night-Indoor-Phone-Photo/resolve/main/nightindoorphoto_krea2--v3510283.safetensors
- Pesos MOSS Image (v3510316): https://huggingface.co/Rupert-Griffin12/Naidan-Realistic-Night-Indoor-Phone-Photo/resolve/main/nightindoorphoto_moss--v3510316.safetensors
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portfolio, serie Cámara: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Portfolio, Snapshots & studio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-snapshot
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079231
- Versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510283
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510316
- Civitai, modelo: https://civitai.com/models/3079231
- Civitai, versión Krea 2: https://civitai.com/models/3079231?modelVersionId=3510283
- Civitai, versión MOSS Image: https://civitai.com/models/3079231?modelVersionId=3510316
- Obra relacionada (Casual Candid & Ultra Realistic Phone Snap): https://huggingface.co/Rupert-Griffin12/Naidan-Casu
