# OrkhonAI/Tigin-9B-Instruct-MLX-4bit

## Resumen

Tigin-9B-Instruct-MLX-4bit es la versión cuantizada a 4 bits en formato MLX del modelo Tigin-9B-Instruct, un ajuste fino conversacional orientado al turco desarrollado por OrkhonAI sobre el modelo base Bilge-9B-base de TÜBİTAK BİLGEM. Esta conversión está pensada específicamente para ejecutarse en hardware Apple Silicon (chips M1, M2, M3 y M4) mediante la librería mlx-lm, sin necesidad de runtimes parcheados, a diferencia de las builds GGUF del mismo modelo.

El modelo cuenta con 9.031.693.312 parámetros totales y se distribuye en un repositorio de 5,1 GB, lo que corresponde a aproximadamente 4,5 bits por peso. La conversión no implicó reentrenamiento alguno: se trata de los pesos v1 (revisión `7d9c3e5`) del modelo instruct convertidos directamente. Su propósito es facilitar el despliegue local en Macs con memoria unificada, manteniendo un rendimiento medido de unos 100 tokens por segundo en un Mac Studio con M2 Ultra y 128 GB de RAM.

La relevancia de esta ficha radica en que documenta una de las pocas alternativas de modelos conversacionales de 9B centrados en turco, con licencia comunitaria específica (bilge-community-1.0) y con un conjunto de limitaciones declaradas explícitamente por el autor. Es un modelo de nicho, con cero descargas en el momento de la consulta, y con pruebas de calidad muy acotadas (diez conversaciones) sobre esta build cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tag `qwen3`); detalles completos no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (aproximadamente 4,5 bits por peso); existen builds GGUF en repositorio aparte |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia comunitaria; ver LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | safetensors (MLX); GGUF disponible en `OrkhonAI/Tigin-9B-Instruct-GGUF` |
| Modelo base | OrkhonAI/Tigin-9B-Instruct (revisión `7d9c3e5`) |
| Libreria | mlx-lm (probado con 0.32.2; 0.29.1 falla al cargar por error de `rope_theta`) |
| Tamano del repositorio | 5,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3` presente en los tags del repositorio, lo que sugiere una arquitectura transformer decoder-only de la familia Qwen3. El modelo original Bilge-9B-base fue desarrollado por TÜBİTAK BİLGEM, y Tigin-9B-Instruct es el ajuste fino conversacional de OrkhonAI orientado primero al turco. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

Esta build MLX-4bit es una conversión pura de pesos: no hubo reentrenamiento. El tokenizador (`tokenizer.json`) es byte-idéntico al de Bilge-9B-base, con hash sha256 `a4dec2a3a50d29eadfda1e2a9ccf2d346dc91064045b0658662e97b4cd106ef1`. La plantilla de chat es ChatML plano, sin mensaje de sistema por defecto; si se pasa un system message, se usa tal cual. El autor advierte explícitamente de no aplicar penalización por repetición: con un valor de 1.1, el modelo de precisión completa terminó solo 13 de 128 respuestas por sí mismo. La conversión se realizó y probó con mlx-lm 0.32.2.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Razonamiento aritmético básico (el ejemplo de la model card resuelve correctamente 2,5 × 40 = 100).
- Traducción inglés-turco (ejemplo verificado: "The train leaves at nine" → "Tren saat dokuzda kalkıyor").
- Explicación de refranes y conceptos en turco.
- Identidad propia definida (se presenta como Tigin, desarrollado por OrkhonAI con Bilge) y rechazo de suplantación (niega ser DeepSeek).
- Seguimiento de instrucciones de formato parcial: en el ejemplo de la model card se pidieron dos frases y produjo una, lo que indica cumplimiento imperfecto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en turco sobre Mac: el modelo puede mantener chats multi-turno en Apple Silicon con mlx-lm, aprovechando la plantilla ChatML incluida y un consumo de memoria de 5,3 GB, adecuado para portátiles y equipos de sobremesa con memoria unificada.
- Traducción inglés-turco en flujos de documentación: útil para traducir cadenas de interfaz, correos o textos técnicos, con la salvedad de que el autor reporta fallos de traducción en el modelo principal y no ha medido el impacto de la cuantización.
- Prototipado de chatbots de atención al cliente en turco: al ejecutarse en local sin depender de APIs, permite iterar sobre prompts y plantillas de sistema en entornos de desarrollo antes de decidir un despliegue mayor.
- Prácticas educativas de aritmética y lenguaje en turco: el modelo resuelve operaciones sencillas y explica refranes, lo que lo hace apto para demos de tutoría básica, siempre con revisión humana.
- Evaluación comparativa de cuantizaciones: este repositorio sirve para medir la degradación de un modelo de 9B al pasar a 4 bits en MLX frente a la versión de precisión completa y a las builds GGUF.
- Investigación sobre modelos de nicho lingüístico: útil para estudiar el comportamiento de modelos entrenados principalmente en turco en tareas de identidad, instrucción y traducción, dado el reducido conjunto de modelos de este tamaño en ese idioma.
- Despliegue offline en entornos sin conectividad: al no requerir runtime parcheado (a diferencia de las builds GGUF), simplifica la instalación en equipos Mac aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una medición de velocidad y memoria:

| Maquina | Velocidad de generacion | Memoria pico |
|---|---|---|
| Mac Studio, M2 Ultra, 128 GB | aprox. 100 tokens/s | 5,3 GB |

La medición se realizó sobre diez conversaciones con temperatura 0 y hasta 400 tokens nuevos; la velocidad se calculó a partir de las tres respuestas de más de 80 tokens (98,7 a 98,9 tokens/s). Las diez respuestas terminaron en el token de fin de turno. El autor señala que las pruebas de calidad, los errores conocidos y los fallos de traducción de la model card principal se midieron sobre los pesos de precisión completa, y que no se ha medido cuánto altera la cuantización a 4 bits esos resultados.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 5,3 GB de memoria pico medida en la build 4-bit.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; la medición oficial se hizo en un Mac Studio con M2 Ultra y 128 GB.
- Compatibilidad con GPU consumer: no aplica a GPUs NVIDIA o AMD; el formato MLX está diseñado para Apple Silicon (chips de la serie M).
- Cabe en equipos Apple con al menos 8-16 GB de memoria unificada, aunque no se han publicado mediciones en configuraciones inferiores al M2 Ultra.
- Opciones de despliegue: mlx-lm (recomendado, versión 0.32.2 o superior) mediante `mlx_lm.chat` o `mlx_lm.generate`; para otros runtimes, usar las builds GGUF del repositorio `OrkhonAI/Tigin-9B-Instruct-GGUF`.
- Latencia y throughput: aproximadamente 100 tokens/s en M2 Ultra con 128 GB; no hay datos para otros chips.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas. A continuación se comparan únicamente características verificables:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tigin-9B-Instruct-MLX-4bit | 9,03B | no disponible | tr, en | bilge-community-1.0 | MLX safetensors 4-bit |
| Tigin-9B-Instruct (precision completa) | 9,03B | no disponible | tr, en | bilge-community-1.0 | safetensors |
| Tigin-9B-Instruct-GGUF | 9,03B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| Alternativas de 9B orientadas a turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada modelos comparables de la misma categoría (9B, centrados en turco) con datos verificables de rendimiento.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo "comete errores": es un modelo de 9B entrenado durante una sola época.
- Las pruebas de calidad de esta build 4-bit se limitan a diez conversaciones; no se ha medido la degradación introducida por la cuantización respecto a los pesos de precisión completa.
- Los fallos de traducción y las respuestas incorrectas conocidas están documentados en la model card del modelo principal, no en esta.
- No se debe aplicar penalización por repetición: con 1.1, el modelo de precisión completa solo terminó 13 de 128 respuestas correctamente.
- La versión 0.29.1 de mlx-lm falla al cargar el modelo por un error de `rope_theta`; es obligatorio actualizar a 0.32.2 o superior.
- La licencia bilge-community-1.0 es una licencia comunitaria con términos específicos (LICENSE, NOTICE, TRADEMARK.md); es imprescindible revisarla antes de cualquier uso comercial.
- TÜBİTAK BİLGEM no creó, probó ni respalda Tigin, según indica el propio autor.
- El soporte lingüístico se limita a turco e inglés; no hay evidencia de capacidades multilingües adicionales.
- No hay información sobre sesgos conocidos, riesgo de alucinación medido ni longitud de contexto, por lo que deben evaluarse empíricamente antes de un uso en producción.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-MLX-4bit
- Modelo base (instruct, precisión completa): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct
- Builds GGUF: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
