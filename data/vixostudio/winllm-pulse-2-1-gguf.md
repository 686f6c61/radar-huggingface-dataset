# VixoStudio/WinLLM-Pulse-2.1-GGUF

## Resumen

WinLLM Pulse 2.1 es un ajuste fino derivado de huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT (a su vez una variante sin censura de Qwen2.5-3B-Instruct de Alibaba), publicado por VixoStudio como archivo GGUF cuantizado en Q4_K_M. El modelo esta pensado como motor de generacion de texto para la aplicacion Android WinAi, donde se ejecuta de forma completamente offline con un prompt de sistema propio y un limite adaptativo de tokens. Su enfoque principal es la resolucion de problemas matematicos con explicaciones paso a paso y la escritura de formulas en LaTeX.

El autor lo entrena con QLoRA de 4 bits sobre 3300 ejemplos matematicos anotados con soluciones paso a paso y 900 ejemplos de conversacion general. El resultado se fusiona con la base, se convierte a GGUF y se cuantiza a Q4_K_M. Con 3.085.938.688 parametros y una ventana de contexto de 4096 tokens, es un modelo de tamano pequeno disenado para hardware movil o GPUs de consumo, no para despliegues de servidor.

Su relevancia radica en dos puntos: por un lado, la cadena de dependencias (Qwen2.5-3B-Instruct abliterado, Apache-2.0) permite uso comercial sin restricciones; por otro, muestra un flujo completo de especializacion de un modelo abliterado mediante LoRA ligero para una tarea concreta (matematicas de nivel escolar) y su distribucion en llama.cpp. La model card no publica benchmarks estandar ni el dataset de entrenamiento, lo que limita su evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct), cuantizada a GGUF Q4_K_M |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `WinLLM-Pulse-2.1-Q4_K_M.gguf`, 1.929.911.008 bytes) |

Datos adicionales de la model card: plantilla de chat ChatML, SHA-256 del archivo `a8295c5f681e0628101553ef0e437d7f2afffd54866df346cf406b665e809c07`, tamano total del repositorio 1.9 GB, pipeline text-generation y compatibilidad con endpoints.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct a traves de la variante abLiterated-SFT de huihui-ai, que aplica la tecnica de abliteration para eliminar la direccion de rechazo del espacio de activaciones. No se introduce ninguna modificacion estructural: el ajuste fino es de tipo QLoRA, con adaptadores de rango r=32 y alpha=64, cuantizacion NF4 con doble cuantizacion en la base, learning rate de 0.0001 con decaimiento coseno, batch efectivo de 8 (batch 1, grad_accum 8) y longitud de secuencia 512.

El entrenamiento cubre 140 pasos, equivalentes a 0.339 epocas sobre 3300 ejemplos, validando sobre 96 ejemplos. Las metricas reportadas son train_loss de 0.8690 y eval_loss de 0.6853, con un pico de VRAM de 4.65 GiB y un tiempo total de 1143.7 segundos. El adaptador se fusiona con la base y el resultado se convierte a GGUF y se cuantiza a Q4_K_M. No se indica el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversational en ruso e ingles con plantilla ChatML.
- Resolucion de matematicas de nivel escolar: ecuaciones lineales, fracciones, porcentajes, geometria (area, perimetro, angulos), probabilidad, ecuaciones cuadraticas y texto de area de Pitagoras.
- Escritura de formulas en LaTeX y explicaciones paso a paso ("modo paso a paso" en la aplicacion WinAi).
- Capacidad conversacional general adquirida del modelo base (dialogo multi-turno mientras quepa en 4096 tokens).
- Ejecucion local con llama.cpp, llama-server y Ollama; compatible con endpoints.
- No se documenta en la model card soporte explicito de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Resolucion de ejercicio matematico offline en movil: dentro de WinAi, el modelo atiende la consulta, desarrolla la ecuacion paso a paso y devuelve la formula en LaTeX sin conexion, con un prompt de sistema que fija la notacion.
- Tutor de matematicas de secundaria en ruso o ingles: el modelo explica cada transicion entre pasos y admite preguntas de seguimiento mientras la conversacion quepa en 4096 tokens.
- Generacion de material docente en LaTeX: el modelo escribe expresiones listas para insertar en documentos, util para hojas de ejercicios o enunciados sencillos.
- Chat de apoyo en escritorio con llama-server: expuesto en `127.0.0.1:8080`, sirve como API local para integrar en un editor o una CLI de notas sin enviar datos a terceros.
- Pruebas de integracion de llama.cpp y plantillas ChatML: el archivo GGUF con `--jinja` sirve para validar tuberias de inferencia en entornos con GPU de 6-8 GB.
- Prototipado de asistentes especializados mediante loRA adicional: al ser Apache-2.0 y de 3B, permite reajustar en un solo GPU de consumo (4-5 GiB de VRAM con QLoRA) para dominio propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible.

