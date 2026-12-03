# oldcard-lab/Qwen3-1.7B-Kepler-GGUF

## Resumen

Qwen3-1.7B-Kepler-GGUF es una cuantizacion del modelo Qwen3-1.7B de Alibaba Qwen, publicada por oldcard-lab como banco de pruebas para la compilacion de llama.cpp con CUDA 10.2 orientada a tarjetas NVIDIA Kepler (GTX 600/700). No es un modelo nuevo ni un fine-tuning: es una conversion a GGUF en cuantizacion Q3_K_S generada con importance matrix, con Q4_K aplicado a los embeddings de tokens y a la cabeza de salida, pensada para caber en GPUs de 1-2 GB de VRAM.

El interes practico es acotado pero muy concreto: permite ejecutar un modelo de 1.720.574.976 parametros en hardware de 2012-2013 que quedo fuera del soporte de las builds modernas de CUDA. El autor documenta verificacion SHA-256, comandos de smoke test y resultados de validacion en GTX 650 Ti (1 GB) y GTX 680 (2 GB), tanto en Linux como en Windows 11.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en un unico fichero GGUF de 787.030.560 bytes. El modelo base Qwen3-1.7B aporta generacion de texto conversacional y modo de razonamiento con etiquetas think, aunque las capacidades efectivas tras una cuantizacion Q3_K_S se ven degradadas respecto al original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea -c 1024) |
| Tipos de cuantizacion | Q3_K_S con importance matrix; Q4_K en embeddings de tokens y cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico Qwen3-1.7B-Q3_K_S-hq4.gguf) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only denso de 1.720.574.976 parametros desarrollado y entrenado por Qwen (Alibaba). La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card original de Qwen, que aqui no se reproduce.

La aportacion de oldcard-lab es exclusivamente el proceso de cuantizacion: se parte de la conversion BF16 publicada por Unsloth (Qwen3-1.7B-BF16.gguf) y se genera un GGUF Q3_K_S usando una importance matrix (imatrix) para minimizar la perdida de calidad en las capas mas sensibles. Los embeddings de tokens y la cabeza de salida se mantienen en Q4_K, una decision habitual para preservar la fidelidad del vocabulario y de la distribucion de logits. No hay innovaciones arquitectonicas propias: el valor esta en la ingenieria de compatibilidad con CUDA 10.2 y en la validacion sobre Kepler.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-1.7B.
- Modo de razonamiento del modelo base, activable mediante etiquetas think (segun la model card de Qwen3; no verificado en esta cuantizacion).
- Generacion de codigo y matematicas basicas, con calidad reducida por la cuantizacion Q3_K_S.
- Soporte de tool calling y function calling heredado del modelo base (no validado en esta publicacion).
- Capacidades multilingues del modelo base (la model card de esta cuantizacion no lista idiomas).
- Ejecucion en llama.cpp con backend CUDA 10.2, incluyendo tarjetas Kepler de 1 GB y 2 GB.
- Inferencia determinista reproducible con --temp 0, empleada en los smoke tests del autor.

## Casos de uso

