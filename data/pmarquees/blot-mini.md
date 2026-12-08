# pmarquees/blot-mini

## Resumen

Blot Mini es una familia de detectores de secretos de desarrollador (claves de API, tokens, credenciales) diseñada para localizar fragmentos sensibles en texto y facilitar su redacción posterior. Lo desarrolla pmarquees con el entorno de investigación agéntica Mill de Succinct Labs, y se publica como tres checkpoints independientes: XS, S y M, con 257.751, 2.283.666 y 6.129.296 parámetros respectivamente. El modelo se distribuye en formato Core ML FP32 y se enmarca en la tarea de token-classification.

Su particularidad es metodológica: los pesos se han escrito directamente mediante "weight-space programming", sin entrenamiento por gradiente, sin optimizador, sin inicialización desde un detector preentrenado y sin destilación de profesor. Los agentes editaron los pesos neuronales a partir de retroalimentación de desarrollo y rondas de tipo fork-and-flush. Esto lo convierte en un caso de investigación sobre autoría directa de pesos más que en un detector de secretos de producción.

Los tres tamaños son checkpoints distintos, no cuantizaciones de un mismo modelo. Todos usan coeficientes FP32 y no se declara ninguna versión INT4/INT8. El checkpoint por defecto es M, congelado como candidato `uuid2` y evaluado el 6 de noviembre de 2026. La relevancia actual es doble: por un lado, ofrece una alternativa ultraligera para prefiltrar secretos antes de un escáner basado en reglas; por otro, documenta un flujo de creación de redes sin gradientes con resultados medibles sobre CredData.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa feedforward con activaciones ReLU; 5.153 características de entrada y 50 / 443 / 1.189 unidades ocultas para XS / S / M |
| Parametros totales | XS: 257.751; S: 2.283.666; M: 6.129.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los tres checkpoints usan coeficientes FP32 y no se declara INT4/INT8 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Core ML FP32 (`bundle/`), pesos NumPy congelados (`weights.npz`) y frontend Python (`model.py`) |
| Tamano de inferencia | XS: 1.044.930 bytes (1.045 MB); S: 9.166.928 bytes (9.167 MB); M: 24.574.583 bytes (24.575 MB) |
| Tarea | Token-classification: deteccion de ubicaciones de secretos de desarrollador |
| Checkpoints | XS: `r3a`; S: `precision-a-2026-11-04`; M: `uuid2-2026-11-05` |

## Arquitectura y entrenamiento

Cada variante es una red densa de tipo perceptrón multicapa con activaciones ReLU, 5.153 características de entrada y un número creciente de unidades ocultas (50, 443 y 1.189). La salida se interpreta como etiquetado a nivel de token para localizar rangos de línea que contienen secretos. El paquete de inferencia incluye un frontend en Python, los pesos congelados en NumPy y un bundle Core ML en FP32; el conjunto de activos medidos excluye dependencias, documentación, ejemplos y cachés de compilación.

El entrenamiento no siguió el paradigma habitual. Según la model card, los agentes de Mill escribieron y editaron directamente los pesos neuronales usando retroalimentación de desarrollo y rondas fork-and-flush, sin entrenamiento por gradiente, sin ajuste de optimizador, sin inicialización desde un detector preentrenado y sin destilación de profesor. La evaluación se realizó sobre el corpus completo de CredData fijado en la revisión `86a918283f086baf9ca896a892519cd8462dfe0a`, con 11.030 archivos, 337 repositorios y 15.188 ubicaciones positivas anotadas. La métrica principal es el F1 de ubicaciones etiquetadas únicas por rango de línea, no la precisión por token ni el F1 de span exacto.

## Capacidades

- Detección de ubicaciones de secretos de desarrollador en texto, orientada a la redacción posterior de claves de API y credenciales.
- Etiquetado a nivel de token para localizar rangos de línea anotados, con métrica de F1 de ubicaciones etiquetadas.
- Tres perfiles de tamaño con comportamiento y redes distintos, seleccionables mediante `variants.json`.
- Ejecución en Core ML con pesos FP32, pensada para despliegue local y ligero.
- Frontend Python incluido para integración en pipelines propios.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Prefiltrado de secretos en repositorios: usar Blot Mini M como primera pasada sobre diffs o ficheros para marcar rangos de línea candidatos antes de un escáner basado en reglas como Gitleaks, reduciendo el volumen que llega a la herramienta principal.
- Redacción de credenciales en registros: integrar el detector en un pipeline de logging para localizar claves de API antes de enviar trazas a un sistema de observabilidad, aprovechando su tamaño de 24,575 MB en el bundle Core ML.
- Escaneo en el cliente o en el dispositivo: desplegar la variante XS (1,045 MB de activos de inferencia) en aplicaciones locales donde no se quiere enviar código ni texto a un servicio externo.
- Revisión previa a commit en entornos de desarrollo: enganchar el frontend Python a un hook de pre-commit para señalar líneas con posibles secretos antes de que lleguen al repositorio remoto.
- Investigación sobre autoría directa de pesos: utilizar los tres checkpoints como referencia reproducible para estudiar redes escritas sin gradiente y comparar el efecto del tamaño en la detección.
- Evaluación comparativa de detectores: emplear el conjunto fijado de CredData y las métricas publicadas para contrastar el comportamiento de detectores ligeros frente a herramientas de reglas.
- Filtrado en pipelines de clasificación de documentos: aplicar el modelo como etapa de token-classification para aislar fragmentos sensibles en corpus de texto antes de tareas posteriores de análisis.

