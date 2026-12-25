# tuhoiisa/Artemis-31B-v1.2-NVFP4-Basalt

## Resumen

Artemis-31B-v1.2-NVFP4-Basalt es un empaquetado cuantizado en formato Basalt v2 (`.basalt`) del modelo TheDrummer/Artemis-31B-v1.2, un fine-tune de google/gemma-4-31B-it orientado a roleplay, escritura creativa y tareas multimodales de imagen-texto. Lo publica el usuario tuhoiisa en Hugging Face y su proposito es reducir el peso de un modelo denso de 31.000 millones de parametros a un unico archivo de 24,33 GiB (~26,1 GB) que pueda cargarse en una GPU de 32 GB de VRAM.

La cuantizacion combina proyecciones MLP en NVFP4, proyecciones de atencion y cabeza de salida en FP8 E4M3, y embeddings en BF16 mantenidos en RAM. El archivo incluye ademas la torre de vision ViT de 27 capas del modelo base (`vision/mmproj`, ~1,1 GiB) y un drafter MTP ajustado especificamente para Artemis 31B v1.2, lo que habilita decodificacion especulativa sin descargar artefactos adicionales.

Su relevancia actual es practica: permite ejecutar un modelo multimodal de 31B en hardware consumer de gama alta (RTX 5090 de 32 GB, con hasta ~238K tokens de contexto usando KV en FP8) mediante el motor Basalt, algo imposible con los pesos BF16 completos en una sola GPU de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 31B) con torre de vision ViT de 27 capas y drafter MTP para decodificacion especulativa |
| Parametros totales | 31.000 millones (modelo denso; no MoE) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta ~238K tokens con KV en FP8 en una RTX 5090 de 32 GB (segun el autor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (proyecciones MLP), FP8 E4M3 (atencion y cabeza de salida), BF16 (embeddings de tokens en RAM) |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, archivo unico de 24,33 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 31.000 millones de parametros derivado de google/gemma-4-31B-it y ajustado por TheDrummer para roleplay y escritura creativa. Esta version concreta no reentrena el modelo: es una conversion de los safetensors BF16 originales mediante `tools/convert/convert.py --mlp-nvfp4` del proyecto `jesdga95/basalt`, aplicando cuantizacion RTN (round-to-nearest) sin calibracion de activaciones.

El paquete integra tres componentes: los pesos cuantizados del modelo principal, la torre de vision ViT de 27 capas (`vision/mmproj`, ~1,1 GiB, que se carga de forma dinamica con `--vision dynamic`) y el drafter MTP de TheDrummer/Artemis-31B-v1.2-MTP, un modelo auxiliar de Gemma 4 31B ajustado por TheDrummer para Artemis 31B v1.2 que permite decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y tareas de escritura creativa y roleplay, el foco declarado del fine-tune.
- Razonamiento multimodal imagen-texto mediante la torre de vision ViT de 27 capas integrada.
- Procesamiento multilingue (etiqueta `multilingual` en la model card, sin lista detallada de idiomas).
- Decodificacion especulativa con drafter MTP incluido en el mismo archivo, lo que acelera la generacion autoregresiva.
- Ejecucion con KV cache en FP8 para ampliar el contexto efectivo en memoria limitada.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el fine-tune esta orientado explicitamente a roleplay; con el drafter MTP incluido se reduce la latencia en conversaciones largas donde el coste por token generado domina.
- Escritura creativa asistida: generacion de ficcion, dialogos y continuaciones con parametros de muestreo recomendados (`temperature=1.0`, `top_p=0.95`, `top_k=64`), desplegable en local sobre una RTX 5090.
- Personajes multimodales con imagen: al incluir la torre de vision ViT, el modelo puede recibir una imagen (por ejemplo, un avatar o una escena) y generar respuestas o descripciones coherentes con ella.
- Prototipado de asistentes conversacionales en local con contexto muy largo (~238K tokens con KV FP8): util para mantener historiales extensos o documentos grandes en memoria sin servicios en la nube.
- Evaluacion de cuantizacion NVFP4 en produccion: este pack sirve como caso de prueba para medir la perdida de calidad frente a BF16 en modelos densos de 31B sobre hardware sm_120.
- Despliegue de un servidor de inferencia unico (`basalt serve ... --kv fp8 --vision dynamic`) para demos internas donde el presupuesto de VRAM es de 32 GB y no se quiere gestionar multiples archivos de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20,6 GiB de pesos residentes en GPU; el archivo completo ocupa 24,33 GiB (26,1 GB) en disco. El autor recomienda 32 GB de VRAM.
- GPU recomendadas: RTX 5090 (32 GB, arquitectura sm_120) segun el autor, con hasta ~238K tokens de contexto usando `--kv fp8`.
- No cabe en una GPU consumer de 16 GB (el autor lo indica explicitamente para este modelo denso de 31B).
- Opciones de despliegue: motor Basalt (v0.6.0 o superior, con soporte nativo de Gemma 4 31B) mediante `basalt serve`. No se documentan otros formatos ni motores compatibles con este archivo `.basalt`.
- Latencia y throughput: no disponible. El autor senala que no ha ejecutado inferencia real en sm_120, por lo que no hay mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-NVFP4-Basalt | 31B denso | Hasta ~238K con KV FP8 en 32 GB | NVFP4 + FP8 + BF16, `.basalt` | Apache 2.0 | Incluye torre ViT y drafter MTP; 24,33 GiB |
| TheDrummer/Artemis-31B-v1.2 | 31B denso | No disponible | BF16 safetensors | Apache 2.0 (segun este pack) | Modelo original sin cuantizar; mayor huella de VRAM |
| google/gemma-4-31B-it | 31B denso | No disponible | BF16 safetensors | No disponible en esta ficha | Arquitectura base sin ajuste de roleplay |

No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion NVFP4 aplicada con RTN y sin calibracion de activaciones puede degradar la calidad frente al BF16 original; no hay evaluaciones publicadas que cuantifiquen la perdida.
- El autor no ha verificado la inferencia en sm_120 en local, por lo que el funcionamiento en RTX 5090 es provisional y depende de feedback de la comunidad.
- Los sesgos especificos del modelo no estan documentados en la informacion disponible.
- Riesgo de alucinacion presente como en cualquier LLM; no hay evaluacion publicada de fidelidad.
- La lista de idiomas no esta detallada: solo consta la etiqueta `multilingual` ademas de `en`.
- Requiere Basalt v0.6.0 o superior; no hay soporte documentado en llama.cpp, vLLM, Ollama o TGI para este formato.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-31B-it, no detalladas aqui.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de ellas sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Artemis-31B-v1.2-NVFP4-Basalt
- Modelo original: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Arquitectura base: https://huggingface.co/google/gemma-4-31B-it
- Motor y convertidor Basalt: https://github.com/jesdga95/basalt
