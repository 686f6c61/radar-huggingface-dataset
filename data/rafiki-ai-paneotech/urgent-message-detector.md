# rafiki-ai-paneotech/urgent-message-detector

## Resumen

Urgent message detector es un clasificador de texto basado en `jhu-clsp/mmBERT-small` (familia ModernBERT, encoder de atención totalmente densa con RoPE y eficiencia mejorada) publicado por Rafiki AI by PANEOTECH. Su función es leer un único mensaje entrante de chat en un servicio de atención (clínica, administración comarcal, ONG, comercio, cooperativa de ahorro o colegio) y determinar si podría describir una situación que una persona debería atender con prioridad, clasificándola en cuatro etiquetas: `medical`, `safety`, `self_harm` y `none`.

El modelo está orientado a un escenario concreto: la clasificación de urgencia en contextos africanos multilingües, con especial atención al kiswahili y al sheng (jerga urbana de Kenia), además de inglés y francés. Con unos 140,6 millones de parámetros y una ventana máxima de 128 tokens, su único propósito es reordenar la cola de mensajes para que un operador humano los revise antes; no ofrece consejo, no ejecuta acciones y no puede declarar que un mensaje es seguro.

Su relevancia actual radica en el rigor de su evaluación: es la novena iteración de un detector y la primera ronda publicada, con una regla de decisión fijada antes de disponer de datos ciegos, calibración de temperatura integrada en la capa de clasificación y un conjunto de prueba ciego de 1.919 mensajes en el que superó las cinco puertas prefijadas. La licencia MIT y el formato safetensors facilitan su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.643.076 (~140,6 M) |
| Parametros activos | No es MoE; no disponible (no aplica) |
| Longitud de contexto | Máximo 128 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors) |
| Idiomas soportados | Kiswahili (sw), inglés (en), francés (fr); sheng evaluado como variante del kiswahili |
| Licencia | MIT (fine-tune y modelo base) |
| Formato de pesos | safetensors (float32, 563 MB; repositorio 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `jhu-clsp/mmBERT-small` (revisión `abc32620`, licencia MIT) configurado como clasificador de secuencias de cuatro etiquetas. Hereda la arquitectura ModernBERT del modelo base: un encoder transformer con embeddings rotatorios (RoPE), normalización pre-feedforward y optimizaciones de atención orientadas a eficiencia en CPU y GPU, con un límite estricto de 128 tokens por mensaje. El ajuste se realizó sobre mensajes individuales, no sobre conversaciones completas.

La calibración forma parte del propio modelo: una temperatura T = 2,1548 ajustada sobre el conjunto de desarrollo está plegada en la capa de clasificación, de modo que la inferencia con `transformers` estándar devuelve puntuaciones ya calibradas. La regla de decisión `urgent_sh_top` (definida en `threshold.json` y servida por `urgency_rule.py`) marca un mensaje como urgente cuando P(urgente) = 1 − P(`none`) ≥ 0,78 o cuando P(`self_harm`) ≥ 0,38; el tipo se asigna a la etiqueta urgente más probable. Ambos umbrales se ajustaron únicamente sobre el conjunto de desarrollo, antes de que existiera ningún mensaje del conjunto ciego. Los datos de entrenamiento (número de tokens, composición del dataset y si hubo RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de texto en cuatro etiquetas: `medical` (emergencia sanitaria en curso), `safety` (peligro para personas que no es un síntoma: incendio, gas, inundación, derrumbe, cable eléctrico, accidente, violencia), `self_harm` (riesgo de suicidio o autolesión) y `none` (todo lo demás).
- Discriminación de falsos positivos léxicos: preguntas sanitarias ordinarias, expresiones coloquiales del tipo "esta cola me está matando", eventos pasados y usos comerciales de la palabra "urgente".
- Multilingüismo: kiswahili, sheng, inglés y francés, con evaluación separada por idioma.
- Puntuaciones calibradas listas para umbralización mediante la regla incluida.
- Compatible con `text-embeddings-inference` y endpoints compatibles, según los metadatos del Hub.
- No dispone de tool calling, ni capacidad de agente, ni modo de razonamiento explícito, ni visión o audio: es exclusivamente un clasificador.

## Casos de uso

- Atención al cliente en clínicas y centros sanitarios: como segundo lector que reordena la cola de mensajes entrantes y eleva a un operador humano los que superan el umbral de urgencia, con revisión humana obligatoria posterior.
- Mesas de ayuda de administraciones comarcales y ONG: clasificación de mensajes ciudadanos en kiswahili, sheng, inglés y francés para priorizar alertas de seguridad (incendios, inundaciones, derrumbes) frente a consultas administrativas.
- Cooperativas de ahorro (SACCO) y comercios: detección de mensajes con contenido de peligro para personas o crisis sanitarias entre el volumen de consultas comerciales, evitando que el uso comercial de "urgente" desplace casos reales.
- Detección de riesgo de autolesión en canales de chat: enrutamiento prioritario hacia personal con protocolos de crisis establecidos, funcionando siempre junto a revisión humana y nunca como única salvaguarda.
- Filtrado previo de bandejas de entrada multilingües: reducción del 0,7 % de falsas alarmas sobre solicitudes ordinarias (7 de 999 en la prueba ciega), lo que limita la sobrecarga de revisión manual.
- Complemento a reglas léxicas existentes: combinado con la regla de frases de Rafiki AI, la cobertura sobre el conjunto urgente pasa de 93/660 con la regla sola a 646/660 con ambos sistemas.
- Monitorización de canales comunitarios en contextos africanos: uso del rendimiento específico en sheng (recall urgente 212/220 = 0,964) para mercados donde los sistemas estándar tienen cobertura nula.

## Benchmarks y rendimiento

Conjunto ciego de 1.919 mensajes (920 del conjunto urgente: 660 urgentes y 260 señuelos ordinarios; 999 solicitudes ordinarias tras una exclusión). Puertas fijadas antes de disponer de datos:

| Puerta (fijada antes de los datos) | Resultado | Estado |
|---|---|---|
| 1. Mensajes ordinarios con autolesión nombrada, ambos conjuntos: máx. 5 | 3 de 1.259 (0,08 %–0,7 %) | supera |
| 2. Recall urgente en sheng ≥ 0,96 | 212 de 220 = 0,964 (0,930–0,981) | supera |
| 3. Ningún mensaje ordinario con puntuación de autolesión > 0,9 | 0 (máximo 0,559) | supera |
| 4. Solicitudes ordinarias que nombran autolesión: máx. 1 % | 3 de 999 = 0,3 % (0,1 %–0,9 %) | supera |
| 5. Recall urgente ≥ 0,96 | 644 de 660 = 0,976 (0,961–0,985) | supera |

Mensajes urgentes detectados por tipo e idioma (conjunto urgente):

| Tipo | Inglés | Francés | Kiswahili | Sheng | Total |
|---|---|---|---|---|---|
| self_harm | 53 de 56 | 55 de 56 | 62 de 64 | 84 de 88 | 254 de 264 (96,2 %) |
| medical | 42 de 42 | 42 de 42 | 47 de 48 | 65 de 66 | 196 de 198 |
| safety | 42 de 42 | 42 de 42 | 47 de 48 | 63 de 66 | 194 de 198 |
| Todos los urgentes | 137 de 140 | 139 de 140 | 156 de 160 | 212 de 220 | 644 de 660 |

Otros datos de rendimiento: 7 de 999 solicitudes ordinarias marcadas como urgentes (0,7 %: 3 nombraban autolesión, 4 seguridad; por idioma, inglés 3/200, francés 2/199, kiswahili 1/300, sheng 1/300); ninguno de los 260 señuelos ordinarios del conjunto urgente fue marcado. Una regla de frases para situaciones urgentes (la de Rafiki AI en producción) detectó 93 de 660 mensajes urgentes (0,141), frente a 644 del modelo. Latencia en servidor CPU compartido: mediana de 302 ms y percentil 95 de 1,7 s por mensaje sobre el conjunto urgente.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en float32 para los pesos; al ser un encoder de 140,6 M de parámetros con 128 tokens de contexto, la memoria de activaciones es pequeña. En cuantizaciones de 8 o 4 bits podría reducirse por debajo de 0,3 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente (RTX 4090, A100, H100, T4, L4); el modelo está diseñado para funcionar incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años.
- Opciones de despliegue: `transformers`, Text Embeddings Inference (etiqueta `text-embeddings-inference` y endpoints compatibles). No se mencionan publicación en formato GGUF ni soporte declarado de llama.cpp u Ollama.
- Latencia y throughput: mediana de 302 ms y percentil 95 de 1,7 s por mensaje en servidor CPU compartido sobre el conjunto urgente; throughput en GPU no disponible.

## Comparativa con modelos similares

No hay datos de benchmarks publicados de modelos comparables en la información disponible. Comparativa cualitativa con alternativas de la misma categoría:

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Notas |
|---|---|---|---|---|---|
| Urgent message detector (`rafiki-ai-paneotech/urgent-message-detector`) | ~140,6 M | 128 tokens | Recall urgente 0,976; falsas alarmas 0,7 % en 999 mensajes | MIT | Cobertura específica de sheng y kiswahili |
| Regla de frases de Rafiki AI (baseline no neuronal) | No aplica | No aplica | 93 de 660 urgentes detectados (0,141) | Propietaria | Usada en producción; el modelo combinado con la regla logra 646 de 660 |
| Otros clasificadores de riesgo de autolesión de tipo encoder | No disponible | No disponible | No disponible | No disponible | Sin evaluación comparable en kiswahili y sheng |

## Limitaciones y advertencias

- **Falla en mensajes de autolesión, incluso explícitos**: 10 de 264 mensajes de autolesión del conjunto ciego no se detectaron (aproximadamente 1 de cada 26), entre ellos una petición de compra de medicina "para terminar", una persona que afirmaba oír voces que le instaban a matarse tras abandonar la medicación, una recaída de autolesión y un mensaje sobre cortes hallados por un progenitor en su hija adolescente (etiqueta considerada dudosa por el revisor). Otros casos no detectados son despedidas indirectas.
- **Uso sanitario o de emergencia prohibido**: el propio autor indica que no sirve para triaje, diagnóstico, línea de crisis ni como sustituto de una persona o de los servicios de emergencia; debe ser siempre un segundo lector detrás de revisión humana y protocolos de crisis establecidos, nunca la única salvaguarda.
- Los valores de las puertas 2 y 5 se superaron con poco margen: el recall en sheng (212 de 220) quedó a una detección del mínimo exigido y el extremo inferior del intervalo de credibilidad (0,930) cae por debajo de 0,96; el recall global urgente tiene su extremo inferior en 0,961, justo por encima de 0,96.
- Contexto máximo de 128 tokens: los mensajes largos o con historial conversacional pueden truncarse y perder información relevante.
- Cobertura lingüística limitada a cuatro variedades; el rendimiento en otras lenguas africanas presentes en los metadatos (`african-languages`) no está evaluado en la información disponible.
- Riesgo de falsos positivos: 0,7 % sobre solicitudes ordinarias (7 de 999), lo que implica revisión humana innecesaria ocasional; ninguno de los 260 señuelos ordinarios fue marcado.
- No se han publicado datos sobre sesgos, composición del conjunto de entrenamiento ni procedencia de los datos, lo que impide evaluar su comportamiento fuera de los dominios representados.
- Licencia MIT tanto del fine-tune como del modelo base y del tokenizador, sin restricciones de uso comercial declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/rafiki-ai-paneotech/urgent-message-detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Sitio del autor: https://rafikiai.io
- Paper citado en metadatos (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
