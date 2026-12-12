# zha-chicken/yanwai-v10-tiny

## Resumen
Yanwai v10 Tiny es un modelo de clasificación de texto en chino centrado en pragmática y detección de hostilidad, desarrollado por el usuario zha-chicken. Se presenta como un modelo puramente neuronal de extremo a extremo para la detección de sarcasmo, ciberacoso, hostilidad implícita y hostilidad superficial, sin reglas regex, orientado a protección en tiempo real de mensajería instantánea y comunidades infantiles y juveniles (por ejemplo, relojes inteligentes para niños).

El modelo deriva del checkpoint hfl/minirbt-h256 y cuenta con 14.561.532 parámetros en formato safetensors, con una arquitectura de 6 capas y dimensión oculta de 256. Predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo o ironía, hostilidad implícita y hostilidad superficial. Está pensado para ejecución en dispositivo (edge), con una versión ONNX cuantizada INT8 de 15,33 MB y latencias declaradas de 1,43 a 4,88 ms p50 en CPU de 4 hilos.

Su relevancia actual reside en la combinación de tamaño muy reducido, licencia Apache 2.0 y un enfoque declarado de cero fugas del conjunto de test, lo que lo hace apto para despliegues locales en navegador mediante WASM o en hardware de bajo consumo, sin subir datos a servidores externos. La información disponible proviene íntegramente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (6 capas, dimensión oculta 256), derivado de hfl/minirbt-h256; cabeceras de clasificación múltiple con modulación FiLM condicionada por contexto |
| Parametros totales | 14.561.532 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX QUInt8 por canal (INT8); pesos originales en safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo parte de hfl/minirbt-h256, un transformer de 6 capas con dimensión oculta 256, y añade cabeceras específicas para cuatro tareas pragmáticas desacopladas. Incorpora una innovación declarada como Context-Gated FiLM Modulation (feature_version=11) para modular las representaciones según el contexto conversacional y reducir falsos positivos por prior léxico benigno. También incluye un Dual-Stream Mandarin Phonetic Sequence Encoder que modela variaciones fonéticas del mandarín (z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v) para detectar abuso ofuscado por homófonos, y una técnica de destilación de conocimiento entre vistas (Clean-to-Cloaked Cross-View KD).

El entrenamiento emplea una destilación de conocimiento asistida por profesor múltiple (3-Teacher Super-TAKD) con pesos 0,55/0,15/0,30. La model card afirma cero reglas regex de hostilidad, cero fugas del conjunto de test y verificación de solapamiento nulo con los benchmarks externos mediante un script de auditoría. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, más allá de las cinco categorías de contexto mencionadas (standalone, social, dialogue, weibo-irony y event).

## Capacidades
- Clasificación de emoción subyacente en 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía con conciencia de contexto en respuestas, hilos sociales, ironía de internet en chino moderno y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con giro concesivo y falsa empatía, preguntas presuntuosas desestimativas, cumplidos con doble filo, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias en ASCII o pinyin (cnm, nmsl, sb), amenazas y abuso ofuscado mediante homófonos, emojis o división de glifos.
- Distinción entre diminutivos afectuosos (小笨蛋, 小迷糊) e insultos reales.
- Procesamiento de texto en chino con soporte de contextos de conversación (respuesta y mensaje previo).
- Capacidad de ejecución en dispositivo mediante ONNX INT8 y WASM en navegador, sin subida de datos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso
- Protección de menores en relojes inteligentes: el modelo clasifica en local mensajes entrantes y detecta hostilidad implícita o superficial con latencias de milisegundos, sin enviar datos a la nube, lo que encaja con las restricciones de privacidad y cómputo de estos dispositivos.
- Moderación de comunidades infantiles y juveniles: permite filtrar mensajes de chats escolares o foros detectando exclusión, chantaje moral y agresividad pasiva, gracias a su cabeza de hostilidad implícita entrenada con contextos sociales.
- Detección de ciberacoso en mensajería instantánea: con las ocho pruebas de flujo IM declaradas sin falsos positivos, puede integrarse en pipelines de mensajería para marcar conversaciones de riesgo en tiempo real.
- Moderación de comentarios en redes sociales: la detección de sarcasmo e ironía en hilos y respuestas permite priorizar revisiones humanas en contenido ambiguo que los filtros léxicos no capturan.
- Análisis de sentimiento pragmático en investigación: las cuatro dimensiones desacopladas permiten estudiar emoción subyacente frente a superficie sarcástica en corpus chinos anotados.
- Filtrado previo en navegador mediante WASM: la demo local sin subida de datos permite ofrecer una capa de seguridad en el cliente para plataformas web dirigidas a público joven.
- Detección de abuso ofuscado: el codificador fonético y la destilación entre vistas permiten identificar insultos escritos con homófonos o emojis en foros y chats.

