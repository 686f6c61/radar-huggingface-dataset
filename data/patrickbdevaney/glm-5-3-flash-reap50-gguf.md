# patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF

## Resumen

GLM-5.3-Flash-REAP50-GGUF es un conjunto de cuantizaciones GGUF del modelo zai-org/GLM-5.3-Flash, publicado por el usuario patrickbdevaney, en el que se han eliminado la mitad de los expertos enrutados de cada capa MoE mediante poda por saliencia REAP (144 de 288 expertos conservados). El objetivo es reducir el peso del modelo lo suficiente para ejecutarlo en una unica maquina con 128 GB de memoria unificada usando llama.cpp, manteniendo un acuerdo top-1 del 0,8425 con el modelo sin podar (medido sobre el padre FP8 en 241.516 tokens reservados; los GGUF en si no han sido evaluados de esa forma).

El modelo base es un transformer hibrido MoE de 164,91 B de parametros totales con 45 capas mas un bloque MTP, 34 capas de atencion lineal KDA y 11 capas MLA, hyper-conexiones mHC de 4 flujos y una torre de vision ViT de 24 bloques. La ventana de contexto declarada en la cabecera es de 1.048.576 tokens, aunque la recuperacion solo se ha probado hasta 32.000 tokens. La licencia es MIT, heredada del modelo base.

Su relevancia practica es acotada pero clara: permite probar un modelo de 165 B en hardware de consumo o de borde (Jetson AGX Thor, equipos de 128 GB) a costa de perder calidad, y el propio autor recomienda para uso general el GGUF sin podar `UD-Q2_K_XL` de unsloth (101 GiB), que ademas carga en llama.cpp upstream. Los ficheros requieren un fork parcheado de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`glm5-next`): 34 capas KDA (atencion lineal) + 11 capas MLA, hyper-conexiones mHC (4 flujos), 1 bloque MTP |
| Parametros totales | 164,91 B (segun `llama-bench` sobre el fichero IQ3_M, MTP incluido); metadatos del Hub: 164.907.253.550 |
| Parametros activos | 8 expertos enrutados activos por token + 1 experto compartido; FFN de experto de ancho 2048; 144 de 288 expertos enrutados por capa tras poda |
| Longitud de contexto | 1.048.576 tokens en la cabecera; recuperacion probada solo hasta 32.000 tokens |
| Tipos de cuantizacion | Q4_K_M (4,82 bits/peso), Q4_K_S (4,54), IQ4_XS (4,27, con imatrix), Q3_K_M (3,82, con imatrix), IQ3_M (3,50, con imatrix); router, norms, mHC y tensores conv/state KDA en F32; `output.weight` en Q6_K; ningun tensor en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp); proyector de vision `mmproj-GLM-5.3-Flash-REAP50-F16.gguf` en F16 |

Otros datos: tamano del repositorio 435,0 GB; vocabulario de 154.880 tokens; hidden size 4096 con 64 cabezas; capas 0-2 con FFN denso; pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base pertenece a la familia GLM-5 Next (`Glm5NextForConditionalGeneration`). La columna vertebral es un transformer hibrido que alterna 34 capas de atencion lineal KDA con 11 capas de atencion MLA (capas 3, 7, ..., 43), e incorpora hyper-conexiones mHC con 4 flujos y un operador Sinkhorn. Las capas 0 a 2 usan FFN denso; el resto son capas MoE con 288 expertos enrutados, 8 activos por token, un experto compartido y ancho de FFN de 2048. Se anade un bloque MTP (multi-token prediction) en `blk.45`, de modo que el GGUF tiene 46 bloques.

Sobre el entrenamiento del modelo base no se dispone de informacion en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). Lo que si se documenta es el proceso de derivacion: se parte del padre FP8 `GLM-5.3-Flash-REAP50-FP8-v2`, al que se aplica una mascara de poda REAP v2 (segunda pasada) que elimina 144 de los 288 expertos enrutados por capa segun su saliencia, y despues se cuantiza con `llama-quantize` en cinco niveles, tres de ellos con imatrix. El proyector de vision (ViT de 24 bloques, tipo `glm4v`, F16) no se poda. Existe tambien una mascara v3 (`pass3-hope/`) solo en los repos FP8 y NVFP4, sin GGUF asociado y nunca evaluada de extremo a extremo.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante el proyector ViT incluido; el autor reporta resultados de ChartQA (17/24 en IQ4_XS, 19/24 en IQ3_M).
- Razonamiento matematico y generacion de codigo: el build NVFP4 de la misma mascara conservo el 94,8 % de la puntuacion HumanEval+ del modelo sin podar en generacion emparejada.
- Recuperacion en contexto largo: probado con NIAH hasta 32.000 tokens en el fichero Q4_K_M.
- Decodificacion especulativa mediante el bloque MTP incluido (probado en IQ3_M).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la documentacion proporcionada.
- Soporte de agentes: no disponible en la documentacion proporcionada.

## Casos de uso

