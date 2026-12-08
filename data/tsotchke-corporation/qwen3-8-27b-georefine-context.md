# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context

## Resumen

Selenite-Qwen3.8-27B-Clear (publicado originalmente como Qwen3.8-27B-GeoRefine-Context) es un checkpoint multimodal de la serie Selenite desarrollado por Tsotchke Corporation a partir de Qwen/Qwen3.8-27B, un modelo de aproximadamente 27.781 millones de parametros. Su particularidad no reside en un reentrenamiento ni en un ajuste fino de comportamiento, sino en el almacenamiento: los pesos se guardan en un formato propietario de compresion sin perdida (`bitexact-predictive-context-package-v1`) que combina frames `BCTX` y `PPCX`, y que se restaura de forma bit a bit identica al checkpoint original en BF16.

El paquete ocupa 36.314 GB frente a los 55.586 GB de la referencia completa, lo que supone una ratio de compresion de 1.530696x sin cuantizacion, sin poda y sin ablacion de ningun componente. Se conservan los 18 shards de safetensors y 13 assets del checkpoint original, incluyendo pesos de lenguaje, torre de vision, pesos de prediccion multi-token (MTP), configuracion y tokenizer.

Es relevante ahora porque demuestra una via alternativa para reducir el coste de almacenamiento y de transferencia de checkpoints grandes manteniendo exactitud numerica, y porque incluye un runtime CUDA propio (`georefine-context-fast-runtime`) con mediciones publicadas en Linux x86-64 sobre GPU Blackwell. La contrapartida es que no es cargable con `transformers.from_pretrained` de forma directa y que su ecosistema esta limitado a Linux/CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.8-27B); incluye torre de vision y cabezas MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas se hicieron con limite de 1.024 tokens) |
| Tipos de cuantizacion | Ninguna en el checkpoint almacenado; pesos en BF16 bit-exactos. El codec es compresion sin perdida, no cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (se debe preservar la licencia y avisos del modelo base) |
| Formato de pesos | `bitexact-predictive-context-package-v1` (frames `BCTX` + `PPCX`); restauracion a safetensors BF16 mediante decodificador incluido |
| Tamano del repositorio | 46.3 GB (Hugging Face); paquete medido 36.314 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (tag), aunque requiere decodificador o runtime propio |
| Plataformas cualificadas | Linux x86-64 / CUDA |

## Arquitectura y entrenamiento

