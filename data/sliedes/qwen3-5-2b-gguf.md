# sliedes/Qwen3.5-2B-GGUF

## Resumen
`sliedes/Qwen3.5-2B-GGUF` es una cuantización GGUF en formato Q3_K_XL del modelo base `Qwen/Qwen3.5-2B`, publicada por el usuario sliedes bajo licencia Apache 2.0. Se trata de un archivo de 1,205 GB y aproximadamente 1.943 millones de parámetros, pensado para ejecutarse en versiones estándar de llama.cpp y en entornos donde el presupuesto de memoria o de disco es reducido.

Su relevancia radica en el método de cuantización: es un archivo dinámico (cada tensor recibe su propio tipo de cuantización) calibrado y evaluado mediante divergencia KL frente al modelo original en BF16. El autor reporta una divergencia KL entre un 37 % y un 46 % inferior a la del archivo generado por la herramienta propia de llama.cpp al mismo tamaño, y entre un 72 % y un 82 % inferior a los archivos de Unsloth para este modelo. Incluye la capa de predicción adicional (MTP) del modelo original y una plantilla de chat sin modificar.

Se publica con cero descargas y cero likes en el momento de la consulta, y no dispone de resultados de benchmarks de tareas ni de pruebas con agentes reales; las métricas disponibles miden únicamente la fidelidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Qwen3.5-2B; detalles de capas y atención no disponibles) |
| Parametros totales | 1.942.653.248 (aproximadamente 1,94 B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 16384` |
| Tipos de cuantizacion | GGUF dinámico Q3_K_XL (4,72 bits por peso en las capas), con cuantización por tensor |
| Idiomas soportados | No disponible (la evaluación usa texto web en cinco idiomas, código y matemáticas, sin listar los idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 1,205 GB |
| Modelo base | Qwen/Qwen3.5-2B (relación: quantized) |
| Capa MTP | Incluida (sin probar la escritura con `--spec-type draft-mtp`) |
| Visión / multimodal | No incluida (no se distribuye mmproj; solo texto) |
| Compatibilidad | Verificada en llama.cpp b9180 (16 mayo 2026) y 1.1.0; versiones anteriores no probadas |

## Arquitectura y entrenamiento
El archivo es una cuantización del modelo `Qwen/Qwen3.5-2B`, no un modelo entrenado desde cero. El autor no documenta la arquitectura interna del modelo base en esta ficha; lo que sí detalla es el método de cuantización: un esquema dinámico ("D" en el nombre del archivo) en el que a cada tensor se le asigna su propio tipo de cuantización, con un presupuesto total de 4,72 bits por peso en las capas. El token embedding se almacena con menos bits que en los archivos de Unsloth del mismo tamaño, lo que permite dedicar más bits a las capas.

La calibración se realizó con texto web en cinco idiomas, código y matemáticas, respuestas propias del modelo con el modo de razonamiento desactivado y prompts de codificación a nivel de repositorio con las primeras respuestas del modelo. Se excluyeron las respuestas en las que el modelo quedaba atrapado repitiéndose. No se emplearon transcripciones de agentes para generar este archivo. El límite de tokens dedicados a respuestas en bucle se ajustó del 5 % al 10 %, y el autor indica que el archivo supera igualmente la prueba de finalización de turnos. Existe un `calibration-manifest.json` con las fuentes, revisiones, licencias y hashes de calibración.

## Capacidades
- Generación de texto y conversación multi-turno mediante la plantilla de chat original del modelo Qwen3.5-2B.
- Razonamiento con etiquetas think: el modo de pensamiento está activado por defecto en llama-server, aunque la plantilla original del modelo lo deja desactivado; se puede desactivar con `--reasoning off` o por petición con `"chat_template_kwargs": {"enable_thinking": false}`.
- Llamada a herramientas (tool calling), verificada en llama.cpp b9180 y 1.1.0.
- Generación de código: la evaluación de fidelidad incluye prompts de codificación a nivel de repositorio y salidas de código.
- Razonamiento matemático: incluido en el conjunto de evaluación de fidelidad (texto web, código y matemáticas).
- Capacidades multilingües: la evaluación emplea texto web en cinco idiomas, aunque no se listan los idiomas concretos.
- Decodificación especulativa mediante la capa MTP incluida en el archivo; el autor ha comprobado que carga, pero no ha probado la escritura con esa capa.
- Solo texto: no hay soporte de visión ni se incluye archivo mmproj.

## Casos de uso
- Asistente conversacional local en portátil o estación de trabajo sin GPU dedicada: con 1,205 GB de tamaño y cuantización Q3, el archivo cabe en memoria RAM convencional y puede servirse con llama-server o cualquier cliente compatible con GGUF.
- Atención al cliente o chatbot de dominio cerrado en despliegues con presupuesto de memoria muy limitado: el modelo ofrece conversación multi-turno y tool calling en versiones estándar de llama.cpp, lo que permite integrarlo en servicios ligeros.
- Generación de código asistida dentro de un IDE o editor: el modelo base está evaluado con prompts de codificación y el archivo es compatible con llama.cpp, por lo que puede conectarse a extensiones que hablen con la API de llama-server.
- Automatización de tareas de programación en pipelines locales: el soporte de tool calling verificado permite invocar utilidades o scripts desde el propio chat en entornos de desarrollo.
- Prototipado e investigación sobre cuantización: el archivo y el `METHOD.md` asociado sirven como referencia reproducible para estudiar el efecto de la cuantización dinámica sobre la fidelidad al modelo original (divergencia KL y coincidencia de los primeros 32 tokens).
- Evaluación comparativa de métodos de cuantización: el autor publica tablas de divergencia KL frente a los archivos de llama.cpp y de Unsloth, útiles para validar metodologías de cuantización en modelos pequeños.
- Inferencia en el borde o contenedores con límite de espacio en disco: el archivo de 1,205 GB se integra en contenedores ligeros con llama.cpp y permite servir un modelo de 1,94 B de parámetros con licencia Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas publicadas miden la fidelidad respecto al modelo original en BF16 mediante divergencia KL; se reproducen a continuación tal como aparecen, con el cociente entre la divergencia KL del archivo propio y la del archivo comparado (valores inferiores a 1 indican mayor cercanía al original):

| Evaluación | llama.cpp mismo tamaño | Unsloth, mayo | Unsloth, marzo |
|---|---|---|---|
| Texto web en cinco idiomas, código y matemáticas | 0,63 (0,60-0,66) | 0,237 (0,226-0,249) | 0,244 (0,234-0,255) |
| Respuestas propias del modelo, pensamiento activado | 0,54 (0,52-0,55) | 0,175 (0,170-0,181) | 0,198 (0,193-0,205) |
| Respuestas propias del modelo, pensamiento desactivado | 0,62 (0,60-0,63) | 0,215 (0,209-0,221) | 0,224 (0,217-0,231) |
| Respuestas propias a prompts de código, pensamiento desactivado | - | 0,213 (0,210-0,215) | - |
| Transcripciones de agentes escritas por otros modelos | - | 0,279 (0,260-0,301) | 0,252 (0,233-0,273) |

En términos absolutos, la divergencia KL sobre texto web es de 0,015 nats por token para el archivo propio, 0,024 para el de llama.cpp y 0,063 para el de Unsloth de mayo. El autor advierte que la comparación principal frente a llama.cpp es la justa, y que la ventaja sobre Unsloth procede en su mayor parte de que sus archivos usan un método anterior (Dynamic 2.0): al emplear la opción `llama-quantize --target-size` de diciembre de 2026, el archivo comparable de llama.cpp ya queda en 0,38 de la KL del de Unsloth de mayo en texto web.

| Coincidencia de los primeros 32 tokens (700 prompts de código y documentos largos) | Propio | Unsloth, mayo | Diferencia (puntos) |
|---|---|---|---|
| Pensamiento desactivado | 11,0 % | 1,7 % | +9,3 (+6,9 a +11,7) |
| Pensamiento activado | 23,6 % | 5,9 % | +17,7 (+14,3 a +21,1) |

| Finalización de turnos (480 turnos, agente en texto plano, pensamiento desactivado) | Turnos cortados |
|---|---|
| Original | 2 (0,4 %) |
| Este archivo | 4 (0,8 %) |
| Unsloth, mayo | 0 |

El autor señala que estos resultados no constituyen puntuaciones de tareas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra explícita; el archivo pesa 1,205 GB en disco, por lo que la VRAM mínima práctica será ligeramente superior a ese tamaño más la memoria de contexto y de activaciones (no cuantificada en la ficha).
- GPU recomendadas: no se listan; la única referencia es una NVIDIA RTX 4090, donde el autor mide aproximadamente 440 tokens/s de escritura, un 2 % más lento que el archivo de Unsloth de mayo, y una lectura de prompts largos alrededor de un 1 % más rápida.
- Cabe previsiblemente en GPU de consumo: no hay datos específicos para modelos concretos; con 1,205 GB de pesos, encaja en GPUs con más de 2 GB de VRAM disponible, aunque el autor no aporta medidas para esas tarjetas.
- Opciones de despliegue: llama.cpp (`llama-server`) en sus versiones b9180 (16 de mayo de 2026) y 1.1.0; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: aproximadamente 440 tokens/s en RTX 4090 (escritura) y lectura de prompts largos un 1 % más rápida que el archivo de Unsloth de mayo; no se publica latencia en milisegundos ni resultados de throughput para CPU.
- Ejecución con contexto: el ejemplo del autor usa `-c 16384`; no se documenta la longitud máxima de contexto soportada.

## Comparativa con modelos similares

| Archivo | Tamaño | Bits por peso en capas | Licencia | Fidelidad (KL relativa frente al propio archivo) | Disponibilidad |
|---|---|---|---|---|---|
| sliedes Qwen3.5-2B-D-Q3_K_XL | 1,205 GB | 4,72 | Apache 2.0 | referencia | Hugging Face |
| llama.cpp `--target-size` mismo tamaño | 1,205 GB | 4,72 | No disponible en la ficha | 0,63 en texto web y 0,54-0,62 en respuestas del modelo | Generado por herramienta |
| Unsloth UD-Q3_K_XL, mayo 2026 (con MTP) | 1,205 GB | 4,33 | No indicada en la información disponible | 0,237 en texto web; 0,175-0,215 en respuestas del modelo | Hugging Face (`unsloth/Qwen3.5-2B-MTP-GGUF`, revisión `e05864f8`) |
| Unsloth UD-Q3_K_XL, marzo 2026 | 1,159 GB | 4,26 | No indicada en la información disponible | 0,244 en texto web; 0,198-0,224 en respuestas del modelo | Hugging Face (`unsloth/Qwen3.5-2B-GGUF`, revisión `f6d5376b`) |

No se dispone de comparativa frente a cuantizaciones de otros modelos de tamaño similar ni de puntuaciones de tareas en la información proporcionada.

## Limitaciones y advertencias
- No se han ejecutado benchmarks de tareas ni tareas reales de agentes para este archivo; las métricas miden únicamente la proximidad al modelo original.
- Es una cuantización Q3: si hay memoria suficiente para un archivo mayor del mismo modelo, este debería estar más cerca del original.
- Los prompts de chat del conjunto de prueba proceden del mismo fondo que los de calibración (aunque no son los mismos), por lo que la mejora puede ser menor en otras conversaciones, como ocurrió con el Qwen3.8-27B Q4 del mismo autor.
- El comportamiento de agente se evaluó únicamente en ingeniería de software.
- Sesgos conocidos: no disponible; la ficha no documenta sesgos del modelo base.
- Riesgo de alucinación: no disponible como evaluación específica; al tratarse de una cuantización Q3, el autor advierte de que la fidelidad al original se reduce respecto a archivos mayores.
- El modo de pensamiento está activado por defecto en llama-server, aunque la plantilla original del modelo lo deja desactivado; hay que configurarlo explícitamente si no se desea.
- La plantilla de chat original rechaza un segundo mensaje de sistema; si el cliente envía uno, hay que pasar otra plantilla con `--chat-template-file`.
- La capa MTP está incluida, pero la escritura con `--spec-type draft-mtp` no ha sido probada.
- Compatibilidad verificada solo en llama.cpp b9180 y 1.1.0; versiones anteriores de llama.cpp no se han probado.
- No hay soporte de visión ni archivo mmproj; las imágenes no se han probado.
- La licencia del modelo base y del archivo es Apache 2.0, que permite uso comercial; no se detallan restricciones adicionales en la ficha.
- No se listan los idiomas soportados ni las limitaciones de contexto por idioma.

## Enlaces
- Hugging Face: https://huggingface.co/sliedes/Qwen3.5-2B-GGUF
- Modelo base: Qwen/Qwen3.5-2B (referenciado en metadatos; no se proporciona URL)
- Archivo de Unsloth con MTP, mayo 2026: https://huggingface.co/unsloth/Qwen3.5-2B-MTP-GGUF (revisión `e05864f8`)
- Archivo de Unsloth, marzo 2026: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF (revisión `f6d5376b`)
- `METHOD.md`: referenciado en la model card (no se proporciona URL directa)
- `calibration-manifest.json`: referenciado en la model card (no se proporciona URL directa)
