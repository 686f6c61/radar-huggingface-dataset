# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text es una cuantizacion a 2 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects. El paquete ocupa 7,5 GB en disco y esta pensado para ejecutarse en Macs con Apple Silicon dentro de la libreria mlx-lm (con `--trust-remote-code`) y en oMLX; es una variante solo de texto, sin el codificador de vision del modelo original.

El modelo base es un transformer denso de 30.000 millones de parametros orientado a programacion y tareas de agente, con contexto de hasta 1 millon de tokens y esfuerzo de razonamiento ajustable. Esta build aplica cuantizacion trellis-coded (TCQ) junto con el esquema LayerFit del autor para reducir el peso a 2 bits manteniendo una fidelidad razonable frente al BF16 de Meta: el 83,5 % de los siguientes tokens coinciden con el modelo original en respuestas propias y el 76,6 % en documentos, con un pico de memoria medido de 9,1 GB.

Su relevancia practica es que permite ejecutar un modelo de 30B en Macs de 16 GB de memoria unificada, algo imposible con builds de 4 o 8 bits, a cambio de una degradacion medible en calidad. El repositorio incluye las 187/200 respuestas correctas en GSM8K (200 preguntas, decodificacion greedy) de esta build, el mismo resultado que la version 2-bit LayerFit TCQ completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B); cuantizacion trellis-coded (TCQ) con LayerFit en MLX |
| Parametros totales | 30B (modelo base); parametros activos no aplica (denso) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 2 bits (TCQ), solo texto; existen builds hermanas de 2,5, 3, 3,5, 4, 4,5, 5, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponibles (la model card no los enumera; se ha evaluado en prosa, codigo, matematicas y "otros idiomas") |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `custom_code`), 7,5 GB en disco; repositorio hermano GGUF para NVIDIA/AMD y llama.cpp |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 30B de parametros desarrollado por Meta, con contexto de 1M tokens y un parametro de esfuerzo de razonamiento configurable en la plantilla de chat (`reasoning_effort="low"`). La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO, por lo que esos datos quedan como no disponibles.

