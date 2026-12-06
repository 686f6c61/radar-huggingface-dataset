# roman220220/NVIDIA-Nemotron-3-Nano-4B-JANG-GPTQ-ipsupport-code-lora

## Resumen

NVIDIA-Nemotron-3-Nano-4B es un modelo de lenguaje de aproximadamente 4.000 millones de parametros desarrollado por NVIDIA, publicado originalmente en BF16 bajo su licencia abierta Nemotron. Esta ficha concreta corresponde a una adaptacion de terceros realizada por el usuario roman220220: un fine-tune LoRA sobre el modelo base, orientado a tareas de agente de programacion (coding agent) y con capacidad de tool calling entrenada explicitamente, posteriormente cuantizado a 8 bits para el ecosistema MLX de Apple.

El modelo resuelve un problema muy concreto: servir de motor local para IPSupport Code, un agente de programacion de terminal que analiza, corrige, prueba y reporta sobre repositorios reales. Para ello se entrena el modelo con datos de tool-calling y se empaqueta en formato MLX cuantizado, de modo que pueda ejecutarse en Mac mediante LLMTray, que expone el modelo a traves de una API compatible con OpenAI.

La relevancia de esta ficha es doble. Por un lado, documenta una receta tecnica poco habitual y bien justificada: LoRA limitado exclusivamente a las proyecciones de atencion (q_proj/k_proj/v_proj/o_proj), cuantizacion 8 bits con group_size 64 mediante la herramienta estandar de MLX, y un analisis explicito de por que GPTQ calibrado rinde peor que la cuantizacion naive round-to-nearest en este caso. Por otro, advierte de que no es un modelo de chat general: su comportamiento esta sesgado hacia la llamada de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `nemotron_h`), con codigo personalizado (`custom_code`) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits uniforme, group_size 64 (8.503 bits/peso); tamano resultante ~4,0 GB frente a ~7,5 GB en BF16 |
| Idiomas soportados | No disponible (la model card muestra ejemplos en ingles y ruso, sin listado oficial) |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors, formato MLX (libreria `mlx`), 8-bit |

## Arquitectura y entrenamiento

La base es un transformer denso de NVIDIA perteneciente a la familia Nemotron 3 Nano, con identificador de arquitectura `nemotron_h` y requerimiento de codigo personalizado para su carga. Sobre ese modelo base en BF16 se aplica un adaptador LoRA con `lora_r=32` y `lora_alpha=64`, dirigido unicamente a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), sin tocar las capas MLP (`up_proj`, `down_proj`). El conjunto de entrenamiento es el dataset de tool-calling de IPSupport Code, ampliado con unas 125 conversaciones sinteticas sin llamada a herramienta (saludos, preguntas de aclaracion y respuestas factuales directas), cada una con un bloque de razonamiento real y no vacio.

La receta incluye varias decisiones tecnicas documentadas por el autor. Primero, se detecto que entrenar LoRA conjuntamente sobre atencion y MLP degradaba gravemente la competencia general en codigo (el C++ pasaba de compilar correctamente a fallar en casi todas las muestras, con includes ausentes y funciones de libreria inventadas), efecto que no se reproducia entrenando solo atencion o solo MLP. Segundo, el pipeline GPTQ propio del proyecto, calibrado con Hessian, se estanco en torno al 65 por ciento de la tasa de compilacion exitosa de C++ del modelo sin cuantizar, independientemente del numero de bits o del corpus de calibracion, mientras que la cuantizacion naive round-to-nearest de `mlx_lm.convert` rindio igual o mejor al mismo ancho de bits; la hipotesis del autor es que la correccion de GPTQ optimiza la fidelidad de reconstruccion para la distribucion de activaciones del corpus de calibracion, que no contiene C++. Por ello la version final usa `mlx_lm.convert -q --q-bits 8 --q-group-size 64` sin GPTQ personalizado.

## Capacidades

- Generacion de codigo en C++ y Python, con verificacion mediante compilacion y ejecucion en las pruebas del autor.
- Tool calling / function calling entrenado de forma explicita sobre datos de agente de programacion.
- Razonamiento multi-paso orientado a agentes: leer archivos, ejecutar comandos, aplicar correcciones y reportar resultados.
- Cierre correcto de las etiquetas think en respuestas conversacionales, tras la incorporacion de ejemplos sin herramienta.
- Respuestas directas a saludos, preguntas de aclaracion y consultas factuales sencillas.
- Capacidad multilingue limitada y no documentada oficialmente; la model card muestra interacciones en ingles y en ruso.
- Integracion con LLMTray, que sirve el modelo mediante una API compatible con OpenAI.

## Casos de uso