## Benchmarks y rendimiento

Evaluación sobre CredData completo fijado: 11.030 archivos, 337 repositorios y 15.188 ubicaciones positivas anotadas. Métrica principal: F1 de ubicaciones etiquetadas por rango de línea único.

| Sistema congelado | Precisión | Recall | F1 de ubicaciones etiquetadas | F1 conservador |
|---|---:|---:|---:|---:|
| Blot Mini XS (1,045 MB) | 58,07 % | 43,35 % | 49,64 % | 42,27 % |
| Blot Mini S (9,167 MB) | 71,15 % | 44,07 % | 54,43 % | 50,87 % |
| Blot Mini M (24,575 MB) | 77,49 % | 56,67 % | 65,46 % | 61,77 % |
| Gitleaks 8.30.1 de serie | 85,99 % | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los activos de inferencia medidos son de 1,045 MB (XS), 9,167 MB (S) y 24,575 MB (M) sin comprimir, excluyendo dependencias y cachés.
- GPU recomendadas: no disponible. El formato Core ML sugiere ejecución en hardware Apple, pero la información no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño reducido de los bundles hace plausible la ejecución en hardware de gama baja, pero no se documenta.
- Opciones de despliegue: Core ML mediante el bundle FP32 incluido y frontend Python con pesos NumPy; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 de ubicaciones etiquetadas (CredData) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blot Mini XS | 257.751 | No disponible | 49,64 % | No disponible | Hugging Face, `variants/xs/` |
| Blot Mini S | 2.283.666 | No disponible | 54,43 % | No disponible | Hugging Face, `variants/s/` |
| Blot Mini M | 6.129.296 | No disponible | 65,46 % | No disponible | Hugging Face, raíz del repositorio |
| Gitleaks 8.30.1 | No aplica (basado en reglas) | No aplica | No disponible; precisión del 85,99 % | No disponible en la información proporcionada | Herramienta de código abierto ampliamente distribuida |

La comparación con Gitleaks solo es parcial: la model card aporta la precisión de Gitleaks (85,99 %) pero no su recall ni su F1 en el mismo corpus, por lo que no puede establecerse una comparación completa de rendimiento. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recall es bajo en las tres variantes (43,35 %, 44,07 % y 56,67 %), lo que implica que una parte relevante de secretos anotados no se detecta.
- La variante M, la de mayor F1, sigue por debajo del 66 % en la métrica principal, por lo que no es adecuada como único mecanismo de seguridad.
- Los resultados se han medido sobre datos de desarrollo reutilizados (CredData completo), lo que puede sobreestimar el rendimiento en datos no vistos.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- No se especifica la longitud de contexto ni cómo se trunca el texto de entrada.
- El modelo se ha creado sin entrenamiento por gradiente, lo que limita la evidencia sobre su generalización frente a detectores entrenados de forma convencional.
- No se ofrecen versiones cuantizadas INT4/INT8; el despliegue se limita a FP32 en Core ML y NumPy.
- El repositorio tiene un tamaño de 0,0 GB según Hugging Face y solo 9 descargas, por lo que la validación comunitaria es mínima.
- Riesgo de falsos positivos y negativos en producción; se recomienda combinarlo con reglas y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmarquees/blot-mini
- Variantes XS: https://huggingface.co/pmarquees/blot-mini/tree/main/variants/xs
- Variantes S: https://huggingface.co/pmarquees/blot-mini/tree/main/variants/s
- Raíz del repositorio (M): https://huggingface.co/pmarquees/blot-mini/tree/main
- Metadatos de variantes: https://huggingface.co/pmarquees/blot-mini/blob/main/variants.json
- Mill de Succinct Labs: https://succinctlabs.ai/mill
- Succinct Labs: https://succinctlabs.ai
- Paper referenciado en las etiquetas: arXiv:2610.07447
