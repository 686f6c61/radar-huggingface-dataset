# SketchyAI/tintin-flux3-klein-GGUF

## Resumen

Tintin Comic · FLUX 3 Klein · GGUF es una exportación cuantizada del transformer de difusión del proyecto Tintin Comic, un ajuste fino de tipo LoRA sobre FLUX 3 Image Klein Base orientado a la generación de ilustraciones con estética de cómic europeo (línea clara, contornos negros definidos, colores planos y rostros simplificados). Lo publica el usuario SketchyAI en Hugging Face y el adaptador ya está fusionado en los pesos a una intensidad de 0,85, de modo que no es necesario cargar la LoRA por separado.

El repositorio contiene únicamente el transformer de difusión en formato GGUF, con tres presets de cuantización (Q8_0, Q6_K y Q4_K) generados con el conversor de stable-diffusion.cpp. El text encoder (Qwen3-VL-4B) y el VAE (FLUX 2 VAE) son componentes separados que el usuario debe obtener por su cuenta, algo habitual en los pipelines de difusión de FLUX.

El modelo tiene 5.538.458.368 parámetros en el transformer y un tamaño de repositorio de 13,9 GB. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de estilo para un dominio visual muy concreto, con una licencia comunitaria de FLUX que impone restricciones y con un aviso explícito del autor de que no confiere derechos sobre el universo Tintin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (FLUX 3 Image Klein Base) con LoRA fusionada a 0,85 |
| Parametros totales | 5.538.458.368 (transformer de difusión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, sin ventana de contexto de texto) |
| Tipos de cuantizacion | Q8_0 (5,97 GB), Q6_K (4,65 GB), Q4_K (3,25 GB) |
| Idiomas soportados | Inglés y francés (según la model card) |
| Licencia | FLUX Community License (license: other) |
| Formato de pesos | GGUF (solo transformer; text encoder y VAE aparte) |
| Trigger / prompt de instancia | tintin_comic |
| Entrenamiento | 3.000 updates sobre FLUX 3 Image Klein Base |
| Tamaño del repo | 13,9 GB |
| Componentes externos | Qwen3-VL-4B (text encoder) y FLUX 2 VAE |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión derivado de FLUX 3 Image Klein Base, la variante ligera de la familia FLUX 3. Sobre esa base se entrenó un adaptador LoRA durante 3.000 updates con el objetivo de capturar el estilo gráfico del cómic europeo de línea clara, y posteriormente el adaptador se fusionó en los pesos del transformer a una intensidad fija de 0,85. El resultado es un modelo de estilo fijo: no permite ajustar la fuerza del estilo en tiempo de inferencia, a diferencia de la versión LoRA publicada por separado.

Las exportaciones GGUF se generaron con el conversor de leejet/stable-diffusion.cpp (commit e41fbcf). La model card advierte de que los presets Q8_0, Q6_K y Q4_K son los del conversor y no equivalen a las etiquetas tipo LLM Q4_K_M o Q4_K_S, y que un preset no implica la misma precisión en todos los tensores. No se detalla la composición del dataset de entrenamiento, el número de imágenes ni si hubo etapas de RLHF o DPO, algo que en modelos de difusión no aplica del mismo modo.

La galería de ejemplos de la model card muestra variedad de personajes (edades, tonos de piel, peinados, profesiones), escenas cotidianas y de aventura, paisajes y retratos. El propio autor aclara que son ejemplos seleccionados manualmente, no una tasa de éxito medida, y que no se han publicado prompts, semillas ni detalles de ejecución por imagen.

## Capacidades

- Generación de imágenes text-to-image con estética de cómic europeo: contornos negros, colores planos y rostros expresivos simplificados.
- Transferencia de estilo a personajes diversos más allá del protagonista original, según los ejemplos de la galería.
- Composición de escenas variadas: interiores de taller, paisajes, entornos industriales, escenas nocturnas y situaciones de acción.
- Detalle en primeros planos de herramientas, gestos y expresiones faciales.
- Soporte de prompt en inglés y francés.
- Activación de estilo mediante el token de instancia `tintin_comic`.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente generativo visual.
- No dispone de capacidades de audio, vídeo ni comprensión multimodal más allá del text encoder Qwen3-VL-4B que se usa para codificar el prompt.

## Casos de uso

