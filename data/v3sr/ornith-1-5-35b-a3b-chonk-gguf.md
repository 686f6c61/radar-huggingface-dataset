# V3sr/Ornith-1.5-35B-A3B-chonk-GGUF

## Resumen

Ornith-1.5-35B-A3B-chonk-GGUF es una cuantizacion en formato GGUF del modelo ornith-ai/Ornith-1.5-35B-A3B, realizada por el usuario V3sr. El modelo base es un MoE de arquitectura `qwen35moe` con 35.505.251.456 parametros totales y aproximadamente 3B parametros activos, disenado para generacion de texto y conversacion. Esta cuantizacion anade cuatro variantes optimizadas (Q4_K_M en dos configuraciones, Q5_K_M y Q6_K) con el objetivo de ejecutar el modelo en GPU de 16 y 24 GB, con especial enfasis en las de 24 GB mediante el uso de expert caching.

La relevancia de estas builds reside en el tratamiento diferencial de tensores: las gates SSM y `nextn.eh_proj` se mantienen en F16, mientras que atencion, expertos compartidos, embeddings y salida se cuantizan a Q8_0. Ademas, se ha medido la divergencia KLD frente a la version BF16 de referencia, con todas las variantes por debajo del umbral `<= 0.050` de KLD medio, lo que documenta empiricamente la perdida de calidad introducida por la cuantizacion.

