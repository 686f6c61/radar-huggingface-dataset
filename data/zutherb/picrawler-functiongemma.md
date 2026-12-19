# zutherb/picrawler-functiongemma

## Resumen

PiCrawler FunctionGemma es un ajuste fino (full fine-tune) de `google/functiongemma-270m-it`, un modelo de 270 millones de parámetros de la familia Gemma 3 orientado a function calling. Lo desarrolla Bernd Zuther (zutherb) como el "cerebro rápido de comandos" de un robot cuadrúpedo SunFounder PiCrawler montado sobre una Raspberry Pi 5: convierte órdenes habladas cortas en llamadas a herramientas (movimiento, misiones, cálculo, hora, clima).

El modelo se distribuye en dos variantes lingüísticas independientes (alemán e inglés), cada una entrenada únicamente con el prompt de desarrollador y los datos de su idioma. Las peticiones que no puede mapear a una herramienta se derivan a un modelo mayor, de modo que actúa como primera capa de enrutamiento de bajo coste y baja latencia. El robot alterna entre idiomas en tiempo de ejecución.

Su relevancia práctica radica en el despliegue en el borde: se exporta a LiteRT-LM en int8 con caché KV de 1536 y se ejecuta en la CPU de la Raspberry Pi 5 con una latencia mediana de 2,0-2,2 s por comando, incluyendo la comprobación de confianza y la respuesta hablada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, modelo base `google/functiongemma-270m-it`) |
| Parametros totales | 270 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la caché KV del artefacto LiteRT-LM está limitada a 1536 tokens) |
| Tipos de cuantizacion | int8 dinámico (artefacto `.litertlm`); pesos float32 safetensors en `model/` |
| Idiomas soportados | Alemán (variante principal) e inglés (subcarpeta `en/`); etiquetas de idioma `de` y `en` |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (float32) y `.litertlm` (LiteRT-LM, int8) |

## Arquitectura y entrenamiento

El modelo parte de FunctionGemma 270M, un transformer decoder-only de la familia Gemma 3 especializado en function calling. Sobre esa base se realiza un ajuste fino completo (no LoRA) con datos sintéticos de comandos por idioma: frases generadas a partir de plantillas y de un LLM, contaminadas con ruido de reconocimiento de voz, más peticiones de chat que no deben invocar ninguna herramienta. El objetivo es que el modelo aprenda tanto a emitir la llamada correcta como a rechazar tareas que no puede ejecutar.

Las herramientas y los prompts de sistema viven en el código del robot (`services/agent/functiongemma.py`), no en el modelo: cada variante solo funciona con el prompt de su idioma. Los resultados de las herramientas se mantienen en inglés (cadenas del robot) mientras que las respuestas se generan en el idioma del modelo. El entrenamiento y la evaluación se hicieron en un Mac con Apple Silicon, la conversión con las herramientas de LiteRT-LM y el benchmark final en la Raspberry Pi 5. Las revisiones se etiquetan como `<idioma>-round<n>` y el despliegue fija un commit concreto.

## Capacidades

- Generación de llamadas a herramientas (function calling) a partir de comandos hablados cortos.
- Enrutamiento de comandos del robot: siete herramientas de movimiento, herramientas de misión (explorar, salas, seguir, buscar, saludar) e información (calcular, hora actual, clima).
- Rechazo explícito de tareas que el robot no puede realizar.
- Búsqueda del tipo "wo ist ..." en la variante alemana.
- Manejo de modismos en inglés (con debilidades documentadas en la ronda inicial).
- Comprensión de ruido de reconocimiento de voz, ya que los datos de entrenamiento incluyen perturbaciones del ASR.
- Capacidad de alternar entre alemán e inglés en tiempo de ejecución del robot.
- No se documentan capacidades de visión, audio nativo, razonamiento multi-paso ni modo de pensamiento (etiquetas think).

## Casos de uso

- Control por voz de un robot cuadrúpedo PiCrawler: el modelo recibe la transcripción del ASR (Vosk con gramática del robot) y emite la llamada a la herramienta de movimiento correspondiente; en pruebas de extremo a extremo con un hablante real acertó 50 de 58 comandos.
- Enrutamiento en dos niveles en el borde: las peticiones que el modelo no puede mapear a una herramienta se reenvían a un modelo mayor, de modo que el 270M actúa como filtro rápido y barato en la Raspberry Pi 5.
- Asistente de información embebido: las herramientas `calculate`, hora y clima permiten responder consultas puntuales sin salir del dispositivo.
- Automatización de misiones de robot: comandos como explorar, seguir o buscar se traducen en secuencias de herramientas de misión, con rechazo controlado cuando la orden no es ejecutable.
- Despliegue en dispositivos con recursos muy limitados: el artefacto int8 con caché KV de 1536 se ejecuta en la CPU de la Raspberry Pi 5 con carga en 3,5 s y mediana de 2,0-2,2 s por comando, lo que lo hace apto para hardware sin GPU.
- Evaluación de pipelines de function calling sintéticos: el repositorio del proyecto incluye scripts de entrenamiento y evaluación que sirven de plantilla para ajustar FunctionGemma a un conjunto propio de herramientas.
- Integración en agentes con ASR: al estar entrenado con ruido de reconocimiento de voz, tolera transcripciones imperfectas típicas de micrófono USB en entornos domésticos.

