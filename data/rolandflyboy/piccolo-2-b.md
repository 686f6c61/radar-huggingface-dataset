# RolandFlyBoy/Piccolo-2-B

## Resumen

Piccolo-2-B es un modelo de lenguaje de 251,7 millones de parametros desarrollado por Roland Selmer (RolandFlyBoy), afinado a partir de la version base Piccolo-2, que a su vez deriva del destilado SmolLM2-1.7B-Instruct. Emplea una arquitectura transformer decoder-only del estilo Qwen3 y esta especializado en conversacion en ingles y en tool calling, con una ventana de contexto de 4.096 tokens.

Su relevancia radica en que alcanza capacidades de chat estructurado y llamada a herramientas en un tamano de solo 252M de parametros, lo que permite su despliegue en CPU, portatiles y dispositivos con recursos muy limitados. El repositorio distribuye pesos en safetensors y GGUF (F16 y Q8_0), y la cuantizacion recomendada ocupa solo 269 MB con un aumento de perplejidad de +0,08% respecto a la precision completa.

El entrenamiento consistio en supervised fine-tuning durante 2 epocas sobre 278 millones de tokens de respuesta, con un coste computacional aproximado de 12 horas de GPU H200 (incluyendo generacion de datos, evaluacion y ejecuciones repetidas). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3) |
| Parametros totales | 251,7M (251.694.080) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | F16 (precisa) y Q8_0 (recomendada); safetensors en precision de referencia |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tokenizer | SmolLM2 (49.152 tokens) |
| Modelo base | RolandFlyBoy/Piccolo-2 |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con el diseno de Qwen3, sin componentes MoE ni hibridos. El tokenizer procede de SmolLM2 y maneja un vocabulario de 49.152 tokens. La ventana de contexto es de 4.096 tokens, limite que el autor destaca expresamente porque el prompt de sistema y las definiciones de herramientas consumen parte del presupuesto de contexto.

El proceso de entrenamiento partio de la version Piccolo-2 (en el commit 1c1e32d), que a su vez habia sido destilada de SmolLM2-1.7B-Instruct. El fine-tuning supervisado se realizo durante 2 epocas sobre 278 millones de tokens de respuesta, con un coste total estimado de cerca de 12 horas de GPU H200. La plantilla de chat esta incluida tanto en el tokenizer como en cada archivo GGUF, y la generacion recomendada usa temperatura 0,7 y top-p 0,9.

Una innovacion practica del autor es la seleccion de la cuantizacion Q8_0 como archivo recomendado: se trata del fichero mas pequeno cuya perplejidad sobre texto reservado se mantiene dentro del 2% de la precision completa (+0,08% ± 0,06% de perplejidad relativa), optimizando el compromiso entre tamano (269 MB) y calidad.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno hasta 4.096 tokens de contexto.
- Tool calling en el formato de Qwen3: el modelo emite llamadas como JSON entre etiquetas tool_call, y los resultados se devuelven como mensajes de tipo tool.
- Conjunto especifico de nueve herramientas entrenadas: `web_search`, `open_page`, `calculate`, `get_current_time`, `get_weather`, `run_python`, `search_documents`, `read_file` y `write_file`, con nombres, descripciones y parametros concretos.
- Razonamiento de varios pasos via encadenamiento de llamadas a herramientas y uso de resultados intermedios.
- Compatibilidad con runners que interpretan el formato de Qwen3, como llama.cpp en modo servidor con `--jinja`, que devuelve las llamadas como resultados estructurados.
- Plantilla de chat embebida en el tokenizer y en los GGUF.
- Inferencia en CPU via llama.cpp y Ollama, y en Apple Silicon via mlx-lm.

## Casos de uso

- Asistentes conversacionales en portatiles y dispositivos de borde: con 269 MB en Q8_0 cabe en memoria de cualquier maquina, y la ventana de 4.096 tokens permite mantener el historial de conversacion y las definiciones de herramientas dentro del contexto.
- Agentes web minimos: el modelo llama a `web_search` y `open_page` para responder consultas actuales y devuelve los resultados al runner, que reinyecta el texto como mensaje de herramienta.
- Automatizacion de calculo y conversiones: `calculate` permite resolver sumas, porcentajes y conversiones de forma exacta sin depender del calculo aproximado del propio modelo.
- Generacion y ejecucion de codigo controlada: `run_python` ejecuta fragmentos en un sandbox y devuelve lo impreso, lo que hace viable un asistente de scripting para tareas de datos o fechas.
- Gestion de ficheros en un espacio de trabajo local: las herramientas `read_file` y `write_file` permiten leer y modificar documentos de un directorio de trabajo desde el asistente.
- Busqueda sobre documentacion interna: `search_documents` devuelve pasajes relevantes de politicas, manuales o informes con el titulo del documento, util para soporte de primer nivel sobre una base local.
- Consultas meteorologicas y de fecha: `get_weather` y `get_current_time` proporcionan informacion actual en lugar de depender del conocimiento congelado en los pesos.
- Prototipado rapido de pipelines de herramientas: al integrarse en transformers y llama.cpp, sirve como banco de pruebas de bajo coste para validar esquemas de function calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la perplejidad relativa de las cuantizaciones respecto a la precision completa: Q8_0 presenta +0,08% ± 0,06%.