- Laboratorio de compatibilidad CUDA: usar el modelo como fixture para validar builds de llama.cpp con CUDA 10.2 sobre GPUs Kepler antes de desplegar modelos mayores en el mismo entorno.
- Recuperacion de hardware legacy: poner en produccion un asistente de texto basico en estaciones con GTX 650 Ti o GTX 680 que de otro modo quedarian inutilizadas para IA generativa.
- Pruebas de regresion de cuantizacion: comparar la salida Q3_K_S con imatrix frente al BF16 de Unsloth para medir la degradacion introducida por la cuantizacion en tareas concretas.
- Generacion de texto de baja latencia en local: con contexto de 1024 tokens y 32 tokens de salida, encaja en escenarios de autocompletado o respuestas cortas sin conexion.
- Educacion y demostraciones: ejecutar un LLM de 1.700 millones de parametros en un equipo de bajo coste para explicar conceptos de cuantizacion, imatrix y offload de capas a GPU.
- Validacion de perfiles de memoria en Windows 11: emplear los perfiles documentados por el autor para probar configuraciones que reparten el modelo entre dos procesos en la misma tarjeta de 1 GB.
- Pipeline de CI con verificacion de integridad: integrar la descarga fijada y el checksum SHA-256 en un job que compruebe que el binario de llama.cpp sigue produciendo salidas coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un documento de resultados (RESULTS.md) del repositorio oldcard-lab/llama-cuda102, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de throughput en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB de pesos en disco; el modelo cabe en 1 GB de VRAM con los perfiles de memoria adecuados.
- GPU validadas por el autor: GeForce GTX 650 Ti (1 GB) en Linux y GeForce GTX 680 (2 GB) en Linux y Windows 11.
- En la GTX 680 el modelo supera la puerta de release completa con ajustes por defecto y sin perfiles de memoria.
- En la GTX 650 Ti con Windows 11 requiere perfiles de memoria especificos, algunos de los cuales dividen el modelo en dos procesos sobre la misma tarjeta.
- GPU modernas (RTX 4090, A100, H100): tecnicamente pueden ejecutarlo, pero no es el objetivo de esta publicacion y no hay datos de rendimiento al respecto.
- Opciones de despliegue: llama.cpp con la build CUDA 10.2 de oldcard-lab; compatible con el ecosistema GGUF (llama-cli, llama-server), aunque no se documenta compatibilidad con vLLM, TGI u Ollama.
- Parametros de ejecucion de referencia: -ngl 99, -fa off, -c 1024, -ub 32, -n 32, --temp 0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| oldcard-lab/Qwen3-1.7B-Kepler-GGUF | 1.720.574.976 | no disponible | Q3_K_S + Q4_K (imatrix) | Apache 2.0 | Compatibilidad CUDA 10.2 / Kepler |
| Qwen/Qwen3-1.7B | 1.720.574.976 | no disponible | BF16 original | Apache 2.0 | Modelo base de referencia |
| unsloth/Qwen3-1.7B-GGUF | 1.720.574.976 | no disponible | Multiples (incl. BF16) | Apache 2.0 | GGUF de proposito general |

La comparativa se limita al mismo modelo base en distintos formatos porque la informacion proporcionada no incluye datos de rendimiento frente a alternativas de otros fabricantes. No disponible comparativa con modelos de tamano similar de otras familias.

## Limitaciones y advertencias

- La cuantizacion Q3_K_S degrada la calidad respecto al BF16 original; no se han publicado mediciones de esa perdida en esta publicacion.
- El contexto de ejemplo es de solo 1024 tokens; no hay confirmacion del contexto maximo soportado tras la cuantizacion.
- El modelo esta pensado como fixture de pruebas, no como modelo de produccion de proposito general.
- No se documentan sesgos especificos de esta cuantizacion; los del modelo base Qwen3-1.7B aplican igualmente.
- Riesgo de alucinacion propio de un modelo de 1.700 millones de parametros, agravado por la cuantizacion agresiva.
- Idiomas soportados no documentados en esta model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia original de Qwen que acompania a los pesos; conviene verificar ambas antes de un despliegue comercial.
- La compatibilidad esta validada solo con la build CUDA 10.2 de oldcard-lab; otras builds de llama.cpp o backends pueden no reproducir los resultados.
- El soporte de tool calling y del modo de razonamiento con etiquetas think no esta verificado en esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcard-lab/Qwen3-1.7B-Kepler-GGUF
- Indice de modelos de prueba de Oldcard: https://huggingface.co/oldcard-lab/Qwen3-1.7B-Kepler-GGUF/blob/main/MODEL-INDEX.md
- Repositorio de la build CUDA 10.2: https://github.com/oldcard-lab/llama-cuda102
- Instrucciones de compilacion y prueba: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmarks: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Resultados en GTX 680 con Linux: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-linux-2026-12-02
- Resultados en GTX 680 con Windows 11: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-windows-11-2026-12-02
- Perfiles de memoria para Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
- Model card de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF BF16 de origen (Unsloth): https://huggingface.co/unsloth/Qwen3-1.7B-GGUF/blob/0c2ffa878ba019f33161b7358a46fb3ede2b9f52/Qwen3-1.7B-BF16.gguf
