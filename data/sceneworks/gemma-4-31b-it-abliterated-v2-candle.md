# SceneWorks/gemma-4-31b-it-abliterated-v2-candle

## Resumen

SceneWorks/gemma-4-31b-it-abliterated-v2-candle es una redistribución cuantizada del modelo multimodal Huihui-gemma-4-31B-it-abliterated-v2, a su vez derivado de google/gemma-4-31B-it mediante la técnica de abliteration (eliminación de direcciones de rechazo en los pesos). El modelo original tiene 31.000 millones de parámetros, arquitectura MoE (mezcla de expertos, según la referencia a "MoE expert banks" en la model card) y procesa entradas de imagen y texto, con salida de texto.

El repositorio lo publica el usuario SceneWorks con el objetivo de ofrecer pesos listos para el motor de inferencia candle-llm del proyecto SceneWorks/inference. Incluye tres carpetas: `q4/` (proyecciones del decodificador y bancos de expertos MoE en 4 bits, embedding de tokens en 8 bits, codificador y proyector de visión en bf16), `q8/` (todo el decodificador y embedding en 8 bits, visión en bf16) y `bf16/` (pesos originales sin modificar). El tamaño total del repositorio es de 115,5 GB.

Su relevancia radica en que permite ejecutar un modelo multimodal de 31B con cuantización agresiva (Q4_K, Q4_0, Q8_0 en formato GGML) en hardware más modesto, aunque con la advertencia de que los bloques GGML solo los lee candle-llm y otro software puede no cargarlos correctamente. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con codificador de visión y proyector |
| Parametros totales | 31.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q4_0, Q8_0 (bloques GGML); bf16 para visión, proyector, router, normas y escalares |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo); bloques GGML dentro de las carpetas q4/ y q8/ para candle-llm |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de transformer con mezcla de expertos (MoE), tal como se deduce de la mención explícita a "MoE expert banks" en la descripción de las cuantizaciones. Incorpora un codificador de visión y un proyector multimodal que se mantienen en bf16 en todas las variantes cuantizadas, lo que preserva la calidad de la rama visual. El router de expertos, las normas y los escalares también permanecen en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "abliterated" procede de huihui-ai y consiste en una modificación de los pesos del modelo oficial google/gemma-4-31B-it para eliminar la dirección de rechazo, lo que altera el comportamiento de seguridad del modelo. El repositorio incluye un archivo `DIFFERENCES_FROM_OFFICIAL.json` que lista todos los tensores en los que la fuente difiere de la release oficial de Google; ninguno de ellos está en el codificador de visión, el proyector de visión ni el embedding de tokens.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto).
- Procesamiento de imágenes mediante codificador de visión y proyector multimodal.
- Razonamiento y conversación multi-turno (capacidad heredada del modelo base Gemma 4 31B).
- Generación de código y matemáticas (capacidad esperada del modelo base, no verificada en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Comportamiento sin rechazos (abliterated): el modelo ha sido modificado para eliminar la dirección de rechazo, lo que afecta a su comportamiento ante solicitudes sensibles.

## Casos de uso

- Descripción y análisis de imágenes en pipelines de candle-llm: el modelo puede recibir una imagen y texto y generar una descripción o respuesta, integrándose directamente en el motor SceneWorks/inference sin conversión adicional de pesos.
- Asistentes multimodales en local: al ofrecer variantes q4 y q8 en formato GGML, permite desplegar un modelo de 31B con requisitos de memoria reducidos en entornos con GPU de gama alta consumer o profesional.
- Prototipado de aplicaciones de visión y lenguaje: la carpeta bf16 conserva los pesos originales sin modificar, útil para validar resultados frente a las versiones cuantizadas.
- Evaluación de cuantización: el repositorio permite comparar directamente q4, q8 y bf16 sobre la misma revisión del modelo base, facilitando estudios de degradación por cuantización.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el efecto de la eliminación de la dirección de rechazo en un modelo multimodal de 31B, con el archivo de diferencias frente a la release oficial como referencia.
- Generación de contenido sin restricciones de rechazo: en entornos controlados de investigación, el modelo puede emplearse para estudiar respuestas ante prompts que el modelo oficial rechazaría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño del modelo (31B) y las cuantizaciones: la variante q4 requiere aproximadamente 18-22 GB de VRAM, la q8 aproximadamente 34-38 GB y la bf16 aproximadamente 62 GB o más, según el reparto entre pesos y caché KV.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, la variante q4 podría caber en una RTX 4090 (24 GB) o A6000 (48 GB); la q8 en A100 40/80 GB o H100; la bf16 en A100 80 GB o H100.
- Cabe en GPU consumer: la variante q4 es la única con posibilidades realistas en GPU consumer de 24 GB, aunque el contexto disponible y el tamaño exacto de la caché KV no están documentados.
- Opciones de despliegue: candle-llm (SceneWorks/inference) es el motor previsto; los bloques GGML (Q4_K, Q4_0, Q8_0) están pensados para candle-llm y otro software puede no cargarlos. La carpeta bf16 es compatible con motores estándar que lean safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/gemma-4-31b-it-abliterated-v2-candle | 31B (MoE) | no disponible | imagen-texto-a-texto | Apache-2.0 | Hugging Face (repo de 115,5 GB) |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2 | 31B (MoE) | no disponible | imagen-texto-a-texto | no disponible en la información | Hugging Face |
| google/gemma-4-31B-it | 31B (MoE) | no disponible | imagen-texto-a-texto | no disponible en la información | Hugging Face (release oficial) |

## Limitaciones y advertencias

- El modelo es una variante abliterated: se han eliminado las direcciones de rechazo, por lo que puede generar contenido que el modelo oficial bloquearía. No es apto para producción sin filtros adicionales.
- Los bloques GGML (Q4_K, Q4_0, Q8_0) de las carpetas q4/ y q8/ están diseñados para candle-llm; otro software puede no cargarlos correctamente.
- La cuantización a 4 bits introduce degradación de calidad frente a bf16, especialmente en tareas de razonamiento y visión; no se han publicado métricas que cuantifiquen esta pérdida.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni benchmarks, lo que dificulta evaluar su idoneidad para casos concretos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.
- El tamaño del repositorio (115,5 GB) implica requisitos de almacenamiento considerables si se descargan todas las variantes.
- La licencia Apache-2.0 se declara en el repositorio, pero la relación con la licencia del modelo base (Gemma) no está detallada en la información disponible; conviene verificar los términos de uso antes de un despliegue comercial.
- Riesgo de alucinación: no cuantificado en la información disponible; es una limitación inherente a los modelos de lenguaje de este tamaño.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SceneWorks/gemma-4-31b-it-abliterated-v2-candle
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2
- Revisión concreta del modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2/tree/7db456efccc577dbd137aaed1fa6aaba086f260c
- Modelo oficial de Google: https://huggingface.co/google/gemma-4-31B-it