| Archivo | Precision | Tamano | Perplejidad relativa |
|---|---|---:|---:|
| `piccolo-2-b-F16.gguf` | Completa | 505 MB | Referencia |
| `piccolo-2-b-Q8_0.gguf` | 8 bits | 269 MB | +0,08% ± 0,06% |

## Requisitos de hardware

- VRAM estimada: con Q8_0 (269 MB de pesos) la inferencia completa cabe en torno a 0,4-0,5 GB en memoria, incluyendo cache KV para 4.096 tokens; en F16 (505 MB) se estima alrededor de 0,7-0,8 GB.
- GPU recomendadas: no requiere GPU. En caso de disponer de ella, funciona sin problemas en tarjetas consumer como RTX 3060, RTX 4060 o cualquier modelo con 6 GB o mas por pura holgura, aunque el modelo queda muy desaprovechado en ellas.
- Cabe en GPU consumer y tambien en CPU: es un modelo pensado para ejecucion en CPU y en Apple Silicon (via mlx-lm), y compite con aplicaciones de escritorio en cuanto a huella de memoria.
- Opciones de despliegue: llama.cpp (`llama-cli -hf RolandFlyBoy/Piccolo-2-B:Q8_0 -c 4096 -cnv`), Ollama (`ollama run hf.co/RolandFlyBoy/Piccolo-2-B:Q8_0`), transformers, mlx-lm, LM Studio, Jan y text-generation-inference (el repo esta marcado como endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, cabe esperar decenas de tokens por segundo en CPU moderna y cientos en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Piccolo-2-B | 251,7M | 4.096 | Apache 2.0 | safetensors, GGUF | Inglés, tool calling entrenado sobre 9 herramientas |
| SmolLM2-1.7B-Instruct | 1.700M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo mayor del que deriva Piccolo por destilacion |
| Modelos Qwen3 pequenos | no disponible | no disponible | no disponible | no disponible | Referencia arquitectonica; no dispongo de datos verificados de la variante de 0,6B |

No se dispone de datos verificados adicionales de modelos comparables dentro de la informacion proporcionada, por lo que no se pueden contrastar benchmark ni rendimiento entre ellos.

## Limitaciones y advertencias

- Solo soporta ingles: las capacidades en castellano no estan entrenadas ni evaluadas.
- Ventana de contexto de 4.096 tokens: el prompt de sistema, las definiciones de herramientas y el historial de conversacion comparten ese presupuesto; hay que cargar el modelo explicitamente a 4.096 tokens, porque los valores por defecto de la aplicacion pueden diferir.
- Tool calling fragil ante cambios: el autor indica que las nueve herramientas deben ofrecerse exactamente con los nombres, descripciones y parametros especificados; variar el esquema puede degradar la tasa de llamadas correctas.
- Riesgo de alucinacion: al ser un modelo pequeno destilado, es propenso a inventar resultados en tareas de conocimiento o a omitir el uso de herramientas cuando deberia; conviene forzar el uso de `web_search`/`calculate` para datos actuales o aritmetica.
- Sin datos de benchmarks publicos ni evaluaciones de sesgos: no hay evidencias cuantitativas de calidad, seguridad ni sesgo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se ha publicado hoy: no hay validacion comunitaria independiente.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, la ausencia de datos de evaluacion hace recomendable validar el comportamiento en dominio antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolandFlyBoy/Piccolo-2-B
- Modelo base: https://huggingface.co/RolandFlyBoy/Piccolo-2
- Modelo del que deriva la destilacion: SmolLM2-1.7B-Instruct (referencia en la model card, sin URL directa en la informacion proporcionada)
- Paper, blog, repositorio o demos adicionales: no disponibles en la informacion proporcionada.
