# V3sr/GLM-4.7-Flash-chonk-GGUF

## Resumen

GLM-4.7-Flash-chonk-GGUF es una cuantizacion en formato GGUF del modelo GLM-4.7-Flash de zai-org, preparada por el usuario V3sr con el objetivo de reducir el peso en disco y en VRAM manteniendo la fidelidad numerica respecto al modelo original en BF16. El modelo subyacente es un transformer MoE de tipo deepseek2/glm4 con atencion multi-head latente (MLA), con 29.943.393.920 parametros totales segun los metadatos del Hub y, segun la model card del cuantizador, 3.000 millones de parametros activos por token.

La cuantizacion aplica Q8_0 a los expertos enrutados y conserva en BF16 las capas mas sensibles (MLA, FFN densa, expertos compartidos, routers, embeddings y capa de salida), una estrategia que el autor denomina BF16-protected y que calibra con matrices de importancia (imatrix). El resultado ocupa 31,54 GiB y esta pensado para ejecutarse en GPU de 24 GB mediante cache de expertos en chonk.cpp o llama-server.

Es relevante ahora porque demuestra que un MoE de ~30B puede servirse en una unica GPU de consumo con una degradacion medida de 0,018 de KLD medio frente a BF16, frente a los 0,0610 de un Q8_0 estandar, es decir, una mejora de 3,4x en fidelidad con un tamano practicamente identico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo deepseek2/glm4 con MLA (multi-head latent attention) |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | ~3B (segun la model card del cuantizador) |
| Longitud de contexto | Hasta 16.384 tokens en los comandos de ejemplo (`-c 16384`) |
| Tipos de cuantizacion | Q8_0 en expertos enrutados + BF16 en MLA, FFN densa, expertos compartidos, routers, embeddings y salida; tambien existe variante con MLA en FP16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |
| Tamano del repo | 33,9 GB (fichero Q8_0-BF16p de 33.862.223.168 bytes / 31,54 GiB) |
| Modelo base | zai-org/GLM-4.7-Flash |
| Libreria | gguf / llama.cpp / chonk.cpp |
| Pipeline | text-generation (conversational) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion multi-head latente (MLA), arquitectura etiquetada en el repo como deepseek2 y glm4. Segun la model card, cuenta con expertos enrutados (cuantizados a Q8_0), expertos compartidos, una FFN densa y routers, todos ellos mantenidos en BF16 en esta cuantizacion. La atencion MLA comprime las claves y valores en un espacio latente de baja dimension, lo que reduce sustancialmente el peso de la cache KV y permite ventanas de contexto largas con menos memoria.

El proceso de cuantizacion lo realiza V3sr: Q8_0 para los expertos enrutados, BF16 protegido para las capas sensibles y calibracion con imatrix. No se proporcionan en la informacion disponible datos sobre el dataset de entrenamiento original, numero de tokens, composicion del corpus ni si hubo RLHF, DPO u otra fase de alineamiento, mas alla del campo `conversational` en los metadatos.

La innovacion tecnica destacable es el esquema BF16-protected: en lugar de cuantizar uniformemente, se cuantizan solo los expertos enrutados (el grueso de los parametros) y se preserva la precision de MLA, la FFN densa, los expertos compartidos, los routers, los embeddings y la capa de salida. Los resultados medidos en WikiText 2 (8 x 512 tokens) muestran un KLD medio de 0,018182 +/- 0,005525, PPL de 14,3559 (base BF16: 14,1114) y 96,86 % de acuerdo top-1, frente a 0,0610 de KLD de un Q8_0 estandar de 31,8 GiB y 0,3051 de un Q5_K_M con MLA en FP16.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecucion local en llama.cpp y chonk.cpp, con plantillas de chat via `--jinja`.
- Servicio como API compatible con endpoints (`endpoints_compatible`), pudiendo exponer un endpoint local tipo OpenAI con `llama-server`.
- Cache de expertos configurable (`--moe-cache-mib 12288`) para encajar en GPU de 24 GB.
- Soporte de cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) y flash attention (`-fa on`).
- Razonamiento y generacion de codigo: no hay detalles especificos en la informacion disponible mas alla de las caracteisticas generales del modelo base GLM-4.7-Flash.
- Tool calling / function calling: no se documenta explicitamente en la informacion proporcionada; depende de las capacidades del modelo base.
- Idiomas: no disponible.

## Casos de uso

