# puihl481723/minicpm5-2b-token-efficient

## Resumen

MiniCPM5-2B Token Efficient es un ajuste fino mediante LoRA del modelo MiniCPM5-2B, publicado por el usuario puihl481723 en Hugging Face. Su objetivo es reducir la verbosidad de las respuestas y aumentar la correccion en tareas de programacion, uso de herramientas agenticas y generacion de codigo Python para Blender y Three.js. No es un lanzamiento oficial de OpenBMB, sino un fine-tune comunitario construido sobre la version abliterated del modelo base, que elimina la direccion de rechazo.

El adaptador tiene rango 32 y 50.233.344 parametros entrenables, un 1,96% del total. Se distribuye tanto como adaptador PEFT (safetensors) como en tres cuantizaciones GGUF (F16, Q8_0 y Q4_K_M), lo que permite desplegarlo desde una GPU de consumo hasta un portatil. El modelo base es de 2B parametros, aunque el tamano exacto del modelo subyacente no se detalla en la informacion proporcionada.

La relevancia de este fine-tune radica en su enfoque en eficiencia de tokens: segun la model card, en una prueba interna de 20 prompts reduce un 64% el numero de palabras por respuesta y pasa 14 de 20 comprobaciones frente a 8 de 20 del modelo base. Esta pensado para escenarios donde la latencia y el coste por token importan, como agentes automatizados o asistentes de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-2B) con adaptador LoRA; no se detalla la arquitectura interna del modelo base |
| Parametros totales | No disponible (modelo base de 2B; el adaptador suma 50.233.344 parametros entrenables, 1,96%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa -c 8192) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) con LoRA sobre MiniCPM5-2B, usando PEFT. El adaptador tiene rango 32 y alpha 64, y se aplica a las proyecciones q, k, v, o, gate, up y down. El entrenamiento se realizo en fp16, con learning rate 1e-4, scheduler coseno y 5% de warmup, batch de 1 por dispositivo con acumulacion de gradiente de 8, durante 5 epocas en una unica GPU Kaggle T4. Se conservo el mejor checkpoint en el paso 300 (aproximadamente 2 epocas) segun la eval_loss sobre el split de validacion. La loss final de entrenamiento fue 0,2122 y la mejor eval_loss 1,3696.

El dataset consta de 1.246 filas con tareas de programacion (Python, shell, SQL, depuracion), trabajo agentico con esquemas de herramientas estilo MCP y trabajo 3D (Python de Blender 4.x y Three.js). Se reservaron 63 filas (5%) para evaluacion. Las filas de herramientas se aplanaron en un unico turno de asistente porque la plantilla de chat del modelo base rechazaba el payload nativo de herramientas; por ello el adaptador escribe las llamadas como texto (`Tool call: name(args)`) en lugar de JSON nativo `tool_calls`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de codigo en Python, shell y SQL, con enfasis en respuestas breves y correctas.
- Depuracion de codigo y resolucion de tareas de programacion acotadas.
- Uso de herramientas agenticas mediante esquemas estilo MCP, escritas como texto plano en formato `Tool call: name(args)`.
- Generacion de scripts de Blender 4.x (Python), incluyendo cambios de Blender 4.1 y 4.2 como EEVEE Next, auto smooth y exportacion GLB.
- Generacion de codigo Three.js para trabajo 3D procedural.
- Capacidad de razonamiento en modo thinking (el modelo base lo usa; el fine-tune reduce el numero de tokens dedicados a ello).
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de vision, audio ni tool calling nativo en JSON.

## Casos de uso

- Asistente de codigo en produccion: el modelo genera respuestas cortas y correctas en Python, shell y SQL, lo que reduce el coste por consulta y la latencia en pipelines de CI/CD o en editores integrados.
- Automatizacion de tareas agenticas: puede emitir llamadas a herramientas en formato textual (`Tool call: name(args)`) para orquestar flujos multi-paso con esquemas MCP, util en agentes que no requieren JSON nativo.
- Generacion de scripts de Blender: crea codigo Python para Blender 4.1 y 4.2 (configuracion de EEVEE Next, samples de render, exportacion GLB), adecuado para artistas tecnicos y pipelines de assets 3D.
- Prototipado de escenas Three.js: genera codigo para escenas 3D en web, con respuestas concisas que facilitan la iteracion rapida.
- Depuracion asistida: identifica y corrige errores en fragmentos de codigo con explicaciones breves, lo que encaja en entornos de revision de codigo automatizada.
- Despliegue en edge o portatil: la cuantizacion Q4_K_M (1,6 GB) permite ejecutarlo con llama.cpp, Ollama o LM Studio en hardware modesto para tareas de codigo y 3D.
- Chat tecnico de bajo coste: al reducir un 64% las palabras por respuesta, es adecuado para interfaces conversacionales donde el ancho de banda o el coste por token son criticos.

