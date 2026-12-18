# wexlab/wex-memo-dense-4b-GGUF

## Resumen

wex-memo-dense-4b-GGUF es la version cuantizada en formato GGUF del modelo wex-memo-dense-4b, un modelo de lenguaje denso de 4,2 mil millones de parametros desarrollado por Wex Labs. Esta pensado para conversacion, generacion de codigo y uso de herramientas (tool calling) en ingles y ruso, con soporte de modo de razonamiento activable mediante etiquetas think en la plantilla de chat.

La relevancia de esta publicacion radica en que ofrece los pesos en GGUF listos para llama.cpp y Ollama, con cuatro niveles de cuantizacion (BF16, Q8_0, Q6_K y Q4_K_M) y una variante adicional denominada low-loop orientada a sesiones de agente largas. El modelo soporta una ventana de contexto de 131.072 tokens, aunque los comandos de ejemplo la limitan a 32.768 para ahorrar memoria.

La licencia es privada y prohibe la redistribucion, por lo que no es un modelo abierto en sentido estricto: su uso esta restringido a quien tenga acceso autorizado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 4.238.708.736 (4,2 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (y variantes -low-loop) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | other / private-no-redistribution (privada, sin redistribucion) |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo base wex-memo-dense-4b es un transformer denso de 4,2 B de parametros. La model card de esta version GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es la cuantizacion en GGUF con soporte completo de chat, razonamiento y tool calling en llama.cpp (build fdbe493) y Ollama 0.40. El modelo expone el razonamiento a traves del campo `reasoning_content` y las llamadas a herramientas en el campo estandar `tool_calls`, con un modo de pensamiento activado por defecto que puede desactivarse mediante `chat_template_kwargs` con `enable_thinking: false`. Existe tambien una variante low-loop pensada para reducir bucles en sesiones de agente prolongadas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y ruso.
- Razonamiento explicito mediante etiquetas think, activable o desactivable por peticion.
- Tool calling / function calling con soporte de multiples herramientas ofrecidas simultaneamente.
- Uso en agentes: el modelo maneja resultados de herramientas y continua la conversacion tras recibir la respuesta de una tool.
- Generacion de codigo (mencionada en la model card junto a chat y tool use).
- Contexto largo de hasta 131.072 tokens.
- Compatibilidad con endpoints OpenAI-compatible a traves de llama-server.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos de cliente sin truncar; su soporte de tool calling permite consultar sistemas internos (pedidos, tickets) durante la conversacion.
- Agentes de automatizacion con herramientas: con razonamiento activo y cuantizacion Q8_0 o superior, el modelo logra un 73-80% de acierto en llamadas a herramientas segun la prueba del autor, adecuado para pipelines donde el agente debe elegir entre varias herramientas.
- Asistente de codigo en local: al ejecutarse via llama.cpp u Ollama en hardware consumer, puede integrarse en editores o CLIs para autocompletado y generacion de codigo en entornos sin conexion o con requisitos de privacidad.
- Procesamiento de documentos largos en ruso e ingles: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos en ambos idiomas.
- Sesiones de agente prolongadas: la variante low-loop esta disenada especificamente para reducir bucles en tareas de agente de larga duracion, como navegacion web automatizada o ejecucion de tareas multi-paso.
- Despliegue en entornos con GPU limitada: la cuantizacion Q4_K_M (2,7 GB) permite ejecutar el modelo en GPUs consumer de gama media, habilitando prototipos de asistentes conversacionales en estaciones de trabajo sin acceso a la nube.
- Backend OpenAI-compatible para pruebas: llama-server expone una API compatible con OpenAI en el puerto 8080, lo que facilita sustituir el modelo en aplicaciones existentes sin cambiar el codigo cliente.

## Benchmarks y rendimiento

El autor publica una prueba propia de llamadas a herramientas correctas ("Right tool call") con 10 peticiones cortas, entre una y seis herramientas ofrecidas, y 60 muestras por celda. Los resultados son:

| Version | Tamano | Tool call correcto, razonamiento on | Tool call correcto, razonamiento off |
|---|---:|---:|---:|
| BF16 GGUF | 8,5 GB | 80% | 43% |
| Q8_0 GGUF (recomendado) | 4,5 GB | 73% | 47% |
| Q6_K GGUF | 3,5 GB | 70% | 50% |
| Q4_K_M GGUF | 2,7 GB | 57% | 45% |
| Pesos originales en vLLM | no disponible | 78% | 45% |

El propio autor advierte que, con 60 muestras por celda, las diferencias inferiores a unos 15 puntos pueden deberse al azar. En los fallos, el modelo casi siempre respondio en texto sin invocar herramienta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: BF16 ~8,5 GB de pesos; Q8_0 ~4,5 GB; Q6_K ~3,5 GB; Q4_K_M ~2,7 GB. A estos valores hay que sumar la memoria de la cache KV, que crece con la longitud de contexto configurada (el ejemplo usa `-c 32768` para ahorrar memoria).
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano de pesos, Q8_0 y Q6_K caben en GPUs consumer de 8-12 GB de VRAM; Q4_K_M cabe en GPUs de 6-8 GB; BF16 requiere al menos 12 GB.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con Q8_0/Q6_K, y de 6 GB con Q4_K_M, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: llama.cpp (llama-server, build fdbe493 verificado), Ollama 0.40 (con el Modelfile suministrado), vLLM para los pesos originales no cuantizados. LM Studio y otros programas basados en llama.cpp no han sido probados segun el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo sugeridos por el autor: `--temp 0.7 --top-p 0.95 --repeat-penalty 1.05`, con `--jinja` y `-ngl 99`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones oficiales con otros modelos en la informacion proporcionada. La unica comparacion disponible es interna, entre los propios pesos originales en vLLM y las cuantizaciones GGUF (ver tabla de benchmarks). Como referencia de categoria, el modelo compite por tamano con modelos densos de ~4 B de parametros, pero no hay datos verificables para establecer una comparativa tecnica con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wex-memo-dense-4b-GGUF | 4,2 B | 131.072 | privada, sin redistribucion | GGUF en Hub |
| Alternativas de ~4 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia privada con prohibicion explicita de redistribucion: no se puede compartir ni publicar el modelo; el uso comercial queda sujeto a los terminos del autor, no disponibles en detalle.
- Solo soporta ingles y ruso; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en la prueba de tool calling, los fallos se debieron a respuestas en texto sin invocar herramienta, no a invocaciones incorrectas.
- El modo de razonamiento desactivado degrada notablemente el acierto en tool calling (43-50% frente a 57-80% con razonamiento activo).
- La cuantizacion Q4_K_M reduce el acierto en tool calling al 57%, por lo que el autor recomienda Q8_0 o superior para trabajo con herramientas.
- La prueba de rendimiento del autor es pequena (60 muestras por celda) y las diferencias inferiores a ~15 puntos pueden ser ruido estadistico.
- LM Studio y otras herramientas basadas en llama.cpp no han sido verificadas.
- La ventana de 131.072 tokens es teorica; en la practica la memoria disponible limita el contexto efectivo (los ejemplos usan 32.768).
- El modelo no ha sido evaluado en benchmarks publicos estandar segun la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wexlab/wex-memo-dense-4b-GGUF
- Modelo base: https://huggingface.co/wexlab/wex-memo-dense-4b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
