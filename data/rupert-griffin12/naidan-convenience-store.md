# Rupert-Griffin12/Naidan-Convenience-Store

## Resumen

Naidan-Convenience-Store es un LoRA de generación de imágenes por difusión (text-to-image) centrado en una única escena: el interior de un supermercado de conveniencia nocturno. Lo publica el autor Rupert-Griffin12 dentro del proyecto artístico "Naidan" (奶蛋), una serie de LoRA temáticos de escenarios y espacios. El modelo no es un modelo fundacional autónomo, sino un adaptador de bajo rango que debe cargarse sobre checkpoints concretos (Krea 2 y MOSS Image) en ComfyUI u otros entornos compatibles con safetensors de difusión.

El LoRA especializa la generación en dos encuadres: una vista de cámara de seguridad en esquina con overlays de cámara y hora, y una vista a pie de calle a nivel de ojos con personas más grandes y nítidas. Resuelve un problema muy concreto de los pipelines de imagen generativa: la consistencia compositiva de un espacio comercial cuando se necesita ubicar estanterías, caja, neveras y congelador en posiciones controladas mediante prompt. El repositorio ocupa 0,4 GB e incluye dos archivos safetensors (234,7 MB para Krea 2 y 148,7 MB para MOSS Image), lo que lo hace ligero para su integración en flujos de trabajo de difusión.

Su relevancia es acotada pero clara: publica versiones emparejadas con checkpoints específicos, parámetros reales de muestreo (pasos, CFG, sampler) y sumas SHA-256, lo que permite reproducir las muestras. El prompt cue compartido es `conveniencestoreconcept`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión text-to-image; librería `diffusion-single-file` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (234,7 MB y 148,7 MB) |
| Idiomas soportados | zh, en |
| Licencia | `mitnc-1.0` (campo `license: other`) |
| Formato de pesos | safetensors (single-file diffusion) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un transformer completo. La model card no documenta el rango, la dimensión de actualización ni qué submódulos se adaptan. Se publican dos variantes emparejadas con checkpoints concretos: Krea 2 (archivo `conveniencestoreconcept_krea2--v3470136.safetensors`, 234,7 MB) y MOSS Image (archivo `conveniencestoreconcept--v3432626.safetensors`, 148,7 MB). El tamaño de los archivos sugiere un adaptador relativamente pesado para los estándares de LoRA, aunque el número de parámetros no se declara.

No hay información sobre el dataset de entrenamiento, el número de pasos, la composición de las imágenes ni si hubo ajuste con RLHF/DPO (no aplica a este tipo de modelo). La información técnica disponible se limita a las configuraciones de muestreo registradas en las muestras públicas: para Krea 2, checkpoint `darkbeast5C_K2T_bf16`, LoRA a fuerza 1, 8 pasos, CFG 1, sampler Euler con schedule simple; para MOSS Image, checkpoint `pornmasterMoss_v1`, LoRA a fuerza 0,6, 50 pasos, CFG 3, sampler Euler con schedule `sgm_uniform`. Ambas muestras llevan además otros LoRA superpuestos, según indica la propia model card.

## Capacidades

- Generación de texto a imagen especializada en el interior de un supermercado de conveniencia nocturno.
- Dos encuadres controlables por prompt: vista CCTV en ángulo alto con overlays de cámara y hora en el borde superior, y vista a nivel de ojos hacia la entrada de cristal oscuro.
- Colocación controlada de elementos por prompt: estanterías centrales, caja y registradora, vitrina de comida caliente, neveras de puerta de cristal en la pared trasera, congelador blanco en esquina y suelo de baldosas reflectantes.
- Control del número de personas y de su ubicación (caja, pasillos, neveras, congelador) mediante frases en lenguaje natural.
- Inclusión de texto literal en los overlays de CCTV mediante comillas, por ejemplo "CAM 01 STORE" con una hora.
- Prompt cue común: `conveniencestoreconcept`.
- Pensado para uso en ComfyUI u otros entornos que carguen LoRA en safetensors.
- Soporte declarado para prompts en chino e inglés.

## Casos de uso

- Diseño conceptual de escenarios para videojuego o serie animada: generar variantes de un mismo supermercado con la distribución de mobiliario y personas consistente, usando el cue `conveniencestoreconcept` y describiendo la disposición de estanterías, caja y neveras en el prompt.
- Storyboarding de escenas de suspense o thriller nocturno: la vista CCTV con overlays de hora permite producir planos de "grabación de seguridad" con composición reproducible (ángulo alto, esquina, texto de cámara en el borde).
- Ilustración editorial o corpus sintético para investigación en visión artificial: generar escenas de comercios nocturnos con cámaras y rótulos legibles para entrenar detectores de texto en imagen o sistemas de OCR en contextos de vigilancia.
- Prototipado de composición para proyectos de arte digital: comparar rápidamente dos encuadres (seguridad frente a plano a pie de calle) antes de pasar a un render final con otros LoRA y checkpoints.
- Creación de fondos y assets para contenido audiovisual: producir planos de local nocturno con alto número de elementos reconocibles (estanterías, neveras, congelador) sin salir del entorno local con ComfyUI.
- Generación de variaciones controladas para estudio de prompts: cambiar el número y ubicación de personas (en caja, en pasillo, junto a las neveras) manteniendo el mismo escenario y comparar resultados con los parámetros documentados (0,6 de fuerza en MOSS Image, 50 pasos, CFG 3).
- Reproducción de muestras publicadas en Civitai como referencia: usar los archivos safetensors y los SHA-256 para validar que la salida propia coincide con las muestras del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no proporciona métricas objetivas (FID, CLIP score u otras), únicamente muestras visuales en Civitai y en su portfolio.

