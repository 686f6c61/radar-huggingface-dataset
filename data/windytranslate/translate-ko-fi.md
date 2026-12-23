# WindyTranslate/translate-ko-fi

## Resumen
`translate-ko-fi` es un modelo de traducción automática neuronal que traduce de coreano (`ko`) a finés (`fi`), publicado por Windstorm Labs dentro de su catálogo abierto WindyTranslate. Se trata de un modelo derivado por ajuste fino del modelo base `Helsinki-NLP/opus-mt-ko-fi` de la familia OPUS-MT de Helsinki-NLP, ampliamente utilizada para traducción multilingüe de bajo coste computacional.

El modelo emplea la arquitectura Marian (transformer encoder-decoder para seq2seq) con aproximadamente 77,5 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de gama baja. Es relevante para casos de traducción de nicho (coreano-finés) donde los modelos multilingües grandes pueden ser excesivos en coste y latencia.

Windstorm Labs no entrenó el modelo original: aplicó una transformación numérica documentada (`epsilon-noise-fog`) sobre 72 de los 254 tensores del modelo base, con una delta máxima absoluta de 5,234e-07. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parámetros totales | 77.484.009 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en el repositorio (el autor menciona builds externos con CTranslate2 INT8) |
| Idiomas soportados | Coreano (`ko`) como origen, finés (`fi`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada de `Helsinki-NLP/opus-mt-ko-fi`. No es un modelo MoE ni híbrido; es un transformer denso de tamaño pequeño (77,5 M de parámetros).

No se realizó un entrenamiento nuevo: según la model card, Windstorm Labs aplicó una transformación numérica reproducible denominada `epsilon-noise-fog` sobre 72 de los 254 tensores del modelo base, con una diferencia máxima absoluta de 5,234e-07, verificada tensor a tensor frente al original el 26 de julio de 2026. No se detalla la composición del dataset de entrenamiento original del modelo base ni si hubo técnicas de RLHF/DPO (los modelos OPUS-MT se entrenan típicamente con datos paralelos de OPUS y técnicas de destilación, aunque este dato no figura en la información proporcionada).

## Capacidades
- Traducción automática de coreano a finés, en una única dirección (`ko` → `fi`).
- Generación de texto secuencial (seq2seq) mediante `AutoModelForSeq2SeqLM` de transformers.
- Procesamiento por lotes (batching) con tokenización y padding.
- Integración directa con la librería `transformers` y el pipeline `translation`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada estrictamente al par coreano-finés.

## Casos de uso
- Traducción de documentación técnica coreana a finés: el modelo puede procesar textos cortos y medianos en lotes mediante `transformers`, adecuado para pipelines de localización donde el par de idiomas es de nicho y no justifica un modelo grande.
- Subtitulado y localización de contenido audiovisual: con 77,5 M de parámetros, la inferencia en CPU es viable, lo que permite traducir guiones o subtítulos en entornos sin GPU dedicada.
- Atención al cliente en finés para usuarios coreanófonos: el modelo puede integrarse como paso de traducción previo o posterior a un sistema de chat, aunque su evaluación limitada (48 frases) exige validación adicional en producción.
- Traducción de reseñas y feedback de usuarios: útil para monitorizar opiniones en coreano y agregarlas en finés dentro de herramientas de analítica de producto.
- Prototipado rápido de sistemas de traducción: al cargarse con tres líneas de código en `transformers`, sirve para validar pipelines de traducción antes de escalar a modelos mayores.
- Investigación comparativa sobre modelos OPUS-MT: permite estudiar el efecto de transformaciones numéricas mínimas sobre el rendimiento de traducción, dado que la model card documenta la delta exacta aplicada.
- Traducción de correos o comunicaciones internas en contextos empresariales con bajo volumen y requisitos de privacidad (ejecución local).

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (coreano → finés) | 33,77 | 6,58 | Usable |

Según la model card, la medición se realizó el 4 de agosto de 2026 y corresponde a una puntuación de cribado (screening), no a un resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). Con 33,77 chrF++ el modelo se sitúa en la banda "Usable". No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,3–0,6 GB en fp32 (77,5 M de parámetros × 4 bytes ≈ 310 MB, más overhead de activaciones y tokenizador).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090, GPUs integradas e incluso CPU.
- Cabe holgadamente en cualquier GPU consumer y en Raspberry Pi o entornos CPU-only para volúmenes moderados.
- Opciones de despliegue: `transformers` (safetensors), y según el autor existen builds externos con CTranslate2 INT8 (no incluidos en este repositorio). Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ko-fi | 77,5 M | No disponible | chrF++ 33,77 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ko-fi (base) | 77,5 M (aprox.) | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| Modelos multilingües grandes (p. ej. NLLB-200) | Cientos de millones a miles de millones | No disponible | No disponible en la información | Varía (CC-BY-NC en algunos casos) | Hugging Face |

La comparativa se limita al modelo base del que deriva y a la categoría general de modelos multilingües; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias
- Dirección única: solo traduce de coreano a finés; no soporta la dirección inversa ni otros pares de idiomas.
- Evaluación muy limitada: la puntuación chrF++ 33,77 proviene de un cribado de 48 frases en FLORES-200 dev, no de un benchmark completo; puede no reflejar el rendimiento en dominios específicos.
- La transformación `epsilon-noise-fog` sobre los pesos, aunque de magnitud mínima (5,234e-07), implica que los pesos difieren del original; el autor aclara que la verificación es de procedencia, no de mejora de calidad.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado, según advierte la propia model card.
- Riesgo de alucinación y errores de traducción inherente a modelos seq2seq pequeños, especialmente en textos largos o dominios especializados.
- No se documentan sesgos específicos, pero al derivar de OPUS-MT hereda los sesgos de los corpus paralelos de OPUS.
- Licencia Apache 2.0 permite uso comercial con atribución; el autor incluye un aviso de atribución a Helsinki-NLP.
- No se incluyen builds cuantizados en el repositorio; para despliegue en producción con CTranslate2 INT8 hay que obtenerlos externamente.
- El modelo tiene 34 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy baja y poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/WindyTranslate/translate-ko-fi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-fi
- Catálogo Windstorm Labs: https://windytranslate.com/models/translate-ko-fi
- Aplicación web Windy Traveler: https://windytraveler.com