## Benchmarks y rendimiento

Resultados publicados por el autor como tasa de llamada a herramienta exacta (float). El conjunto `bench` es de comandos fijos; `fresh*` son formulaciones nuevas escritas después del entrenamiento; `info` cubre cálculo, hora y clima; las conversaciones held-out proceden de los datos generados.

Alemán, `de-round7` (loss de evaluación final 0,037), con números en palabras convertidos a dígitos previamente:

| Conjunto | Casos | Correctos |
|---|---|---|
| bench | 20 | 20 |
| fresh | 50 | 49 |
| fresh2 | 34 | 33 |
| fresh3 | 37 | 35 |
| fresh4 | 28 | 24 |
| info | 25 | 24 |
| conversaciones held-out | 200 | 196 |

Inglés, `en-round4` (learning rate 4e-5, loss de evaluación final 0,016):

| Conjunto | Casos | Correctos |
|---|---|---|
| bench | 20 | 20 |
| fresh | 45 | 45 |
| missions | 28 | 28 |
| fresh2 | 25 | 24 |
| fresh4 | 28 | 27 |
| info | 25 | 24 |
| conversaciones held-out | 200 | 199 |

Rondas anteriores: `de-round5c` (loss 0,059) obtuvo 20/20 en bench, 49/50 en fresh y 185/200 en conversaciones held-out; `en-round1` (loss 0,022) obtuvo 20/20 en bench, 28/28 en missions, 32/45 en fresh (modismos) y 200/200 en conversaciones held-out.

Rendimiento en Raspberry Pi 5 con int8 (ventilador, todos los servicios del robot activos): mismas puntuaciones que int8 en el Mac, carga en 3,5 s y mediana de 2,0-2,2 s por comando, incluyendo la comprobación de confianza y la respuesta hablada.

## Requisitos de hardware

- Inferencia en CPU: el artefacto `.litertlm` int8 está pensado para ejecutarse en la CPU de una Raspberry Pi 5; no requiere GPU.
- VRAM estimada: no disponible para GPU; con 270 M de parámetros en int8 el peso ocupa del orden de cientos de MB, y la caché KV está acotada a 1536 tokens.
- GPU recomendadas: no documentadas; el flujo de despliegue del autor es exclusivamente CPU con LiteRT-LM.
- Cabe en GPU de consumo: sí, por tamaño (270 M en float32 o int8), aunque no hay datos de rendimiento en GPU publicados.
- Opciones de despliegue: LiteRT-LM (vía principal, en Raspberry Pi 5), `transformers` con los pesos safetensors, y conversión a otros formatos por el tamaño reducido del modelo.
- Latencia y throughput: mediana de 2,0-2,2 s por comando en Raspberry Pi 5 con int8, incluyendo comprobación de confianza y respuesta hablada; carga del modelo en 3,5 s. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zutherb/picrawler-functiongemma | 270 M | No disponible (KV limitada a 1536 en LiteRT-LM) | Function calling para robot, de/en | Gemma Terms of Use | Hugging Face (repo de 6,9 GB) |
| google/functiongemma-270m-it | 270 M | No disponible en la información | Function calling general | Gemma Terms of Use | Hugging Face |
| Modelos de function calling de mayor tamaño (no especificados) | No disponible | No disponible | Enrutamiento de respaldo | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es su modelo base `google/functiongemma-270m-it`, del que este ajuste hereda arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Cada variante solo funciona con el prompt de sistema de su idioma; usar el modelo alemán con el prompt inglés (o viceversa) degrada el resultado.
- Los modismos son el punto débil documentado en la ronda inglesa inicial (`en-round1`): expresiones como "hang a right", "cut it out" o "retreat three steps" fallaban con frecuencia.
- El conjunto `fresh4` alemán cae a 24/28, lo que indica sensibilidad a formulaciones alejadas de las plantillas de entrenamiento.
- El modelo está entrenado con datos sintéticos y ruido de ASR; no hay evaluación con hablantes múltiples ni acentos diversos más allá de las 58 grabaciones de un solo hablante.
- La caché KV del artefacto LiteRT-LM está limitada a 1536 tokens, lo que restringe el historial de conversación en el despliegue real.
- Riesgo de alucinación en llamadas a herramientas: el diseño mitiga este punto con rechazo explícito y comprobación de confianza, pero no se publican tasas de falsos positivos.
- Restricciones de licencia: se aplican Gemma Terms of Use y Gemma Prohibited Use Policy a este modelo y a cualquier trabajo derivado; es necesario revisarlas antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- El tamaño del repositorio (6,9 GB) es desproporcionado para un modelo de 270 M, probablemente por incluir pesos float32 duplicados por idioma y artefactos LiteRT-LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zutherb/picrawler-functiongemma
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio del proyecto (código del robot, entrenamiento y evaluación): https://github.com/zutherb/picrawler
- Scripts de entrenamiento: https://github.com/zutherb/picrawler/tree/master/spikes/functiongemma
- Sitio del autor: https://bernd-zuther.de
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