- Despliegue local de un MoE de ~30B en una unica GPU de 24 GB: con la cache de expertos de 12.288 MiB y contexto de 16.384 tokens, el modelo se sirve en una RTX 4090 o una A10G/L4 con 24 GB, evitando infraestructura multi-GPU para cargas de desarrollo e investigacion.
- Asistente conversacional con contexto largo: el soporte de MLA y cache KV cuantizada a q8_0 permite mantener 16K tokens de historico en consumer GPU, adecuado para asistencia personal o prototipos de chatbot.
- Investigacion en tecnicas de cuantizacion: los ficheros `glm47_receipt.json` y `receipts/` ofrecen datos reproducibles de KLD, PPL y acuerdo top-1 frente a BF16, utiles como referencia para comparar estrategias de imatrix y BF16-protected.
- Backend local compatible con endpoints: el tag `endpoints_compatible` y `llama-server --host 127.0.0.1 --port 8080` permiten integrarlo en aplicaciones que ya consumen APIs compatibles con OpenAI sin cambiar el codigo cliente.
- Evaluacion comparativa de arquitecturas MoE/MLA: al poderse ejecutar en una RTX 4090 o similar, es util para medir en local el comportamiento de atencion latente y enrutado de expertos sin acceso a cluster.
- Pruebas de calidad de cuantizacion: los datos de WikiText 2 y las sumas SHA-256 publicados permiten verificar integridad y cuantificar la degradacion antes de adoptar el modelo en produccion.
- Prototipado de aplicaciones de generacion de texto en un entorno aislado: el servidor puede arrancarse en `127.0.0.1` con contexto de 16K para pruebas sin exposicion externa.

## Benchmarks y rendimiento

Datos medidos por el cuantizador en WikiText 2 (8 fragmentos de 512 tokens, comparados contra GLM-4.7-Flash en BF16):

| Fichero | Tamano | KLD medio vs BF16 | PPL | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| `GLM-4.7-Flash-Q8_0-BF16p.gguf` | 31,54 GiB | 0,018182 +/- 0,005525 | 14,3559 (base 14,1114) | 96,86 % |
| Q8_0 estandar (referencia) | 31,8 GiB | 0,0610 | no disponible | no disponible |
| Q5_K_M con MLA FP16 (referencia) | no disponible | 0,3051 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero completo pesa 31,54 GiB; con cache de expertos de 12.288 MiB y `--moe-cache-mib 12288`, el autor indica que funciona en una GPU de 24 GB. En configuracion de 16 GB, el repo incluye el tag `16gb-gpu`, aunque no se detalla el ajuste exacto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) y A10G/L4 (24 GB) para el fichero Q8_0-BF16p; la fuente original puede requerir hardware de mayor VRAM en BF16.
- Cabe en consumer GPU: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) segun la propia documentacion; la etiqueta `16gb-gpu` sugiere compatibilidad con 16 GB, si bien no se especifican los parametros.
- Opciones de despliegue: llama.cpp y chonk.cpp; el ejemplo usa `llama-server` con `-ngl 99 -cmoe --moe-cache-mib 12288 -fa on -ctk q8_0 -ctv q8_0 --jinja --host 127.0.0.1 --port 8080`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-chonk-GGUF (este) | ~30B totales / ~3B activos | hasta 16.384 tokens en los ejemplos | KLD 0,0182 vs BF16 en WikiText 2; 96,86 % acuerdo top-1 | MIT | GGUF en el Hub, 1269 descargas |
| GLM-4.7-Flash (zai-org) | ~30B totales | no disponible | referencia BF16: PPL 14,1114 en WikiText 2 | MIT (segun el repo de cuantizacion) | safetensors en el Hub |
| Q8_0 estandar de GLM-4.7-Flash | ~30B totales | no disponible | KLD 0,0610 vs BF16 | MIT | GGUF |
| Q5_K_M con MLA FP16 de GLM-4.7-Flash | ~30B totales | no disponible | KLD 0,3051 vs BF16 | MIT | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; deben evaluarse por caso de uso heredados del modelo base.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la informacion disponible; en tareas sensibles conviene validacion adicional.
- Limitaciones de contexto: los ejemplos usan 16K tokens (`-c 16384`); no se documenta la longitud nativa maxima del modelo base ni su rendimiento a contextos mayores.
- Rendimiento en contexto largo: la comparacion con BF16 se limita a WikiText 2 con 8 fragmentos de 512 tokens; la fidelidad en prompts largos no esta verificada en la documentacion.
- Restricciones de licencia: MIT; puede usarse en aplicaciones comerciales, pero la licencia del modelo base (zai-org/GLM-4.7-Flash) debe verificarse en su propia ficha, ya que la informacion proporcionada solo muestra la licencia MIT de esta cuantizacion.
- Compatibilidad: el fichero esta modelado en `llama.cpp`/`chonk.cpp`; el autor indica que `llama.cpp` estandar puede cargarlo, pero las mejoras de MLA en BF16 y la cache de expertos depends de chonk.cpp. El rendimiento de los valores de KLD puede variar con builds distintos.
- Tamano del fichero: 31,54 GiB, no cabe en GPU de menos de 24 GB sin cache de expertos o configuraciones adicionales no detalladas.
- Idiomas: no disponibles; no se puede asumir cobertura multilingue sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/GLM-4.7-Flash-chonk-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- chonk.cpp (repo): https://github.com/V3sr/chonk.cpp
- Discusiones: https://github.com/V3sr/chonk.cpp/discussions/18
- Contacto del cuantizador: andy@v3sr.ca
