# orqan137/URLGate-Init-0.1-0.5M

## Resumen

URLGate-Init-0.1-0.5M es un clasificador binario de riesgo de URL desarrollado por el usuario orqan137, diseñado como primera barrera de seguridad local para agentes de IA y sistemas que consumen enlaces externos. El modelo resuelve un problema acotado pero critico: decidir si una URL desconocida debe permitirse, marcarse para revision o bloquearse antes de realizar la primera peticion de red, sin depender de DNS, APIs de reputacion ni contenido de la pagina. Su relevancia actual radica en que los agentes autonomos cada vez mas descargan recursos, citan fuentes y llaman a herramientas HTTP, y un filtro previo de bajo coste reduce la exposicion a phishing sin introducir latencia ni fugas de informacion.

Tecnicamente es un modelo muy compacto: 490.945 parametros entrenados desde cero sobre la vista solo-URL del dataset PhreshPhish, empaquetado como un unico archivo ONNX de 1,99 MB. La arquitectura es una CNN temporal dilatada residual a nivel de byte, sin tokenizador externo, lo que permite inferencia en CPU y despliegue junto a un agente existente sin cargar un LLM de seguridad. El autor reporta un average precision de 0,9700 y un P@R=0,9 de 0,9383 sobre el protocolo oficial completo de PhreshPhish.

No es un verificador de sitios en vivo ni un sustituto de controles de red: aprende patrones estadisticos de bytes de URLs etiquetadas y no puede observar redirecciones, TLS, edad de dominio ni inteligencia de amenazas actual. Se distribuye con licencia Apache 2.0, junto con un arnes de politicas y una skill para agentes compatibles con SKILL.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN temporal dilatada residual a nivel de byte (byte-level residual dilated temporal CNN), entrenada desde cero |
| Parametros totales | 490.945 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de URL con truncado indicado por el campo `truncated`) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX de 1,99 MB; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (operacion a nivel de byte, independiente de idioma natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), ejecutado con onnxruntime |

## Arquitectura y entrenamiento

El modelo es una red convolucional temporal dilatada con conexiones residuales que opera directamente sobre los bytes de la URL, sin tokenizador ni vocabulario externo. Esta eleccion elimina la descarga de artefactos adicionales y permite clasificar cadenas arbitrarias, incluidas URLs con caracteres poco frecuentes o codificaciones exoticas. Los 490.945 parametros se entrenaron desde cero sobre la vista de entrenamiento solo-URL de PhreshPhish; el autor indica explicitamente que no es un checkpoint renombrado de URLBERT ni de PhishScout, que se usan unicamente como lineas base de evaluacion.

El entrenamiento se realizo sobre URLs etiquetadas como phishing y benignas, aprendiendo patrones estadisticos de bytes. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables en un clasificador de este tipo). Como innovaciones destacables, el paquete incluye una capa opcional de calibracion consciente de la tasa base: si se proporciona una tasa de phishing medida en el despliegue, devuelve una distribucion `{benign, phish}` bajo ese prior en lugar de presentar la puntuacion de entrenamiento balanceado como probabilidad universal. Tambien incorpora un contrato de decision en dos capas: la puntuacion neuronal produce `model_policy` y guardrails transparentes pueden elevar un destino ambiguo a `warn`.

## Capacidades

- Clasificacion de riesgo de URLs en tres niveles de politica: `allow`, `warn` y `block`.
- Puntuacion de ranking (`risk_score`) util para priorizar revision, no calibrada como probabilidad por defecto.
- Calibracion opcional bajo una tasa base de phishing declarada por el operador (`--base-rate`).
- Inspeccion completamente offline: cero peticiones de red, sin DNS, HTTP, API de reputacion ni telemetria.
- Inferencia en CPU sin GPU, adecuada como etapa siempre activa en entornos restringidos o compartidos.
- Integracion con agentes mediante el arnes de politicas y la skill `skills/url-gate-preflight/` compatible con SKILL.md.
- Capacidad multilingue: no aplica como capacidad linguistica; al operar sobre bytes, procesa URLs con cualquier juego de caracteres.
- No soporta tool calling ni function calling como tal; su funcion es ser llamada como herramienta de preflight por otro agente.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Preflight en agentes con acceso a red: antes de que un agente ejecute una herramienta HTTP o de navegacion, URLGate clasifica la URL y devuelve `allow`, `warn` o `block`, evitando que el agente contacte dominios sospechosos en el primer salto.
- Ingesta de RAG y citas: en pipelines que descargan documentos o resuelven referencias de busqueda, el modelo filtra URLs de fuentes antes de la descarga, reduciendo el riesgo de incorporar contenido de dominios de phishing al indice vectorial.
- Proteccion de clientes de correo y mensajeria: integrado como etapa local, marca enlaces entrantes antes de que el usuario o un bot los abra, sin enviar la URL a servicios externos y preservando la privacidad del destinatario.
- Descargadores y scrapers automatizados: como primer filtro en colas de descarga, descarta URLs con alta puntuacion de riesgo antes de consumir ancho de banda, proxies o cuotas de API.
- Entornos air-gapped o con requisitos de soberania: al no requerir red ni telemetria, es adecuado para despliegues donde no se permite consultar APIs de reputacion externas.
- Puerta de revision humana: con la politica `warn`, el modelo deriva destinos ambiguos a confirmacion del usuario o a un escaner de contenido mas lento, actuando como capa de triaje de bajo coste.
- Evaluacion de enlaces en herramientas de productividad: plugins de navegador o asistentes de documentacion pueden puntuar URLs pegadas por el usuario antes de generar una vista previa o una peticion.

