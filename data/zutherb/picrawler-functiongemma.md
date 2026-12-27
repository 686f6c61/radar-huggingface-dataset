# zutherb/picrawler-functiongemma

## Resumen

PiCrawler FunctionGemma es un ajuste fino (fine-tune completo) de FunctionGemma 270M IT de Google, realizado por Bernd Zuther para convertir comandos hablados breves en llamadas a herramientas (tool calls) destinadas al robot cuadrúpedo SunFounder PiCrawler sobre Raspberry Pi 5. El modelo funciona como el "cerebro rápido" del robot: las peticiones que no puede mapear a una herramienta se derivan a un modelo mayor.

Se publica un modelo por idioma (alemán e inglés), cada uno entrenado únicamente con el prompt de desarrollador y los datos de su idioma. Los resultados de las herramientas permanecen en inglés y las respuestas se producen en el idioma del modelo. El robot alterna entre idiomas en tiempo de ejecución.

Es relevante porque demuestra el despliegue de un modelo de 270M parámetros para function calling en hardware muy limitado (CPU de Raspberry Pi 5), con pesos int8 en formato LiteRT-LM y una versión alemana de vocabulario reducido que ocupa 107 MB y reduce la memoria pico de 749 MB a 303 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, base FunctionGemma 270M IT) |
| Parámetros totales | 270 millones (base) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | KV cache de 1536 (modelo principal) y 512 (versión alemana de vocabulario reducido) en los archivos LiteRT-LM; no se especifica la longitud de contexto nominal del base |
| Tipos de cuantización | Float32 (safetensors) e int8 dinámico (LiteRT-LM) |
| Idiomas soportados | Alemán (de) e inglés (en); un modelo por idioma |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | Safetensors (float32) y `.litertlm` (LiteRT-LM, int8) |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un transformer de 270 millones de parámetros de la familia Gemma 3 orientado a function calling. Sobre esa base se realiza un ajuste fino completo (full fine-tune) con datos sintéticos de comandos por idioma, generados a partir de plantillas y de un LLM, con ruido de reconocedor de voz añadido. El conjunto incluye además peticiones de chat que no invocan ninguna herramienta.

La versión alemana `de-round9` se entrenó con un vocabulario reducido (unos 6000 tokens) y sin declaraciones de herramientas en el prompt (`tools_in_prompt = false`), solo la instrucción. El entrenamiento y la evaluación se hicieron en un Mac con Apple Silicon, la conversión con las herramientas de LiteRT-LM y el benchmark en la Raspberry Pi 5. La versión inglesa `en-round4` usó una tasa de aprendizaje de 4e-5 con pérdida de evaluación final de 0.016; la alemana `de-round7` alcanzó una pérdida de evaluación final de 0.037.

## Capacidades

- Generación de llamadas a herramientas (tool/function calling) a partir de comandos hablados breves y conversacionales.
- Mapeo de comandos a herramientas de movimiento y misión del robot: explorar, habitaciones, seguir, buscar, saludar y siete herramientas de movimiento.
- Herramientas de información: calcular, hora actual y tiempo meteorológico.
- Rechazo de tareas no soportadas ("tareas domésticas" que el robot no puede ejecutar) y detección de peticiones que no requieren llamada a herramienta.
- Manejo de modismos y frases coloquiales en inglés (con limitaciones en la iteración `en-round1`, mejoradas en `en-round4`).
- Capacidad multilingüe por modelos separados (alemán e inglés), con conmutación en tiempo de ejecución.
- Integración pensada para cadenas ASR (Vosk con gramática del robot) previas a la inferencia.
- Inferencia en CPU de Raspberry Pi 5 mediante LiteRT-LM.

## Casos de uso

- Control por voz de un robot cuadrúpedo educativo: el modelo traduce comandos hablados en alemán o inglés a llamadas de herramientas de movimiento, con una mediana de 0.76 s por comando y 303 MB de memoria pico en la versión alemana pequeña, adecuada para ejecutarse junto al resto de servicios del robot.
- Robótica de bajo coste en Raspberry Pi 5: el formato LiteRT-LM int8 permite ejecutar el modelo en la CPU del Pi sin GPU, reduciendo la memoria pico frente a la versión principal (303 MB frente a 749 MB).
- Enrutado de peticiones (fallback): el modelo actúa como filtro rápido; las peticiones que no mapea a herramienta se derivan a un modelo mayor, por lo que sirve como primera capa de un agente multietapa.
- Demostración de function calling en hardware limitado: como referencia técnica para proyectos que necesiten tool calling con un modelo de 270M parámetros y pesos cuantizados a int8.
- Agentes de voz con reconocimiento encadenado: el modelo está diseñado para recibir la salida de un sistema ASR (Vosk con gramática) y producir la llamada a herramienta, con 50 de 58 comandos correctos end-to-end en grabaciones reales de un hablante.
- Gestión de tareas no ejecutables: rechaza peticiones domésticas que no corresponden a herramientas del robot, evitando ejecuciones erróneas (8 llamadas erróneas ejecutadas de 230 frases en `de-round9`).
- Búsqueda de información y consultas simples: responde a peticiones de cálculo, hora y tiempo mediante las herramientas de información.

## Benchmarks y rendimiento

