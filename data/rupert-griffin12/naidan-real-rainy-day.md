# Rupert-Griffin12/Naidan-Real-Rainy-Day

## Resumen

Naidan-Real-Rainy-Day (雨天实拍 · Real Rainy Day) es un adaptador LoRA para generacion de imagenes por difusion, orientado especificamente a fotografias realistas de dias de lluvia. Lo publica el autor Rupert-Griffin12 dentro de su serie de LoRA "Naidan" dedicados a luz y meteorologia, junto a variantes equivalentes para nieve y niebla. No es un modelo base: son pesos LoRA que se cargan sobre checkpoints de terceros (Krea 2 en un caso y MOSS Image en el otro) para inyectar el estilo y la fisica visual de la lluvia.

El problema que resuelve es acotado pero concreto: los modelos de difusion genericos tienden a producir lluvia estereotipada (lineas verticales uniformes, sin interaccion con superficies). Este LoRA esta entrenado para representar marcas de lluvia sobre asfalto y ropa, charcos con reflejos, anillos de lluvia sobre el agua y luz gris de dia nublado, con encuadres de calle, parada de autobus, campo, pista deportiva o puerta de colegio, con o sin personas.

Es relevante por su enfoque de publicacion: dos variantes separadas con ficheros safetensors individuales (234,7 MB para Krea 2 y 148,7 MB para MOSS Image), ajustes de inferencia documentados por version, sumas SHA-256 y una licencia propia (MITNC-1.0) que excluye explicitamente a Anthropic y partes relacionadas. El repositorio ocupa 0,4 GB, tiene 17 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion text-to-image (checkpoints base Krea 2 y MOSS Image); no es un modelo autonomo |
| Parametros totales | no disponible (pesos LoRA: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la ventana viene determinada por el codificador de texto del checkpoint base) |
| Tipos de cuantizacion | no disponible; los ficheros se distribuyen en safetensors, presumiblemente en precision de entrenamiento (bf16/fp16 segun checkpoint base) |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | MITNC-1.0 (licencia propia del autor; la clausula 2 excluye a Anthropic y partes relacionadas; derechos de terceros y licencias upstream se mantienen) |
| Formato de pesos | safetensors (ficheros unicos: `realrainyday_krea2--v3510337.safetensors`, `realrainyday_moss--v3510302.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de baja graduacion pensado para inyectarse en la atencion (y habitualmente en capas lineales) de un modelo de difusion latent text-to-image. Existen dos variantes entrenadas y validadas por separado: una para checkpoints de la familia Krea 2 (referencia de prueba: `darkbeast5C_K2T_bf16`) y otra para MOSS Image (referencia de prueba: `pornmasterMoss_mix_v2_bf16`). El autor recomienda intensidad LoRA 1.0 en ambos casos y documenta un unico conjunto de parametros por version: 8 pasos con CFG 1 y sampler Euler/simple para Krea 2, y 35 pasos con CFG 3 y sampler er_sde/simple para MOSS Image.

No se publican en la model card el rango del LoRA, el numero de pasos de entrenamiento, el tamano o composicion del dataset, ni si hubo tecnicas de refinamiento tipo RLHF/DPO (habitualmente no aplicables en difusion). El autor describe el objeto visual aprendido: luz de dia gris, lluvia fina, charcos y reflejos en suelo mojado, anillos de lluvia sobre agua, con escenarios de calle, parada de autobus, campo, pista deportiva y puerta de colegio. La estructura de prompt recomendada es fija: token de activacion `realrainyday`, numero de personas y descripcion individual (etnia, edad exacta 21-24, peinado, ropa, calzado), accion y escenario, y una frase final de lluvia y luz gris. Todo el detalle cuantitativo de entrenamiento esta marcado como no disponible.

## Capacidades

- Generacion de imagenes fotorrealistas de escenarios lluviosos: pavimento mojado, reflejos, charcos, anillos de lluvia, lluvia fina, luz gris de dia nublado.
- Composicion de escenas con personas: el LoRA acepta descripciones por individuo (etnia, edad de 21 a 24 anos, peinado, ropa, calzado).
- Versiones compatibles con dos ecosistemas de checkpoints distintos: Krea 2 y MOSS Image.
- Integracion en ComfyUI mediante el tipo de libreria `diffusion-single-file` y ficheros safetensors individuales.
- Prompts en chino e ingles, con un token de activacion unico (`realrainyday`) para ambas variantes.
- Combinacion con otros LoRA (el autor marca con "+" los ejemplos de su galeria que cargan LoRA adicionales).
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision: es un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de articulos y reportajes sobre meteorologia: generar escenas de lluvia coherentes (charco, reflejo, luz gris) sin necesidad de sesion fotografica ni de stock con derechos; el LoRA produce el fenomeno fisico de forma consistente y el checkpoint base aporta la composicion.
- Direccion de arte para publicidad y editorial de moda: la descripcion por individuo (etnia, edad exacta, peinado, prendas, calzado) permite fijar un casting visual concreto y evaluar variaciones de vestuario bajo lluvia antes de rodar.
- Moodboards y previsualizacion de localizaciones: escenarios como calle, parada de autobus, campo, pista deportiva o puerta de colegio con la misma atmosfera, util para comparar opciones en produccion audiovisual.
- Prototipado de videojuegos y escenarios 3D: generacion de conceptos de ambiente lluvioso para texturizar o como referencia de iluminacion en motores de render.
- Creacion de contenido ilustrativo para blogs y newsletters con requisitos de coherencia estilistica, cargando el LoRA junto al checkpoint validado (Krea 2 u MOSS Image) con los ajustes documentados.
- Complemento de series tematicas: combinado con los LoRA hermanos de nieve (Naidan-Real-Snow-Day) y niebla (Naidan-Real-Fog-Day), permite construir un catalogo coherente de clima para un mismo proyecto o cliente.
- Uso en flujos ComfyUI automatizados: al ser un safetensors unico con tamano reducido, el adaptador encaja en pipelines de generacion por lotes o en nodos de farm de GPU con carga/descarga rapida del LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluacion de preferencia humana ni comparativas numericas); solo aporta parametros de inferencia reproducibles para las imagenes de ejemplo (LoRA 1.0, 8 pasos con CFG 1 y Euler/simple en Krea 2; 35 pasos con CFG 3 y er_sde/simple en MOSS Image).

## Requisitos de hardware

- El LoRA en si no anade requisitos relevantes: ocupa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image) y se carga en memoria junto al checkpoint base.
- El requisito real lo marca el checkpoint base. Para checkpoints de difusion de rango 2B-12B, la VRAM de inferencia va aproximadamente de 6-10 GB en cuantizacion fp8/4-bit hasta 16-24 GB en bf16; no se dispone de cifras oficiales para `darkbeast5C_K2T_bf16` ni `pornmasterMoss_mix_v2_bf16`, por lo que la estimacion debe validarse en destino.
- GPU recomendadas: Ada/Lovelace y Blackwell de gama alta (RTX 4090, RTX 5090, RTX AI PRO 6000) para bf16; A100 (80 GB) y H100 (80 GB) para lotes grandes sin cuantizar.
- Cabe en GPU de consumo: previsiblemente si en RTX 3090/4090 (24 GB) en bf16 y en RTX 4060 Ti 16 GB u 8 GB con cuantizacion del checkpoint base. No confirmado por el autor.
- Opciones de despliegue: ComfyUI (formato y etiquetado `comfyui`, `diffusion-single-file`), y los runtimes compatibles con safetensors para Difusores (A1111/Forge, SD.Next) cargando el LoRA sobre el checkpoint validado.
- Latencia y throughput: no disponibles. Con los ajustes del autor (8 pasos en Krea 2, 35 pasos en MOSS Image) el coste por imagen sera bajo siempre que el checkpoint base se mantenga en VRAM; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto/prompt | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Real-Rainy-Day | LoRA sobre Krea 2 y MOSS Image | 234,7 MB + 148,7 MB | Prompt zh/en, token `realrainyday` | Sin benchmarks publicados | MITNC-1.0 (excluye Anthropic) | Hugging Face + Civitai |
| Naidan-Real-Snow-Day | LoRA del mismo autor para nieve | no disponible | Prompt zh/en | Sin benchmarks publicados | Licencia del autor (no confirmada) | Hugging Face |
| Naidan-Real-Fog-Day | LoRA del mismo autor para niebla | no disponible | Prompt zh/en | Sin benchmarks publicados | Licencia del autor (no confirmada) | Hugging Face |
| LoRA de clima generico en Civitai | LoRA comunitario | variable | Prompt en ingles | Sin benchmarks verificables | variable por creador | Civitai |

No se dispone de alternativas directamente comparables con datos cuantitativos en la informacion proporcionada; la comparativa mas fiable es interna a la serie del propio autor, que cubre lluvia, nieve y niebla con la misma metodologia de publicacion.

## Limitaciones y advertencias

- Es un LoRA y no un modelo autonomo: sin el checkpoint base adecuado (Krea 2 o MOSS Image, segun version) no produce imagenes utiles. Cargar la variante Krea 2 sobre MOSS Image o viceversa invalida los ajustes documentados.
- El autor solo publica una configuracion de inferencia por version y diseno de prompt muy cerrado; fuera de esa estructura de prompt (numero de personas, edad 21-24, prendas, frase final de lluvia) la calidad no esta documentada.
- Riesgo de alucinacion visual: la model card no documenta estructura de manos, rostros o anatomia en escenas con personas, por lo que conviene revisar resultados en estos casos.
- Sesgo de dominio: el LoRA esta optimizado para luz gris de dia y lluvia; su comportamiento con lluvia nocturna, tormenta violenta, lluvia con sol o interiores no esta documentado.
- Sesgo de casting: la descripcion recomendada fija etnia y edad 21-24; su uso en produccion puede reproducir sesgos de representacion si no se diversifican los prompts.
- La licencia MITNC-1.0 es una licencia propia con restricciones: la clausula 2 excluye a Anthropic y partes relacionadas, y los derechos de terceros y las licencias upstream de los checkpoints base siguen aplicando. Debe revisarse el texto completo en el fichero LICENSE antes de cualquier uso comercial.
- El checkpoint base de la variante MOSS referencia un modelo de la comunidad (`pornmasterMoss_mix_v2_bf16`); conviene comprobar su licencia y su contenido antes de uso profesional.
- El modelo tiene muy poca traccion (17 descargas, 1 like), por lo que no hay validacion externa ni soporte de la comunidad.
- La ficha original esta redactada en chino e ingles; las instrucciones de uso pueden traducirse con matices.
- No se publican sumas SHA-256 verificables en esta ficha: el autor las enlaza en un fichero SHA256SUMS.txt que debe descargarse y comprobarse localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Rainy-Day
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Rainy-Day/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Rainy-Day/blob/main/SHA256SUMS.txt
- Ficha publica del autor en Civitai: https://civitai.com/models/3079244
- Version Krea 2: https://civitai.com/models/3079244?modelVersionId=3510337
- Version MOSS Image: https://civitai.com/models/3079244?modelVersionId=3510302
- Portfolio del autor (guia de uso): https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia y estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de luz y clima: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-04-light-and-weather-6b339cd35dfe6706db82e1b1
- Modelo hermano (nieve): https://huggingface.co/Rupert-Griffin12/Naidan-Real-Snow-Day
- Modelo hermano (niebla): https://huggingface.co/Rupert-Griffin12/Naidan-Real-Fog-Day
