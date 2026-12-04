# SceneWorks/sensenova-u1-8b-infographic-v2-candle

## Resumen

sensenova-u1-8b-infographic-v2-candle es una conversión nativa para Candle (el framework de inferencia en Rust desarrollado por Hugging Face) del modelo SenseNova U1 8B, en su variante "infographic-v2" afinada por SceneWorks. El modelo base SenseNova U1 8B es un modelo de lenguaje de aproximadamente 8.000 millones de parámetros orientado a generación de contenido visual estructurado, en este caso especializado en infografías. El repositorio publica únicamente los pesos cuantizados en formato GGML (GGUF-block), no el modelo original ni su model card completa.

La relevancia de este repositorio es fundamentalmente de infraestructura: ofrece tiers de cuantización Q4_1 (convertido sin pérdida desde el tier MLX q4) y Q8_0 (cuantizado desde los pesos bf16) empaquetados como bloques U8 compatibles con el runtime Candle. Está pensado para despliegue en Windows y Linux, mientras que macOS se cubre con los tiers MLX del repositorio hermano. No aporta información sobre arquitectura interna, datos de entrenamiento ni evaluación.

La información disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, fue creado el 28 de noviembre de 2026, ocupa 32,7 GB y no incluye pipeline declarado, idiomas soportados ni resultados de benchmarks. Todo dato no presente en la model card se marca explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido del nombre y tamano; no confirmado en la model card) |
| Parametros totales | aproximadamente 8.000 millones (por el sufijo "8b" del identificador; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_1 (desde tier MLX q4, conversion sin perdida) y Q8_0 (desde pesos bf16); normas y embeddings permanecen densos |
| Idiomas soportados | no disponible |
| Licencia | other (ver fichero LICENSE dentro de cada carpeta de tier; mismos terminos que el repositorio origen) |
| Formato de pesos | safetensors, GGUF-blocks (GGML: cada lineal cuantizado es un tensor U8 `{base}.weight` de forma [out, in/32, block_bytes]); config.json con `quantization: {bits, storage: ggml}` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base SenseNova U1 8B en la documentación proporcionada: no se detalla si es un transformer denso, un modelo MoE, híbrido o SSM, ni el número de capas, dimensión oculta o mecanismo de atención. El identificador sugiere un modelo de aproximadamente 8.000 millones de parámetros, pero este dato no está confirmado explícitamente en la model card.

Respecto al entrenamiento, tampoco hay datos sobre volumen de tokens, composición del dataset, fases de RLHF/DPO o técnicas de alineación. Lo único documentado es el proceso de conversión y cuantización: el tier q4 se obtiene de forma sin pérdida desde el tier MLX q4 del repositorio SceneWorks/sensenova-u1-8b-infographic-v2-mlx (commit 9c2f476), y el tier q8 se cuantiza a Q8_0 desde los pesos bf16 del mismo origen. La herramienta empleada es `candle_gen::ggml_tier` del repositorio SceneWorks/inference.

## Capacidades

- Generación de texto y contenido estructurado: el modelo está afinado para la variante "infographic-v2", lo que sugiere capacidad de producir descripciones o especificaciones de infografías, aunque no se detalla el formato exacto de salida.
- Razonamiento y generación de código: no disponible en la información proporcionada.
- Matemáticas: no disponible en la información proporcionada.
- Visión: no disponible; pese al nombre "infographic", no se confirma que el modelo procese imágenes como entrada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Inferencia nativa en Candle: sí, con tiers GGML compatibles con el runtime Candle en Windows y Linux.

## Casos de uso

- Despliegue en producción sobre Candle en Windows y Linux: el repositorio está empaquetado específicamente para el runtime Candle, lo que permite servir el modelo en entornos Rust sin depender de Python, con tiers Q4_1 y Q8_0 para ajustar memoria y calidad.
- Generación de borradores de infografías: dado el sufijo "infographic-v2", el modelo puede emplearse para producir descripciones estructuradas de paneles, jerarquías visuales y textos de apoyo que después se rendericen con una herramienta de diseño; conviene validar el formato de salida con pruebas propias, ya que no está documentado.
- Prototipado rápido en equipos de investigación: el tier Q4_1 permite cargar un modelo de ~8B en hardware de gama media, facilitando experimentos de prompting sin infraestructura dedicada.
- Integración en pipelines de generación de contenido editorial: el modelo puede insertarse como paso de redacción de resúmenes visuales o fichas gráficas dentro de un flujo automatizado, usando el tier Q8_0 cuando la fidelidad de texto sea prioritaria.
- Evaluación comparativa de cuantizaciones: al ofrecer Q4_1 (sin pérdida desde MLX q4) y Q8_0 (desde bf16), el repositorio sirve para medir la degradación de calidad entre ambos tiers en tareas de generación de texto.
- Servicio de inferencia en macOS mediante el repositorio hermano MLX: aunque este repositorio es para Candle, el ecosistema SceneWorks cubre macOS con los tiers MLX, lo que permite mantener una misma familia de modelos en flotas heterogéneas.
- Investigación sobre cuantización GGML: los bloques U8 con forma [out, in/32, block_bytes] son útiles para estudiar el impacto del empaquetado GGML en modelos de 8B dentro de frameworks no-Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de ~8B en Q4_1 ocuparía del orden de 5-6 GB de pesos y en Q8_0 del orden de 8-9 GB, más overhead de contexto y activaciones (cifras estimadas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, un modelo de ~8B cuantizado a Q4_1 podría caber en GPUs de consumo con 8-12 GB de VRAM, pero el autor no lo especifica.
- Opciones de despliegue: runtime Candle (obligatorio para estos pesos, dado el formato GGML-block propietario de Candle); no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.
- Plataformas soportadas: Windows y Linux (Candle); macOS mediante los tiers MLX del repositorio hermano.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, contexto ni rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información extremadamente escasa: la model card no documenta arquitectura, contexto, idiomas, datos de entrenamiento ni evaluación; cualquier uso en producción requiere validación propia.
- Licencia "other": los términos reales están en el fichero LICENSE de cada carpeta de tier y remiten al repositorio origen; es imprescindible revisarlos antes de un uso comercial.
- Formato propietario del runtime: los pesos son GGML-block con layout U8 específico de Candle (`candle_gen::ggml_tier`), por lo que no son directamente utilizables en llama.cpp, Ollama u otros motores GGUF estándar.
- Riesgo de alucinación: no evaluado ni documentado por el autor.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: no disponibles; no se declara ningún idioma soportado.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta, sin evidencia de uso en comunidad ni mantenimiento continuado.
- El tier q4 deriva de una conversión MLX, lo que puede introducir diferencias numéricas respecto al bf16 original más allá de la propia cuantización Q4_1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/sensenova-u1-8b-infographic-v2-candle
- Repositorio origen MLX (referenciado en la model card): SceneWorks/sensenova-u1-8b-infographic-v2-mlx, commit 9c2f476b136ff146691fc7c792e46c8a8df6a10b (sin URL completa en la información disponible)
- Repositorio de herramientas de inferencia (referenciado): SceneWorks/inference (sin URL completa en la información disponible)
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
