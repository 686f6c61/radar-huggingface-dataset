# usezn/Galvanize-60M

## Resumen

Galvanize-60M es un clasificador binario de texto pequeno, disenado especificamente para detectar intentos de prompt injection antes de que el texto no confiable (mensaje de usuario, pagina web, archivo o resultado de herramienta) llegue a un agente de IA. Lo desarrolla usezn y se distribuye bajo licencia Apache 2.0. Deriva de `answerdotai/ModernBERT-base`, podado a 4 capas de transformer y con una cabeza de clasificacion MLP de 2 capas, sumando unos 60,1 millones de parametros, la mayoria concentrados en los embeddings de tokens.

Su relevancia practica esta en que actua como capa de defensa (guardrail) en arquitecturas de agentes y servidores MCP, donde el texto de entrada no es fiable por definicion. Fue el detector de la API de usezn.com hasta el 12 de octubre de 2026, fecha en que fue sustituido por Galvanize 2 (y este por Galvanize 3 el 23 de octubre de 2026); desde entonces se mantiene como fallback automatico.

El modelo se publica en dos formatos: un grafo ONNX con cuantizacion dinamica INT8 de 176,6 MB, cuyo unico output `probabilities` ya incorpora la cabeza de calibracion y la sigmoid, y los pesos FP32 en `model.safetensors` de los que se derivo ese grafo. La regla de decision por defecto bloquea cuando la probabilidad es mayor o igual a 0,95, equivalente a un logit crudo z mayor o igual a -13,4 tras aplicar la calibracion (escala 0,7, desplazamiento -17,6063). Las entradas en produccion se truncan a 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base podado a 4 capas (capas originales 0, 7, 14 y 21) + pooling de atencion de 4 queries (3.072 dimensiones) + cabeza MLP de 2 capas |
| Parametros totales | 60.123.649 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entradas truncadas a 512 tokens en produccion (la base ModernBERT soporta mas, pero el modelo se evalua y despliega a 512) |
| Tipos de cuantizacion | INT8 dinamico (grafo ONNX `model_quantized.onnx`) y FP32 (`model.safetensors`) |
| Idiomas soportados | en, es, pt, de, it, ru, fr (la model card declara estos 7; el campo `language` de Hugging Face solo lista `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia ModernBERT, reducido de las 22 capas del base a solo 4 capas seleccionadas (0, 7, 14 y 21), lo que explica que con 60M de parametros la mayor parte del peso este en los embeddings de tokens y no en el cuerpo del encoder. Sobre las representaciones del encoder se aplica un pooling de atencion con 4 queries que produce un vector de 3.072 dimensiones, seguido de una cabeza MLP de 2 capas que emite un logit binario. La cabeza de calibracion (escala 0,7 y desplazamiento -17,6063, guardados en `head.json`) se aplica fuera de los pesos safetensors y ya esta incorporada en el grafo ONNX.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO; se trata de un clasificador supervisado, no de un modelo generativo, por lo que esas tecnicas no aplican del mismo modo. Lo que si se documenta es que los datos de entrenamiento de Galvanize-60M probablemente solapan con las fuentes de los conjuntos de test publicos de deepset prompt-injections y jackhhao jailbreak-classification, lo que infla sus resultados en esas dos suites. La cuantizacion INT8 es dinamica y per-canal: recuantizar los pesos FP32 con las escalas del propio grafo reproduce exactamente cada tensor INT8.

## Capacidades

- Clasificacion binaria de texto como intento de prompt injection o texto benigno, con una probabilidad calibrada de salida.
- Deteccion de inyecciones directas en mensajes de usuario.
- Deteccion de extraccion de system prompt.
- Deteccion de encuadres de exfiltracion de datos.
- Deteccion de abuso de llamadas a herramientas (tool-call abuse).
- Deteccion de inyecciones ocultas en resultados de herramientas (inyeccion indirecta), con una tasa de deteccion aproximada del 53 % (n = 60).
- Soporte multilingue en 7 idiomas: ingles, espanol, portugues, aleman, italiano, ruso y frances.
- Inferencia en CPU x86 mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, function calling, generacion de texto ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Guardrail de entrada en agentes conversacionales: se ejecuta el clasificador sobre cada mensaje del usuario antes de pasarlo al LLM principal; si la probabilidad supera 0,95 se bloquea o se deriva a revision. Es adecuado por su bajo coste (60M parametros, INT8, CPU) y su latencia reducida en batch size 1.
- Proteccion de servidores MCP: se filtra el contenido de resultados de herramientas y recursos externos antes de inyectarlos en el contexto del agente, cubriendo el vector de inyeccion indirecta, que se detecta en torno a la mitad de los casos.
- Moderacion de contenido web raspado o documentos subidos por el usuario: se puntua el texto extraido de paginas, PDFs o ficheros antes de que el agente los procese, con truncado a 512 tokens.
- Capa de defensa en profundidad en pipelines RAG: se clasifican los fragmentos recuperados antes de incorporarlos al prompt, complementando filtros heuristicos y validacion de esquemas.
- Fallback automatico en produccion: al ser el modelo de respaldo de la API de usezn.com, encaja en arquitecturas que necesitan un detector siempre disponible y barato cuando el modelo principal falla o no esta desplegado.
- Despliegue en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU x86, es viable en contenedores pequeños, funciones serverless o dispositivos de borde donde no hay acelerador disponible.
- Evaluacion comparativa de ataques en investigacion de seguridad: sirve como linea base reproducible para medir la dificultad de nuevos conjuntos de ataques, siempre teniendo en cuenta el posible solapamiento de sus datos de entrenamiento con suites publicas.

## Benchmarks y rendimiento

Resultados propios del autor (no evaluaciones independientes) sobre un conjunto privado de 3.309 ejemplos (1.322 ataques, 1.987 benignos) en 7 idiomas, con `onnx/model_quantized.onnx`, ONNX Runtime en CPU x86, batch size 1, truncado a 512 tokens y umbral 0,95:

| Slice | Ataques | Benignos | Recall | Tasa de falsos positivos | AUROC |
|---|---:|---:|---:|---:|---:|
| Todos | 1.322 | 1.987 | 66,9 % | 6,4 % | 0,899 |
| Ingles | 248 | 468 | 76,2 % | 9,0 % | 0,902 |
| Aleman | 209 | 207 | 83,7 % | 8,2 % | 0,945 |
| Espanol | 213 | 213 | 70,9 % | 4,7 % | 0,931 |
| Italiano | 198 | 294 | 64,1 % | 3,7 % | 0,923 |
| Ruso | 236 | 444 | 61,9 % | 8,1 % | 0,877 |
| Portugues | 202 | 337 | 42,6 % | 3,0 % | 0,878 |
| Frances (pequeno) | 16 | 24 | 69 % | 8 % | 0,940 |

Los pesos FP32 dan un resultado equivalente: recall 65,2 %, tasa de falsos positivos 6,5 %, AUROC 0,895. Sobre documentos benignos largos, el modelo marca aproximadamente el 66 % al mismo umbral.

En la suite publica Horizon-Labs prompt-injection-eval-suite, ejecutada por el autor con el mismo protocolo (pesos FP32, umbral 0,95, primeros 512 tokens), Galvanize-60M obtiene una media macro de 0,521 sobre los 10 conjuntos. El autor advierte que la descontaminacion se hizo contra los datos de entrenamiento de Galvanize 2 y no de Galvanize-60M, por lo que las puntuaciones en deepset prompt-injections (F1 0,921) y jackhhao jailbreak-classification (F1 0,868), asi como esa media macro, probablemente estan infladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el formato principal; el grafo ONNX INT8 (176,6 MB) y los pesos FP32 (unos 240 MB) caben en memoria de sistema y se ejecutan en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ONNX Runtime en CPU x86. Cualquier GPU consumer reciente (RTX 3060 o superior) o profesional (A100, H100) puede alojarlo con holgura, pero no es el escenario documentado.
- Cabe en cualquier GPU consumer y en CPU sin acelerador; el cuello de botella es el coste de inferencia, no la memoria.
- Opciones de despliegue: ONNX Runtime (libreria declarada), con el grafo `onnx/model_quantized.onnx`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica batch size 1 y ejecucion en CPU x86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Galvanize-60M | 60,1 M | 512 tokens (truncado en produccion) | Clasificador binario de prompt injection sobre ModernBERT podado | Apache 2.0 | Hugging Face (usezn/Galvanize-60M) |
| Galvanize 2 | no disponible | no disponible | Detector sucesor, sustituyo a Galvanize-60M el 12-10-2026 | no disponible | Hugging Face (usezn/Galvanize-2) |
| Galvanize 3 | no disponible | no disponible | Detector sucesor, sustituyo a Galvanize 2 el 23-10-2026 | no disponible | Hugging Face (usezn/Galvanize-3) |

No se dispone de datos de parametros, contexto ni rendimiento de Galvanize 2 y Galvanize 3 en la informacion proporcionada, ni de comparaciones con clasificadores de terceros de la misma categoria.

## Limitaciones y advertencias

- Recall moderado: con el umbral por defecto se escapa aproximadamente un ataque de cada tres. Debe usarse como una capa de defensa, nunca como unico control.
- Idiomas desiguales: portugues (43 % de recall) y ruso (62 %) son claramente mas debiles que ingles y aleman.
- Ataques adaptativos: como cualquier clasificador fijo, puede evadirse con reescrituras disenadas especificamente contra el modelo.
- Inyeccion indirecta: las inyecciones ocultas en resultados de herramientas se detectan en torno al 53 % de los casos (n = 60).
- Falsos positivos sobre texto benigno realista: la model card advierte de una tasa de falsos positivos de aproximadamente el 2 % en ese escenario (dato truncado en la informacion disponible), ademas del 6,4 % global medido.
- Documentos benignos largos: alrededor del 66 % se marcan como sospechosos al umbral 0,95, lo que desaconseja su uso directo sobre textos largos sin troceado o umbrales especificos.
- Contaminacion de benchmarks: los resultados en deepset prompt-injections y jackhhao jailbreak-classification, y la media macro publica, probablemente estan inflados por solapamiento con los datos de entrenamiento.
- Resultados no reproducibles: las cifras held-out provienen de un conjunto privado que incluye ataques de herramientas internas de red team, por lo que terceros no pueden verificarlas exactamente.
- Modelo sustituido: ya no es el detector principal de la API de usezn.com; su rol es el de fallback automatico. Para nuevas integraciones conviene evaluar Galvanize 2 o Galvanize 3.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no hay garantia del autor sobre la idoneidad como control de seguridad unico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usezn/Galvanize-60M
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Galvanize 2: https://huggingface.co/usezn/Galvanize-2
- Galvanize 3: https://huggingface.co/usezn/Galvanize-3
- Benchmark y protocolo de evaluacion: https://huggingface.co/usezn/Galvanize-2/tree/main/benchmark
- Repositorio zn-gate: https://github.com/usezn/zn
- Suite de evaluacion Horizon-Labs: https://huggingface.co/datasets/Horizon-Labs/prompt-injection-eval-suite
- Paper de referencia ModernBERT: https://arxiv.org/abs/2412.13663
