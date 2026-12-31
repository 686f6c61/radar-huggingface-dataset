# Rupert-Griffin12/Naidan-Brand-Scar-Raised-Skin-Marks

## Resumen

Naidan-Brand-Scar-Raised-Skin-Marks es un LoRA de difusión para generación de imagen (text-to-image) especializado en reproducir marcas de quemadura o brand scars con relieve sobre piel realista: anillos, triángulos, estrellas y barras paralelas, con tonos rojizos o rosados y bordes con textura granular. Lo publica el usuario Rupert-Griffin12 dentro de su serie de detalles y materiales "Naidan", orientada a fotografía de piel, anatomía y gestos en estilo fotorrealista.

El archivo principal es un único fichero safetensors de 148,7 MB (el repo ocupa 0,1 GB), pensado para cargarse como LoRA sobre el modelo base MOSS Image (checkpoint de referencia en los ejemplos: `pornmasterMoss_mix_v2_bf16`) mediante ComfyUI u otros runners compatibles con LoRA de difusión. Se activa con el token `brandscarconcept` y se recomienda una intensidad de 0,8 a 1,0.

Su relevancia es acotada pero clara: cubre un caso de uso muy específico (detalle de piel con cicatrices/marcas con relieve) que los modelos base rara vez resuelven con fidelidad de material y control fino de forma, color y posición, y lo hace con un adaptador ligero que no requiere reentrenar el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image; no disponible el backbone exacto del modelo base |
| Parámetros totales | No disponible (adaptador LoRA; fichero de 148,7 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no disponible la resolución nativa del base) |
| Tipos de cuantización | No disponible (se distribuye en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | Chino (zh) e inglés (en) en los prompts |
| Licencia | MITNC-1.0 (cláusula 2 excluye a Anthropic y partes relacionadas); derechos de terceros y licencias upstream sin cambios |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de un LoRA de difusión, es decir, un conjunto de matrices de bajo rango inyectadas en las capas de atención/proyección de un modelo base de difusión. El autor no detalla el rango del LoRA, las capas objetivo, el dataset de entrenamiento, el número de pasos ni la composición de imágenes usadas; tampoco se indica si hubo ajuste de hiperparámetros o regularización. Todo ello queda como "no disponible".

La información pública se limita a las instrucciones de uso: el token de activación es `brandscarconcept`, se recomienda una intensidad entre 0,8 y 1,0, y los ejemplos registrados usan 35 pasos, CFG 3 y muestreador `er_sde` con scheduler `simple` sobre `pornmasterMoss_mix_v2_bf16`. El autor indica que el adaptador funciona mejor sobre la base MOSS y describe su efecto como una marca geométrica en relieve sobre piel con luz natural cercana.

## Capacidades

- Generación de imágenes fotorrealistas de piel con marcas de quemadura/relieve (brand scars) en formas geométricas: anillos, triángulos, estrellas y barras paralelas.
- Control separado de posición, forma, color y grado de relieve de la marca mediante prompt en inglés o chino.
- Integración como LoRA en pipelines de difusión (ComfyUI y compatibles).
- Aplicable a distintas zonas del cuerpo (brazos, escápulas, pantorrillas, pecho y, en figuras adultas, cadera, cara interna del muslo y zona lumbar).
- Prompt bilingüe (zh/en).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio ni generación de texto; es un adaptador puramente de imagen.

## Casos de uso

- **Ilustración editorial y narrativa**: generar primeros planos de piel con marcas de marca/relieve para portadas o escenas de ficción, usando `brandscarconcept` seguido de la forma, color y localización del personaje.
- **Diseño de personajes para producción audiovisual o videojuegos**: mantener consistencia de una cicatriz concreta (por ejemplo, una estrella rojiza en el omóplato) entre distintos planos aplicando el mismo prompt y semilla.
- **Ambientación histórica o de fantasía**: representar marcas de hierro candente o rituales sobre piel en escenas de época, combinando el LoRA con otros adaptadores del mismo autor para piel y anatomía.
- **Fotografía de producto dermatológico o cosmético (contexto ficticio/artístico)**: prototipar imágenes de antes/después o de textura cutánea con relieve para moodboards, siempre que se respete la licencia y el contenido permitido.
- **Prototipado rápido en ComfyUI**: iterar prompts con 35 pasos, CFG 3 y `er_sde`/`simple` para evaluar variantes de color (rojizo-marrón frente a rosado) y relieve.
- **Generación de material para cómics o novelas gráficas**: producir viñetas con cicatrices geométricas coherentes usando el LoRA a intensidad 0,8–1,0 sobre la base MOSS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible para el LoRA en sí; la demanda depende del modelo base de difusión MOSS Image, cuyo tamaño y requisitos no se especifican en la información proporcionada.
- **GPU recomendadas**: no disponibles; el autor no indica GPU concretas. En la práctica dependerá de la base MOSS (no disponible).
- **Consumer GPU**: no se confirma compatibilidad con GPU de consumo; depende del checkpoint base y de la cuantización usada (no disponible).
- **Despliegue**: ComfyUI (formato diffusion-single-file y tag `comfyui`); el resto de runners compatibles con LoRA de difusión no se detalla.
- **Latencia y throughput**: no disponibles; los ejemplos usan 35 pasos, CFG 3, sampler `er_sde`, scheduler `simple`, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables publicados en la información proporcionada. Como referencia cualitativa dentro del mismo autor y serie:

| Modelo | Tipo | Tema | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Brand-Scar-Raised-Skin-Marks | LoRA (MOSS Image) | Marcas de relieve en piel | MITNC-1.0 | Hugging Face, 148,7 MB |
| Naidan-Veins-Visible-Arm-Veins | LoRA (serie Naidan) | Venas visibles en brazos | No disponible | Hugging Face |
| Naidan-MaleSkinMark-Tatoo-and-Scar | LoRA (serie Naidan) | Tatuajes y cicatrices en piel | No disponible | Hugging Face |
| Naidan-Male-Smoke | LoRA (serie Naidan) | Acción de fumar | No disponible | Hugging Face |

No hay benchmarks ni comparaciones cuantitativas disponibles para estos adaptadores.

## Limitaciones y advertencias

- **Contenido sensible**: el material de ejemplo y el modelo base referenciado (`pornmasterMoss_mix_v2_bf16`) apuntan a contenido para adultos; no debe usarse para generar material con personas reales ni contenido ilegal.
- **Licencia**: MITNC-1.0 es una licencia personalizada que excluye expresamente a Anthropic y partes relacionadas en su cláusula 2; antes de uso comercial, revisar el texto completo en el repositorio. Derechos de terceros y términos upstream del modelo base siguen aplicando.
- **Dependencia del base**: el autor indica que funciona mejor sobre MOSS; el comportamiento sobre otras bases no está documentado.
- **Especificidad**: es un LoRA de detalle muy acotado; no controla anatomía global ni composición, y debe combinarse con prompts y otros adaptadores.
- **Riesgo de artefactos y alucinación visual**: no se documentan tasas de fallo, sesgos ni estabilidad; en modelos de difusión es esperable variabilidad en forma y color de la marca.
- **Idiomas**: solo zh y en; prompts en otros idiomas pueden degradar el resultado.
- **Madurez**: repositorio con 13 descargas y 1 like, actualizado en 2026-12-31; poca evidencia comunitaria de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Brand-Scar-Raised-Skin-Marks
- Fichero de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Brand-Scar-Raised-Skin-Marks/resolve/main/brandscarconcept_moss--v3486689.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Brand-Scar-Raised-Skin-Marks/blob/main/LICENSE
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Brand-Scar-Raised-Skin-Marks/blob/main/SHA256SUMS.txt
- Guía: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Página de versión: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486689
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063062
- Serie "Details & Materials": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details
- Serie "Arms, skin & gestures": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details/details-skin
- Civitai (modelo): https://civitai.com/models/3063062
- Civitai (versión): https://civitai.com/models/3063062?modelVersionId=3486689
- Ejemplos en Civitai: https://civitai.com/images/150035443 · https://civitai.com/images/150035448 · https://civitai.com/images/150035445
- Colección HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-08-details-and-materials-6b339d782d45f98187fefbab
- Relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Veins-Visible-Arm-Veins · https://huggingface.co/Rupert-Griffin12/Naidan-MaleSkinMark-Tatoo-and-Scar · https://huggingface.co/Rupert-Griffin12/Naidan-Male-Smoke