## Benchmarks y rendimiento

| Prueba | Base | Token Efficient | Cambio |
|---|---|---|---|
| Comprobacion de palabras clave (20 prompts retenidos) | 8/20 | 14/20 | +6 |
| Palabras por respuesta (proxy de tokens) | 228,6 | 82,3 | -64% |
| Segundos por respuesta (T4) | 21,4 | 17,8 | -17% |
| HumanEval pass@1 (40 de 164 problemas, seed 42) | 0/40 (0,0%)\* | 16/40 (40,0%) | +16 |
| Tokens nuevos medios por respuesta (HumanEval) | 256 (todos topados) | 217 | -39 |

\* El modelo base no escribio codigo en ninguna de las 40 respuestas: todas se detuvieron en el limite de 256 tokens mientras seguia en modo thinking. Esta fila mide el presupuesto de tokens, no la habilidad de codificacion del base. Una puntuacion justa del base requeriria un presupuesto mayor.

La model card indica que el run completo de HumanEval (164 problemas) para ambos modelos y un subconjunto no oficial de 2 tareas de Terminal-Bench 4.1 estaban aun en ejecucion. El run de 3DCodeBench (20 tareas, Blender 5.0) no se muestra porque todos los scripts fallaron al arrancar Blender, por lo que 0/20 es una prueba rota, no una puntuacion del modelo. Los resultados de la prueba de 20 prompts son una comprobacion interna pequena, no un benchmark publico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; segun los tamanos de archivo publicados, el GGUF Q4_K_M ocupa aproximadamente 1,6 GB, el Q8_0 unos 2,7 GB y el F16 unos 5,0 GB. El adaptador LoRA en safetensors ocupa unos 200 MB y requiere cargar el modelo base en fp16.
- GPU recomendadas: una unica T4 fue suficiente para el entrenamiento; para inferencia, cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones GGUF. Para el adaptador PEFT en fp16 se necesita capacidad para el modelo base de 2B.
- Cabe en GPU de consumo: si, las cuantizaciones Q4_K_M y Q8_0 estan pensadas para portatil y edge. No se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: transformers con PEFT (probado con transformers 5.x y peft 0.22), llama.cpp (build b12847 o posterior), Ollama y LM Studio para los GGUF.
- Latencia y throughput: en la prueba interna, 17,8 segundos por respuesta en una T4 frente a 21,4 del base (-17%). No se proporcionan datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B Token Efficient | 2B (base) + LoRA r32 | No disponible | HumanEval 16/40 (subconjunto); 14/20 en prueba interna | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| MiniCPM5-2B (base) | 2B | No disponible | HumanEval 0/40 en el mismo test (limitado por presupuesto de tokens) | No disponible en la informacion | Hugging Face (openbmb) |
| MiniCPM5-2B Abliterated Uncensored | 2B | No disponible | No disponible | No disponible en la informacion | Hugging Face (0xSojalSec) |

No se dispone de datos de benchmarks publicos comparables con otros modelos de 2B en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El adaptador parte de una version abliterated del modelo base y no tiene alineacion de seguridad; puede generar contenido sin filtros.
- Riesgo de alucinacion: es un modelo de 2B y comete errores en tareas largas, segun la propia model card.
- El tool calling se emite como texto plano (`Tool call: name(args)`), no como JSON nativo `tool_calls`; los pipelines que esperen JSON deberan adaptarse.
- Las filas de herramientas se aplanaron en un unico turno, lo que puede limitar la fidelidad en conversaciones multi-turno con herramientas.
- Solo soporta ingles; no se documentan otros idiomas.
- La evaluacion interna se basa en 63 filas del mismo conjunto escrito a mano y en un subconjunto de 40 problemas de HumanEval; no es un benchmark publico completo.
- El resultado de HumanEval del modelo base (0/40) esta sesgado por el limite de 256 tokens y no refleja su habilidad real de codificacion.
- La prueba de 3DCodeBench no es valida (fallo al arrancar Blender), por lo que no hay evidencia de rendimiento en tareas 3D reales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede tener implicaciones legales o eticas adicionales que no se detallan.
- El tamano del repo (9,5 GB) incluye todas las cuantizaciones y el adaptador; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/puihl481723/minicpm5-2b-token-efficient
- Modelo base abliterated: https://huggingface.co/0xSojalSec/MiniCPM5-2B-Abliterated-Uncensored-Safetensors
- MiniCPM5-2B oficial: https://huggingface.co/openbmb/MiniCPM5-2B
