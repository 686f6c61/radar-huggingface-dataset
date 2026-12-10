# primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4 es una compilación cuantizada del modelo multimodal Qwen4-35B-A3B, publicado originalmente por el equipo Qwen. La desarrolla el usuario primitive-ai y su objetivo es reducir el peso del modelo base de 113,6 GB en BF16 a 37,9 GB mediante cuantización NVFP4 de los expertos enrutados y de la tabla de embeddings n-gram, manteniendo el resto de tensores en BF16 byte a byte idénticos al release original. Esto permite desplegar un modelo de 46.583 millones de parámetros totales en una única GPU Blackwell de 96 GB con una ventana de 32.768 tokens y un pool de KV cache de más de 4,4 millones de tokens.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros nominales y 3B activos, orientado a tareas image-text-to-text, con soporte de tool calling, razonamiento separado y decodificación especulativa mediante MTP. La compilación emplea el formato NVFP4 (E2M1 con escala E4M3 por cada 16 valores y una escala global FP32) para los pesos de los 256 expertos enrutados de cada una de las 40 capas, y una tabla n-gram de 20B parámetros también en NVFP4. Las activaciones permanecen en BF16.

La relevancia de esta build radica en que hace viable el modelo en hardware de una sola tarjeta profesional, con un drift medido de +21,00×10⁻³ nats por token respecto a BF16 y una concordancia top-1 del 94,5%, además de mejoras de throughput sustanciales: 1.002 tok/s a concurrencia 32 frente a 700 tok/s del release BF16 en la misma tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder, MTP y hyper-connections |
| Parametros totales | 46.583.032.467 |
| Parametros activos | 3B (nominal, segun nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion de despliegue medida) |
| Tipos de cuantizacion | NVFP4A16: expertos enrutados y tabla n-gram en NVFP4 (E2M1, escala E4M3 por 16 valores, escala global FP32); resto en BF16; KV cache en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamano del repo | 41,9 GB (pesos efectivos 37,91 GB) |
| Libreria de inferencia | vLLM (imagen `vllm/vllm-openai:qwen4`) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, cada una con 256 expertos enrutados, ademas de expertos compartidos, routers, hyper-connections, una capa MTP (multi-token prediction) para decodificacion especulativa y un vision encoder para entrada de imagen. La compilacion de primitive-ai no reentrena el modelo: parte de los pesos publicados por Qwen y aplica cuantizacion post-entrenamiento NVFP4 a los pesos de los expertos enrutados y a la tabla de embeddings n-gram de 20B parametros. El resto de tensores (atencion, expertos compartidos, routers, hyper-connections, capa MTP, embeddings, LM head y vision encoder) se conservan en BF16 e identicos byte a byte al release.

La innovacion tecnica principal es la combinacion de cuantizacion NVFP4 de expertos con una tabla n-gram tambien en NVFP4, lo que reduce el peso total a un tercio del BF16 y libera memoria para el KV cache. La build incluye una actualizacion del 8 de diciembre de 2026 que incorpora los pesos MTP revisados por Qwen (commit e45bb95), que mejoran la velocidad de generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (parser `qwen4` en vLLM).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante vision encoder en BF16.
- Tool calling y function calling nativos, con parser dedicado y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso como agente, con separacion de razonamiento y respuesta.
- Decodificacion especulativa mediante MTP con 3 tokens draft, que eleva los tokens aceptados por paso de 2,5 a 2,8-2,9.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de KV cache en NVFP4, formato para el que Qwen entreno el modelo.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y un pool de KV cache de 4,4 millones de tokens en una sola tarjeta, puede gestionar conversaciones multi-turno largas y muchas sesiones concurrentes sin degradacion por falta de memoria.
- Agentes con tool calling en produccion: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrarlo en pipelines que invocan APIs externas, con una puntuacion medida de 81,7 en la suite de tool calls de 200 items.
- Asistente multimodal sobre documentos: al aceptar imagen y texto, sirve para extraer informacion de capturas, formularios o diagramas combinados con consultas en lenguaje natural.
- Razonamiento con presupuesto controlado: el modo thinking con presupuesto de 16.384 tokens y la separacion de razonamiento lo hacen adecuado para tareas de analisis que requieren trazas auditables.
- Despliegue en una sola GPU profesional: con 37,9 GB de pesos cabe en una RTX PRO 6000 Blackwell de 96 GB, lo que permite ofrecer inferencia a concurrencia 32 con 1.002 tok/s medidos.
- Generacion de codigo y tareas de conocimiento: la suite de conocimiento de 1.170 items puntua 92,1, similar al BF16, por lo que es apto para asistentes tecnicos donde el coste de memoria es critico.
- Servicio de altas prestaciones con SGLang: mediante el parche `sglang/qwen4_exp.py` incluido en el repo se puede servir con SGLang manteniendo 92,0 en conocimiento.

