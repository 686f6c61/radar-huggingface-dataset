# SpiritKing/VISION-Ornith-1.5-9B

## Resumen
VISION-Ornith-1.5-9B es un adaptador LoRA (PEFT) sobre el modelo base ornith-ai/Ornith-1.5-9B, un modelo de lenguaje causal de tipo decoder-only de 9.000 millones de parametros. Lo desarrolla SPIRIT ORG y esta orientado a funcionar como asistente de escritorio local, con capacidad de invocar herramientas del sistema (clima, bolsa, criptomonedas, ficheros, busqueda de codigo, control de ventanas y portapapeles, temporizadores, estado del sistema), escribir y reparar codigo, razonar paso a paso y responder en formato hablado para el modo voz de la aplicacion.

El adaptador se entrena de forma continua: la version publicada corresponde a la generacion 23, con pasadas diarias de 4,2 horas sobre GPU Tesla T4 en la capa gratuita de Kaggle y un control de calidad que solo sustituye al adaptador anterior si no empeora la evaluacion fija. El repositorio contiene unicamente los pesos del adaptador (2,8 GB); existe una version cuantizada en GGUF publicada aparte. La licencia es MIT, heredada del modelo base, y el idioma soportado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA se distribuye como pesos adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (usado en evaluacion sobre 2x Tesla T4); version GGUF publicada aparte |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only causal de 9B parametros. El adaptador se entrena mediante LoRA/QLoRA de forma continua sobre el adaptador anterior, con un presupuesto fijo de 4 horas de reloj diarias, ejecutado en una Tesla T4 de la capa gratuita de Kaggle. La generacion publicada es la numero 23 y cada pasada consume datos frescos de codigo, razonamiento, logica, voz y UI.

El conjunto de entrenamiento se mezcla diariamente e incluye curriculum de codigo y razonamiento (Evol-Instruct, Magicoder, GSM8K, MATH-500, unas 690 filas), datos de voz (unas 89 filas para forma de respuesta hablada, robustez a errores de ASR e intenciones habladas), llamadas a herramientas y forma de codigo (unas 61 filas con llamadas explicitas a las 27 herramientas), y 200 filas de replay del dataset publicado para mitigar el olvido catastrofico. Cada candidato se verifica antes de entrar en el pool: el codigo Python se parsea con `ast`, se descartan prompts por debajo de un umbral de longitud y las llamadas a herramientas deben nombrar una herramienta real con argumentos objeto; la tasa de aceptacion actual ronda el 98 %. El modelo base emite razonamiento envuelto en etiquetas think antes de la respuesta y las llamadas a herramientas en formato `<tool_call>` con `<function>` y `<parameter>`, aunque tambien produce a veces llamadas con estilo JSON.

## Capacidades
- Llamada a herramientas (function calling) para las 27 herramientas de escritorio de VISION: clima, bolsa, criptomonedas, ficheros, busqueda de codigo, renderizado de UI, control de ventanas y portapapeles, temporizadores y estado del sistema.
- Escritura y reparacion de codigo en Python y otros lenguajes.
- Razonamiento paso a paso en matematicas y logica, con etiquetas think antes de la respuesta final.
- Respuesta en formato hablado para el modo voz: frases cortas, sin markdown y con numeros escritos como se pronuncian.
- Capacidad de llamadas a multiples funciones en un mismo turno.
- Razonamiento multi-paso y encadenamiento de herramientas dentro de una tarea.
- Soporte de conversacion multi-turno mediante plantilla de chat con definiciones de herramientas.
- Capacidad de aprendizaje continuo: el adaptador se reentrena a diario y se sustituye solo si supera la puerta de evaluacion.
- No dispone de vision real pese al nombre del proyecto; la etiqueta "vision" se refiere al nombre del asistente, no a entrada multimodal.

