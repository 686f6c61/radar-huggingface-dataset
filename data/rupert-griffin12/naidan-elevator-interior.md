# Rupert-Griffin12/Naidan-Elevator-Interior

## Resumen

Naidan-Elevator-Interior es un LoRA de difusión para generación de imágenes centrado en un escenario muy concreto: el interior de una cabina de ascensor de pasajeros. Lo desarrolla Rupert-Griffin12 dentro de su serie Naidan de escenas y espacios, y se distribuye como ficheros únicos en formato safetensors para su uso en ComfyUI. El modelo resuelve un problema de consistencia visual: reproducir de forma fiable los elementos característicos de un ascensor real —paneles de acero inoxidable cepillado con reflejos difuminados, pasamanos horizontal, columna de botones redondos iluminados, pantalla de planta y luces cuadradas de techo— y encajar a los pasajeros con encuadres que van desde el gran angular en esquina (estilo vigilancia) hasta la altura de los ojos.

Se publica en dos variantes compatibles con checkpoints distintos: Krea 2 (234,7 MB) y MOSS Image (148,7 MB), ambas con la misma palabra de activación `elevatorinteriorconcept`. El repositorio ocupa 0,4 GB en total y la model card documenta ajustes reales de muestreo por versión (por ejemplo, 8 pasos y CFG 1 con sampler Euler para Krea 2; 25 pasos y LoRA 0,6 con res_multistep para MOSS Image). Es relevante ahora porque demuestra un patrón de publicación muy granular: escenas reutilizables, prompts en dos idiomas (chino e inglés) y parámetros de referencia verificables, algo poco habitual en LoRAs de escenario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de difusión sobre modelo base (familia Krea 2 y MOSS Image); no se detalla la arquitectura interna del modelo base |
| Parámetros totales | No disponible (el LoRA pesa 234,7 MB en la versión Krea 2 y 148,7 MB en la versión MOSS Image) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (generación de imagen text-to-image) |
| Tipos de cuantización | No disponible; el repositorio solo distribuye safetensors en precisión de entrenamiento |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MITNC-1.0 (nombre de licencia declarado: mitnc-1.0; la etiqueta de Hugging Face figura como "other") |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de difusión en fichero único, pensado para cargarse sobre checkpoints Krea 2 o MOSS Image en ComfyUI. La model card no proporciona detalles del proceso de entrenamiento: no indica número de imágenes, pasos de entrenamiento, resolución de entrenamiento, ajuste de rango ni composición del dataset. Tampoco menciona técnicas de optimización como decodificación especulativa o atención lineal, que no aplican a este tipo de adaptador.

La innovación práctica está en la ingeniería de prompt y en la parametrización. El modelo está entrenado para responder a una palabra de activación específica (`elevatorinteriorconcept`) seguida de sujetos, acciones y encuadre, y cubre dos gramáticas visuales: la de fotografía convencional y la de supervisión por CCTV, con overlays de texto en las esquinas superior izquierda y derecha que se pueden especificar explícitamente en el prompt. La model card documenta además scripts de inicialización y parámetros de muestreo por checkpoint base, lo que reduce la ambigüedad al integrar el LoRA en flujos ya existentes.

## Capacidades

- Generación de imagen text-to-image de interiores de cabina de ascensor de pasajeros.
- Control de materiales: acero inoxidable cepillado, reflejos difuminados, suelo oscuro con patrón.
- Control de elementos de mobiliario y señalética: pasamanos horizontal, columna de botones redondos iluminados, pantalla de planta, luces cuadradas en el techo.
- Composición de pasajeros: posiciones, posturas y acciones dentro de la cabina.
- Encuadres múltiples: gran angular desde la esquina superior (estética de videovigilancia) y plano a la altura de los ojos.
- Superposición de texto tipo CCTV en las esquinas superior izquierda y derecha, indicando el texto exacto en el prompt.
- Prompts bilingües en chino e inglés.
- Compatibilidad con ComfyUI mediante ficheros single-file safetensors.
- Integración con otros LoRA: los ejemplos de la versión Krea 2 indican la presencia de LoRA adicionales cargados simultáneamente, con intensidad 1 para este fichero.
- No es un modelo de conversación: no soporta tool calling, function calling, agentes ni modo de razonamiento. No hay etiquetas think en la model card.

## Casos de uso

