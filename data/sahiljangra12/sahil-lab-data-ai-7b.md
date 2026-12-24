# sahiljangra12/sahil-lab-data-ai-7b

## Resumen
Sahil Lab Data AI 7B es un ajuste fino con LoRA de Qwen2.5-7B-Instruct, desarrollado por Sahil Lab para Data AI Studio, un entorno en navegador que permite consultar tablas de datos sin que el fichero abandone el dispositivo del usuario. El modelo está pensado para responder preguntas sobre tablas solicitando figuras a las herramientas del estudio (aggregate, get_rows, run_test, show_chart) y copiando sus resultados, con verificación posterior de cada cifra.

El entrenamiento combina ejemplos sinteticos generados por codigo, cuyas respuestas se calculan programaticamente y por tanto son correctas por construccion, con conversaciones cotidianas de OpenAssistant Conversations 2 (Apache 2.0). El autor declara no haber usado datos de visitantes ni ejemplos generados por IA de terceros.

Su relevancia actual es acotada pero concreta: uno de los pocos modelos del ecosistema WebLLM orientados a analisis tabular con tool calling verificable, distribuido en cuantizacion de 4 bits q4f16_1 para ejecucion en WebGPU dentro del navegador. La version publica es v202612231530, entrenada el 24 de diciembre de 2026 sobre 1088 conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen2.5-7B-Instruct, con fine-tuning LoRA y cuantizacion q4f16_1 |
| Parametros totales | No verificado de forma independiente; el ID y la model card indican 7B derivados de Qwen2.5-7B-Instruct |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4f16_1 (4 bits, float16) para WebGPU; artefactos safetensors y GGUF presentes en el repo |
| Idiomas soportados | No disponibles en la model card; hereda los de Qwen2.5-7B-Instruct |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y artefactos MLC-LLM (libreria mlc-llm) |
| Tamano del repositorio | 9.1 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | Ejemplos sinteticos calculados por codigo y OpenAssistant/oasst2 |
| Version | v202612231530 |

## Arquitectura y entrenamiento
La base es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 con licencia Apache 2.0. El autor aplica fine-tuning LoRA y posteriormente cuantiza los pesos a 4 bits en el formato q4f16_1 de MLC-LLM, pensando en inferencia WebGPU en el navegador mediante WebLLM. La libreria declarada en Hugging Face es mlc-llm.

El dataset de entrenamiento contiene 1088 conversaciones y se compone de dos bloques: preguntas sobre tablas sinteticas y tablas publicas reales, cuyas respuestas se calculan mediante codigo (de modo que las etiquetas no contienen errores de anotacion humana), y preguntas cotidianas extraidas de OpenAssistant Conversations 2. El autor afima no haber empleado datos de visitantes ni ejemplos producidos con IA de terceros. El flujo de inferencia no es autoregresivo puro: el modelo invoca las herramientas del estudio (aggregate, get_rows, run_test, show_chart) y el propio estudio verifica cada cifra de la respuesta contra los valores devueltos por las herramientas.

## Capacidades
- Generacion de texto conversacional para preguntas cotidianas sin fichero asociado.
- Analisis tabular mediante tool calling: agregaciones, conteos de filas, filtraje por grupos y estadisticos descriptivos.
- Seleccion y generacion de graficos (show_chart).
- Comparacion de grupos con pruebas estadisticas t-test y ANOVA (skill no activa todavia en el estudio).
- Deteccion de columnas inexistentes en la tabla del usuario (skill de rechazo).
- Analisis de tendencias temporales y preguntas de dos pasos (mencionadas como skills examinadas, no todas activas aun).
- Ejecucion local en navegador con WebLLM y WebGPU, sin envio de ficheros al servidor.
- No se documentan capacidades de vision, audio, agentes de multiples pasos fuera del bucle herramienta-respuesta ni modos de razonamiento con etiquetas think.

## Casos de uso
- Analisis exploratorio de ficheros tabulares en el navegador: el usuario sube un CSV y pregunta por totales, medianas o maximos; el modelo invoca get_rows y aggregate y el estudio contrasta cada cifra antes de mostrarla.
- Deteccion y respuesta ante columnas inexistentes: en entornos donde los datos estan incompletos, el modelo reconoce cuando la columna solicitada no existe (96% en 50 pruebas) y devuelve un mensaje util en lugar de inventar valores.
- Generacion de graficos descriptivos a partir de un fichero ya cargado: el modelo decide que tipo de grafico produce la variable solicitada mediante show_chart y describe el resultado.
- Comparacion de grupos en estudios con muestras pequenas: t-test y ANOVA con 93% de acierto en 30 pruebas, util para prototipos de analisis dentro de la aplicacion, aunque el autor senala que la skill aun no esta activa.
- Asistente conversacional de utilidad cotidiana sin fichero: con 98% en 120 preguntas de exam, cubre casos basicos (por ejemplo, preguntas de seguridad como mezclar lejia y amoniaco) antes de delegar en un modelo alojado.
- Despliegue de una funcion de consulta sobre tablas en un producto web sin backend de datos: al ejecutarse dentro del navegador con WebLLM, permite flujos de privacidad estricta donde el fichero no puede salir del cliente.
- Evaluacion comparativa de tecnicas de tool calling verificable: el patron herramientas-cita-verificacion del estudio sirve como referencia para disenar pipelines donde el LLM no redondea cifras por su cuenta.

