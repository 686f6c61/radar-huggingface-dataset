# zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend

## Resumen
Qwen3.5-9B-W8A8-Dynamic-Ascend es una version cuantizada en formato W8A8 dinamico de Qwen3.5-9B, preparada por el autor zabr (Yulin Hong) para ejecucion en aceleradores Huawei Ascend (NPU 910B/910C) mediante CANN, ModelSlim y los motores vLLM-Ascend y SGLang. El modelo base es propiedad de Qwen (Alibaba) y conserva su licencia Apache-2.0; esta variante se limita a aplicar cuantizacion selectiva a pesos y activaciones en INT8 en las capas de mayor carga computacional, manteniendo en BF16 las proyecciones criticas para la estabilidad numerica del bloque recurrente Gated DeltaNet.

El checkpoint ocupa 12,8 GB en el repositorio y reduce la huella de pesos en HBM de 17,85 GB a 11,83 GB (-6,02 GB) en una sola tarjeta Ascend 910C de 64 GB, lo que libera memoria para cache KV y slots Mamba. Segun los datos publicados por el autor, alcanza 83,80 tok/s en decodificacion monostream frente a 59,18 tok/s del BF16 baseline (+41,6%) y 379,47 tok/s agregados con B=32 en contexto de 64K.

Resulta relevante ahora porque demuestra un flujo de cuantizacion practical y reproducible (CANN 9.0.0, ModelSlim AscendV1, cero hooks personalizados) para servir modelos Qwen3.5 de ~9B en hardware ascendente, un entorno donde la mayoria de recetas de cuantizacion solo cubren GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hibrida con capas Gated DeltaNet (GDN) y capas de atencion completa; incluye torre de vision y cabecera MTP |
| Parametros totales | No disponible en la informacion (denominacion comercial 9B sobre el base Qwen/Qwen3.5-9B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 65.536 tokens verificado (--max-model-len 65536; probado de 4K a 64K) |
| Tipos de cuantizacion | W8A8 dinamico (pesos INT8 + activaciones INT8 por token) selectivo en 176 capas; BF16 en el resto |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | Checkpoint vLLM/SGLang con especificacion ModelSlim AscendV1 (no se indica safetensors/GGUF); 951 tensores, 12,8 GB en repositorio |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del original Qwen3.5-9B. La arquitectura del base combina capas GDN (linear attention recurrente) y capas de atencion completa: segun la tabla de proteccion del repositorio hay 24 capas GDN (tuplas in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj), 32 capas con proyecciones MLP completas y 8 capas con proyecciones Q/K/V/O de atencion completa. Sobre esa mezcla, el autor aplica W8A8 dinamico de forma selectiva: 96 pesos MLP, 32 pesos de atencion completa y 48 pesos de proyecciones de entrada GDN en INT8, mientras deja en BF16 las puertas de decaimiento (in_proj_a, in_proj_b), out_proj de GDN, el lm_head, embed_tokens, la torre de vision y la cabecera MTP. No se aportan datos sobre tokens de preentrenamiento ni si hubo RLHF/DPO: esos extremos pertenecen al modelo base y no se documentan en esta ficha.

La innovacion tecnica se concentra en la calibracion y el diseno de precision por capa. El autor reporta PPL unica (N=2047) de 8,7173 frente a 8,4111 del BF16 (delta +0,3062) y 12/12 prompts en decodificacion greedy identicos, lo que supone reducir el delta de PPL en 0,0863 respecto a un all-W8A8 ingenuo. El paquete se genera con ModelSlim (AscendV1) sin Python personalizado ni hooks de ejecucion, y se distribuye con SHA256SUMS.txt para verificar integridad.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y codigo heredados del Qwen3.5 base (no se detallan tareas concretas ni scoring).
- Capacidad multimodal: la torre de vision (model.visual.*) se conserva en BF16 y el autor afirma que la vision y la cabecera MTP quedan intactas.
- Soporte de decodificacion especulativa via MTP interno (mtp.* en BF16); interoperable con motores vLLM-Ascend y SGLang.
- Atencion hibrida: mezcla de atencion completa y linear attention (GDN) con estado recurrente, orientada a contextos largos.
- Contexto largo verificado hasta 64K sin prefix cache.
- Despliegue en NPU Ascend 910B/910C con CANN 9.0.0 y cuantizacion tipo `ascend` o `modelslim`.

## Casos de uso
- Atencion al cliente automatizada en chino o ingles: el modelo sostiene conversaciones multi-turno gracias a sus 65.536 tokens de contexto y a la arquitectura hibrida GDN, que reduce el coste de KV frente a un transformer de atencion completa pura.
- Servicio de chat en produccion sobre infraestructura Huawei Ascend: el checkpoint encaja en una sola tarjeta 910C con vLLM-Ascend o SGLang, y reduce el peso en HBM a 11,83 GB, dejando margen para batching y cache KV.
- Analisis de documentos largos: con TTFT de 3,2 s en 16K y 13,2 s en 64K (datos del autor), es viable resumir informes extensos, contratos o logs sin trocear agresivamente el contexto.
- Generacion de codigo en pipelines de CI/CD: puede servir como asistente de revision o generacion de parches cuando el despliegue debe ejecutarse en servidores ascendentes sin GPUs NVIDIA.
- Procesamiento cargo con alto rendimiento: con B=32 y 128 tokens generados por peticion el autor mide 379,47 tok/s agregados, lo que permite servir colas de trabajo por lotes en una sola 910C.
- Prototipado multimodal en entornos ascendentes: la torre de vision se mantiene en BF16, de modo que el modelo puede usarse para preguntas sobre imagenes en escenarios de inspeccion o documentacion.
- Referencia para ingenieros de cuantizacion: el repositorio sirve como plantilla reproducible (ModelSlim, SHA256SUMS, tablas de calibracion por capa) para adaptar otros modelos Qwen3.5 a Ascend.

## Benchmarks y rendimiento
Datos publicados por el autor en una sola Ascend 910C (64 GB, CANN 9.0.0, SGLang NPU):

| Metrica | BF16 baseline | W8A8_DYNAMIC (176 capas) | Diferencia |
|---|---:|---:|---:|
| Decode B=1 (tok/s) | 59,18 (16,90 ms) | 83,80 | +41,6% |
| Decode a 64K sin cache (tok/s) | No disponible | 69,00 | No disponible |
| Agregado B=32 (tok/s) | No disponible | 379,47 | No disponible |
| Peso en HBM | 17,85 GB (583K KV) | 11,83 GB (686K KV) | -6,02 GB (+17,7% KV) |
| PPL unica (N=2047) | 8,4111 | 8,7173 | +0,3062 |
| Prompts greedy (12) | 12/12 | 12/12 PASS | Sin regresion |

Rendimiento de contexto y concurrencia (SGLang NPU, sin prefix cache, 64 tokens generados):

| Contexto | TTFT (ms) | TPOT (ms) | Decode (tok/s) | Batch | Agregado (tok/s) |
|---:|---:|---:|---:|---:|---:|
| 4K | 1.136,8 | 12,46 | 80,26 | B=1 | 74,59 |
| 16K | 3.229,9 | 13,09 | 76,41 | B=8 | 126,13 |
| 32K | 5.808,0 | 13,36 | 74,84 | B=16 | 225,71 |
| 64K | 13.182,0 | 14,49 | 69,00 | B=32 | 379,47 |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible. Las metricas anteriores se evaluan sobre una placa concreta y no representan comparativa con otros aceleradores.

## Requisitos de hardware
- VRAM/VRAM equivalente: pesos en HBM de 11,83 GB; baseline BF16 17,85 GB. En una Ascend 910C de 64 GB quedan ~52 GB para KV cache y estado Mamba.
- GPU/NPU recomendadas: Huawei Ascend 910C (64 GB) y Ascend 910B segun la coleccion de modelos del autor; no se detallan requisitos para GPU NVIDIA porque la cuantizacion esta dirigida a NPU.
- Compatibilidad con consumer GPU: no disponible; la checkpoint esta compilada y verificada sobre ascend y modelslim, no sobre formatos GGUF/cuD VLLM.
- Motores de despliegue: vLLM-Ascend (`vllm serve ... --quantization ascend`) y SGLang NPU (`--quantization modelslim --device npu`).
- Software requerido: CANN 9.0.0; el autor indica que vllm-ascend necesita glibc >= 2.34, y que sus pruebas de servicio se hicieron con SGLang NPU por disponer el contenedor de glibc 2.31.
- Latencia estimada: TPOT de 12,46 ms a 4K y 14,49 ms a 64K; TTFT 1.137 ms a 4K y 13.182 ms a 64K (entrada no cacheada).
- Almacenamiento: 12,8 GB para el repositorio de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-W8A8-Dynamic-Ascend | ~9B (no detallado) | 65.536 | 83,80 tok/s B=1; 379,47 tok/s B=32 (1x 910C) | Apache-2.0 | HF y ModelScope |
| Qwen/Qwen3.5-9B (BF16) | ~9B | No detallado | 59,18 tok/s B=1 (1x 910C) | Apache-2.0 | HF |
| Qwen3.5-9B W8A8 all-layer naive | ~9B | 65.536 | Delta de PPL peor en 0,0863 que esta version | Apache-2.0 | No disponible publicamente |
| Qwen3.8-27B-W8A8-Dynamic-Ascend (companion, 27B) | 27B | No detallado | No disponible | No disponible | HF |

## Limitaciones y advertencias
- Solo probado en Ascend 910C con CANN 9.0.0; en escalones de drivers o CANN distintos puede requerir recalibracion.
- El modelo base solo soporta ingles y chino; no hay validacion documentada para otros idiomas.
- La cuantizacion introduce un aumento de perplejidad de +0,3062 frente a BF16 (0,0863 mejor que all-W8A8), lo que implica un riesgo residual de alucinaciones o deriva en contextos muy largos no medido en la card.
- No hay benchmarks academicos (MMLU, HumanEval, GSM8K) para evaluar calidad de razonamiento o codigo tras la cuantizacion.
- El requisito de glibc >= 2.34 en vllm-ascend puede bloquear despliegues en contenedores antiguos (el autor tuvo que usar SGLang NPU en sus pruebas).
- Aunque la licencia es Apache-2.0 para el modelo, el uso de CANN y el software de Huawei puede estar sujeto a sus propias condiciones.
- La decodificacion especulativa con MTP no se ha cuantificado en la card; no hay datos de rendimiento con MTP activado.
- El paquete carece de formato GGUF u opciones para CPU, de modo que no sirve fuera de entornos Ascend.
- El modelo base no documenta DPSS/calibracion de sesgo ni audits exhaustivos; cualquier uso sensible requiere evaluacion adicional.

## Enlaces
- Repositorio principal: https://huggingface.co/zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Mirror ModelScope: https://modelscope.cn/models/zabr1314/Qwen3.5-9B-W8A8-Dynamic-Ascend
- Coleccion Single-Card Ascend 910B/910C Drop-In W8A8: https://huggingface.co/collections/zabr/single-card-ascend-910b-910c-drop-in-w8a8-6b37770ad617dd42fee292dd
- Informe tecnico en Huawei Ascend Community: https://www.hiascend.com/developer/blog/details/02242233900818075277
- Release hermano: https://huggingface.co/zabr/Qwen3.8-27B-W8A8-Dynamic-Ascend
- Release hermano: https://huggingface.co/zabr/SenseNova-Loop-9B-W8A8-Dynamic-Ascend
- Release hermano: https://huggingface.co/zabr/Matrix-Game-4.0-W8A8-Ascend
- Repositorio PolarNPU-Ascend: https://github.com/zabr1314/PolarNPU-Ascend
- Repositorio npu-truth: https://github.com/zabr1314/npu-truth
- Perfil del autor en GitHub: https://github.com/zabr1314
- Perfil del autor en ModelScope: https://modelscope.cn/profile/zabr1314
- Perfil del autor en X: https://x.com/Gprofessor516