## Casos de uso
- Asistente de escritorio local: el modelo invoca herramientas del sistema (clima, bolsa, criptomonedas, estado del sistema) en respuesta a peticiones del usuario, con ejecucion completamente local y sin dependencia de la nube.
- Control asistido de ventanas y portapapeles: el adaptador propone y explica acciones sobre ventanas y portapapeles; la aplicacion aplica permisos y ejecuta, de modo que el modelo nunca actua de forma autonoma.
- Generacion y reparacion de codigo en pipelines locales: escribe funciones en Python y otros lenguajes y corrige errores a partir de mensajes de fallo, con verificacion sintactica previa mediante `ast` en el pipeline de datos.
- Modo voz en aplicaciones de escritorio: genera respuestas cortas y sin markdown, con numeros escritos como se pronuncian, adecuadas para sintesis de voz y para entradas con errores de transcripcion ASR.
- Razonamiento matematico y logico asistido: resuelve problemas paso a paso con etiquetas think antes de dar la respuesta final, util en tutoria o comprobacion de calculos.
- Automatizacion de consultas financieras y de mercado: llama a las herramientas de bolsa y criptomonedas para componer respuestas con datos actualizados en lugar de inventarlos.
- Busqueda de codigo en repositorios locales: utiliza la herramienta de busqueda de codigo para localizar simbolos y ficheros y responder con referencias concretas.
- Prototipado de agentes con tool calling: sirve como banco de pruebas para disenar agentes multi-paso con llamadas a funciones en formato `<tool_call>` o JSON.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Evaluacion global | 43/48 (89,6 %) frente al 68,4 % del modelo base (+28,9 puntos) |
| Tareas held out (generalizacion) | 24/29 (82,8 %) |
| Tareas vistas en entrenamiento (memorizacion) | 19/19 (100,0 %) |
| Velocidad en 2x Tesla T4, 4-bit | 5,46 tokens/s, 10,3 s por tarea |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores corresponden a la evaluacion interna del autor sobre un conjunto fijo y pequeno.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 9B en float16 ronda los 18 GB; en 4-bit, aproximadamente 5-6 GB mas el adaptador.
- GPU recomendadas: A100 o H100 para inferencia en float16 con margen; en cuantizacion 4-bit cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080.
- Cabe en GPU de consumo: si, en cuantizacion 4-bit o mediante la version GGUF (por ejemplo, RTX 3060 de 12 GB o superiores).
- Opciones de despliegue: transformers con peft (`PeftModel.from_pretrained`), llama.cpp u Ollama con la version GGUF publicada, vLLM si se fusiona el adaptador con el modelo base.
- Latencia y throughput estimados: 5,46 tokens/s y 10,3 s por tarea medidos en 2x Tesla T4 con cuantizacion 4-bit; no hay datos de otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISION-Ornith-1.5-9B | 9B base + LoRA | no disponible | 89,6 % en evaluacion interna | MIT | Adaptador PEFT y GGUF en Hugging Face |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | 68,4 % en la misma evaluacion interna | MIT | Modelo base en Hugging Face |
| Otros asistentes de escritorio con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base, sobre el que el adaptador mejora 28,9 puntos en la evaluacion interna. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenado con unas pocas horas diarias de computo en 2x T4: es una actualizacion continua pequena, no un preentrenamiento, y no anade conocimiento nuevo.
- El pool de entrenamiento esta dominado por curriculos publicos de codigo y matematicas; el comportamiento especifico de la aplicacion VISION es una minoria de la mezcla.
- La evaluacion es un smoke test sobre un conjunto fijo y pequeno, no un estudio exhaustivo; una puntuacion alta no garantiza calidad general.
- Riesgo de alucinacion en respuestas factuales y en llamadas a herramientas, especialmente fuera de las 27 herramientas entrenadas.
- Solo soporta ingles; no se garantiza comportamiento en otros idiomas.
- El comportamiento de seguridad es de seguimiento de instrucciones, no una garantia: la aplicacion debe imponer permisos de forma independiente y nunca tratar el juicio del modelo como frontera de seguridad.
- Uso fuera de alcance: consejo medico, legal o financiero; sistemas que requieran correccion garantizada sin revision humana; control autonomo del ordenador (el modelo propone y explica, no hace clic, escribe ni borra por si mismo); sistemas criticos de seguridad.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el adaptador no incorpora garantias de ningun tipo.
- El repositorio contiene solo pesos de adaptador; es necesario cargar el modelo base ornith-ai/Ornith-1.5-9B para su uso.

## Enlaces
- Repositorio del adaptador en Hugging Face: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Version GGUF: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Repositorio GitHub del proyecto: https://github.com/Akilesh8950/VISION
- Aplicacion de escritorio VISION para Windows: demo local, no alojada, segun la model card