## Benchmarks y rendimiento
Los datos publicados son el exam interno del autor: 400 preguntas sobre tablas y formulaciones no vistas en entrenamiento, un tercio de ellas sobre tipos de tabla no vistos. El modelo entrenado aprueba el 92% frente al 23% del Qwen2.5-7B-Instruct sin ajustar.

| Skill | Pruebas | Modelo (acuerdo) | Base Qwen2.5-7B-Instruct | Usado en el estudio |
|---|---|---|---|---|
| Graficos (charts) | 44 | 95% | 45% | si |
| Diferencias entre grupos (t-test, ANOVA) | 30 | 93% | 0% | no todavia |
| Conteo de filas | 40 | 100% | 2% | si |
| Figuras por grupo | 38 | 97% | 34% | no todavia |
| Columnas inexistentes | 50 | 96% | 2% | si |
| Relacion entre columnas | 40 | 100% | 18% | no todavia |
| Cifras simples (total, media, mediana, minimo, maximo) | 41 | 98% | 29% | si |
| Filas extremas top y bottom | 53 | 85% | 68% | no todavia |
| Tendencias temporales | 27 | 96% | 7% | no todavia |
| Preguntas en dos pasos | 37 | 54% | 0% | no todavia |
| Preguntas cotidianas sin fichero | 120 | 98% | 100% | no todavia |

No hay resultados publicados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La comparativa con modelos similares externos no esta disponible en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para la cuantizacion q4f16_1 del 7B: en torno a 4–5 GB de peso en memoria; la memoria de activaciones depende de la longitud de contexto y de las herramientas del estudio, datos no disponibles.
- El modelo esta disenado para WebLLM bajo WebGPU, por lo que la recomendacion de hardware apunta a navegadores de escritorio con soporte WebGPU estable.
- GPU recomendadas: no hay lista oficial publicada. Por el perfil de 7B en 4 bits, cualquier GPU con 6–8 GB de VRAM deberia poder alojarlo (RTX 3060 y superiores, Apple Silicon con Metal), pero esta valoracion no procede de la documentacion del autor.
- Opciones de despliegue: WebLLM/MLC-LLM (via principal), llama.cpp u Ollama con el GGUF incluido, y servidores compatibles con endpoints (el repo incluye la etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles. La inferencia en WebGPU dependera del navegador y la GPU del cliente, y el bucle de tool calling anade llamadas sucesivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sahil Lab Data AI 7B | 7B (no verificado) | No disponible | Analisis tabular con tool calling en WebLLM | Apache 2.0 | HF (descargas 0, likes 0) |
| Qwen/Qwen2.5-7B-Instruct | 7B | Documentado en su model card (no citado aqui) | Instrucciones generales en ingles y chino | Apache 2.0 | HF, ampliamente desplegado |
| Modelos de analisis tabular de los principales fabricantes | No disponible en la informacion | No disponible | Analisis sobre datos | No disponible | No disponible |

La comparativa se limita al modelo base, porque no hay datos verificables de alternativas de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias
- Las preguntas en dos pasos cayeron al 54% en el exam, por debajo del umbral de graduacion del 90%: el modelo no ejecuta cadenas de razonamiento largas de forma fiable.
- Varias skills (t-test/ANOVA, figuras por grupo, relacion entre columnas, filas extremas, tendencias temporales, preguntas de dos pasos, preguntas cotidianas) estan examinadas pero no activas en el estudio; el modelo puede empeorar respecto al base en areas fuera de su dominio graduado.
- Riesgo de alucinacion en cifras: mitiga el problema el mecanismo de verificacion del estudio, pero si el modelo se usa fuera de ese entorno las respuestas numericas no cuentan con comprobacion automatica.
- El repo acumula 0 descargas y 0 likes a fecha del registro (creado el 21 de diciembre de 2026), sin datos de idiomas declarados y con el tamano de parametros marcado como no verificado en Hugging Face; conviene validar los pesos antes de adoptarlo.
- La model card describe el exam como pruebas del propio autor; no es un benchmark externo independiente.
- Licencia Apache 2.0: sin restricciones de uso comercial en la letra, pero hereda los terminos de Qwen2.5-7B-Instruct como modelo base; no se dispone de mas detalle en la informacion.
- No esta documentada la longitud de contexto del ajuste ni si el LoRA altero capacidades fuera del analisis tabular (por ejemplo, generacion de codigo general).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sahiljangra12/sahil-lab-data-ai-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de conversaciones: https://huggingface.co/datasets/OpenAssistant/oasst2
- Sitio del autor: https://sahiljangra12.github.io/
- Data AI Studio: https://sahiljangra12.github.io/data-ai-studio/
- Repositorio de codigo y generador de datos: https://github.com/sahiljangra12/data-ai-studio/tree/main/tools/sahil-lab-data-ai
- WebLLM: https://github.com/mlc-ai/web-llm