La innovacion tecnica de esta build es la cuantizacion **TCQ (trellis-coded quantization)**: en lugar de cuantizar cada peso de forma independiente, codifica grupos de pesos conjuntamente, lo que acerca la distribucion de pesos a la del modelo BF16. Se combina con el esquema LayerFit del autor (asignacion no uniforme de bits por capa) y una reduccion adicional al eliminar el codificador de vision, lo que rebaja el peso total de 9,2 GB (build 2-bit TCQ completa) a 7,5 GB. Las mediciones publicadas por el autor usan un MacBook Pro M5 Max (128 GB) y comparan frente al BF16 de Meta ejecutado en MLX.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`).
- Razonamiento con esfuerzo ajustable (`reasoning_effort` en la plantilla de chat, con etiquetas think en la salida). El autor indica que puede devolver razonamiento y respuesta separados mediante la plantilla.
- Generacion de codigo: el modelo base esta orientado por Meta a programacion y trabajo de agente.
- Tool calling / function calling: soportado y verificado en la propia build segun la model card.
- Razonamiento matematico: evaluado en GSM8K (187/200 en esta build).
- Multilingue: no documentado explicitamente por el autor (el set de evaluacion "Documents" incluye otros idiomas, pero no se indica la lista).
- Vision: **no** en esta build; requiere el add-on con el codificador de vision descrito en la model card (MLX-VLM).
- Compatible con el flujo de chat de mlx-lm 0.32.2 y con oMLX (activando "Trust Remote Code").

## Casos de uso

- Asistente de codigo local en Mac: con 7,5 GB de pesos, el modelo cabe junto a IDE y navegador en un Mac de 16 GB y permite autocompletado y explicacion de codigo sin salir del equipo; la cuantizacion 2-bit conserva el 83,5 % de coincidencia de siguiente token con el BF16.
- Agente con tool calling en local: la model card confirma que las llamadas a herramientas funcionan en esta build, por lo que se puede usar para automatizar tareas (lectura de ficheros, ejecucion de comandos, busquedas) dentro de oMLX en equipos Apple Silicon.
- Asistente conversacional de contexto largo: con hasta 1M tokens de ventana, es util para consultas sobre documentos extensos, aunque el pico de memoria de las pruebas se midio con un prompt de 4.096 tokens y habria que calibrar la RAM real con prompts mayores.
- Experimentacion academica con cuantizacion: los datos publicados (coincidencia de siguiente token, KL frente al BF16, GSM8K) sirven como caso de estudio reproducible de TCQ y LayerFit en un modelo de 30B.
- Evaluacion de degradacion por cuantizacion: permiten comparar builds de 2 a 8 bits del mismo modelo base (misma tabla comparativa del autor), util para decidir el compromiso memoria-calidad en un proyecto.
- Generacion de codigo en pipelines de CI: aunque el modelo elimina la vision, la parte de texto y tool calling permite usarlo como agente local de correccion o generacion de tests en un Mac de desarrollo.

## Benchmarks y rendimiento

Los datos publicados son del autor de la cuantizacion (netprojects), medidos en un MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026 frente al BF16 de Meta en MLX. "Respuestas propias" son 5.142 tokens generados por el BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de token de prosa, codigo, matematicas y otros idiomas no usados en la cuantizacion. GSM8K es sobre 200 preguntas con decodificacion greedy y respuesta directa, sin razonamiento privado.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4,5-bit LayerFit TCQ | 17,6 GB | 97,1 % | 93,1 % | 0,010 | 0,043 | 194/200 | 19,0 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3,5-bit LayerFit TCQ | 14,3 GB | 94,2 % | 88,2 % | 0,036 | 0,088 | 192/200 | 16,3 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,066 | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| **2-bit LayerFit TCQ (texto)** | **7,5 GB** | **83,5 %** | **76,6 %** | **0,260** | **0,322** | **187/200** | **9,1 GB** |

No se han publicado resultados de MMLU, HumanEval ni de otros benchmarks estandar en la informacion disponible. El pico de memoria de las builds solo-texto corresponde a un prompt de 4.096 tokens en mlx-lm.

## Requisitos de hardware

- Memoria: pico medido de 9,1 GB en MLX con prompt de 4.096 tokens; la model card lo recomienda para Macs de 16 GB de memoria unificada.
- GPU: exclusivamente Apple Silicon via MLX. Para GPUs NVIDIA o AMD, y para LM Studio, Ollama o llama.cpp, el autor remite a su build GGUF.
- Encaje en consumer: si, en cualquier Mac con 16 GB o mas (M1 en adelante; las pruebas se hicieron en M5 Max, no hay datos de rendimiento en chips anteriores).
- Opciones de despliegue: mlx-lm 0.32.2 (con `--trust-remote-code`), oMLX (con "Trust Remote Code" activado). La model card menciona MLX-VLM solo para la variante con vision.
- Latencia y throughput: no disponibles en la informacion proporcionada (solo el pico de memoria).
- El modelo base tiene ventana de 1M tokens, pero no se han publicado mediciones de memoria para prompts largos; con 2 bits el KV cache crecera proporcionalmente y puede exceder los 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text (este) | 30B denso, 2 bits TCQ, 7,5 GB | 1M (modelo base) | 83,5 % next-token, KL 0,260, GSM8K 187/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text (hermano) | 30B denso, 2,5 bits TCQ, 9,1 GB | 1M | 89,0 % next-token, KL 0,131, GSM8K 192/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-8bit (hermano) | 30B denso, 8 bits, 33,4 GB | 1M | 99,1 % next-token, KL 0,001, GSM8K 193/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-BF16 (modelo base de Meta) | 30B denso, BF16 | 1M | Referencia | Apache 2.0 (segun la build derivada) | Hugging Face (meta-models) |

No se han identificado en la informacion disponible modelos de terceros comparables en esta categoria (30B denso con tool calling y contexto de 1M). La comparativa natural se establece frente a las builds hermanas del mismo autor y al modelo base.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada notablemente la calidad: la coincidencia de siguiente token baja al 83,5 % en respuestas propias y al 76,6 % en documentos, y la divergencia KL sube a 0,260 y 0,322 respectivamente (frente a 0,001-0,011 en 8 bits). El autor recomienda para una descarga nueva de 4 bits una build LayerFit por su mayor fidelidad.
- El GSM8K reportado (187/200) es ligeramente inferior al de 8 bits (193/200); no es una prueba exhaustiva de razonamiento.
- Esta build **no incluye** el codificador de vision: cualquier tarea de imagen requiere el add-on o la build 2-bit TCQ completa.
- Requiere `--trust-remote-code` (o "Trust Remote Code" en oMLX) por el uso de `custom_code`; implica ejecutar codigo del repositorio y debe revisarse antes de desplegar.
- Estas pruebas se hicieron en un M5 Max de 128 GB; el rendimiento en chips Apple Silicon inferiores no esta documentado.
- El contexto real manejable con 16 GB de RAM es muy inferior a 1M tokens: no hay mediciones publicadas por encima de 4.096 tokens.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; se heredan las limitaciones del modelo base, que tampoco documenta sesgos.
- Licencia Apache 2.0, sin restricciones de uso comercial evidentes, pero el modelo se distribuye como cuantizacion no oficial; el autor no es Meta.
- Al ser un cuantizacion de bajo bit, puede mostrar errores de formato en respuestas estructuradas (JSON, llamadas a herramientas complejas) no capturados por las metricas publicadas.

## Enlaces

- [Hugging Face: netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Build GGUF para NVIDIA/AMD y llama.cpp](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF)
- [Build 2-bit LayerFit TCQ completa (con vision)](https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit)
- [Explicacion de LayerFit TCQ](https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
