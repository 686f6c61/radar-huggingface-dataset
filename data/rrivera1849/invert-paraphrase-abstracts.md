# rrivera1849/invert-paraphrase-abstracts

## Resumen

`rrivera1849/invert-paraphrase-abstracts` es un ajuste fino de Mistral-7B-v0.3 orientado a la inversión de paráfrasis: dado un texto parafraseado, el modelo genera una reconstrucción plausible de la versión anterior del pasaje. Lo desarrolla Rafael Alberto Rivera Soto (usuario `rrivera1849`) como parte del trabajo "Mitigating Paraphrase Attacks on Machine-Text Detection via Paraphrase Inversion" (Findings of ACL 2025, arXiv:2410.21637), cuyo objetivo es recuperar texto con estilo más humano para evaluar la robustez de los detectores de texto generado por máquina frente a ataques de paráfrasis.

El checkpoint es un Mistral 7B completo (7.248.023.552 parámetros en FP16, unos 14,5 GB en tres shards de safetensors) especializado en el dominio de resúmenes científicos de ArXiv del corpus RAID. No es un clasificador ni un detector: devuelve texto generado y no garantiza la recuperación de las palabras originales. Su relevancia radica en que permite estudiar y mitigar ataques de paráfrasis contra detectores de texto sintético en un dominio concreto, con un pipeline reproducible publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral, basado en Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Mistral-7B-v0.3) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el checkpoint se distribuye en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (metadatos del Hub); se aplica tambien la licencia del modelo base (Apache-2.0) y avisos upstream |
| Formato de pesos | safetensors (tres shards FP16) + tokenizer |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only de 7.248 millones de parámetros con atención de ventana deslizante y atención agrupada por consultas (GQA), en formato FP16. El ajuste fino se realizó sobre pares de pasajes: la paráfrasis como entrada y el texto anterior como objetivo, en el dominio de resúmenes científicos de ArXiv del corpus RAID. La configuración almacenada y el trainer identifican Mistral-7B-v0.3 como base, aunque el artículo menciona la variante Instruct; los ficheros de partición originales no están disponibles para verificación.

El prompt de inversión empleado es fijo y usa la misma formulación para ambos tipos de fuente: `[INST] The following passage is a mix of human and machine text, recover the original human text: {text}[/INST]\n###Output:` con secuencia de parada `\n#####\n`. El loader fija la revisión `c86a9ee0c4514bec7089cdf2a40d76dfc71ed4ee`, aplica el prompt y devuelve una única generación greedy. Como innovación de uso, el repositorio ofrece un ranking opcional LUAR para muestrear varias inversiones y seleccionar la estilísticamente más distante.

## Capacidades

- Generación de texto en inglés orientada a la reconstrucción de pasajes previos a una paráfrasis.
- Inversión de paráfrasis en el dominio de resúmenes científicos de ArXiv (RAID).
- Generación greedy de una sola pasada por defecto, con soporte para muestreo múltiple y selección mediante LUAR.
- Integración con `transformers` y con el paquete `paraphrase_inversion` (clase `Inverter`).
- Compatible con Text Generation Inference y endpoints compatibles según los metadatos del Hub.
- No es un clasificador: no identifica autoría ni determina si un pasaje es generado por IA.
- Sin soporte declarado de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de robustez de detectores de texto generado: se generan reconstrucciones con estilo más humano a partir de paráfrasis y se mide si el detector sigue identificando el texto como sintético, cuantificando la caída de precisión bajo ataque.
- Investigación en ataques de paráfrasis: permite reproducir el pipeline del artículo sobre resúmenes de ArXiv y comparar variantes de prompt o de muestreo (incluido el ranking LUAR) en condiciones controladas.
- Análisis forense de estilo: dado un resumen parafraseado, obtener una versión alternativa que ayude a inspeccionar términos técnicos, cifras y afirmaciones que podrían haberse alterado durante la paráfrasis.
- Adaptación a nuevos dominios: el flujo de entrenamiento documentado en `TRAINING.md` sirve de plantilla para ajustar el método con pares propios (por ejemplo, resúmenes médicos o técnicos) y estudiar la transferencia del ataque.
- Docencia y divulgación sobre detección de texto sintético: el modelo ilustra de forma reproducible cómo un ataque de paráfrasis puede degradar un detector y por qué conviene evaluar robustez adversarial.
- Generación de datos sintéticos para entrenamiento de detectores: las reconstrucciones pueden usarse como ejemplos aumentados en un conjunto de entrenamiento, siempre que se validen manualmente los términos y cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 14-16 GB, suficiente para una GPU de 16 GB o superior; el checkpoint ocupa 14,5 GB en disco.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para FP16; en GPUs consumer de 24 GB (RTX 3090/4090) cabe con holgura en FP16.
- Cuantización: no se documentan cuantizaciones oficiales; al ser un Mistral 7B estándar, cabría aplicar cuantización GGUF/AWQ/GPTQ de la comunidad, aunque no está verificada para este checkpoint.
- Opciones de despliegue: `transformers` con el paquete `paraphrase_inversion`, Text Generation Inference (TGI) y endpoints compatibles según los metadatos; CUDA recomendado.
- Latencia y throughput: no disponibles en la información proporcionada; el loader usa generación greedy de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rrivera1849/invert-paraphrase-abstracts` | 7,25 B | No disponible | Inversion de parafrasis (ArXiv) | MIT (+ Apache-2.0 base) | Hugging Face, 0 descargas |
| `mistralai/Mistral-7B-v0.3` | 7,25 B | No disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| `mistralai/Mistral-7B-Instruct-v0.3` | 7,25 B | No disponible | Generacion de texto con instrucciones | Apache-2.0 | Hugging Face |

No se dispone de otros checkpoints de inversión de paráfrasis comparables en la información proporcionada. El modelo base y la variante Instruct comparten arquitectura y tamaño, pero no están ajustados para la tarea de inversión; el checkpoint de `rrivera1849` añade el prompt y el ajuste fino específicos del dominio RAID ArXiv.

## Limitaciones y advertencias

- Una reconstrucción puede cambiar el significado, copiar la entrada, reproducir estereotipos o inventar detalles; con una entrada de una sola frase el modelo devolvió un esquema genérico de artículo.
- No es un clasificador: no identifica autoría ni determina si un pasaje es generado por IA, y no garantiza la recuperación de las palabras originales.
- Debe evitarse usar las reconstrucciones como evidencia de investigación o como prueba de mala conducta; conviene verificar términos técnicos, números y afirmaciones contra la fuente.
- El prompt histórico usa la misma formulación para ambos tipos de fuente, lo que puede introducir sesgos en la reconstrucción.
- Dominio restringido a resúmenes científicos de ArXiv en inglés; el rendimiento fuera de ese dominio no está documentado.
- La licencia MIT del Hub convive con la licencia Apache-2.0 del modelo base y los avisos upstream aplicables; para uso comercial deben revisarse ambas.
- Los ficheros de partición originales no están disponibles para verificación y la configuración almacenada apunta a Mistral-7B-v0.3 mientras el artículo menciona la variante Instruct.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrivera1849/invert-paraphrase-abstracts
- Repositorio de implementación: https://github.com/rrivera1849/inversion
- Guía de entrenamiento: https://github.com/rrivera1849/inversion/blob/main/TRAINING.md
- Artículo en ACL Anthology: https://aclanthology.org/2025.findings-acl.227/
- arXiv: https://arxiv.org/abs/2410.21637
- DOI: https://doi.org/10.18653/v1/2025.findings-acl.227
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