El repositorio ocupa 134.3 GB e incluye todos los ficheros de cuantizacion con checksums SHA-256. Se distribuye bajo licencia MIT y esta etiquetado como compatible con endpoints de inferencia, llama.cpp y chonk.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen35moe` (transformer disperso con MTP y componentes SSM segun la model card) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B (segun la model card) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en la model card para 24 GB) |
| Tipos de cuantizacion | Q4_K_M (con Q8_0 y F16 en tensores clave), Q5_K_M, Q6_K; down projections en Q5_K o Q6_K segun build; gates SSM y `nextn.eh_proj` en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE identificada en la model card como `qwen35moe`, con 35.5B parametros totales y aproximadamente 3B activos por token. La model card menciona el uso de MTP (multi-token prediction) y referencias a gates de SSM (state space model), lo que sugiere un diseno hibrido que combina atencion con componentes de espacio de estados. Las etiquetas `imatrix` y `mtp` refuerzan la presencia de prediccion multi-token y de una cuantizacion guiada por matriz de importancia.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO. La cuantizacion realizada por V3sr emplea un esquema mixto: mantiene en F16 las gates SSM y `nextn.eh_proj`, cuantiza a Q8_0 atencion, expertos compartidos, embeddings y capa de salida, y usa Q5_K o Q6_K para las down projections. La validacion se realizo con 8 ventanas de 512 tokens sobre WikiText 2, comparando frente a la build BF16 de ornith-ai, con un KLD medio de 0.043806 para la build Q4_K_M-Q8p y hasta 0.023866 para Q6_K-F16p.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, segun las pruebas de WikiText 2 y la etiqueta `conversational`.
- Capacidad de procesamiento de imagenes mediante un fichero mmproj complementario (mmproj-Ornith-1.5-35B-BF16.gguf) alojado en el repositorio de ornith-ai.
- Soporte de plantillas de chat y mensajes con formato Jinja (`--jinja` en llama-server).
- Compatible con endpoints de inferencia (`endpoints_compatible` en las etiquetas).
- Dispone de prediccion multi-token (MTP) segun la model card, lo que puede acelerar la generacion en implementaciones que lo soporten.
- No se especifica en la informacion disponible el soporte de tool calling o function calling.

## Casos de uso

- Inferencia local en GPU de 24 GB: la build Q4_K_M-Q8p ocupa 22.00 GiB y permite contexto de 16K con expert caching (`--moe-cache-mib 12288`), por lo que es adecuada para assistants locales en una RTX 3090, 4090 o GDDR6 24 GB.
- Despliegue en workstation con GPU de 16 GB: las builds Q4_K_M o Q5_K_M son las unicas viables sin offload agresivo, aunque la model card no detalla configuracion exacta para 16 GB mas alla de la etiqueta `16gb-gpu`.
- Atencion al cliente con carga variable: al ser MoE con 3B activos, el coste por token es menor que el de un modelo denso de 35B, lo que reduce latencia y permite atender multiples peticiones concurrentes en un server con llama-server o compatible.
- Analisis de documentos con vision: combinando esta build GGUF con el mmproj del repositorio de ornith-ai se puede pasar imagen y texto en la misma conversacion, util para extraccion de informacion de capturas o formularios.
- Evaluacion y fine-tuning sobre modelos cuantizados: los checksums SHA-256 y las metricas KLD documentadas permiten reproducir experimentos y comparar mediciones de degradacion con fines de investigacion.
- Integracion en pipelines de CI/CD que requieran LLM local: las builds Q5_K_M y Q6_K ofrecen KLD bajo 0.03 frente a BF16, adecuadas para tareas donde la fidelidad al modelo original importe y el hardware lo permita.
- Sustitucion de infraestructura en la nube: la licencia MIT y el formato GGUF simplifican la migracion desde APIs externas hacia inferencia autoalojada.

## Benchmarks y rendimiento

La model card incluye mediciones de KLD medio y PPL sobre WikiText 2 (8 x 512 tokens) frente a la build BF16 de ornith-ai:

| Fichero | Tamano | KLD medio vs BF16 | PPL | Top-1 agreement |
|---|---:|---:|---:|---:|
| `Ornith-1.5-35B-A3B-Q4_K_M-Q8p.gguf` | 22.00 GiB | 0.043806 +/- 0.002584 | 7.5588 (base 7.4591) | 90.73% |
| `Ornith-1.5-35B-A3B-Q4_K_M-F16p.gguf` | 24.63 GiB | 0.039918 +/- 0.002468 | 7.5156 (base 7.5397) | 91.08% |
| `Ornith-1.5-35B-A3B-Q5_K_M-F16p.gguf` | 26.52 GiB | 0.028103 +/- 0.001635 | 7.4863 (base 7.5397) | 93.48% |
| `Ornith-1.5-35B-A3B-Q6_K-F16p.gguf` | 29.91 GiB | 0.023866 +/- 0.001739 | 7.5554 (base 7.5397) | 93.97% |

Ademas, el autor referencia que un `Q4_K_M` estandar obtuvo un KLD medio de 0.058, por encima del umbral `<= 0.050`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22.00 GiB para Q4_K_M-Q8p, 24.63 GiB para Q4_K_M-F16p, 26.52 GiB para Q5_K_M-F16p y 29.91 GiB para Q6_K-F16p.
- GPU recomendadas: RTX 3090, RTX 4090 o cualquier GPU de 24 GB de VRAM para Q4_K_M-Q8p con contexto de 16K (etiqueta `24gb-gpu`). Las builds F16p y Q5/Q6 requieren GPUs de mayor capacidad (A6000, A100, H100) o uso intensivo de expert caching.
- Consumer GPU de 16 GB: la etiqueta `16gb-gpu` indica que existe soporte, aunque en la informacion disponible no se detalla la configuracion exacta; cabe esperar Q4 con expert caching o contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server), chonk.cpp (con `chonk_launch.py`), y otros backends compatibles con GGUF. La model card muestra una invocacion de llama-server con `-ngl 99 -cmoe --moe-cache-mib 12288 -fa on -ctk q8_0 -ctv q8_0 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay informacion disponible sobre modelos comparables en la documentacion facilitada. Como referencia interna, las cuatro variantes del propio repositorio se pueden comparar por tamano, KLD y agreement; el modelo base ornith-ai/Ornith-1.5-35B-A3B y su build BF16 son el punto de comparacion natural en terminos de calidad, pero no se dispone de sus metricas de tarea.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: incluso la mejor build (Q6_K-F16p) presenta un KLD medio de 0.023866 y un 93.97% de agreement con BF16 sobre WikiText 2.
- La arquitectura es hibrida (componentes SSM mas atencion) y la model card menciona MTP; cualquier implementacion de inferencia debe soportar estas caracteristicas o no funcionara correctamente.
- No se especifica el listado de idiomas soportados; la model card y el repositorio solo documentan evaluacion en ingles (WikiText 2).
- El comportamiento en tool calling y function calling no esta documentado; los casos de uso con agentes requieren validacion propia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks facilitados son solo perplejidad y KLD.
- El uso de mmproj para vision requiere descargar un fichero adicional del repositorio de ornith-ai, no incluido en este repositorio.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero conviene verificar la licencia del modelo base (ornith-ai/Ornith-1.5-35B-A3B) antes de redistribuir.
- Tamano del repositorio de 134.3 GB: es necesario descargar solo el fichero que se vaya a usar, no el repositorio completo.

## Enlaces

- Hugging Face: https://huggingface.co/V3sr/Ornith-1.5-35B-A3B-chonk-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Build BF16 y mmproj de referencia: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusiones de chonk.cpp: https://github.com/V3sr/chonk.cpp/discussions/18
- Contacto: andy@v3sr.ca