Resultados alemanes, `de-round9` (vocabulario reducido) frente a `de-round7`, ambos int8 en la CPU de Raspberry Pi 5, 230 frases de prueba tecleadas y con la comprobación de confianza del agente:

| Métrica | de-round7 | de-round9 |
|---|---|---|
| Llamada a herramienta exacta | 216 | 217 |
| Llamada errónea ejecutada | 10 | 8 |
| Tiempo mediano por comando | 2.19 s | 0.76 s |
| Memoria pico | 749 MB | 303 MB |

Resultados alemanes de `de-round7` (pérdida de evaluación final 0.037), con números en palabras convertidos primero a dígitos:

| Conjunto | Casos | Correctos |
|---|---|---|
| bench | 20 | 20 |
| fresh | 50 | 49 |
| fresh2 | 34 | 33 |
| fresh3 | 37 | 35 |
| fresh4 | 28 | 24 |
| info | 25 | 24 |
| Conversaciones reservadas | 200 | 196 |

Resultados ingleses de `en-round4` (pérdida de evaluación final 0.016):

| Conjunto | Casos | Correctos |
|---|---|---|
| bench | 20 | 20 |
| fresh | 45 | 45 |
| missions | 28 | 28 |
| fresh2 | 25 | 24 |
| fresh4 | 28 | 27 |
| info | 25 | 24 |
| Conversaciones reservadas | 200 | 199 |

Resultados tempranos: `de-round5c` obtuvo 20/20 en bench, 49/50 en FRESH y 185/200 en conversaciones reservadas; `en-round1` obtuvo 20/20 en bench, 28/28 en missions, 32/45 en fresh (idioms) y 200/200 en conversaciones reservadas. En end-to-end con grabaciones reales de un hablante: 50 de 58 comandos correctos.

No se han publicado resultados de benchmarks en la información disponible para pruebas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 303 MB de memoria pico en int8 con la versión alemana de vocabulario reducido (`de-round9`, KV cache 512) y 749 MB en int8 con la versión principal (`de-round7`, KV cache 1536) en Raspberry Pi 5.
- GPU recomendadas: no se especifican; el despliegue publicado està orientado a CPU de Raspberry Pi 5 (con ventilador y todos los servicios del robot en ejecución, con las mismas puntuaciones que int8 en un Mac).
- Cabida en GPU de consumo: no se indica; se trata de un modelo de 270M parámetros, por lo que en abstracción sería de tamaño reducido, pero no se aportan datos de ejecución en GPU.
- Opciones de despliegue: LiteRT-LM en CPU (formato `.litertlm`), y safetensors float32 con transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: mediana de 0.76 s por comando en `de-round9` y 2.19 s en `de-round7` en Raspberry Pi 5 con la comprobación de confianza; en el Pi con todos los servicios, mediana de 2.0-2.2 s por comando incluyendo la comprobación de confianza y la respuesta hablada, con carga de 3.5 s.
- El archivo pequeño `de-small/picrawler-functiongemma-small_q8_ekv512.litertlm` ocupa 107 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (KV cache) | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zutherb/picrawler-functiongemma (`de-round9`) | 270M | 512 | 217/230 llamadas exactas en Pi 5 | Gemma Terms | Hugging Face (repo 7.4 GB) |
| zutherb/picrawler-functiongemma (`de-round7`) | 270M | 1536 | 216/230 llamadas exactas en Pi 5 | Gemma Terms | Hugging Face |
| google/functiongemma-270m-it (base) | 270M | No disponible | No disponible | Gemma Terms | Hugging Face |

No se han aportado resultados de comparación frente a otros modelos de function calling de tamaño similar; los modelos comparables disponibles en la información son las distintas iteraciones del mismo ajuste fino y el modelo base.

## Limitaciones y advertencias

- Cada modelo funciona solo con el prompt y el prompt de sistema de su idioma; los datos de herramientas permanecen en inglés.
- `de-round9` no incluye declaraciones de herramientas en el prompt (`tools_in_prompt = false`): fallará si se usa con el prompt de la versión principal.
- Fallos conocidos de `de-round9`: dos movimientos en una misma frase a veces ejecutan solo el primero; "Geh ein paar Schritte weiter" camina hacia atrás.
- No probado con grabaciones de voz en `de-round9`; el end-to-end con voz se midió con un único hablante (50 de 58 aciertos).
- Los modismos son el punto débil de `en-round1` ("hang a right", "cut it out", "retreat three steps"); debe usarse `en-round4`.
- Riesgo de ejecutar llamadas erróneas: 8 llamadas erróneas ejecutadas de 230 frases en `de-round9` con la comprobación de confianza.
- No apto para peticiones fuera del dominio de herramientas: las tareas domésticas no ejecutables se rechazan; las peticiones no mapeables deben derivarse a un modelo mayor.
- Licencia: se aplican los Gemma Terms of Use y la Gemma Prohibited Use Policy; el uso comercial está sujeto a esas condiciones.
- Revisiones con etiquetas `<language>-round<n>`; el despliegue del robot fija un commit concreto, por lo que conviene fijar la revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zutherb/picrawler-functiongemma
- Proyecto del robot y scripts de entrenamiento: https://github.com/zutherb/picrawler
- Scripts de entrenamiento: https://github.com/zutherb/picrawler/tree/master/spikes/functiongemma
- Web del autor: https://bernd-zuther.de
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