- Agente de programacion en terminal: el modelo se conecta a IPSupport Code a traves del endpoint OpenAI-compatible de LLMTray para analizar un repositorio, localizar el fallo, proponer un parche, ejecutar las pruebas y generar un informe. Es su escenario de diseno y el unico para el que fue entrenado.
- Correccion de errores de compilacion en C++: dado un mensaje de error y el arbol de fuentes, el modelo puede inspeccionar los archivos relevantes mediante herramientas y aplicar los includes o cambios de firma necesarios.
- Refactorizacion guiada por pruebas en Python: el agente lee los tests existentes, ejecuta la suite, identifica los modulos que fallan y propone cambios incrementales verificables.
- Automatizacion de tareas de mantenimiento de repositorios: actualizacion de dependencias, ajuste de scripts de CI o generacion de parches pequenos que requieren lectura de archivos y ejecucion de comandos.
- Asistente local con privacidad de codigo: al ejecutarse en una Mac mediante MLX, el codigo del repositorio no sale del equipo, lo que resulta adecuado para entornos con restricciones de confidencialidad.
- Evaluacion de pipelines de agentes: sirve como modelo pequeno de referencia para probar orquestaciones de tool calling, plantillas de chat y flujos de razonamiento antes de escalar a modelos mayores.
- Chat tecnico acotado: con una regla de sistema que restrinja la llamada de herramientas y una temperatura baja, puede usarse para consultas puntuales sobre codigo, aunque no es su proposito principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta pruebas internas de compilacion y ejecucion sobre C++ y Python, con 3 semillas y 3 temperaturas, indicando que el rendimiento en generacion de codigo es comparable al techo del modelo base sin fine-tune. El autor menciona que el pipeline GPTQ propio alcanzaba aproximadamente el 65 por ciento de la tasa de compilacion exitosa del modelo sin cuantizar, sin detallar la cifra absoluta.

## Requisitos de hardware

- VRAM o memoria unificada estimada: ~4,0 GB para los pesos en 8 bits, mas overhead de contexto y cache KV; en la practica conviene disponer de 6-8 GB libres.
- Plataforma objetivo: Apple Silicon mediante MLX; el autor distribuye LLMTray para Mac (DMG), lo que sugiere un flujo de despliegue centrado en macOS.
- GPU NVIDIA: no se documenta soporte nativo para CUDA en esta publicacion MLX; seria necesario reconvertir el adaptador o el modelo a otro formato.
- GPU consumer: en equipos Apple con memoria unificada de 8 GB o superior el modelo deberia caber con margen limitado; no hay datos de rendimiento en RTX 4090 u otras GPU consumer para esta variante.
- Opciones de despliegue: LLMTray (servidor OpenAI-compatible), libreria `mlx` / `mlx_lm`; vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Nemotron-3-Nano-4B + LoRA ipsupport-code, MLX 8-bit) | ~4B | No disponible | MLX 8-bit, safetensors | nvidia-nemotron-open-model-license | Tool calling entrenado; orientado a agente de codigo en Mac |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | No disponible | BF16, safetensors | nvidia-nemotron-open-model-license | Modelo base sin fine-tune ni cuantizar; ~7,5 GB |
| Modelos de codigo de ~4B (familia Qwen Coder, por ejemplo) | ~4B | No disponible en esta ficha | Multiples (GGUF, safetensors) | Variable segun modelo | Alternativas genericas de generacion de codigo; no verificadas contra esta receta |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- No es un modelo de uso autonomo: esta pensado para ejecutarse dentro de LLMTray y ser consumido por IPSupport Code; usarlo suelto no es el flujo previsto.
- Fuerte sesgo hacia la llamada de herramientas: incluso en conversacion general puede invocar herramientas para charla trivial. El autor senala que el hermano de 30B llama a una herramienta de imagen en 10 de 20 casos ante un "hello"; este modelo de 4B no se midio por separado.
- Mitigaciones parciales: una regla de sistema que limite las llamadas a peticiones explicitas y una temperatura baja reducen el comportamiento; para chat general se recomienda un modelo sin este fine-tune.
- Degradacion conocida si se entrena LoRA sobre atencion y MLP a la vez: el autor documenta perdida grave de competencia en C++. Cualquier reentrenamiento deberia respetar la restriccion a proyecciones de atencion.
- La cuantizacion GPTQ calibrada no aporta ventaja en este caso segun las pruebas del autor; usar recetas GPTQ propias puede degradar el rendimiento en codigo.
- Riesgo de alucinacion inherente a un modelo de ~4B, especialmente en APIs de librerias y funciones inexistentes; conviene validar siempre con compilacion y tests.
- Idiomas soportados no documentados oficialmente; el soporte mas alla del ingles y el ruso no esta verificado.
- Longitud de contexto no disponible; no se debe asumir una ventana amplia para repositorios grandes.
- Licencia `nvidia-nemotron-open-model-license`: es necesario revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar y la publicacion la etiqueta como `other`.
- El repositorio tiene muy poca traccion (91 descargas, 0 likes) y fue creado y actualizado en septiembre de 2026; no hay validacion independiente de la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/NVIDIA-Nemotron-3-Nano-4B-JANG-GPTQ-ipsupport-code-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Repositorio del agente IPSupport Code: https://github.com/ipsupport-llc/ipsupport-code
- Sitio de IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- LLMTray (repositorio): https://github.com/ipsupport-llc/llmtray
- LLMTray (descarga para Mac): https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- Documento de hallazgos de la sesion de entrenamiento (secciones 7u-7v): https://github.com/rromenskyi/quant-ternary (ruta `docs/session_findings_2026-09-11.md`)
