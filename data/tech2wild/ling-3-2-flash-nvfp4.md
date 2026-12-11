# Tech2wild/Ling-3.2-flash-NVFP4

## Resumen
Ling-3.2-flash-NVFP4 es una compilación cuantizada en NVFP4 del modelo inclusionAI/Ling-3.2-flash, un MoE multimodal nativo (texto, imagen y vídeo) de 560B parámetros totales y 25B activos. La desarrolla el usuario Tech2wild como adaptación práctica del release oficial en FP8, con el objetivo explícito de que el modelo quepa en cuatro máquinas NVIDIA DGX Spark (GB10), algo imposible con los 574,7 GB del checkpoint original.

La intervención es quirúrgica: solo se recodifican los pesos de los expertos enrutados (W4A16, pesos NVFP4 con activaciones BF16), mientras que atención, capas densas, experto compartido, router, embeddings, lm_head y codificador de visión se mantienen byte a byte como en el release oficial. El resultado ocupa 331,4 GB en disco, un 42 % menos, y conserva la licencia MIT del modelo base.

Es relevante ahora porque demuestra que un MoE multimodal de escala frontera puede desplegarse en hardware de escritorio de gama alta mediante cuantización selectiva de expertos y un pequeño parche de ~25 líneas sobre vLLM. No es un modelo nuevo, sino un artefacto de despliegue reproducible con métricas de error de pesos documentadas por el autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl) con atención KDA y MLA con puerta |
| Parametros totales | 572.572.234.288 (~572,6B) |
| Parametros activos | ~25B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos enrutados; FP8 E4M3 con bloques 128x128 y BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (54 shards), cargable con vLLM |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal nativo con 512 expertos enrutados por capa en las capas 4 a 71, más una capa MTP (multi-token prediction) en la capa 72. Incluye 4 capas densas, un experto compartido, router con sesgo por experto, atención KDA y MLA con puerta, y un codificador de visión con proyector. Admite entrada de texto, imagen y vídeo.

Esta compilación no reentrena nada: recodifica los pesos de los 35.328 expertos (105.984 matrices) desde el FP8 oficial. Cada matriz se almacena como valores E2M1 de 4 bits (dos por byte), con una escala FP8 E4M3 por cada 16 valores de entrada y una escala global FP32 por matriz. Para elegir escalas, el conversor prueba 8 candidatos (absmax multiplicado por 1,0 a 1,5) y conserva el de menor error cuadrático, lo que reduce el error ~21 % frente al redondeo absmax simple. Las activaciones permanecen en BF16, por lo que no requiere calibración. Además, el autor corrige tres parámetros de configuración: activa `num_nextn_predict_layers: 1` (el release lo dejaba desactivado), añade `eh_proj` y `mlp.gate` de la capa 72 a `modules_to_not_convert`, y declara `store_dtype: "nvfp4a16"` junto con un bloque `routed_experts_format` que describe el layout de tensores.

## Capacidades
- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text).
- Razonamiento y matemáticas (heredado del modelo base; sin benchmarks publicados en esta compilación).
- Generación de código.
- Capacidad de predicción multi-token (MTP) activada explícitamente en esta build.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso
- Despliegue en clúster de cuatro DGX Spark: el caso de uso principal documentado por el autor; permite ejecutar un MoE de 560B con TP4 y ~80 GiB de pesos por nodo en hardware compacto.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales.
- Procesamiento de vídeo para descripción y resumen: el modelo base admite entrada de vídeo, útil para pipelines de catalogación o moderación de contenido audiovisual.
- Asistentes conversacionales de contexto largo: la arquitectura MoE con 25B activos reduce el coste por token frente a un denso equivalente, adecuado para chat multi-turno.
- Generación de código asistida en entornos con hardware limitado: al caber en estaciones DGX Spark, permite servir un modelo de gran escala en infraestructura local sin depender de la nube.
- Investigación en cuantización: el artefacto incluye métricas de error por matriz (NMSE, SNR, coseno), lo que lo convierte en un caso de estudio reproducible para evaluar NVFP4 sobre MoE multimodales.
- Prototipado de agentes multimodales: combinable con vLLM para servir endpoints compatibles con OpenAI en un clúster pequeño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea final en la información disponible. El autor solo documenta métricas de error de pesos frente al FP8 oficial:

| Capa | Matrices | NMSE medio | Peor NMSE | SNR mínima (dB) | Coseno mínimo |
|---|---|---|---|---|---|
| 4 (primera MoE) | 12 | 0,00711 | 0,00716 | 21,4 | 0,99641 |
| 37 (intermedia) | 12 | 0,00706 | 0,00711 | 21,5 | 0,99644 |
| 70 (tardía) | 12 | 0,00716 | 0,00735 | 21,3 | 0,99635 |
| 72 (MTP) | 12 | 0,00710 | 0,00717 | 21,4 | 0,99641 |

Medición global durante la conversión de las 105.984 matrices: NMSE medio 0,00709 (~21,5 dB SNR); por proyección, gate 0,00712, up 0,00712, down 0,00704. El autor advierte explícitamente que son cifras a nivel de pesos y no dicen nada sobre la calidad en tareas finales.

## Requisitos de hardware
- VRAM estimada: ~80 GiB de pesos por nodo en TP4 sobre cuatro DGX Spark; el checkpoint completo ocupa 331,4 GB en disco.
- GPU recomendadas: cuatro NVIDIA DGX Spark (GB10) con ConnectX-7 para TP4. No se documenta funcionamiento en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en una GPU de consumo individual; el diseño apunta a clúster de cuatro nodos.
- Opciones de despliegue: vLLM nightly `eff4de9` (0.34.0rc1.dev1163) con el parche `vllm_patch/fp8_nvfp4a16.patch` aplicado sobre `vllm/model_executor/layers/quantization/fp8.py`, o montando una copia parcheada sobre el contenedor.
- Variables de entorno necesarias en GB10: `VLLM_DISABLED_KERNELS=DeepGemmFp8BlockScaledMMKernel,CutlassFp8BlockScaledMMKernel,FlashInferFp8DeepGEMMDynamicBlockScaledKernel`, `VLLM_MOE_USE_DEEP_GEMM=0` y `VLLM_DEEP_GEMM_WARMUP=skip`. Sin ellas, vLLM compila ~11.800 kernels DeepGEMM a ~2 s cada uno en el arranque; con DeepGEMM desactivado sin estas variables se selecciona un kernel CUTLASS que falla en `fused_qkv_a_proj` (ancho de salida 2112).
- Kernels en GB10: expertos en Marlin NVFP4, lineales FP8 en B12x block-FP8 y `fused_qkv_a_proj` en Marlin FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-flash-NVFP4 (esta build) | ~572,6B | ~25B | no disponible | NVFP4 W4A16 + FP8/BF16 | MIT | Hugging Face, vLLM parcheado |
| inclusionAI/Ling-3.2-flash (FP8 oficial) | ~560B | ~25B | no disponible | FP8 128x128 | MIT | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra el release oficial FP8: 574,7 GB frente a 331,4 GB en disco, mismos 54 shards y mismo layout tensor-a-shard, con 320.342 tensores frente a 214.358.

## Limitaciones y advertencias
- Solo se han publicado métricas de error de pesos; no hay evaluación de calidad en tareas finales, por lo que el impacto real de la cuantización NVFP4 es desconocido.
- Requiere un parche no oficial de vLLM (~25 líneas) y una versión nightly concreta; no funciona con vLLM estándar sin modificaciones.
- Dependencia de kernels y variables de entorno específicas de GB10; el comportamiento en otras GPU no está documentado.
- El autor no garantiza soporte ni mantenimiento del parche frente a futuras versiones de vLLM.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado para esta build.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- Uso comercial: permitido por la licencia MIT, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.2-flash.
- El despliegue en producción exige validación propia de calidad, latencia y estabilidad antes de adoptarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tech2wild/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Repositorio de vLLM (referencia del parche): https://github.com/vllm-project/vllm
