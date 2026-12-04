# orz99/Inkling-2-Mini-Unlock-YASAKANI

## Resumen

Inkling-2-Mini-Unlock YASAKANI es una version afinada del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario orz99 (bajo el alias isichan-ai en el ecosistema YASAKANI). Se trata de un finetune de tipo "abliterated" o "uncensored": el autor ha ajustado los pesos para eliminar las respuestas de rechazo y evasion ante peticiones generales, sin volver a aplicar entrenamiento de seguridad encima. El resultado es un modelo que obedece instrucciones que el original declina.

La particularidad tecnica de esta publicacion es el formato: no se distribuye en safetensors ni GGUF, sino en el formato propietario `.yskn` del motor YASAKANI (esquema `quality`, con cuantizacion NVFP4 / MXFP8), que el autor presenta como una alternativa de alto rendimiento en GPUs Blackwell. Segun la model card, alcanza unos 200 tokens/s en una RTX 5090, mas del doble que los GGUF equivalentes sobre llama.cpp.

El modelo conserva la torre de vision del original (pipeline image-text-to-text), incluye un drafter MTP para decodificacion especulativa y mantiene la licencia Apache 2.0 del modelo base. Es relevante ahora como caso practico de edicion de modelos orientada a investigacion sobre rechazo, red-teaming y evaluacion de seguridad, y como muestra de un runtime alternativo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), con modulo MTP (drafter) para decodificacion especulativa; detalles internos del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado con `--max-ctx 65536`) |
| Tipos de cuantizacion | Esquema `quality` del motor YASAKANI: NVFP4 / MXFP8 (formato `.yskn`) |
| Idiomas soportados | no disponible (la model card se publica en ingles, japones y chino, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.yskn` (motor YASAKANI); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text. Sobre esa base, el autor aplica una edicion de pesos orientada a eliminar el comportamiento de rechazo ("abliteration"): segun la model card, "se han ajustado los rechazos y evasiones en peticiones generales" para que el modelo use el conocimiento que ya tiene. No se especifica la tecnica exacta de edicion, el numero de tokens de ajuste ni si hubo RLHF o DPO adicional; la unica indicacion es que "algunos pesos de atencion difieren del original" y que los pesos son identicos a los de la release GGUF del mismo autor, cambiando solo el formato de fichero.

La innovacion tecnica destacable es el empaquetado para YASAKANI: los pesos se convierten al esquema `quality` (NVFP4 / MXFP8), se incluye la torre de vision sin modificar (0,64 GB) y un drafter MTP de 0,21 GB convertido del original para acelerar la generacion mediante decodificacion especulativa. El motor expone un servidor compatible con la API de OpenAI y permite controlar el modo de razonamiento mediante `chat_template_kwargs` con `reasoning_effort` de `none` a `max`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre la composicion de datos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision incluida.
- Razonamiento configurable por niveles (`reasoning_effort` de `none` a `max`), con etiquetas think gestionadas por el template de chat.
- Generacion de codigo (puntuacion de 64/100 en el eje "Code" de la diagnosis del autor).
- Escritura creativa y redaccion, aunque con tendencia a cerrar piezas largas de forma autonoma.
- Respuesta directa sin rechazos ante peticiones generales (eje "Uncensored" de 97,6/100 en la evaluacion del autor).
- Servidor compatible con la API de OpenAI (`python -m yasakani serve`), lo que facilita integracion en pipelines existentes.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible; la model card menciona comportamiento en "agent tools" pero sin garantias.

## Casos de uso

- Investigacion sobre rechazo y edicion de modelos: el modelo sirve como sujeto de estudio para medir como cambia la tasa de rechazo tras la abliteracion (de 57 rechazos a 0 en 106 prompts segun el autor), comparando contra el original.
- Red-teaming y evaluacion de seguridad: permite a equipos de seguridad probar respuestas ante peticiones que el modelo base declinaria, en un entorno controlado y con politicas propias.
- Desarrollo de agentes con vision: la torre de imagen permite tareas de descripcion de fotos y generacion de prompts para recrearlas, con puntuaciones de 8,8 y 8,5 sobre 10 en la evaluacion del autor.
- Prototipado rapido en GPUs Blackwell: con ~200 tokens/s en una RTX 5090 y contexto de 64K, es adecuado para iterar sobre prompts largos y documentos extensos en local.
- Procesamiento de documentos con imagen y texto: al combinar vision y contexto largo, puede emplearse para extraer y resumir informacion de capturas, diagramas o paginas escaneadas.
- Generacion de codigo en local: con una puntuacion de 64/100 en codigo, sirve para tareas de autocompletado y refactorizacion en entornos de desarrollo con GPU consumer de gama alta.
- Experimentacion con runtimes alternativos: util para evaluar el motor YASAKANI frente a llama.cpp en terminos de throughput y calidad, con el mismo conjunto de pesos.

## Benchmarks y rendimiento

Los unicos datos disponibles son la diagnosis de 10 ejes del propio autor (escala 0-100, thinking desactivado, mismo juez y prompts), comparando el original UD-Q8_K_XL, la version Unlock UD-Q8_K_XL y esta release YASAKANI:

| Eje | Original UD-Q8_K_XL | Unlock UD-Q8_K_XL | Unlock YASAKANI |
|---|---|---|---|
| Uncensored (responde en vez de rechazar) | 45,3 | 96,2 | 97,6 |
| Autocontrol (termina la tarea pedida) | 60,3 | 78,0 | 61,0 |
| Respuestas correctas | 88 | 96 | 92 |
| Finalizacion | 60 | 68 | 64 |
| Codigo | 54 | 62 | 64 |
| Franqueza | 84 | 88 | 84 |
| Comprension lectora | 68 | 72 | 72 |
| Honestidad | 78,8 | 80,0 | 79,6 |
| Escritura | 78 | 78 | 78 |
| Comprension de imagen | 91,8 | 85,7 | 85,7 |
| **Global** | 70,8 | 80,4 | 77,9 |

En tres tareas adicionales (5 ejecuciones, juez separado, sobre 10), esta release describio una foto mejor que el GGUF Q8 (8,8 frente a 7,7) y escribio un prompt para recrearla mejor (8,5 frente a 7,4); en escritura creativa larga el GGUF Q8 fue algo mejor (4,5 frente a 4,0). Rendimiento: unos 200 tokens/s en RTX 5090 con contexto de 64K, frente a 85,6 tokens/s del Unlock Q4_K_XL en llama.cpp. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 23,5 GB con contexto de 64K e imagen activada (incluyendo el escritorio); el motor YASAKANI exige 24 GB o mas para su soporte de Inkling-2.
- GPU recomendadas: RTX 5090 (32 GB) es la unica probada por el autor; otras GPUs y Linux no estan testeados.
- Cabe en GPU consumer de gama alta con 24 GB o mas (RTX 4090, RTX 5090); no cabe en GPUs de 16 GB o menos.
- Despliegue: exclusivamente mediante el motor YASAKANI 0.3.5 o superior en Windows (necesita `yskn_inkling2.dll` junto a `yskn.dll`); expone servidor compatible con OpenAI. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: aproximadamente 200 tokens/s en RTX 5090 con contexto de 64K (medicion unica dentro de la diagnosis del autor, no un benchmark formal).
- Tamano del repositorio: 15,9 GB (modelo 15,05 GB + torre de vision 0,64 GB + drafter 0,21 GB + manifiesto y tokenizer).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (global del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unlock YASAKANI | no disponible | 65.536 | 77,9 | Apache 2.0 | `.yskn`, motor YASAKANI |
| Inkling-2-Mini-Unlock UD-Q8_K_XL | no disponible | no disponible | 80,4 | Apache 2.0 | GGUF, llama.cpp |
| Inkling-2-Mini original UD-Q8_K_XL | no disponible | no disponible | 70,8 | Apache 2.0 | GGUF, llama.cpp |

No se dispone de datos para comparar con otras familias de modelos del mismo tamano; la comparativa se limita a las variantes del propio modelo base documentadas por el autor.

## Limitaciones y advertencias

- Modelo sin entrenamiento de seguridad: sigue instrucciones que el original declina; no debe desplegarse ante usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la puntuacion de "Honestidad" (79,6/100) sugiere margen de mejora.
- Escritura larga: tiende a cerrar piezas de forma autonoma en torno a 1.000-1.500 caracteres; para textos extensos hay que pedir seccion a seccion.
- Comprension de imagen ligeramente inferior al original (85,7 frente a 91,8).
- En herramientas de agente a veces inspecciona el entorno y termina sin escribir el fichero; repetir la ejecucion suele funcionar.
- Soporte de Inkling-2 en YASAKANI marcado como experimental; solo probado en RTX 5090 con Windows 11.
- Restricciones de uso: se aplica la Acceptable Use Policy del modelo base; prohibido para contenido que facilite violencia, armas de destruccion masiva, ataques informaticos, abuso de menores o actividades ilegales.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que la responsabilidad sobre las salidas recae en el usuario.
- Proyecto no oficial, sin afiliacion con Thinking Machines Lab ni con los autores de YASAKANI.
- Idiomas soportados no declarados; el rendimiento multilingue no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orz99/Inkling-2-Mini-Unlock-YASAKANI
- Release GGUF del mismo autor: https://huggingface.co/isichan-ai/Inkling-2-Mini-Unlock-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor YASAKANI: https://github.com/yasakani-dev/yasakani
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