- Prototipado de modelos de 165 B en una sola maquina de 128 GB de memoria unificada: los cinco niveles (67,2 a 92,5 GiB) permiten cargar el modelo completo en llama.cpp con el fork parcheado, algo inviable con el modelo sin podar en ese hardware.
- Inferencia en dispositivos de borde: todos los ficheros pasaron una puerta de carga, aritmetica y perplejidad en un Jetson AGX Thor con `-ngl 0 --no-repack`, lo que habilita experimentos en plataformas embebidas con memoria unificada.
- Analisis de documentos con imagenes y graficos: el proyector ViT F16 sin podar permite tareas de pregunta-respuesta sobre figuras y tablas (ChartQA), util en extraccion de datos de informes.
- Evaluacion de tecnicas de poda de expertos: el repositorio sirve como banco de pruebas reproducible para comparar mascaras REAP v2 frente a v3 y frente al modelo sin podar, con el padre FP8 disponible para generar cuantizaciones propias.
- Recuperacion de informacion en contextos de decenas de miles de tokens: con NIAH verificado hasta 32.000 tokens en Q4_K_M, es adecuado para resumen y QA sobre corpus largos dentro de ese limite.
- Generacion de codigo asistida en entornos con restricciones de memoria: el build NVFP4 de la misma mascara retuvo el 94,8 % de HumanEval+, lo que sugiere viabilidad para autocompletado y generacion de codigo en equipos de un solo nodo, con la cautela de los limites de generacion descritos abajo.
- Experimentacion con decodificacion especulativa: el bloque MTP permite medir aceleraciones de decodificacion en el fork de llama.cpp sin necesidad de un modelo borrador externo.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Acuerdo top-1 con el modelo sin podar | 0,8425 | Padre FP8 con mascara v2 frente al sin podar, 241.516 tokens reservados |
| HumanEval+ (retencion) | 94,8 % de la puntuacion del sin podar | Build NVFP4 de la mascara v2, generacion emparejada |
| ChartQA | 17/24 (IQ4_XS), 19/24 (IQ3_M) | Evaluacion del autor sobre los GGUF |
| NIAH | Correcto hasta 32.000 tokens | Fichero Q4_K_M |
| Tasa de corte por limite de tokens | 44-72 % de los prompts de conocimiento general e instrucciones | Build NVFP4 de la mascara v2 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) para estos ficheros GGUF en la informacion disponible. El autor indica explicitamente que ninguna medicion ordena los niveles de cuantizacion por calidad y que los GGUF no han sido evaluados con el criterio de acuerdo top-1.

## Requisitos de hardware

- VRAM/memoria estimada: entre 67,18 GiB (IQ3_M) y 92,51 GiB (Q4_K_M) para los pesos, mas overhead de contexto KV y el proyector de vision F16.
- GPU recomendadas: el autor documenta recetas (investigadas, no probadas) para DGX Spark, RTX 50/40/30, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Cabe en GPU de consumo: si, en equipos con 128 GB de memoria unificada (el caso objetivo declarado); en GPUs discretas de 24 GB no cabe ningun fichero.
- Opciones de despliegue: llama.cpp con el fork `patrickbdevaney/llama.cpp` (rama `glm5-next-r...`), que anade la arquitectura `glm5-next`, el operador Sinkhorn mHC, el grafo hibrido KDA/MLA y la torre de vision. llama.cpp upstream tiene arquitectura `glm5-next` pero espera claves de metadatos distintas (`glm5-next.hyper_connection.count` y `glm5-next.attention.indexer.kpool`), por lo que deberia rechazar estos ficheros. vLLM, Ollama y TGI: no disponible para estos GGUF.
- Latencia y throughput: no disponible. El unico dato operativo es que todos los ficheros pasaron la puerta de carga, aritmetica y perplejidad en Jetson AGX Thor con `-ngl 0 --no-repack`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-REAP50-GGUF (este) | 164,91 B (144/288 expertos) | 1.048.576 en cabecera; probado 32.000 | 0,8425 acuerdo top-1 (FP8 padre); ChartQA 17-19/24 | MIT | GGUF en HF, requiere fork de llama.cpp |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | Referencia sin podar | MIT | HF |
| unsloth/GLM-5.3-Flash-GGUF `UD-Q2_K_XL` | no disponible | no disponible | Mejor medido que estos ficheros para uso general en 128 GB | MIT (heredada) | GGUF en HF, carga en llama.cpp upstream |
| GLM-5.3-Flash-REAP50-FP8-v2 | no disponible | no disponible | Padre de estos GGUF; 0,8425 acuerdo top-1 | MIT | safetensors FP8 en HF |
| GLM-5.3-Flash-REAP50-NVFP4-v2 | no disponible | no disponible | HumanEval+ 94,8 %; corte en 44-72 % de prompts generales | MIT | safetensors NVFP4 en HF |

## Limitaciones y advertencias

- La poda REAP v2 degrada el comportamiento en conocimiento general e instrucciones: en el build NVFP4 de la misma mascara, el modelo alcanzo el limite de tokens en el 44-72 % de los prompts. El autor recomienda el GGUF sin podar `UD-Q2_K_XL` (101 GiB) para uso general en 128 GB.
- Los GGUF no han sido evaluados con la metrica de acuerdo top-1; ese 0,8425 corresponde al padre FP8. No hay mediciones que ordenen los niveles de cuantizacion por calidad.
- Dependencia de un fork: llama.cpp upstream espera claves de metadatos distintas y deberia rechazar estos ficheros (conclusion del autor por lectura del codigo fuente, no por prueba).
- La ventana de contexto de 1.048.576 tokens es nominal; la recuperacion solo se ha verificado hasta 32.000 tokens.
- La mascara v3 existe solo en los repos FP8 y NVFP4, nunca se ha evaluado de extremo a extremo y su curacion uso un estimador de respaldo; no hay GGUF v3.
- Riesgo de alucinacion y sesgos: no disponible en la documentacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero el modelo base y los ficheros derivados pueden heredar obligaciones adicionales no detalladas aqui; conviene revisar la licencia del modelo base.
- Requiere hardware con al menos 67 GiB libres para pesos, mas contexto y proyector; no es desplegable en GPUs de consumo de 24-48 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp
- Recetas de portabilidad: https://github.com/patrickbdevaney/glm-5.3-reap/tree/main/PORTING
- Padre FP8: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2
- Hermano NVFP4: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4-v2
- GGUF sin podar recomendado: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Paper referenciado en los tags (arXiv:2510.13999): https://arxiv.org/abs/2510.13999
