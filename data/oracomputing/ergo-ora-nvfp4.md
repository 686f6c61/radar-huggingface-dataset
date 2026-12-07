# oracomputing/Ergo-Ora-NVFP4

## Resumen

Ergo-Ora-NVFP4 es una re-cuantización del modelo Amazon Ergo, desarrollada por Ora Computing, que sustituye el formato MXFP4 de los expertos enrutados del MoE original por NVFP4. El modelo base, Amazon Ergo, es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 1,17 billones de parámetros totales, orientado a generación de texto y conversación en inglés. Esta variante no introduce nuevos pesos: re-codifica los códigos E2M1 de 4 bits de Amazon y cambia únicamente las escalas, manteniendo intactos atención, router, normas, experto compartido, embeddings y capa de salida.

La relevancia de este checkpoint es de infraestructura más que de modelado: solo funciona en la imagen de servicio propia de Ora (`ghcr.io/orallmcompress/ergo-nvfp4`), que ejecuta las capas MoE con el kernel fusionado NVFP4 de DeepGEMM (`nvfp4_mega_moe`) parcheado para Ergo. Según el autor, ofrece hasta 1,19× el throughput de prefill y 1,10× el de decode respecto a la imagen de Amazon en 8 × NVIDIA B200, con benchmarks de precisión dentro del margen de error de medida. El checkpoint ocupa 660 GB frente a los 626 GB de la versión original, porque las escalas NVFP4 ocupan el doble de bytes que las MXFP4.

