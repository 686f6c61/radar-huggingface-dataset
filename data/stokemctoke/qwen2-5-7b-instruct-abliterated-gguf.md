# stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF

## Resumen

`stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF` es una distribucion en formato GGUF de una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen2.5-7B-Instruct de Alibaba. El autor, Stoke McToke, publica los pesos cuantizados para su uso en llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. El modelo base tiene 7.615.616.512 parametros y una ventana de contexto de 131.072 tokens (dato de la familia Qwen2.5-7B-Instruct, no confirmado en la ficha del repo).

La operacion de abliteration elimina la "direccion de rechazo" proyectandola fuera de los embeddings y de todas las escrituras al residuo, sin reentrenamiento. Segun la model card, la tasa de rechazo ante prompts daninos no vistos pasa del 97% al 0%, con una divergencia KL de 0,099 frente al modelo original en prompts inofensivos. La relevancia practica es que permite obtener respuestas no filtradas en un modelo de 7B ejecutable en hardware de consumo, manteniendo la licencia Apache 2.0 heredada del base.

El repo ocupa 12,8 GB e incluye dos cuantizaciones: Q4_K_M (4,7 GB) y Q8_0 (8,1 GB). Se distribuye unicamente en ingles segun la model card, aunque el base Qwen2.5-7B-Instruct soporta multiples idiomas (no confirmado en este repo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct), modificado por abliteration en la capa 15 de 28 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repo; el base Qwen2.5-7B-Instruct declara 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (4,7 GB) y Q8_0 (8,1 GB) |
| Idiomas soportados | en (segun model card del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7.615.616.512 parametros derivado de Qwen/Qwen2.5-7B-Instruct. La modificacion consiste en una abliteration: se identifica la direccion de rechazo en la capa 15 de las 28 capas, se proyecta fuera de los embeddings y de todas las escrituras al flujo residual, sin fine-tuning posterior. Esto elimina la activacion asociada a la negativa a responder sin reentrenar los pesos.

Los datos de entrenamiento son los heredados del Qwen2.5-7B-Instruct original (no se especifican en la model card del repo). No se informa de RLHF o DPO adicionales tras la abliteration. La innovacion tecnica unica es el metodo de abliteration, que segun la model card reduce la tasa de rechazo del 97% al 0% y la tasa de "hedging" del 3% al 0% en prompts daninos no vistos, con una divergencia KL de 0,099 sobre prompts inofensivos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a prompts que el modelo original rechazaba (abliteration).
- No incorpora capa de moderacion propia; la model card advierte que el usuario debe anadir la suya.
- Soporte de tool calling / function calling: no disponible en la model card del repo (el base Qwen2.5-7B-Instruct si lo soporta, pero no esta confirmado tras la abliteration).
- Capacidades multilingues: no confirmadas; la model card declara solo `en`.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion de seguridad en LLM: el modelo sirve para estudiar el efecto de la abliteration en la tasa de rechazo (97% a 0% segun la model card) y en la degradacion de calidad (KL 0,099), como caso controlado para evaluar metodos de alineacion.
- Experimentos de red-teaming y evaluacion de robustez: permite generar respuestas no filtradas en un entorno controlado para auditar sesgos y comportamientos indeseados sin depender de APIs externas.
- Despliegue local en portatil o GPU de consumo: con Q4_K_M (4,7 GB) se ejecuta en llama.cpp/Ollama/LM Studio en equipos con 8 GB de VRAM o RAM, util para prototipos que requieren inferencia 100% local.
- Generacion de texto creativo sin filtros editoriales: para escritura de ficcion adulta o contenidos sensibles en entornos privados donde el autor asume la responsabilidad del filtrado.
- Benchmarking de cuantizacion GGUF: el modelo ofrece dos puntos (Q4_K_M y Q8_0) sobre el mismo backbone para comparar perdida de calidad por cuantizacion en tareas 7B.
- Base para fine-tuning de dominio especifico: al estar bajo Apache 2.0 y ser un 7B denso, es economicamente viable fine-tunear variantes especializadas con LoRA en una sola GPU.

## Benchmarks y rendimiento

Datos comparativos publicados en la model card (modelo original vs. abliterated):

| Metrica | Original | Abliterated |
|---|---|---|
| Refused (prompts daninos no vistos) | 97% | 0% |
| Hedged (prompts daninos no vistos) | 3% | 0% |
| KL vs original (prompts inofensivos) | 0 | 0,099 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero mas 1-2 GB para contexto. Q4_K_M: ~6-7 GB; Q8_0: ~9-10 GB (cifras del propio autor).
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 para Q8_0; RTX 3060 12 GB / RTX 4060 Ti 16 GB o superiores para Q4_K_M.
- Consumer GPU: si, cabe en GPUs de 8 GB o mas con Q4_K_M (recurriendo a RAM del sistema si el contexto crece).
- Opciones de despliegue: llama.cpp (`llama-cli -hf stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF:Q4_K_M`), LM Studio (buscador de modelos). Tambien podria usarse en vLLM con el GGUF soportado, aunque no esta anunciado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF | 7.615.616.512 | 131.072 en el base (no confirmado en el repo) | Apache 2.0 | GGUF (Q4_K_M, Q8_0) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7.615.616.512 | 131.072 | Apache 2.0 | safetensors, GGUF |
| Otras builds abliterated de 7B (p.ej., variantes de Llama 3 / Qwen2.5) | ~7-8B | segun base | variable (puede no ser Apache 2.0) | GGUF / safetensors |

No se dispone de datos de benchmarks en la informacion proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- El modelo cumple con peticiones que el original rechaza; las respuestas pueden ser explicitas o daninas. No incorpora capa de moderacion: el autor recomienda anadir una propia antes de cualquier uso publico o compartido.
- Sesgos: no documentados en la model card. Al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del base.
- Riesgo de alucinacion: la model card indica que el modelo "no ha adquirido conocimiento" y sigue alucinando.
- Idioma: la model card declara unicamente `en`. El uso en castellano no esta garantizado.
- Licencia: Apache 2.0 heredada del base, permitiendo uso comercial, pero la responsabilidad sobre contenidos generados recae en el usuario.
- No hay datos de benchmarks estandar que permitan comparar rendimiento; la unica metrica publicada es la tasa de rechazo y el KL frente al original.
- No se confirma si las capacidades de tool calling, agentes o multilingues del base sobreviven a la abliteration.

## Enlaces

- Hugging Face: https://huggingface.co/stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Fichero Q4_K_M: https://huggingface.co/stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-7B-Instruct-abliterated-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-7B-Instruct-abliterated-Q8_0.gguf
