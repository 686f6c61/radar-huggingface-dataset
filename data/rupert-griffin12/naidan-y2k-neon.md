# Rupert-Griffin12/Naidan-Y2K-Neon

## Resumen

Naidan-Y2K-Neon (en chino, 千禧霓虹 · Y2K Neon) es un LoRA de estilo visual para generación de imágenes mediante difusión, publicado por Rupert-Griffin12 bajo la serie "Naidan" de la misma autora. El adaptador aplica una paleta neón de estética del año 2000: cielos morados y rosas, ciudades luminosas con reflejos en el agua, lunas enormes y materiales metálicos brillantes. Se distribuye en dos variantes, una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), empaquetadas como archivos `safetensors` individuales compatibles con ComfyUI.

El modelo resuelve un problema acotado y frecuente en pipelines de generación: fijar un look coherente sin reentrenar un checkpoint completo. Al ser un LoRA, se carga sobre checkpoints base de terceros (los ejemplos de la model card usan `darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2`) con una sola palabra de activación, `y2kneon`, y unos pocos pasos de muestreo. Es relevante para ilustradores y estudios pequeños que necesitan consistencia estilística en series largas sin coste de fine-tuning.

El repositorio ocupa 0,4 GB en total, acumula 23 descargas y 1 "like" en el momento de la consulta, y se publicó el 29 de diciembre de 2026 con actualización el 31 de diciembre de 2026. La licencia es MITNC-1.0, una variante de MIT con una cláusula que excluye a Anthropic y a las partes relacionadas que la propia licencia define.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusión text-to-image (Krea 2 y MOSS Image); red base no disponible |
| Parámetros totales | No disponible (adaptador LoRA; tamaño de archivo 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parámetros activos | No es MoE |
| Longitud de contexto | No aplica (modelo de imagen); resolución de salida no disponible |
| Tipos de cuantización | No disponible (pesos `safetensors`; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MITNC-1.0 (derivada de MIT; la sección 2 excluye a Anthropic y partes relacionadas) |
| Formato de pesos | `safetensors` (archivos individuales, librería `diffusion-single-file`) |
| Palabra de activación | `y2kneon` |
| Tamaño del repositorio | 0,4 GB |
| Pipeline declarado | `text-to-image` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo fundacional. El LoRA se aplica sobre la red de atención del modelo de difusión base: Krea 2 en una variante y MOSS Image en la otra, según los archivos publicados (`y2kneon_krea2--v3471745.safetensors` y `y2kneon_moss--v3467759.safetensors`). La model card no describe la arquitectura interna del backbone (por ejemplo, tipo de UNet o DiT, número de bloques o dimensión de los embeddings), ni el rango o el alpha del adaptador.

Tampoco se documentan el dataset de entrenamiento, el número de imágenes, el número de pasos de entrenamiento, la tasa de aprendizaje ni el uso de técnicas como DreamBooth o fine-tuning con captions. Los únicos parámetros de inferencia registrados son los de los ejemplos publicados: para Krea 2, 8 pasos, CFG 1, sampler Euler con schedule simple y fuerza LoRA 1, cargado además con otros LoRA; para MOSS Image, 35 pasos, CFG 3, sampler `er_sde` con schedule simple y fuerza LoRA 1, también con otros LoRA. El autor recomienda prompts breves separados por comas, con la estructura sujeto, detalles, fondo, y advierte de que la luna gigante puede aparecer aunque no se solicite, por lo que conviene describir el fondo de forma explícita si no se desea.

## Capacidades

- Generación de imágenes a partir de texto con una estética neón de finales de los noventa y principios de los dos mil: cielos morados y rosas, rascacielos iluminados, reflejos sobre agua, luna grande y cielo estrellado.
- Aplicación de materiales y acabados concretos: chaquetas plateadas reflectantes, superficies metálicas y contornos luminosos, tal como recomienda la propia model card al pedirlos por separado.
- Cobertura temática amplia según las notas de publicación: arquitectura, interiores, paisajes, bodegones y figuras humanas.
- Compatibilidad con dos backbones distintos mediante archivos separados, lo que permite usar el mismo estilo en Krea 2 y en MOSS Image.
- Integración en ComfyUI como LoRA estándar; también puede cargarse en otras interfaces que acepten LoRA en formato `safetensors`.
- Activación mediante una única palabra clave, `y2kneon`, sin necesidad de prompts largos.
- Soporte de prompts en chino e inglés.
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades de audio o vídeo: es exclusivamente un adaptador de generación de imagen.

## Casos de uso

- Ilustración editorial con serie estilística coherente: aplicar `y2kneon` sobre un checkpoint base permite producir decenas de portadas o piezas de un mismo número con una paleta homogénea, algo útil para revistas o suplementos con estética retrofuturista.
- Diseño de portadas musicales y cartelería de eventos: la paleta neón, los reflejos y los cielos morados encajan con géneros como synthwave o electrónica, y los 8 pasos de muestreo de la variante Krea 2 permiten iterar muchas variantes por minuto.
- Concept art para videojuegos con ambientación de los años 2000: la variante LoRA sirve para explorar arquitectura, interiores y paisajes de forma rápida antes de pasar a modelado, manteniendo una dirección visual única en todo el documento de arte.
- Generación de fondos para redes sociales y web: prompts cortos con `y2kneon` y descripción del fondo producen escenas de ciudad o paisaje nocturno con reflejos en agua, reutilizables como banners.
- Ilustración de producto y bodegón: el adaptador se comporta bien en materiales metálicos y superficies brillantes, por lo que se puede usar para maquetas visuales de packaging con acabado metalizado.
- Prototipado de moodboards para publicidad: combinar este LoRA con otros adaptadores (los ejemplos publicados lo hacen) permite construir referencias visuales por bloques temáticos para presentar a clientes.
- Flujos de trabajo en ComfyUI con lotes automatizados: al ser un archivo `safetensors` individual con una palabra de activación, se puede encadenar en un grafo de ComfyUI que genere cientos de variantes con prompts tabulados y una fuerza de LoRA fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye ajustes de inferencia de ejemplo y enlaces a las imágenes generadas en Civitai, sin métricas cuantitativas (FID, CLIP score, preferencia humana u otras).

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Depende íntegramente del checkpoint base sobre el que se aplique; el LoRA añade un coste marginal de memoria (del orden de cientos de MB para los 149–235 MB de pesos por variante).
- GPU recomendadas: no especificadas por el autor. Para los backbones de difusión contemporáneos (Krea 2, MOSS Image), se requiere normalmente una GPU con al menos 8–12 GB de VRAM en cuantizaciones reducidas; no hay datos confirmados en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de los archivos sugiere que el LoRA en sí no es un limitante, pero el checkpoint base sí puede serlo.
- Opciones de despliegue: ComfyUI (etiqueta explícita `comfyui` en el repo), y cualquier interfaz que cargue LoRA en `safetensors` sobre Krea 2 o MOSS Image. No hay referencias a vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles. Los ejemplos con Krea 2 usan 8 pasos, lo que sugiere inferencias considerablemente más rápidas que la variante MOSS Image con 35 pasos, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Licencia | Palabra de activación | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Y2K-Neon | LoRA de estilo neón Y2K | Krea 2 y MOSS Image | MITNC-1.0 | `y2kneon` | Hugging Face y Civitai |
| Naidan-Dreamcore | LoRA de estética dreamcore | No disponible | No disponible | No disponible | Hugging Face y enlace de la misma colección |
| Naidan-Pulp-Fantasy-Cover-Male | LoRA de portadas de fantasía pulp | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Flat-Cinematic-Sci-Fi-Adventure-Game | LoRA de ciencia ficción plana | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los adaptadores del mismo autor citados en la model card, porque no se aportan datos de modelos equivalentes de terceros. No hay cifras de rendimiento ni de contexto para ninguno de ellos en la información disponible, por lo que la comparación solo pueden hacerse por estética, backbone declarado y licencia.

## Limitaciones y advertencias

- Sesgo artístico fuerte: el adaptador empuja sistemáticamente hacia lunas grandes, cielos estrellados y paletas moradas y rosas; la propia model card advierte de que la luna puede aparecer aunque no se pida, lo que exige describir el fondo con detalle para controlar el resultado.
- Riesgo de deriva cuando se mezcla con otros LoRA: los ejemplos publicados combinan `y2kneon` con adaptadores adicionales, y la fuerza registrada (1) es la del archivo, no la de la mezcla; no se documenta el impacto de combinar varios estilos.
- Especificidad de backbone: cada archivo único está entrenado para un backbone concreto (Krea 2 o MOSS Image); aplicarlo sobre plataformas distintas no está garantizado.
- Dependencia de checkpoints de terceros: los ejemplos usan checkpoints base externos (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2`) cuyas licencias y condiciones de uso no se detallan en el repositorio; el autor indica que los derechos de terceros y las condiciones upstream permanecen vigentes.
- Licencia MITNC-1.0: aunque deriva de MIT, la sección 2 excluye expresamente a Anthropic y a las partes relacionadas que la propia licencia define. Conviene revisar el texto completo antes de desplegar el modelo en una organización que tenga relación comercial con esas partes.
- Cobertura lingüística limitada a chino e inglés en los prompts; no hay evidencias de comportamiento correcto con castellano.
- Al tratarse de un LoRA de estilo y no de un modelo completo no hay datos de seguridad, filtrado de contenido ni moderación; el contenido generado depende del checkpoint base y del pipeline del usuario.
- Sin documentación de cuantización ni de despliegue en hardware de consumo, por lo que el rendimiento real y los requisitos de VRAM no se pueden verificar con la información publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Neon
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Neon/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Neon/blob/main/SHA256SUMS.txt
- Portfolio de la autora: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de arte: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art
- Serie de ilustración y dreamcore: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art/art-fantasy
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3049556
- Versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3471745
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3467759
- Página original en Civitai: https://civitai.com/models/3049556
- Imágenes de ejemplo en Civitai: https://civitai.com/images/149041784 · https://civitai.com/images/148847574 · https://civitai.com/images/148847575 · https://civitai.com/images/148847588
- Colección Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-09-art-and-miniatures-6b339d8a2d45f98187feffea
- Trabajo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Pulp-Fantasy-Cover-Male
- Trabajo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Flat-Cinematic-Sci-Fi-Adventure-Game
- Trabajo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Dreamcore
