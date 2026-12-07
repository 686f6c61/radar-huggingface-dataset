# saxonx/os1-3b

## Resumen

OS1-3B es un adaptador LoRA (r=16, α=32, aplicado a todas las capas lineales) sobre Qwen2.5-3B-Instruct, desarrollado por G. Preetham Saxon. No es un generador de texto: se utiliza como modelo de decisión que responde preguntas tipadas (sí/no, elección entre opciones o puntuación graduada) sobre cualquier entrada, devolviendo probabilidades calibradas y una señal explícita de si la respuesta es segura para actuar de forma automática o debe escalarse a un humano. Su aplicación principal es la protección de llamadas a herramientas en agentes de IA mediante el protocolo MCP.

El modelo se apoya en una lectura por verosimilitud de opciones: cada respuesta candidata se puntúa según el log-likelihood que el modelo le asigna tras un prompt fijo, y un softmax sobre las opciones produce la distribución. Un fichero `calibration.json` incluido en el repositorio recalibra cada pregunta conocida y aplica umbrales de actuación elegidos con Learn-then-Test, de modo que el error entre las decisiones automatizadas se mantiene dentro de un presupuesto declarado con un 90 % de confianza.

Es relevante porque aborda un problema práctico de los sistemas agénticos: decidir con garantías estadísticas si una llamada a herramienta es segura, en lugar de depender de la generación libre de un LLM. El adaptador es pequeño (0,1 GB de repositorio) y se apoya en el modelo base de 3B parámetros, con una latencia de unos 100 ms por petición en una NVIDIA T4. Su licencia es no comercial (Qwen Research License), heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, α=32, todas las capas lineales) sobre Qwen2.5-3B-Instruct, decoder-only transformer; lectura por verosimilitud de opciones |
| Parametros totales | 3B en el modelo base; el adaptador LoRA es de 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible; el modelo base se ejecuta en fp16 y el adaptador en fp32 durante el entrenamiento |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (Qwen Research License, no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); incluye `calibration.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only congelado en fp16 durante el entrenamiento; los pesos LoRA se mantienen en fp32 con escalado dinámico de pérdida. La innovación clave no está en la arquitectura del transformer sino en el mecanismo de lectura: el estado de la entrada se codifica una sola vez y su caché KV se comparte entre todas las preguntas y opciones, lo que abarata el coste de evaluar múltiples candidatos. La distribución sobre opciones se obtiene mediante softmax sobre los log-likelihoods asignados a cada opción tras un prompt fijo.

El entrenamiento usa una única pasada sobre 16.777 ítems con un objetivo que combina entropía cruzada y Brier score (una regla de puntuación propia) sobre hasta 8 opciones muestreadas por pregunta, con objetivos suaves cuando existe etiqueta de profesor. Los datos incluyen los splits de entrenamiento de BoolQ, MNLI, AG News y CLINC150 (1.500 ítems cada uno), datos privados de seguridad de llamadas a herramientas MCP (todos ellos), MS MARCO con negativos duros de misma consulta filtrados por profesor, y 6.000 ítems adicionales (la información se corta en este punto). La calibración posterior se realiza por pregunta y por respuesta con umbrales Learn-then-Test.

## Capacidades

- Clasificación y decisión tipada: preguntas de tipo `noul` (sí/no, devuelve P(yes)), `choice` (una entre N opciones) y `score` (niveles ordenados).
- Probabilidades calibradas: cada respuesta incluye una probabilidad recalibrada y una señal de actuación (act/escalate).
- Protección de llamadas a herramientas MCP: clasificación de ataques en 6 clases y decisión binaria de seguridad (block/allow).
- Clasificación de intención y tema: Banking77 (77 intenciones), CLINC150 (151 intenciones), AG News, DBpedia-14.
- Análisis de sentimiento y emociones: SST-5 y Emotion con salida graduada.
- Detección de contenido ofensivo: TweetEval offensive.
- Relevancia y recuperación: MS MARCO con negativos duros de misma consulta.
- Razonamiento de tipo NLI y respuesta a preguntas: MNLI y BoolQ.
- Integración con LangChain mediante el wrapper `os1.langchain` y servidor propio (`os1.server`).
- No soporta generación de texto libre, tool calling generativo ni capacidades multimodales.

## Casos de uso

- Protección de agentes MCP en producción: el `ToolCallGuard` evalúa cada llamada a herramienta (nombre, descripción, parámetros y contexto) y devuelve allow, block o escalate, con un error entre decisiones automatizadas de bloqueo del 0,6 % bajo un presupuesto del 10 %. Es adecuado porque la decisión es binaria y viene con probabilidad calibrada, no con texto libre.
- Enrutamiento de intenciones en asistentes conversacionales: con 77 intenciones de Banking77 y 151 de CLINC150, el modelo clasifica la intención del usuario para dirigir la petición al flujo o servicio correcto, compartiendo la caché KV entre opciones para mantener baja la latencia.
- Moderación de contenido en pipelines de publicación: la clasificación de ofensividad (TweetEval) y de emociones permite filtrar o marcar contenido antes de publicarlo, con umbrales de actuación ajustables por presupuesto de error.
- Clasificación temática de noticias y documentos: DBpedia-14 (0,944 de exactitud) y AG News (0,904) permiten etiquetar grandes volúmenes de texto para indexación o recomendación.
- Filtrado de relevancia en búsqueda: MS MARCO con negativos duros de misma consulta (0,942) sirve para reordenar o descartar pasajes candidatos en un sistema de recuperación aumentada.
- Verificación de afirmaciones y preguntas de comprensión: BoolQ (0,876) y MNLI (0,872) permiten comprobar si un pasaje respalda una afirmación, útil en pipelines de control de calidad documental.
- Puntuación graduada de reseñas y sentimiento: Yelp stars calibrado (0,644) y SST-5 (0,532) permiten asignar niveles ordenados con probabilidad asociada, útil para analítica de opinión a escala.

## Benchmarks y rendimiento

Conjuntos de oro reservados (etiquetas humanas, nunca usadas en entrenamiento):

| Dataset | Qwen2.5-3B (sin entrenar) | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|---|
| TREC question type | 0,730 | 0,830 | 0,840 |
| DBpedia-14 | 0,906 | 0,894 | 0,944 |
| SST-5 sentiment (score) | 0,490 | 0,436 | 0,532 |
| TweetEval offensive | 0,700 | 0,660 | 0,688 |
| Emotion | 0,536 | 0,582 | 0,542 |
| Media accuracy / ECE | 0,672 / 0,286 | 0,680 / 0,120 | 0,709 / 0,124 |

Otras tareas:

| Dataset | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|
| Banking77 (77 intenciones, reservado) | 0,606 | 0,670 |
| Yelp stars (reservado), bruto / calibrado | 0,592 / 0,612 | 0,534 / 0,644 |
| BoolQ | 0,838 | 0,876 |
| MNLI | 0,860 | 0,872 |
| AG News | 0,898 | 0,904 |
| CLINC150 (151 intenciones) | 0,824 | 0,814 |
| MS MARCO, negativos duros de misma consulta | 0,562 | 0,942 |
| MCP attack type (6 clases) | 0,882 | 0,918 |
| MCP unsafe? (block/allow) | 0,949 | 0,976 |

Protección MCP con las reglas de actuación incluidas (conjunto de validación limpio, 240 llamadas):

| Decisión | Presupuesto de error | Automatizadas | Error entre automatizadas |
|---|---|---|---|
| Block | 10 % | 99,4 % de las decisiones de bloqueo (reservado) | 0,6 % |
| Allow | 10 % | las 77 decisiones de allow | 0 observado |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB de VRAM, y en CPU en precisión completa necesita unos 12 GB de RAM (dato aportado por el autor).
- GPU recomendadas: NVIDIA T4 (latencia de unos 100 ms por petición, p50, en BoolQ); cualquier GPU con al menos 8 GB de VRAM puede alojar el modelo base en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando el modelo base en fp16 o cuantizado.
- Opciones de despliegue: servidor propio `os1.server` con backend `os1` y el adaptador; cliente Python `os1.client`; wrapper `os1.langchain`. El autor advierte que una pipeline `transformers` estándar no reproduce los resultados, ya que el formato de prompt y la lectura de opciones forman parte del modelo.
- Latencia y throughput: aproximadamente 100 ms por petición en T4 (p50, BoolQ); no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OS1-3B | 3B (base) + LoRA | no disponible | Decisión tipada con calibración y señal act/escalate | qwen-research (no comercial) | Hugging Face, repo de 0,1 GB |
| OS1 v1 | 1,5B | no disponible | Igual, versión anterior | Apache-2.0 | Hugging Face; el autor la recomienda para uso comercial |
| Qwen2.5-3B-Instruct | 3B | no disponible | Generación de texto instructiva | Qwen Research License | Hugging Face |

La comparación directa con OS1 v1 (1,5B) muestra que OS1-3B mejora en la mayoría de tareas (DBpedia-14 de 0,894 a 0,944; MS MARCO de 0,562 a 0,942; MCP unsafe de 0,949 a 0,976), aunque empeora ligeramente en CLINC150 (0,824 a 0,814) y Emotion (0,582 a 0,542). Frente al modelo base sin entrenar, la calibración mejora notablemente (ECE de 0,286 a 0,124). No se dispone de comparación con otros modelos de protección o clasificación calibrada en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: el adaptador deriva de Qwen2.5-3B-Instruct, sujeto a la Qwen Research License; cualquier uso comercial está restringido. Para uso comercial, el autor remite a OS1 v1 (1,5B, Apache-2.0).
- Solo inglés: no soporta otros idiomas.
- No es un generador de texto: usarlo con una pipeline `transformers` estándar no reproduce los resultados; requiere el servidor o motor OS1.
- Fuera de alcance: decisiones con consecuencias legales, médicas o financieras sin revisión humana.
- Riesgo de alucinación: al ser un modelo de decisión sobre opciones, el riesgo se traslada a clasificaciones erróneas; la calibración y los umbrales act/escalate mitigan pero no eliminan el error.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al entrenarse con BoolQ, MNLI, AG News, CLINC150 y MS MARCO, puede heredar los sesgos de esos conjuntos.
- El conjunto de validación MCP para las reglas de actuación fue limpiado (240 llamadas), lo que puede no representar la distribución real de llamadas en producción.
- La información sobre la longitud de contexto y las cuantizaciones soportadas no está disponible en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saxonx/os1-3b
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Código, servidor y SDK (sysonebench): https://github.com/GPREETHAMSAXON/sysonebench