## Requisitos de hardware

- El LoRA no incluye checkpoints base: la VRAM depende del modelo de difusión sobre el que se aplique (Krea 2 o MOSS Image), no solo del adaptador.
- Los archivos safetensors son de 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), por lo que la memoria adicional del LoRA es pequeña frente al checkpoint.
- No hay datos publicados de VRAM mínima ni recomendada para inferencia con estos checkpoints. No se dispone de información sobre si cabe en GPUs de consumo.
- Opciones de despliegue: ComfyUI es el entorno al que apunta el proyecto (etiqueta `comfyui`); cualquier plataforma compatible con LoRA en safetensors debería poder cargarlo, aunque no se documentan otras.
- Latencia y throughput: no disponibles. Los únicos parámetros de muestreo documentados son 8 pasos con CFG 1 (Krea 2) y 50 pasos con CFG 3 (MOSS Image), ambos con sampler Euler.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Idiomas | Licencia | Repositorio |
|---|---|---|---|---|---|
| Naidan-Convenience-Store | LoRA sobre difusión | Supermercado nocturno, vista CCTV o a nivel de ojos | zh, en | `mitnc-1.0` | 0,4 GB |
| Naidan-Billiard-Hall | LoRA sobre difusión (mismo autor) | Sala de billar | no disponible | no disponible | no disponible |
| Naidan-Internet-Cafe | LoRA sobre difusión (mismo autor) | Cibercafé | no disponible | no disponible | no disponible |
| Naidan-KTV-Room | LoRA sobre difusión (mismo autor) | Sala privada de karaoke | no disponible | no disponible | no disponible |
| Naidan-Foot-Spa | LoRA sobre difusión (mismo autor) | Centro de masaje de pies | no disponible | no disponible | no disponible |

No se dispone de comparativa con LoRA de escenas similares de otros autores en la información disponible.

## Limitaciones y advertencias

- El modelo es un LoRA específico de una única escena: no generaliza a otros interiores ni a otros encuadres fuera de los descritos, y requiere cargarse sobre un checkpoint compatible (Krea 2 o MOSS Image).
- Exige un checkpoint base identificado en la model card (`darkbeast5C_K2T_bf16` para Krea 2, `pornmasterMoss_v1` para MOSS Image); usar otro checkpoint puede producir resultados dispares y no existe garantía de compatibilidad.
- Las muestras públicas utilizan otros LoRA superpuestos además de este, por lo que replicar el aspecto exacto requiere consultar la configuración completa, no solo este archivo.
- En vista de ángulo alto (CCTV), las poses tumbadas tienden a ocultar las caras, según advierte el autor; conviene mantener a las personas de pie o sentadas.
- La licencia `mitnc-1.0` aparece como `license: other` en los metadatos; las condiciones exactas deben consultarse en el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El nombre del checkpoint base de MOSS Image (`pornmasterMoss_v1`) indica que el LoRA fue entrenado o probado sobre un checkpoint con contenido para adultos; el uso en producción con datos sensibles o en contextos regulados requiere evaluación previa.
- Riesgo de alucinación visual y de texto: en los overlays de CCTV la legibilidad del texto generado no está garantizada, aunque el prompt indique texto entre comillas.
- No hay información pública sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento.
- El repositorio tiene 19 descargas y 1 like, un volumen bajo que limita la validación comunitaria y la existencia de reportes de fallos.
- No se documentan pasos, muestras por iteración ni otros parámetros de entrenamiento, lo que impide auditar la procedencia de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store/blob/main/SHA256SUMS.txt
- Peso Krea 2 v3470136: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store/resolve/main/conveniencestoreconcept_krea2--v3470136.safetensors
- Peso MOSS Image v3432626: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store/resolve/main/conveniencestoreconcept--v3432626.safetensors
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Serie de locales y vida nocturna: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-city
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3022889
- Versión Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3470136
- Versión MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3432626
- Modelo en Civitai (Krea 2): https://civitai.com/models/3022889?modelVersionId=3470136
- Modelo en Civitai (MOSS Image): https://civitai.com/models/3022889?modelVersionId=3432626
- Muestra 01 (Krea 2): https://civitai.com/images/148971751
- Muestra 02 (MOSS Image): https://civitai.com/images/146974874
- Muestra 03 (Krea 2): https://civitai.com/images/148971750
- Muestra 04 (MOSS Image): https://civitai.com/images/146974869
- Muestra 05 (MOSS Image): https://civitai.com/images/146974872
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall, https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe, https://huggingface.co/Rupert-Griffin12/Naidan-KTV-Room, https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa
