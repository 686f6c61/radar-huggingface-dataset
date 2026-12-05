# orqan137/URLGate-Init-0.1-0.5M-Legacy

## Resumen

URLGate-Init-0.1-0.5M-Legacy es un clasificador de riesgo de URLs diseñado específicamente como primera barrera de seguridad para agentes autónomos y pipelines que consumen enlaces no confiables. Lo desarrolla el usuario independiente orqan137 y está entrenado desde cero sobre la vista URL-only del dataset PhreshPhish. Su propuesta diferencial es operar sin ninguna petición de red: no consulta DNS, no resuelve redirecciones, no llama a APIs de reputación ni envía telemetría, de modo que puede evaluar una URL antes de que el sistema la contacte o la divulgue a terceros.

Técnicamente es una CNN temporal dilatada residual de nivel de byte (ByteTCN) con 490.945 parámetros entrenables, empaquetada como un único archivo ONNX de 1,99 MB. No usa tokenizador externo ni GPU: la inferencia corre en CPU, lo que permite mantenerla siempre activa junto a un agente sin cargar un LLM de seguridad. El repositorio es una copia archivada del layout de paquete original de URLGate Init v0.1, conservada por reproducibilidad; las integraciones nuevas deben partir de `URLGate-Init-0.1-0.5M`.

El modelo se posiciona explícitamente como un clasificador de cadenas de URL, no como un verificador de sitios en vivo. Devuelve una puntuación de riesgo (`risk_score`) que es una señal de ranking, no una probabilidad calibrada, y una política de tres niveles (`allow`, `warn`, `block`) que combina la salida neuronal con guardarraíles transparentes. Es relevante ahora porque los agentes que navegan y descargan recursos necesitan un filtro previo barato y local antes de exponerse a contenido malicioso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN temporal dilatada residual de nivel de byte (ByteTCN), entrenada desde cero |
| Parámetros totales | 490.945 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: cadena de URL; el campo `truncated` indica truncamiento) |
| Tipos de cuantización | no disponible (se distribuye un único `model.onnx` de 1,99 MB) |
| Idiomas soportados | no disponible (clasificación sobre bytes de URL, independiente del idioma del texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), ejecutado con onnxruntime |

## Arquitectura y entrenamiento

El modelo es una red convolucional temporal dilatada con conexiones residuales que opera directamente sobre los bytes de la URL, sin tokenizador. Esta elección elimina la dependencia de un vocabulario descargable y permite procesar cadenas arbitrarias, incluidas aquellas con caracteres poco frecuentes o codificaciones raras. El autor indica explícitamente que no es un checkpoint renombrado de URLBERT ni de PhishScout: se entrenó desde cero sobre la vista de entrenamiento solo-URL de PhreshPhish.

El conjunto de datos es `phreshphish/phreshphish`, y la métrica objetivo declarada es average precision (AP). La model card enfatiza que los resultados se presentan bajo roles controlados contra fuga de datos y que se reporta el rendimiento a una tasa base de phishing del 0,05 %, en lugar de ocultarlo tras una puntuación de test balanceada. Como referencia comparativa, el propio ByteTCN mejora la AP a 0,05 % de 0,3408 a 0,4274 frente a un modelo lineal de hashing de caracteres con 1,05 M de pesos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

Una innovación destacable es la capa opcional de calibración consciente de la tasa base: si el despliegue conoce su tasa de phishing medida, puede solicitar una distribución `{benign, phish}` bajo ese prior en lugar de interpretar la salida de entrenamiento balanceado como probabilidad universal. Además, el paquete incluye un arnés de políticas y un archivo `SKILL.md` para agentes compatibles.

## Capacidades

- Clasificación de riesgo de URLs de phishing y maliciosas a partir exclusivamente de la cadena de la URL.
- Salida estructurada en JSON con `risk_score`, `model_policy`, `policy`, `policy_reasons`, `truncated` y `observations`.
- Política de decisión en tres niveles (`allow`, `warn`, `block`) con guardarraíles transparentes que pueden elevar un destino ambiguo a `warn`.
- Calibración opcional bajo una tasa base de despliegue declarada por el usuario (`--base-rate`).
- Inspección sin red: cero peticiones DNS, HTTP, APIs de reputación o telemetría durante la evaluación.
- Inferencia en CPU sin GPU y sin descarga de tokenizador.
- Integración como skill para agentes compatibles con `SKILL.md`, con instrucciones sobre cuándo comprobar y cómo actuar ante cada política.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión, audio ni capacidades multilingües de comprensión; es un clasificador binario/de ranking, no un modelo generativo.

## Casos de uso

- Preflight en agentes con navegación web: instanciar un `URLGate` al arrancar el proceso y llamar a `inspect()` antes de cada petición HTTP externa, de modo que una URL `block` detenga la acción antes de contactar el destino.
- Ingesta de RAG y citas: filtrar los enlaces extraídos de documentos o resultados de búsqueda antes de descargarlos, evitando incorporar contenido de dominios sospechosos al índice vectorial.
- Descargadores y fetchers automatizados: colocar el gate delante de la cola de descargas para que las URLs `warn` pasen a un escaneo más lento de reputación o contenido, y las `block` requieran revisión explícita.
- Entornos con recursos restringidos: al ocupar 1,99 MB y correr en CPU, encaja como primera etapa siempre activa en contenedores pequeños o entornos compartidos donde no cabe un LLM de seguridad.
- Protección de la privacidad del enlace: al no emitir peticiones ni telemetría, permite evaluar una URL sensible antes de divulgarla a un servicio externo de reputación.
- Enriquecimiento de pipelines SOC o de correo: puntuar en lote las URLs de mensajes y adjuntos para priorizar la revisión humana según `risk_score` y la política resultante.
- Integración en clientes HTTP de agentes: envolver la función de petición externa con un chequeo previo que devuelva `{"action": "stop"}` cuando la política sea `block`.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Parámetros | 490.945 |
| Tamaño del modelo ONNX | 1,99 MB |
| PhreshPhish official full AP | 0,9700 |
| PhreshPhish official full P@R=0,9 | 0,9383 |
| AP a tasa base de phishing 0,05 % (ByteTCN) | 0,4274 |
| AP a tasa base de phishing 0,05 % (baseline hashing lineal, 1,05 M pesos) | 0,3408 |
| Peticiones de red durante la inspección | 0 |

No se han publicado en la información disponible resultados comparativos frente a MMLU, HumanEval, GSM8K ni otros benchmarks de modelos generativos, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX de 1,99 MB se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, pero no la aprovecha; el despliegue típico es CPU-only.
- Opciones de despliegue: onnxruntime (librería declarada), con el script `inference.py` incluido y la clase `URLGate` para uso programático.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja por URL, pero no se aportan cifras medidas.
- Dependencias: `requirements.txt` del repositorio; sin descarga de tokenizador.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | AP (full) | AP a 0,05 % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| URLGate-Init-0.1-0.5M-Legacy | 490.945 | ByteTCN sobre bytes de URL, sin red | 0,9700 | 0,4274 | Apache 2.0 | Hugging Face (ONNX) |
| Baseline hashing lineal de caracteres | 1.050.000 | Hashing lineal de caracteres | no disponible | 0,3408 | no disponible | baseline de evaluación |
| URLBERT | no disponible | Modelo tipo BERT sobre URL | no disponible | no disponible | no disponible | baseline de evaluación |
| PhishScout | no disponible | Clasificador de phishing | no disponible | no disponible | no disponible | baseline de evaluación |

Los tres últimos se citan en la model card únicamente como baselines de evaluación, sin especificaciones públicas en la información disponible.

## Limitaciones y advertencias

- No es un verificador de sitios en vivo: no observa redirecciones, DNS, TLS, contenido de página, antigüedad del dominio, compromiso de sitios legítimos ni inteligencia de amenazas actual.
- `risk_score` es una señal de ranking, no una probabilidad calibrada; interpretarlo como probabilidad requiere la capa opcional de calibración con una tasa base medida.
- `allow` significa únicamente que la cadena de URL no superó un umbral local; nunca implica que el sitio sea seguro o esté verificado.
- No sustituye el manejo de redirecciones, el sandboxing, la autenticación ni la inspección de contenido de los sistemas existentes.
- Puede sufrir deriva frente a patrones de phishing nuevos que no estén representados en los datos de entrenamiento.
- El repositorio está archivado como Legacy; no recibirá actualizaciones y las integraciones nuevas deben usar `URLGate-Init-0.1-0.5M`.
- No se documentan sesgos específicos ni cobertura por idioma; al operar sobre bytes de URL, la noción de idioma no aplica del mismo modo que en modelos de texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset PhreshPhish para obligaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M-Legacy
- Versión recomendada para nuevas integraciones: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- Índice de la serie URLGate: https://huggingface.co/orqan137
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Paper de referencia (arXiv:2507.10854): https://arxiv.org/abs/2507.10854