## Benchmarks y rendimiento

| Metrica | Protocolo | Valor |
|---|---|---|
| Average precision (AP) | PhreshPhish oficial, conjunto completo | 0,9700 |
| Precision con recall = 0,9 (P@R=0,9) | PhreshPhish oficial, conjunto completo | 0,9383 |
| AP a tasa base de phishing del 0,05% | Protocolo con roles controlados por fuga | 0,4274 |
| AP a tasa base del 0,05%, linea base hashing lineal (1,05M pesos) | Mismo protocolo | 0,3408 |

El autor reporta que, en el escenario de evento raro (0,05% de phishing), el modelo mejora el AP de 0,3408 a 0,4274 frente a un modelo lineal de hashing de caracteres con 1,05M de pesos. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo ONNX ocupa 1,99 MB y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. No se documentan aceleraciones GPU especificas.
- Cabe en cualquier GPU consumer, pero no es necesario usarla.
- Opciones de despliegue: onnxruntime con Python (`pip install numpy onnxruntime`), invocacion directa mediante `inference.py` o integracion como modulo `URLGate` en un pipeline existente. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador ONNX de este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la ausencia de tokenizador o red, se espera una latencia muy baja en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| URLGate-Init-0.1-0.5M | 490.945 | Bytes de URL | CNN temporal dilatada, ONNX offline | Apache 2.0 | Hugging Face |
| URLBERT | no disponible | Texto de URL tokenizado | Transformer tipo BERT, linea base de evaluacion | no disponible | no disponible |
| PhishScout | no disponible | URL | Linea base de evaluacion citada por el autor | no disponible | no disponible |
| Modelo hashing lineal de caracteres | 1.05M pesos | Caracteres de URL | Regresion lineal con hashing | no disponible | no disponible |

El autor posiciona URLGate frente a URLBERT, PhishScout y un modelo lineal de hashing como lineas base, pero no se detallan en la informacion disponible sus parametros, contextos ni licencias. En la serie URLGate existen ademas variantes como URLGate-Static-0.1-Hybrid (URL + snapshot HTML no ejecutable) y Kanana-URLGate-Decide-3B (capa de decision con interfaz de probabilidad tipada), sin datos comparativos adicionales.

## Limitaciones y advertencias

- Es un clasificador de riesgo sobre la cadena de la URL, no un verificador de sitios en vivo: no observa redirecciones, DNS, TLS, contenido de pagina, edad de dominio, compromiso de sitios legitimos ni inteligencia de amenazas actual.
- `risk_score` es una senal de ranking, no una probabilidad calibrada; interpretarlo como probabilidad sin la capa de calibracion por tasa base es incorrecto.
- `allow` solo significa que la puerta local no supero un umbral; nunca implica que el sitio sea seguro o este verificado.
- Riesgo de alucinacion en sentido estadistico: puede clasificar como benignas URLs de phishing novedosas que no compartan patrones de bytes aprendidos, y como sospechosas URLs legitimas con estructuras atipicas.
- No sustituye el manejo de redirecciones, el sandboxing, la autenticacion ni la inspeccion de contenido de los sistemas existentes.
- No se documentan sesgos especificos ni cobertura linguistica o geografica del dataset de entrenamiento; la evaluacion se limita al protocolo PhreshPhish.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al dataset de evaluacion.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, y su creacion figura en 2026-11-13; conviene tratar los resultados como no replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- Listado de modelos del autor: https://huggingface.co/orqan137
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Paper de referencia citado en los tags (arXiv:2507.10854): https://arxiv.org/abs/2507.10854
- README en coreano: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M/blob/main/README_KO.md
