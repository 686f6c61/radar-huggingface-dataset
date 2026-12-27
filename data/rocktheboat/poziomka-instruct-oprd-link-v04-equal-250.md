# RockTheBoat/poziomka-instruct-OPRD-Link-v04-equal-250

## Resumen

Poziomka Instruct OPRD-Link v0.4 (variante "equal", paso 250) es un modelo de lenguaje de arquitectura MoE (`bailing_moe`) desarrollado por el usuario RockTheBoat sobre el checkpoint base `cpral/poziomka_instruct_eksperyment_bieg15_5214`. Se trata de un experimento de destilación de conocimiento (knowledge distillation) mediante una técnica propia denominada OPRD-Link, con pesos independientes ("standalone weights") entrenados a partir de la ejecución Run15. El modelo cuenta con 4.119.797.632 parámetros totales según los metadatos del Hub y un repositorio de 8,2 GB en formato safetensors.

La relevancia es limitada y de carácter estrictamente experimental: el modelo está orientado al idioma polaco (`pl`), no tiene descargas ni likes registrados en el momento de la consulta, carece de licencia declarada y se publicó el 26 de diciembre de 2026. Resulta útil como referencia técnica para investigar técnicas de destilación con pérdidas geométricas (correlación, varianza y covarianza reescaladas por lote) y para estudiar la evolución de un entrenamiento híbrido que combina LINK, PowerOPD y SFT replay.

No se dispone de información sobre longitud de contexto, datos de entrenamiento ni resultados de benchmarks estándar en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe` (MoE, transformer con mezcla de expertos) |
| Parametros totales | 4.119.797.632 (4,12 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`custom_code`) |
| Modelo base | `cpral/poziomka_instruct_eksperyment_bieg15_5214` |
| Datos de configuracion MoE (expertos, top-k) | no disponible |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe`, una implementación de mezcla de expertos gestionada mediante `custom_code`, lo que exige habilitar `trust_remote_code` en el Hub. Los metadatos declaran 4,12 mil millones de parámetros totales, pero no se indica el número de parámetros activos ni la configuración de enrutamiento (número de expertos, top-k o granularidad de la capa MoE).

El entrenamiento parte del checkpoint base `cpral/poziomka_instruct_eksperyment_bieg15_5214` y corresponde al paso 250 de la ejecución Run15 del proyecto OPRD-Link (código en GitHub: `adamo1139/OPRD-Link`). Se aplican tres señales simultáneas: LINK, PowerOPD y SFT replay, con objetivos iniciales de norma de gradiente por bloque de 85/10/5 respectivamente. A partir del paso 126, el entrenamiento reinicia el optimizador AdamW desde los pesos del paso 125 y reajusta los pesos a 50/10/40. Además, las pérdidas de correlación, varianza y covarianza se reescalan por lote para lograr contribuciones equilibradas a la pérdida geométrica ("equal"). El autor reporta puntuaciones de Łodyga de 1,91, 1,87 y 1,89 (media 1,89), sin especificar la naturaleza exacta de dicha métrica.

## Capacidades

- Generación de texto en polaco, presumiblemente con comportamiento instructivo derivado del SFT replay del entrenamiento, aunque no se detalla.
- Destilación de conocimiento desde el modelo base mediante OPRD-Link, con supervisión distribuida (LINK, PowerOPD y SFT replay).
- Optimización geométrica de representaciones internas mediante pérdidas de correlación, varianza y covarianza reescaladas por lote.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponible en la documentación.
- Capacidades multimodales (visión, audio) o modo de razonamiento: no disponible.
- Capacidades multilingües: el campo de idioma solo declara `pl`.

## Casos de uso

- Investigación en destilación de conocimiento: reproducción o extensión del método OPRD-Link usando el modelo y su código asociado, con los pesos del paso 250 como referencia de una trayectoria de entrenamiento concreto.
- Estudio de dinámicas de optimización con AdamW: comparar las configuraciones 85/10/5 (pasos 1–125) y 50/10/40 (a partir del paso 126) para analizar cómo el reescalado por lote de pérdidas geométricas afecta a la convergencia.
- Generación de texto en polaco en entornos de bajo requisito de servicio: el tamaño de 4,12 mil millones de parámetros permite inferencia en GPU de gama media, útil para prototipos de texto en polaco con fines académicos.
- Evaluación interna de modelos MoE personalizados: servir como checkpoint de referencia para comparar arquitecturas `bailing_moe` frente a alternativas en el mismo laboratorio.
- Reproducción de experimentos de "standalone weights": analizar el comportamiento de pesos entrenados desde el base sin reutilizar pesos del modelo original más allá del punto de partida.
- Estudio de métricas Łodyga: usar los valores reportados (1,91 / 1,87 / 1,89) como referencia para comparar futuras ejecuciones del mismo proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado en la model card son las puntuaciones Łodyga (1,91, 1,87 y 1,89; media 1,89), sin contexto comparativo ni definición de la métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con 4,12 mil millones de parámetros totales, en FP16 se situaría en torno a 8,2 GB de pesos, más overhead de activaciones y KV-cache; en cuantizaciones de 8 bits o 4 bits (no documentadas) sería inferior.
- GPU recomendadas: no disponible. Por tamaño, una GPU con 12–16 GB de VRAM sería suficiente en FP16 para cargar pesos, siempre que la arquitectura MoE no requiera más memoria por enrutamiento.
- GPU de consumo: previsiblemente compatible con RTX 4080/4090 (16–24 GB) y GPUs con ≥16 GB; compatibilidad con GPUs de 8–10 GB dependería de cuantización, no confirmada.
- Opciones de despliegue: no especificadas. El uso de `custom_code` implica que el despliegue requiere `trust_remote_code` y soporte para `bailing_moe` en el runtime elegido (vLLM, TGI, llama.cpp u Ollama podrían requerir kernels específicos no disponibles).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se ha identificado modelos comparables en la información proporcionada; la arquitectura `bailing_moe` y el método OPRD-Link son específicos del proyecto. Los modelos alternativos disponibles en el Hub para polaco o MoE de tamaño similar no se detallan en los datos recibidos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct OPRD-Link v0.4 (equal, paso 250) | 4,12 mil millones | no disponible | Łodyga media 1,89 | no disponible | Hugging Face |
| Alternativas de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue en producción.
- Modelo experimental, no verificado: 0 descargas y 0 likes; no hay evidencia externa de calidad o estabilidad.
- Idioma: únicamente polaco; el comportamiento en castellano u otros idiomas no está documentado.
- Ausencia de benchmarks convencionales: no hay mediciones de MMLU, HumanEval, GSM8K ni pruebas de alucinación, lo que impide evaluar el riesgo de invención de hechos o de código erróneo.
- `custom_code` obligatorio: el uso requiere `trust_remote_code=True`, lo cual implica ejecutar código no revisado del repositorio; el autor recomienda revisar el código antes de habilitarlo.
- Dependencia del proyecto base: el modelo solo existe como checkpoint de paso 250; las mejoras o regresiones respecto al modelo base no están cuantificadas.
- MoE sin parámetros activos declarados: no es posible estimar con precisión los costes de inferencia o el perfil de latencia.
- Riesgo de sesgo: las pérdidas geométricas y la destilación no están documentadas; el conjunto de datos SFT replay y su composición son desconocidos, lo que impide evaluar sesgos de dominios concretos.
- Compatibilidad con runtimes: el estado de soporte de `bailing_moe` en vLLM, llama.cpp, Ollama o TGI no está documentado; puede requerir implementación a medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v04-equal-250
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link