La model card solo reporta una evaluacion propia sobre 11 problemas de ejemplo, con los siguientes resultados cualitativos:

| Conversacion evaluada | Resultado reportado |
|---|---|
| Ecuaciones lineales, fracciones, porcentajes, area y perimetro, angulos, probabilidad, ecuacion cuadratica | Acierto |
| Teorema de Pitagoras sin prompt de sistema | Error en la muestra |
| Teorema de Pitagoras con prompt de sistema WinAi (formula explicita) | Acierto: hipotenusa 10 cm |
| Enunciados con redaccion libre | "Posibles asperezas" segun el autor |

No se reportan metricas de MMLU, HumanEval, GSM8K ni ninguna otra referencia publica.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2.2-2.8 GiB para el archivo Q4_K_M de 1.93 GB mas la cache KV a 4096 tokens (dependiendo del backend y del contexto asignado).
- Entrenamiento del adaptador: el autor reporta un pico de 4.65 GiB con QLoRA 4-bit NF4, batch 1 y grad_accum 8 a longitud de secuencia 512.
- GPU recomendadas: cabe con holgura en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares de consumo; tambien en A100/H100 si se necesita procesamiento por lotes. No se recomienda despliegue en tarjetas con menos de 4 GB de VRAM.
- Ejecucion en movil: disenado para Android en WinAi; no se especifica el hardware movil de referencia ni el motor de inferencia usado en la app.
- Opciones de despliegue documentadas: `llama-cli`, `llama-server` (con `--jinja`), y Ollama por ser GGUF con plantilla ChatML. No se menciona vLLM ni TGI, que requieren pesos safetensors.
- Latencia y throughput estimados: no disponibles; la model card no aporta datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| WinLLM-Pulse-2.1-GGUF | 3.085.938.688 | 4096 | Apache-2.0 | GGUF, Q4_K_M | Sin benchmarks; 11 tareas propias |
| Qwen2.5-3B-Instruct (Alibaba) | 3.08 B | 32 K segun documentacion publica del autor original | Apache-2.0 | safetensors y GGUF | No disponible en la informacion proporcionada |
| huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT | 3.08 B | no disponible | Apache-2.0 | safetensors | No disponible en la informacion proporcionada |
| Modelos 3B cuantizados en GGUF para movil (p. ej. Llama 3.2 3B Instruct) | 3.2 B | no disponible en la informacion proporcionada | licencia del fabricante | GGUF | No disponible en la informacion proporcionada |

La comparativa se limita a lo declarado en la ficha; los datos de rendimiento de los modelos vecinos no se han consultado en esta informacion.

## Limitaciones y advertencias

- Es un ajuste fino ligero (0.339 epocas, 140 pasos) sobre la base; la mejora se concentra en la tarea matematica supervisada y no implica mejoras generales.
- La base es una version abliterada de Qwen2.5-3B-Instruct, lo que elimina los rechazos de contenido; sin politicas adicionales puede producir contenido inapropiado en produccion.
- Sin prompt de sistema, el autor documenta al menos un error en la tarea del teorema de Pitagoras; la recomendacion es usar el prompt de WinAi y el modo paso a paso.
- El contexto util es de 4096 tokens frente a los 32 000 del modelo base segun documentacion publica del fabricante original, lo que limita conversaciones largas y el razonamiento con documentos extensos.
- Solo ruso e ingles declarados; el castellano no figura como idioma soportado.
- Riesgo de alucinacion en enunciados con redaccion libre, segun el propio autor.
- Solo se publica una cuantizacion Q4_K_M; no hay safetensors ni otras cuantizaciones (Q5, Q8, IQ4_XS) para reproducir el modelo o desplegarlo en vLLM/TGI.
- La model card no documenta la composicion del dataset de entrenamiento ni sus fuentes, lo que dificulta evaluar sesgos y contaminacion.
- Licencia Apache-2.0: uso comercial permitido con atribucion y aviso de cambios; conviene conservar las notas de licencia de la base y del repnego.
- El repositorio tiene 0 descargas y 0 likes al registro de consulta; no hay validacion externa de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Pulse-2.1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