## Benchmarks y rendimiento

| Metrica | Esta build (NVFP4A16-PLE) | Release BF16 |
|---|---|---|
| Conocimiento (suite 1.170 items) | 92,1 | 92,1 |
| Tool calls (suite 200 items) | 81,7 | 83,1 |
| Abstain | 67,5 | 66,7 |
| Drift vs BF16 (nats/token) | +21,00×10⁻³ | referencia |
| Concordancia top-1 | 94,5% | referencia |
| Throughput single-stream (sin MTP) | 157,9 tok/s | 139,0 tok/s |
| Throughput concurrencia 32 (sin MTP) | 1.002 tok/s | 700 tok/s |
| Throughput single-stream (con MTP nuevo) | 295 tok/s | no disponible |
| Throughput concurrencia 32 (con MTP nuevo) | 2.871 tok/s | no disponible |
| Tokens aceptados por paso (MTP) | 2,8-2,9 | no disponible |

Medido en una RTX PRO 6000 Blackwell (96 GB) con temperatura 0,6, top_p 0,95, top_k 20, thinking activo, presupuesto de 16.384 tokens y concurrencia 32, con autoevaluacion sin juez LLM.

## Requisitos de hardware

- VRAM estimada: 37,9 GB de pesos; el repo ocupa 41,9 GB en disco. Con ventana de 32.768 tokens y KV cache NVFP4, el pool cabe en una tarjeta de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma medida y validada. No se han publicado pruebas en A100 ni H100; el soporte NVFP4 depende de arquitectura Blackwell.
- GPU de consumo: no disponible; el modelo no cabe en tarjetas consumer de 24 GB y no se documenta su comportamiento en RTX 4090.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4`; SGLang con la imagen `lmsysorg/sglang:qwen4` y el parche `sglang/qwen4_exp.py` montado. La tabla n-gram se mantiene por defecto en memoria de host (unos 11,5 GB).
- Latencia y throughput: 157,9 tok/s single-stream y 1.002 tok/s a concurrencia 32 sin MTP; 295 y 2.871 tok/s respectivamente con los pesos MTP nuevos y 3 tokens draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4 | 46,58B totales | 32.768 | NVFP4 expertos + tabla n-gram NVFP4 | apache-2.0 | Build medida, 37,9 GB |
| primitive-ai/Qwen4-35B-A3B-NVFP4A16 | 46,58B totales | 32.768 | NVFP4 expertos + tabla FP8 | apache-2.0 | Carga en SGLang sin parche |
| primitive-ai/Qwen4-35B-A3B-NVFP4 | 46,58B totales | 32.768 | NVFP4 con tabla FP8 de Qwen | apache-2.0 | Carga en la imagen SGLang tal cual |
| Qwen/Qwen4-35B-A3B (BF16) | 46,58B totales | 32.768 | BF16 | apache-2.0 | 113,6 GB, referencia de calidad |

## Limitaciones y advertencias

- El drift de +21,00×10⁻³ nats por token y la concordancia top-1 del 94,5% implican que aproximadamente un 5,5% de las predicciones top-1 difieren del BF16; en tareas de alta precision conviene validar contra el release original.
- La puntuacion de tool calls baja de 83,1 a 81,7 respecto a BF16, lo que puede afectar a pipelines de agentes sensibles a la precision en la invocacion de funciones.
- El soporte NVFP4 requiere hardware Blackwell; no se documenta funcionamiento en A100, H100 ni GPUs consumer.
- SGLang no puede cargar este repo tal cual: necesita el parche del pull request sgl-project/sglang#41624 o montar `sglang/qwen4_exp.py`.
- La tabla n-gram en memoria de host consume unos 11,5 GB adicionales de RAM del sistema.
- Los pesos MTP cambiaron el 8 de diciembre de 2026; si se descargo el repo antes de esa fecha hay que volver a bajar `rest-001.safetensors`.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada.
- Licencia apache-2.0, que permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Build con tabla FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Build NVFP4 con tabla FP8 de Qwen: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Pull request de soporte NVFP4 en SGLang: https://github.com/sgl-project/sglang/pull/41624
- Web del autor: https://primitive.com