Es, por tanto, un artefacto para despliegue a gran escala en hardware Blackwell, no un modelo para uso general en GPUs de consumo ni en vLLM estándar. La licencia es la Amazon Ergo Open Weight License, que restringe el uso comercial según sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 63 capas MoE; activación relu2; experto compartido en BF16 |
| Parametros totales | 1.173.196.700.928 (dato safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (según `--max-model-len` del ejemplo de uso) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (escalas E4M3 por bloque de 16, escala global FP32 por experto); MXFP8 en experto compartido (cuantizado al cargar); resto en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Amazon Ergo Open Weight License (`license: other`) |
| Formato de pesos | safetensors (repo de 659,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Amazon Ergo: un transformer MoE con 63 capas de mezcla de expertos, activación `relu2` y un experto compartido. En esta variante, los expertos enrutados (`feed_forward.up_proj` y `feed_forward.down_proj`) almacenan los mismos bytes de códigos E2M1 empaquetados que el release de Amazon, pero con escalas E4M3 por bloque de 16 entradas en lugar de escalas E8M0 (potencia de dos) por bloque de 32. Se añaden tensores nuevos: `up_proj_scale_2` y `down_proj_scale_2` (una escala global FP32 por experto, potencia de dos) y `down_proj_input_scale` (escala global FP32 de la entrada NVFP4 de `down_proj`, calculada como el mayor valor de entrada sobre 64 filas de calibración dividido por 6 × 448).

Los códigos de 4 bits solo cambian en bloques cuya escala está más de 17 potencias de dos por debajo de la escala de bloque máxima del experto; esos bloques toman la escala E4M3 más pequeña y sus valores se redondean al valor E2M1 más cercano con desempate al código par. Esto afecta al 0,4 %–2,7 % de los bytes de código de `up_proj` y a ninguno de `down_proj`. No hay reentrenamiento ni datos de entrenamiento nuevos: es una re-codificación de los pesos MXFP4 de Amazon. La innovación técnica es el kernel `nvfp4_mega_moe` de DeepGEMM adaptado para soportar expertos enrutados NVFP4, experto compartido MXFP8, activación `relu2` y RMS norm de la salida de cada experto. El modelo soporta decodificación especulativa con el drafter `Amazon-FMR/Ergo-dspark`.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y generación de código heredados del modelo base Amazon Ergo (no cuantificados en esta variante más allá de los expertos).
- Soporte de tool calling / function calling (el modelo base incluye evaluación BFCL según la model card).
- Decodificación especulativa mediante `Amazon-FMR/Ergo-dspark` (8 tokens de borrador, tasa de aceptación ~29 % en prompts sintéticos).
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Despliegue de inferencia a gran escala en clústeres Blackwell: el checkpoint está pensado para servir en un nodo de 8 × B200 con la imagen de Ora, obteniendo mayor throughput de prefill y decode que la imagen de Amazon con el mismo hardware.
- Servicio de chat conversacional de alto volumen: con 131.072 tokens de contexto y decodificación especulativa, es adecuado para atender muchas peticiones concurrentes (la model card mide a 1, 16 y 256 peticiones concurrentes).
- Sustitución directa de Amazon Ergo en infraestructura existente: al mantener nombres de tensores, tokenizer, chat template y generation config, se puede reemplazar el checkpoint sin cambiar el pipeline de aplicación, solo la imagen de servicio.
- Evaluación comparativa de kernels de cuantización: útil para equipos que investigan el rendimiento de NVFP4 frente a MXFP4 en MoE de gran tamaño sobre DeepGEMM.
- Pipelines de agentes con tool calling: el modelo base soporta function calling (BFCL) y contexto largo, lo que permite orquestar tareas multi-paso en inglés.
- Benchmarking de hardware Blackwell: sirve como carga de referencia para medir throughput de prefill y decode en 8 × B200 con AIPerf.

## Benchmarks y rendimiento

La model card indica que las diferencias de precisión entre la imagen de Amazon y la de Ora son menores que su error estándar, y que dos ejecuciones de BFCL de la imagen de Amazon difieren entre sí hasta 0,8 puntos. No se publican valores absolutos de MMLU, HumanEval, GSM8K ni otros en la información disponible.

| Métrica | Resultado |
|---|---|
| Throughput prefill (vs. Amazon Ergo, 8 × B200) | hasta 1,19× |
| Throughput decode (vs. Amazon Ergo, 8 × B200) | hasta 1,10× |
| Throughput prefill con DSpark (8 tokens borrador) | 1,16–1,17× |
| Throughput decode con DSpark (8 tokens borrador) | 1,07–1,09× |
| Tasa de aceptación del drafter | 29,0 % (Ora) y 28,9 % (Amazon) en prompts sintéticos |
| Precisión en benchmarks | diferencias dentro del error estándar; sin valores absolutos publicados |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 660 GB; se requiere un nodo con 8 × NVIDIA B200 (amd64) según la model card.
- GPU recomendadas: NVIDIA B200 (Blackwell); no se documenta soporte para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo.
- Despliegue: exclusivamente mediante la imagen `ghcr.io/orallmcompress/ergo-nvfp4:v0.3.1` con vLLM parcheado (`--moe-backend deep_gemm_mega_moe`, `--attention-backend FLASHINFER`, `--tensor-parallel-size 8`, `--enable-expert-parallel`). vLLM estándar no carga el checkpoint.
- Latencia y throughput: solo se publican ratios relativos frente a la imagen de Amazon (ver sección de benchmarks); no hay valores absolutos de latencia ni tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-Ora-NVFP4 | 1,17 B (1.173.196.700.928) | 131.072 | NVFP4 (expertos enrutados) | Amazon Ergo Open Weight License | Hugging Face + imagen Ora |
| Amazon-FMR/Ergo | no disponible en la información | no disponible | MXFP4 (expertos enrutados) | Amazon Ergo Open Weight License | Hugging Face + imagen Amazon vLLM |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | no disponible | no disponible | Hugging Face (drafter) |

No se dispone de datos de benchmarks absolutos ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en la imagen de servicio propietaria de Ora; vLLM estándar no carga el checkpoint, lo que limita la portabilidad y crea dependencia de un proveedor.
- Requiere hardware Blackwell (8 × B200); no hay soporte documentado para generaciones anteriores.
- Idiomas: solo inglés.
- Licencia Amazon Ergo Open Weight License: revisar `LICENSE.md` antes de cualquier uso comercial; la model card no detalla las restricciones concretas.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de seguridad ni de sesgos en esta variante.
- La cuantización NVFP4 modifica códigos en bloques de escala muy pequeña (0,4 %–2,7 % de `up_proj`), lo que puede introducir degradaciones menores no medidas en tareas específicas.
- El experto compartido se cuantiza a MXFP8 en tiempo de carga, lo que añade un paso de conversión y posible variabilidad.
- El checkpoint es un 5,4 % más grande que el original (660 GB frente a 626 GB), lo que exige más almacenamiento y ancho de banda de carga.
- No se publican valores absolutos de benchmarks de precisión, solo diferencias pareadas dentro del error estándar.

## Enlaces

- Hugging Face: https://huggingface.co/oracomputing/Ergo-Ora-NVFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Imagen de servicio: https://github.com/OraLLMCompress/ergo-nvfp4
- Web de Ora: https://www.oracomputing.com/en
- Blog de Ora: https://www.oracomputing.com/en/blog
- Contacto: https://www.oracomputing.com/en/contact
- AIPerf: https://github.com/ai-dynamo/aiperf