- Ilustración editorial con estética de cómic: generar viñetas o ilustraciones de acompañamiento para artículos, fanzines o material divulgativo usando el trigger `tintin_comic` para fijar el estilo de línea clara.
- Pruebas de concepto de personajes: crear hojas de personaje con distintos rasgos (edad, vestuario, profesión) manteniendo coherencia estilística, útil en fases tempranas de diseño.
- Prototipado de storyboards: generar escenas de aventura, viajes o acción para validar composición y atmósfera antes de encargar arte final.
- Exploración de estilo para proyectos de animación o novela gráfica: usar las variantes Q4_K (3,25 GB) para iterar rápido en local y Q8_0 para renderizados finales de mayor fidelidad.
- Docencia y demostraciones de difusión cuantizada: el rango de presets permite ilustrar el compromiso entre tamaño y calidad en un pipeline FLUX 3 completo.
- Generación de material visual para entornos con recursos limitados: la variante Q4_K reduce el transformer a 3,25 GB, lo que facilita ejecutarlo en GPU de consumo medias junto con el text encoder y el VAE.
- Investigación sobre transferencia de estilo en difusión: comparar los resultados del adaptador LoRA ajustable frente al fusionado a 0,85 en el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, comparaciones automáticas) ni comparaciones medidas entre las distintas cuantizaciones; la galería se presenta explícitamente como ejemplos seleccionados por el autor y no como validación.

## Requisitos de hardware

- VRAM del transformer: aproximadamente 3,25 GB (Q4_K), 4,65 GB (Q6_K) y 5,97 GB (Q8_0) solo para los pesos.
- VRAM total del pipeline: hay que sumar el text encoder Qwen3-VL-4B y el VAE FLUX 2, además de las asignaciones del runtime; la model card no proporciona cifras totales.
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, una RTX 4090 (24 GB) o una RTX 4080 (16 GB) deberían acomodar el pipeline completo con Q4_K o Q6_K; para Q8_0 conviene una GPU de 24 GB o superior (A100, H100, L40S) si se quiere margen.
- GPU de consumo: sí cabe en tarjetas de 8-12 GB con Q4_K, siempre que el text encoder y el VAE se gestionen con cuidado (por ejemplo, descargando componentes o usando precisión reducida).
- Opciones de despliegue: runtime compatible con FLUX 3 que acepte GGUF; el conversor indicado es stable-diffusion.cpp (leejet). No se confirma compatibilidad con vLLM, TGI ni Ollama, que no están orientados a transformers de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (transformer) | Contexto / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tintin Comic · FLUX 3 Klein · GGUF | 5.538.458.368 | Text-to-image, estilo cómic | FLUX Community License | GGUF en Hugging Face |
| FLUX 3 Image Klein Base | No disponible en la información | Text-to-image, propósito general | FLUX Community License | Pesos base de FLUX |
| SketchyAI/tintin-flux3-klein-LoRA | Adaptador de unos 321,3 MB | Text-to-image, estilo ajustable | FLUX Community License | LoRA en Hugging Face |
| SketchyAI/tintin-flux3-klein-merged | No disponible en la información | Text-to-image, estilo fijo BF16 | FLUX Community License | Safetensors en Hugging Face |

La comparación más directa es con las otras dos publicaciones del mismo autor: la LoRA permite ajustar la intensidad del estilo y la versión fusionada en BF16 sirve como referencia de calidad sin cuantizar, mientras que esta versión GGUF prioriza el tamaño reducido y la portabilidad a runtimes ligeros. No se dispone de datos de benchmarks para comparar el rendimiento frente a otros modelos de difusión de estilo.

## Limitaciones y advertencias

- Sesgos de estilo: el ajuste está entrenado sobre un universo gráfico concreto y puede reproducir estereotipos visuales de la obra original; la galería muestra variedad de personajes, pero no hay evaluación sistemática de sesgos.
- Alucinación visual: como todo modelo de difusión, puede generar anatomías inconsistentes, texto ilegible en la imagen y detalles incoherentes, especialmente en las cuantizaciones más agresivas.
- Estilo fijo: la LoRA está fusionada a 0,85, por lo que no se puede reducir o aumentar la intensidad del estilo sin recurrir a la versión LoRA separada.
- Idiomas: solo se declaran inglés y francés; el comportamiento con prompts en castellano no está documentado.
- Licencia: la FLUX Community License impone condiciones de uso comercial que deben revisarse antes de producción; el autor añade que el modelo no confiere derechos sobre el universo Tintin ni es un producto oficial de sus titulares, lo que supone un riesgo legal relevante para uso comercial.
- Componentes externos: el repositorio solo incluye el transformer; sin el text encoder Qwen3-VL-4B y el VAE FLUX 2 el modelo no es funcional.
- Compatibilidad: requiere un runtime que soporte GGUF para difusión FLUX 3; no se garantiza funcionamiento en herramientas orientadas a LLM.
- Sin métricas: no hay benchmarks publicados, por lo que la calidad debe validarse empíricamente en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SketchyAI/tintin-flux3-klein-GGUF
- Modelo fusionado BF16: https://huggingface.co/SketchyAI/tintin-flux3-klein-merged
- LoRA del proyecto: https://huggingface.co/SketchyAI/tintin-flux3-klein-LoRA
- Conversor stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/tree/e41fbcf455e0fbb45e08bd535b00
- Licencia FLUX Community: https://huggingface.co/SketchyAI/tintin-flux3-klein-GGUF/blob/main/LICENSE.md
