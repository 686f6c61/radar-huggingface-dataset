# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context

## Resumen

Selenite-Qwen3.8-27B-Clear (anteriormente Qwen3.8-27B-GeoRefine-Context) es un checkpoint multimodal derivado de Qwen/Qwen3.8-27B que aplica el códec GeoRefine Context v2 de Tsotchke Corporation para almacenar el modelo completo en un formato comprimido sin pérdida (bitexact-predictive-context-package-v1). El paquete reduce el almacenamiento de 55,586 GB a 36,314 GB (ratio 1,530696x) sin cuantizar pesos, sin podar y sin ablación: los 18 shards safetensors y 13 assets del checkpoint original se restauran bit a bit.

El modelo conserva intactas todas las capacidades del Qwen3.8-27B base: lenguaje, visión (torre visual), predicción multi-token (MTP), razonamiento, código y uso agéntico. Su relevancia radica en que demuestra una vía de compresión sin pérdida para modelos de 27,8 mil millones de parámetros que además mejora el rendimiento de decodificación en servidor (hasta 1,42x frente a BF16 denso en decodificación por petición con 128 usuarios concurrentes), a costa de requerir un runtime propio (georefine-context-fast-runtime) y de no poder cargarse con `transformers.from_pretrained` estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5/Qwen3.8) con torre de visión y cabezal MTP; almacenamiento en códec BCTX/PPCX |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card (las pruebas se realizaron con límite de 1.024 tokens) |
| Tipos de cuantización | BF16 bit-exacto (sin cuantización real; el códec es compresión sin pérdida) |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | bitexact-predictive-context-package-v1 (frames BCTX/PPCX); restaurable a safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer multimodal con torre de visión, pesos de predicción multi-token (MTP) y configuración de razonamiento y uso agéntico. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO; esos datos deben consultarse en la ficha del modelo base.

La innovación de este checkpoint está en el códec GeoRefine Context v2: combina frames de pesos BCTX con frames predictivos PPCX condicionados por referencia. Toda la información del checkpoint original se conserva y se restaura de forma idéntica bit a bit. El runtime asociado (`georefine-context-fast-runtime==0.1.1+cu129`, entrada `glc_serve.context_batch_server`, kernels TBE21-v2 CUDA) permite servir el paquete directamente. En las mediciones publicadas, el candidato usa MTP natural (`spec_k=1`, confirmación solo de KV) mientras que la referencia BF16 densa usa `spec_k=0`, por lo que las ganancias de velocidad cubren la ruta combinada de códec, runtime, batching y MTP, no solo el códec.

## Capacidades

- Generación de texto conversacional y razonamiento.
- Generación de código y tareas de programación.
- Flujos agénticos y razonamiento multi-paso.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de visión incluida).
- Soporte multilingüe (inglés, chino y otros idiomas).
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad declarada con vLLM, MLX, llama.cpp y endpoints compatibles (según etiquetas), si bien el runtime medido y cualificado es Linux x86-64 con CUDA.

## Casos de uso

- Servicio de inferencia multimodal en producción: el paquete se sirve con `glc_serve.context_batch_server` y el runtime CUDA, con hasta 855 tokens/s agregados a 128 usuarios concurrentes en una RTX PRO 6000 Blackwell, lo que lo hace adecuado para despliegues de alto rendimiento con menor huella de almacenamiento.
- Asistentes conversacionales con imagen: el pipeline `image-text-to-text` permite consultas sobre imágenes en entornos de atención al cliente o análisis documental con soporte multilingüe inglés/chino.
- Agentes de código: las capacidades de razonamiento, programación y uso agéntico lo hacen apto para automatización de tareas de desarrollo, con la salvedad de que la ventana de contexto real debe verificarse en el modelo base.
- Despliegue con restricciones de disco o ancho de banda: la reducción de 55,586 GB a 36,314 GB (1,53x) facilita distribuir el checkpoint en clústeres o nodos con almacenamiento limitado, restaurándolo a BF16 bit-exacto cuando se necesite.
- Evaluación de compresión sin pérdida: sirve como referencia reproducible para investigar códecs de pesos y comparar exactitud de logits/tokens (768 comparaciones idénticas registradas en el frame Blackwell).
- Inferencia en GPU de gama alta con memoria ajustada: en una A100-SXM4-40GB el proceso alcanzó un pico de 40,13 GB con 17,96 tokens/s de decodificación por petición, útil para entornos con GPUs de 40 GB.
- Investigación en decodificación especulativa con MTP: el checkpoint incluye los pesos MTP del modelo base, lo que permite estudiar y medir aceleraciones de decodificación en servidores por lotes.

## Benchmarks y rendimiento

