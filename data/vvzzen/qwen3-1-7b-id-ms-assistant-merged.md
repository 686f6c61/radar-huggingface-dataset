# vvzzen/qwen3-1.7b-id-ms-assistant-merged

## Resumen

qwen3-1.7b-id-ms-assistant-merged es un ajuste fino del modelo Qwen/Qwen3-1.7B publicado por el usuario vvzzen. Se trata de la version fusionada (merged) del adaptador LoRA vvzzen/qwen3-1.7b-id-ms-assistant-lora, integrado en los pesos base mediante PEFT `merge_and_unload`, fusionado en float32 y guardado en bfloat16. El resultado es un modelo autonomo que no requiere cargar el adaptador por separado en tiempo de inferencia.

El modelo esta especializado en una tarea concreta: mapear comandos coloquiales en indonesio, malayo e indonesio-ingles con cambio de codigo (code-switching) a una de 8 acciones de asistente, devueltas como JSON plano. Es, por tanto, un modelo de slot-filling y function calling orientado a asistentes de voz o texto en el sudeste asiatico, no un modelo de proposito general.

Su relevancia radica en cubrir un nicho linguistico poco atendido (indonesio coloquial y malayo con mezcla de ingles) con un modelo pequeno de 1.700 millones de parametros, desplegable en dispositivo, bajo licencia Apache 2.0. El repositorio ocupa 3,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el modelo base admite cuantizacion GGUF/AWQ, no confirmado para este ajuste) |
| Idiomas soportados | indonesio (id), malayo (ms), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 en su variante densa de 1.700 millones de parametros, un transformer decoder-only con atencion por grupos de consultas (GQA) y soporte de modo de razonamiento controlable mediante etiquetas think en la plantilla de chat. Sobre esta base se entreno un adaptador LoRA que posteriormente se fusiono con los pesos originales mediante PEFT `merge_and_unload`, en precision float32 y guardado final en bfloat16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica unicamente que el ajuste ensena al modelo a mapear comandos coloquiales en indonesio, malayo y code-switching indonesio-ingles a 8 acciones de asistente en JSON plano. El uso previsto es zero-shot con el system prompt de `src/prompting.py`, plantilla de chat con `enable_thinking=False` y decodificacion greedy.

## Capacidades

- Generacion de texto conversacional en indonesio, malayo e ingles.
- Function calling restringido a un conjunto de 8 acciones de asistente, devueltas como JSON plano.
- Slot-filling: extraccion de parametros de comandos coloquiales para rellenar los campos de la accion.
- Comprension de code-switching indonesio-ingles (frases que mezclan ambos idiomas).
- Modo de razonamiento desactivable mediante la plantilla de chat; el autor recomienda `enable_thinking=False`.
- Decodificacion greedy recomendada para resultados deterministas.
- No se documentan capacidades de vision, audio, agentes multi-paso ni tool calling generico fuera de las 8 acciones definidas.

## Casos de uso

- Asistente de voz para dispositivos del hogar en Indonesia y Malasia: el modelo traduce ordenes coloquiales ("nyalain lampu", "tutup AC") a JSON de accion que un backend ejecuta, con un modelo de 1,7 B desplegable en el propio dispositivo.
- Automatizacion de movil o IoT: integracion del JSON de salida en un despachador de comandos que enruta cada accion a la API correspondiente, sin necesidad de un LLM grande en la nube.
- Procesamiento de lenguaje natural para atencion al cliente local: normalizacion de peticiones de usuarios que mezclan indonesio e ingles en un unico esquema de accion estructurado.
- Investigacion en code-switching: banco de pruebas para estudiar como un modelo pequeno maneja la mezcla de idiomas en tareas de extraccion estructurada.
- Prototipado rapido de asistentes regionales: al ser un modelo fusionado y con licencia Apache 2.0, permite iterar sobre el pipeline sin gestionar adaptadores PEFT.
- Despliegue en hardware modesto: su tamano de 1,7 B y formato bfloat16 lo hacen apto para entornos con recursos limitados, aunque el autor no publica cifras de latencia.
- Evaluacion comparativa en dispositivo: el autor referencia una comparacion on-device en su repositorio de GitHub, util para reproducir el pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del autor para consultar resultados y limitaciones, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,4 GB solo para pesos, mas memoria para el contexto y el runtime (estimacion a partir de 1.720.574.976 parametros, no publicada por el autor).
- En cuantizacion de 8 bits cabria en torno a 1,7 GB; en 4 bits, en torno a 0,9 GB, aunque el autor no publica versiones cuantizadas de este ajuste.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, RTX 4090); en centro de datos, A100 o H100 sobran para este tamano.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 6 GB o mas en bfloat16.
- Opciones de despliegue: transformers con PEFT no necesario (modelo ya fusionado), vLLM, llama.cpp u Ollama si se generan pesos GGUF, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3-1.7b-id-ms-assistant-merged | 1,7 B | no disponible | id, ms, en | Apache 2.0 | Asistente JSON, 8 acciones |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible en la informacion | multilingue amplio | Apache 2.0 | Proposito general |
| vvzzen/qwen3-1.7b-id-ms-assistant-lora | 1,7 B + adaptador | no disponible | id, ms, en | Apache 2.0 | Mismo ajuste, requiere PEFT |

La comparativa con alternativas de la misma categoria (asistentes JSON para indonesio y malayo) no esta disponible en la informacion proporcionada. El modelo base Qwen3-1.7B es la referencia natural; el adaptador LoRA original es funcionalmente identico pero requiere cargar PEFT en tiempo de inferencia.

## Limitaciones y advertencias

- Modelo de nicho: solo cubre 8 acciones de asistente predefinidas; no es un modelo de proposito general ni un function caller generico.
- Idiomas limitados a indonesio, malayo e ingles; el rendimiento fuera de estos idiomas no esta documentado.
- Riesgo de alucinacion en la generacion del JSON: al ser un modelo pequeno, puede producir acciones o campos fuera del esquema; se recomienda validacion estricta de la salida.
- Requiere el system prompt especifico de `src/prompting.py` y `enable_thinking=False`; usarlo de otra forma puede degradar los resultados.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad.
- No se publican datos de entrenamiento, por lo que no se puede auditar la composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-merged
- Adaptador LoRA original: https://huggingface.co/vvzzen/qwen3-1.7b-id-ms-assistant-lora
- Repositorio GitHub (resultados y limitaciones): https://github.com/vvzzen/id-ms-assistant-lora
- System prompt de referencia: https://github.com/vvzzen/id-ms-assistant-lora/blob/main/src/prompting.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