- Diseño de escenarios para producción audiovisual: el LoRA genera planos consistentes de cabina de ascensor con materiales, iluminación y mobiliario correctos, lo que permite crear storyboards y previsualizaciones antes de construir el set real.
- Concept art de videojuegos: un nivel ambientado en un edificio se puede poblar con variantes de ascensor coherentes entre sí usando la misma palabra de activación y cambiando solo el encuadre y los pasajeros.
- Ilustración de narrativa policial o de misterio: el encuadre gran angular en esquina con overlays de CCTV se ajusta a escenas de vigilancia; basta especificar el texto exacto de las esquinas superiores.
- Simulación visual para seguridad y formación: generar imágenes de referencia de cabinas con distinto número de pasajeros y posiciones para manuales de evacuación o protocolos de espacio cerrado.
- Maquetación de escenas para arquitectura e interiorismo: comparar acabados (acero cepillado, suelo oscuro con patrón, luces de techo) antes de decidir especificaciones de material.
- Control de calidad de prompts en pipelines de ComfyUI: el LoRA cuenta con parámetros de muestreo documentados por checkpoint base (Euler a 8 pasos y CFG 1; res_multistep a 25 pasos), lo que permite integrarlo como nodo de escena fijo en un grafo de generación por lotes.
- Banco de pruebas de evaluación de LoRAs de escenario: por su granularidad y su documentación de ajustes reales, sirve para comparar el efecto de la intensidad del LoRA (0,6 frente a 1) sobre la fidelidad del escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta ajustes de muestreo y ejemplos visuales, no métricas cuantitativas (FID, CLIP score, preferencia humana ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA por sí solo ocupa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image), pero la VRAM real la determina el checkpoint base cargado. No disponible el desglose por resolución.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño del LoRA no es un cuello de botella, pero depende del modelo base.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file, etiqueta comfyui en el repositorio). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusión.
- Latencia y throughput: no disponibles; los ajustes documentados (8 pasos en Krea 2, 25 pasos en MOSS Image) indican el orden de magnitud del coste por imagen, pero no hay cifras de tiempos.
- Almacenamiento: el repositorio completo ocupa 0,4 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Escenario | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Elevator-Interior | LoRA de difusión | Cabina de ascensor | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Sleeper-Train | LoRA de difusión | Compartimento de tren cama | No disponible en esta ficha | Hugging Face |
| Naidan-Gas-Station-Photo-or-CCTV-Angle | LoRA de difusión | Gasolinera, ángulo foto o CCTV | No disponible en esta ficha | Hugging Face |
| Naidan-Underground-Parking | LoRA de difusión | Aparcamiento subterráneo | No disponible en esta ficha | Hugging Face |

Los tres modelos comparables pertenecen a la misma serie y comparten autor y metodología; no se dispone de sus datos técnicos en la información proporcionada, por lo que la comparación cuantitativa no es posible. No se identifican alternativas de otros autores para este escenario concreto.

## Limitaciones y advertencias

- El alcance es muy estrecho: es un LoRA de un único escenario (cabina de ascensor) y no está pensado para otros interiores, exteriores o composiciones generales.
- La fidelidad depende del checkpoint base; la model card solo valida los ajustes publicados para Krea 2 y MOSS Image, y no garantiza el comportamiento con otros modelos.
- Sesgos conocidos: no hay información disponible sobre sesgos demográficos o representación de los pasajeros generados.
- Riesgo de alucinación: no aplica en el sentido de texto; en imagen se traduce en artefactos típicos de difusión (botones deformes, reflejos incoherentes, texto ilegible en la pantalla de planta y en los overlays de CCTV), aunque no hay métricas publicadas.
- Los overlays de CCTV requieren indicar el texto exacto en el prompt; con texto no especificado, la legibilidad no está garantizada.
- Restricciones de licencia: MITNC-1.0 se aplica al material original del autor, con una exclusión explícita de Anthropic y las partes relacionadas definidas en la sección 2 de la licencia. Los derechos de terceros y las condiciones de licencia de los modelos base (Krea 2, MOSS Image) siguen vigentes y deben respetarse. En la ficha de Hugging Face la licencia aparece como "other".
- Para uso comercial es imprescindible revisar la licencia MITNC-1.0 y las licencias de los checkpoints base, no solo la del LoRA.
- El número de descargas es muy bajo (18) y no hay validación de la comunidad ni evaluaciones independientes.
- Los ficheros se distribuyen únicamente como safetensors; no hay versiones GGUF ni cuantizadas para otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Elevator-Interior
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-Elevator-Interior/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Elevator-Interior/blob/main/SHA256SUMS.txt
- Página original en Civitai: https://civitai.com/models/3036296
- Portfolio de Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Serie tránsito y pasajes: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-transit
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3036296
- Versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3480597
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3450207
- Colección Naidan 05 Scenes: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Relacionado — Sleeper Train: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train
- Relacionado — Gas Station Photo or CCTV Angle: https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle
- Relacionado — Underground Parking: https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking
