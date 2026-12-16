# spidercob/code-risk-classifier

## Resumen

Code Risk Classifier es un modelo de clasificación de texto basado en SetFit y afinado a partir de `sentence-transformers/all-MiniLM-L6-v2`, desarrollado por spidercob (Spidercob). Su función no es detectar secretos desde cero, sino clasificar en cuatro categorías un fragmento de código que un escáner previo (regex o entropía) ya ha marcado como sospechoso: `REAL_SECRET`, `VULNERABLE_LOGIC`, `TEST_MOCK` y `SAFE_CODE`. De este modo actúa como una segunda capa de triaje orientada a reducir falsos positivos.

La relevancia del modelo radica en su enfoque de evaluación: en lugar de partir aleatoriamente filas de un mismo repositorio (lo que infla la precisión por memorización de estilo), los autores retienen repositorios completos. Con datos negativos reales procedentes de unos 1.000 repos de servidores MCP, el modelo reduce los bloqueos de filas benignas entre 5 y 15 veces en cada partición, manteniendo el recall sobre secretos retenidos.

Es un modelo pequeño (22,7 millones de parámetros de pesos completos, repositorio de 0,7 GB) que se ejecuta en CPU, con licencia Apache 2.0 y entrenado exclusivamente sobre texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SetFit sobre transformer BERT (base `sentence-transformers/all-MiniLM-L6-v2`) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (límite del modelo base, con truncado de entradas) |
| Tipos de cuantizacion | no disponible (modelo pequeño; no se documentan cuantizaciones específicas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería SetFit) |

## Arquitectura y entrenamiento

El modelo emplea SetFit, un paradigma de ajuste fino de sentence transformers para clasificación de texto con muy pocos ejemplos por clase. El backbone es `all-MiniLM-L6-v2`, un transformer BERT de 6 capas y 384 dimensiones de embedding, que se ajusta mediante entrenamiento contrastivo (1 época, 10 iteraciones de pares, batch de 16) y un límite de aproximadamente 300 ejemplos por clase.

Los datos de entrenamiento provienen de aplicaciones públicas vulnerables por diseño, corpus de pruebas de escáneres de secretos, archivos de test de GitHub minados para obtener no-secretos realistas, ejemplos sintéticos de relleno y negativos procedentes de un escaneo de unos 1.000 repositorios de servidores MCP. El formato de entrada esperado es `Analyze this <issue_type>: <snippet>`, por lo que debe respetarse ese prefijo en inferencia. La reproducción del entrenamiento y la evaluación agrupada por repositorio están disponibles en los scripts `scripts/train_code_risk_classifier.py` y `scripts/eval_code_risk_grouped.py` del repositorio Spidercob.

## Capacidades

- Clasificación de fragmentos de código en cuatro etiquetas: `REAL_SECRET`, `VULNERABLE_LOGIC`, `TEST_MOCK` y `SAFE_CODE`.
- Reducción de falsos positivos de escáneres de secretos y vulnerabilidades ya ejecutados.
- Devuelve probabilidades por clase mediante `predict_proba`, lo que permite umbrales de decisión ajustables.
- Ejecución en CPU sin necesidad de GPU, apta para pipelines de CI/CD.
- Integración con el escáner DLP de Spidercob y con Spidercob Gateway.
- Soporte de `text-embeddings-inference` y endpoints compatibles según los metadatos del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de texto puro.

## Casos de uso

- Triaje de alertas de escáneres de secretos en CI/CD: tras una detección por regex o entropía, el modelo decide si el hallazgo es un secreto real que debe bloquear el pipeline o un valor de prueba que puede permitirse, reduciendo el ruido en las revisiones.
- Prevención de fugas de credenciales en repositorios públicos: integrado en hooks de pre-commit o en un bot de revisión de pull requests, bloquea commits con claves con apariencia de activas y deja pasar fixtures y ejemplos de documentación.
- Clasificación de hallazgos en plataformas DLP: el modelo puede etiquetar fragmentos extraídos de correos, tickets o logs para distinguir credenciales reales de cadenas de ejemplo antes de escalar a un analista.
- Filtrado de falsos positivos en auditorías de seguridad: en un escaneo masivo de miles de repositorios, el modelo ordena los hallazgos por probabilidad de ser reales, permitiendo priorizar la revisión humana.
- Análisis de código vulnerable en pipelines de análisis estático: la etiqueta `VULNERABLE_LOGIC` permite separar patrones explotables de código seguro cuando el escáner previo solo aporta una señal débil.
- Enriquecimiento de alertas en un gateway de seguridad: Spidercob Gateway puede consultar el modelo para añadir una etiqueta de riesgo y una probabilidad a cada evento, facilitando políticas de bloqueo automático o de revisión manual.
- Detección de secretos en repositorios MCP: el modelo se entrenó con negativos reales de este ecosistema, por lo que es adecuado para auditar servidores MCP antes de desplegarlos.

## Benchmarks y rendimiento

Evaluación con repositorios completos retenidos (no vistos en entrenamiento), comparando modelos entrenados sin y con datos de escaneo de servidores MCP:

| Partición | `REAL_SECRET` retenidos | Recall (sin → con datos MCP) | Filas benignas bloqueadas (sin → con) |
|---|---|---|---|
| 1 | 7 | 100% → 100% | 3,9% → 0,7% |
| 2 | 8 | 100% → 100% | 4,3% → 0,5% |
| 3 | 7 | 100% → 100% | 5,6% → 0,4% |
| 4 | 17 | 94% → 100% | 7,2% → 1,1% |

Como referencia, una partición aleatoria 80/20 por filas arroja aproximadamente un 99,5% de precisión sobre 213 filas de test, cifra que los autores consideran un límite superior que premia la memorización del estilo del repositorio y no la precisión esperada en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo (22,7 millones de parámetros) cabe holgadamente en memoria RAM y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo, pero no es necesario.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos cientos de MB de VRAM libres.
- Opciones de despliegue: SetFit (Python), `text-embeddings-inference` y endpoints compatibles con el Hub; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo comparte backbone con `sentence-transformers/all-MiniLM-L6-v2` (mismo tamaño y contexto de 256 tokens), pero se especializa en clasificación de riesgo en código en lugar de embeddings generales. No hay datos de benchmarks frente a otros clasificadores de seguridad de código.

## Limitaciones y advertencias

- Pocos positivos reales: solo hay unas decenas de secretos etiquetados en los repositorios retenidos, con 7 a 17 por partición; un 100% de recall significa "sin fallos en una muestra pequeña", no una garantía. Las particiones retenidas se solapan, por lo que no son ensayos independientes.
- Etiquetas parcialmente heurísticas: buena parte de los datos se etiquetó con reglas y triaje (ruta de archivo, nombres, contexto), no con revisión humana exhaustiva; las filas del escaneo MCP no contienen secretos activos confirmados. Se debe esperar ruido en las etiquetas.
- Sesgo hacia Python: aproximadamente el 56% de los archivos de entrenamiento con extensión conocida son `.py`; el resto son sobre todo TypeScript, PHP, JavaScript, Ruby y Go (cada uno entre el 2% y el 6%). Otros lenguajes y estilos de código muy distintos están menos cubiertos.
- Solo fragmentos cortos: las entradas se truncan a 256 tokens; debe pasarse la línea más un poco de contexto.
- No es una frontera de seguridad por sí solo: reduce el ruido de un escáner, no lo sustituye. Mantener un escáner determinista delante y revisión humana para cualquier bloqueo en producción.
- Un secreto con apariencia de valor de prueba se pasará por alto (por ejemplo, una clave real en un archivo llamado `test_*.py`).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con las limitaciones anteriores.
- Idioma: entrenado solo en inglés; el prefijo `Analyze this <issue_type>:` debe respetarse para obtener el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spidercob/code-risk-classifier
- Sitio de Spidercob: https://spidercob.com
- Spidercob Gateway: https://github.com/SpiderCob/spidercob-gateway
- Repositorio Spidercob (scripts de entrenamiento y evaluación): https://github.com/SpiderCob
- Librería SetFit: https://github.com/huggingface/setfit
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