## Benchmarks y rendimiento
Los resultados provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Metrica | Resultado declarado |
|---|---|---|
| SCCD social_thread | Exactitud | 0,8215 |
| SCCD social_thread | Correlación (ρ) | 0,7689 |
| ToxiCloakCN (texto original) | Exactitud | 0,8970 |
| ToxiCloakCN (homófonos por palabra clave) | Exactitud | 0,8349 |
| ToxiCloakCN (homófonos de frase completa) | Exactitud | 0,8267 |
| ToxiCloakCN (texto original) | Tasa de falsos positivos | 7,0 % |
| SCCD | Tasa de falsos positivos | 4,0 % |
| Suite H (22 pares) | Verdaderos positivos / falsos positivos | 21/22 TP, 0/22 FP |
| Blasfemia corta | Exactitud | 15/15 (100 %) |
| Flujo IM (8 escenarios) | Falsos positivos | 0 |

La model card compara estos resultados con DeepSeek-Flash, afirmando una exactitud de 88,7 % frente a 88,5 % en ToxiCloakCN original y de 80,1 % frente a 79,6 % en homófonos de frase completa, con una tasa de falsos positivos 4,1 veces menor (7,0 % frente a 29,0 %) y 6,3 veces menor en SCCD (4,0 % frente a 25,3 %). No se detallan en la información disponible los resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en FP32 para los 14,6 M de parámetros; el ONNX INT8 ocupa 15,33 MB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y ejecución en dispositivo.
- Cabe en cualquier GPU de consumo e incluso en hardware embebido de relojes inteligentes.
- Opciones de despliegue: transformers con trust_remote_code, ONNX Runtime, WASM en navegador y llama.cpp no aplica (no es un modelo generativo).
- Latencia declarada: 1,43 a 4,88 ms p50 en CPU de 4 hilos con ONNX INT8; diferencia de logits casi nula (0,018 a 0,047) respecto al modelo sin cuantizar.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-v10-tiny | 14,6 M | No disponible | Clasificación pragmática y hostilidad en chino | Apache 2.0 | Hugging Face |
| yanwai-v10-lite | 119,2 M (12 capas) | No disponible | Misma familia, mayor capacidad | No disponible en la información | Hugging Face |
| DeepSeek-Flash | No disponible | No disponible | Modelo generativo comparado por el autor | No disponible en la información | No disponible |

La model card menciona una familia de cinco niveles (5-Tier) de la que solo se detallan tiny y lite. No se dispone de información suficiente para comparar con otras alternativas especializadas en detección de sarcasmo o ciberacoso en chino.

## Limitaciones y advertencias
- El modelo solo soporta chino; no se documenta rendimiento en otros idiomas.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegues con conversaciones largas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en contextos ambiguos o dominios distintos a los de entrenamiento.
- Posibles sesgos derivados de los corpus de entrenamiento (redes sociales, foros y datos anotados), no documentados en la información disponible.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los modelos base y de los datasets empleados antes de un uso comercial.
- El modelo está orientado a moderación y protección; su uso para vigilancia o perfilado de usuarios plantea riesgos éticos y legales que deben evaluarse.
- La model card incluye afirmaciones comparativas frente a DeepSeek-Flash que no se han podido contrastar.

## Enlaces
- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-tiny
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Modelo de la familia lite: https://huggingface.co/zha-chicken/yanwai-v10-lite