| Medición | Resultado | Ámbito |
|---|---|---|
| Ratio padre completo / paquete | 55.586.113.293 / 36.314.261.945 bytes; 1,530696x | Inventarios completos con metadatos |
| Ratio payload de tensores / paquete | 55.562.855.904 / 36.314.261.945 bytes; 1,530056x | Numerador de payload de tensores |
| Restauración del checkpoint original | 18 shards y 13 assets coincidentes | Restauración sin pérdida |
| Decodificación vs BF16, 64 usuarios | 1,2106x; 14,6145 vs 12,0724 tokens/s | Tasa media por petición |
| Decodificación vs BF16, 128 usuarios | 1,4197x; 8,7160 vs 6,1393 tokens/s | Tasa media por petición |
| Throughput extremo a extremo vs BF16, 64 usuarios | 1,2333x; 787,1734 vs 638,2456 tokens/s agregados | Ventana completa de cliente |
| Throughput extremo a extremo vs BF16, 128 usuarios | 1,3412x; 855,4938 vs 637,8640 tokens/s agregados | Ventana completa de cliente |
| Exactitud en el mismo runtime | 768 comparaciones idénticas | Comparaciones de tokens/logits en Blackwell |
| TTFT p99 | 2,4738 s a 64 usuarios; 5,7606 s a 128 usuarios | Frame Blackwell |
| Pico GPU del proceso completo | 93.306.486.784 bytes | Incluye proceso de servicio y asignaciones |
| Pico RSS de host | 67.127.918.592 bytes | Frame Blackwell |
| Componente CUDA TBE21 | 462 casos de matriz y una decodificación BF16 completa; cero discrepancias | Resultado de componente en dispositivo |
| A100-SXM4-40GB, 8 peticiones | 512/512 filas idénticas; 15,7556 tokens/s agregados; 17,9645 tokens/s medios por petición; TTFT p99 0,6212 s | Ejecución Linux con un GPU visible |
| Pico GPU en A100 40GB | 40.133.197.824 bytes | Proceso de servicio |
| Arranque externo (dos etapas) | 906,861 s / 908,570 s | A100 40GB |

Las pruebas en Blackwell se realizaron con 48 vCPU, 180 GiB de RAM nominal, límite de contexto de 1.024 tokens y 64 tokens de salida; los prompts promediaron unos 68 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el proceso completo alcanzó 93,31 GB de pico en RTX PRO 6000 Blackwell 96GB y 40,13 GB en A100-SXM4-40GB con el runtime medido.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96GB (cualificada), A100-SXM4-40GB (evidencia de ejecución), H100 no mencionada en la model card.
- GPU de consumo: no disponible; no hay evidencia de ejecución en RTX 4090 u otras GPUs consumer.
- RAM de host: 180 GiB nominales en la prueba Blackwell; 170 GiB en la VM de la prueba A100.
- Opciones de despliegue: `glc_serve.context_batch_server` con `georefine-context-fast-runtime==0.1.1+cu129` (Linux x86-64/CUDA); las etiquetas mencionan vLLM, MLX y llama.cpp, pero solo el runtime CUDA está cualificado. `transformers.from_pretrained` no carga directamente los frames BCTX/PPCX; es necesario restaurar a BF16 con el decodificador incluido.
- Latencia y throughput: TTFT p99 de 2,47 s (64 usuarios) y 5,76 s (128 usuarios) en Blackwell; 17,96 tokens/s por petición en A100 40GB; throughput agregado de hasta 855,49 tokens/s a 128 usuarios en Blackwell.
- Arranque: los tiempos de inicio externos medidos en A100 40GB fueron de unos 907-909 s para dos etapas, lo que excede el límite original de 600 s mencionado en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Clear | 27,78 mil millones | no disponible (pruebas a 1.024 tokens) | Hasta 1,42x decodificación vs BF16; 855 tokens/s agregados a 128 usuarios | Apache 2.0 | Hugging Face, runtime Linux CUDA propio |
| Qwen/Qwen3.8-27B (padre) | 27,78 mil millones | no disponible | Referencia BF16 densa: 637,86 tokens/s agregados a 128 usuarios | Apache 2.0 | Hugging Face, ecosistema transformers estándar |
| Otros modelos de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo padre, ya que la información proporcionada no incluye datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- El formato BCTX/PPCX no es cargable con `transformers.from_pretrained`; requiere el decodificador incluido o el runtime Linux CUDA específico.
- Ámbito de release restringido: Linux x86-64/CUDA; Windows y macOS Metal no están cualificados.
- Las aceleraciones publicadas cubren la ruta combinada de códec, runtime, batching y MTP, no son ganancias aisladas del códec ni una comparación independiente con el runtime estándar de Hugging Face.
- La memoria GPU del proceso completo (93,31 GB en Blackwell) no equivale al ratio de compresión de pesos almacenados.
- La prueba en A100 40GB usó una VM de dos GPUs con una sola visible; no es un resultado de inferencia multi-GPU.
- El tiempo de arranque medido (~907 s) supera el límite de 600 s mencionado en la model card original.
- No hay datos publicados de benchmarks estándar ni de sesgos conocidos; el riesgo de alucinación debe evaluarse en el modelo base.
- La ventana de contexto efectiva no está documentada en la model card; las pruebas se limitaron a 1.024 tokens.
- Se debe preservar la licencia Apache 2.0 y los avisos del modelo upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context
- Repositorio GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine/tree/main/context-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