El modelo no introduce cambios en la arquitectura respecto a Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`). Se trata de un transformer multimodal con torre de vision y pesos de prediccion multi-token (MTP), que el runtime aprovecha para decodificacion especulativa (`spec_k=1` con confirmacion solo de KV en el candidato, frente a `spec_k=0` en la referencia BF16 densa). No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO, porque el autor no reentrena el modelo base.

La innovacion tecnica esta en la capa de codec: el checkpoint completo se almacena en frames predictivos condicionados por referencia (`PPCX`) junto a frames de pesos (`BCTX`), lo que permite restaurar exactamente los 18 shards y 13 assets originales. El runtime medido es `glc_serve.context_batch_server` con kernels TBE21-v2 sobre CUDA 12.9. La compresion es estrictamente sin perdida: no hay cuantizacion, poda ni ablacion, y la exactitud se valido con 768 comparaciones de tokens y logits identicas en el frame Blackwell, ademas de 512/512 filas identicas en la prueba con A100.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.8-27B.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Pesos de prediccion multi-token (MTP) conservados, utilizables para decodificacion especulativa en el runtime compatible.
- Restauracion bit-exacta del checkpoint original para servir con el stack estandar una vez decodificado.
- Servicio por lotes concurrente mediante el runtime `georefine-context-fast-runtime` (medido a 64 y 128 usuarios).
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada (dependen del modelo base, no documentados aqui).

## Casos de uso

- Almacenamiento y distribucion de checkpoints a gran escala: usar el paquete comprimido para reducir de 55.586 GB a 36.314 GB el coste de almacenamiento y de transferencia en registries internos, restaurando bit a bit cuando se necesite servir.
- Servicio multimodal por lotes en Linux/CUDA: desplegar `glc_serve.context_batch_server` con el runtime emparejado para atender cargas concurrentes (64-128 usuarios) con throughput agregado medido de hasta 855 tokens/s en Blackwell.
- Investigacion en compresion sin perdida de modelos: emplear el par referencia/paquete como caso de validacion reproducible de ratios de compresion y exactitud numerica en pesos BF16.
- Entornos con memoria de GPU ajustada: el runtime reporto un pico de proceso de 93.306 GB en una GPU de 96 GB y de 40.133 GB en una A100 de 40 GB, util para planificar despliegues al limite de VRAM.
- Pipelines de evaluacion que exigen reproducibilidad numerica: la restauracion bit-exacta permite comparar salidas contra el checkpoint original sin deriva por cuantizacion.
- Archivado a largo plazo de modelos base: conservar el paquete comprimido con capacidad de reconstruir el checkpoint Apache-2.0 original cuando se requiera.

## Benchmarks y rendimiento

| Medicion | Resultado | Ambito |
|---|---:|---|
| Referencia completa / paquete | 55.586.113.293 / 36.314.261.945 bytes; 1.530696x | Inventarios completos con metadatos |
| Payload de tensores / paquete | 55.562.855.904 / 36.314.261.945 bytes; 1.530056x | Numerador de payload tensorial |
| Restauracion del checkpoint original | 18 shards y 13 assets coincidentes | Restauracion sin perdida |
| Decode por peticion vs BF16, 64 usuarios | 1.2106x; 14,6145 vs 12,0724 tokens/s | Media por peticion |
| Decode por peticion vs BF16, 128 usuarios | 1.4197x; 8,7160 vs 6,1393 tokens/s | Media por peticion |
| Throughput extremo a extremo vs BF16, 64 usuarios | 1.2333x; 787,1734 vs 638,2456 tokens/s | Ventana completa de cliente |
| Throughput extremo a extremo vs BF16, 128 usuarios | 1.3412x; 855,4938 vs 637,8640 tokens/s | Ventana completa de cliente |
| Exactitud en el mismo runtime | 768 comparaciones identicas | Tokens y logits registrados |
| TTFT p99 candidato | 2,4738 s a 64 usuarios; 5,7606 s a 128 usuarios | Frame Blackwell |
| Pico de GPU del proceso | 93.306.486.784 bytes | Proceso de servicio y asignaciones |
| Pico de RSS en host | 67.127.918.592 bytes | Frame Blackwell |
| Componente CUDA TBE21 | 462 casos de matriz y un decode BF16 completo; cero discrepancias | Componente aislado |
| A100 40GB: filas identicas | 512/512 en ocho peticiones | Ejecucion completa en Linux |
| A100 40GB: throughput agregado | 15,7556 tokens/s; decode medio 17,9645 tokens/s; TTFT p99 0,6212 s | Una GPU visible |
| A100 40GB: pico de GPU del proceso | 40.133.197.824 bytes | Proceso de servicio |
| Arranque externo (dos etapas) | 906,861 s / 908,570 s | Supera el criterio original de 600 s |

Las pruebas Blackwell usaron 48 vCPU, 180 GiB de RAM nominal, contexto de 1.024 tokens y 64 tokens de salida, con prompts de unos 68 tokens y tres peticiones secuenciales por worker tras warmup (192 peticiones a 64 usuarios y 384 a 128). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pico de proceso medido de 93.306 GB en GPU de 96 GB (Blackwell) y de 40.133 GB en A100-SXM4-40GB; el pico incluye el proceso de servicio, no solo los pesos.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96GB (entorno medido) y A100-SXM4-40GB (entorno medido). Otras GPU no estan cualificadas en la informacion disponible.
- GPU de consumo: no disponible; no hay evidencia de que quepa en GPU consumer.
- RAM de host: 180 GiB nominales en el entorno Blackwell; 170 GiB en la VM de la prueba A100.
- Opciones de despliegue: decodificador incluido para restaurar safetensors BF16 y servir con el stack estandar, o runtime `georefine-context-fast-runtime==0.1.1+cu129` con `glc_serve.context_batch_server` y kernels TBE21-v2.
- Latencia y throughput: TTFT p99 de 2,4738 s (64 usuarios) y 5,7606 s (128 usuarios) en Blackwell; throughput agregado de 787,1734 y 855,4938 tokens/s respectivamente; 15,7556 tokens/s agregados en A100 40GB.
- Arranque en frio: aproximadamente 907 s en dos etapas; las peticiones reutilizan el proceso cargado, pero un reinicio o desalojo repite el arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Clear | 27.781 M | no disponible | Paquete `BCTX`/`PPCX` 1.530696x, BF16 bit-exacto | Apache-2.0 | Linux x86-64/CUDA |
| Qwen/Qwen3.8-27B (referencia) | 27.781 M | no disponible | Safetensors BF16 denso | Apache-2.0 | Multiplataforma segun el autor base |
| Alternativas de compresion sin perdida de checkpoints | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada; la comparacion se limita al modelo base y al formato de almacenamiento.

## Limitaciones y advertencias

- No es cargable con `transformers.from_pretrained` directamente: requiere el decodificador incluido o el runtime emparejado.
- Cualificacion limitada a Linux x86-64/CUDA; Windows y macOS Metal no estan cualificados.
- Las cifras de rendimiento no son un certificado universal de serving ni de multiplataforma, y las aceleraciones incluyen codec, runtime, batching y MTP, no solo el codec.
- El arranque en frio de aproximadamente 907 s supera el criterio original de 600 s y se acepto solo para worker residente; reinicios o desalojos repiten ese coste.
- La prueba A100 uso una VM de dos GPU con una sola visible; no es un resultado de inferencia multi-GPU.
- El pico de memoria del proceso no equivale a la ratio de compresion del checkpoint almacenado.
- Sesgos, riesgo de alucinacion y limitaciones de idioma o contexto: no disponibles en la informacion proporcionada; dependen del modelo base.
- Uso comercial permitido por Apache-2.0, con obligacion de preservar la licencia y avisos del modelo base.
- Solo 41 descargas y 2 likes en Hugging Face: ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context
- Codigo del runtime GeoRefine Context: https://github.com/Tsotchke-Corporation/GeoRefine/tree/main/context-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
