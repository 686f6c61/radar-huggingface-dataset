# Xylolabs/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una cuantización de precisión reducida del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por Xylolabs. Se trata de un checkpoint de tipo Mixture-of-Experts (MoE) con capacidades de visión y lenguaje (pipeline image-text-to-text), convertido a formato NVFP4 mediante la librería compressed-tensors. El modelo conserva la arquitectura original (bailing_moe_v3_vl) y aplica cuantización FP4 E2M1 con escalas de bloque FP8 E4M3 a las proyecciones de los expertos enrutados, manteniendo el resto de componentes en BF16.

El modelo resuelve el problema del coste de memoria en la inferencia de un MoE de gran tamaño: el checkpoint original en FP8 se reduce a 346,44 GB distribuidos en 71 shards de safetensors, lo que permite ejecutarlo en hardware con menos VRAM que el modelo sin cuantizar. La cuantización se realiza con Full-Hessian Block-OBS combinado con GPTQ intra-bloque, lo que según el autor reduce el error de reconstrucción (Hessian-MSE) un 75,72 % frente a RTN en los expertos enrutados y un 96,30 % en la capa MTP 72.

Es relevante ahora porque demuestra que es posible cuantizar a FP4 un MoE multimodal de más de 570 000 millones de parámetros manteniendo una fidelidad alta respecto al checkpoint FP8 original (KL media de 0,034972 en W4A16 y 0,064940 en W4A4 sobre tres conjuntos de evaluación). Está pensado para desarrolladores que necesitan desplegar el modelo en entornos con restricciones de memoria y aceptan una ligera pérdida de precisión a cambio de una reducción de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (Mixture-of-Experts multimodal, transformer con visión) |
| Parametros totales | 572.572.234.288 (~572,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3, grupo 16); W4A16 y W4A4; componentes no experto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors `nvfp4-pack-quantized`), 71 shards, 346,44 GB; también disponible en GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal con 512 expertos enrutados por capa en las capas 4 a 71, más una capa MTP (multi-token prediction) nativa en la capa 72. La arquitectura se identifica como bailing_moe_v3_vl e incluye un codificador visual (`model.visual.*`) y un proyector lineal (`linear_proj.*`) para el procesamiento de imágenes. Dispone de expertos compartidos, routers MoE, capas densas en las capas 0 a 3 y módulos de atención estándar. El checkpoint original fue publicado por inclusionAI en FP8 (revisión e3042e5f).

La cuantización de este repositorio aplica Full-Hessian Block-OBS con GPTQ intra-bloque de 16 columnas sobre las 105.984 proyecciones de expertos enrutados (gate_proj, up_proj, down_proj), usando escalas globales unificadas por experto para gate y up (compatibilidad con FusedMoE de vLLM) y tensores `input_global_scale` calibrados por proyección para ejecución W4A16 y W4A4. El proceso incluye shrinkage empírico-bayesiano ponderado por hits para expertos con pocos datos, refit Gauss-Seidel de escalas FP8 E4M3 y descenso por coordenadas E2M1, calibrado sobre 128 x 1024 tokens limpios sin solapamiento con los textos de evaluación. Los 1.742 tensores no experto (visión, proyector, capas densas, atención, expertos compartidos, routers, RMSNorms, embeddings y lm_head) se mantienen en BF16.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento multimodal de imagen y texto: el codificador visual y el proyector se conservan en BF16.
- Razonamiento y generación de código: capacidades heredadas del modelo base, si bien no se detallan en la información disponible.
- Soporte de decodificación multi-token mediante la capa MTP nativa (capa 72).
- Compatibilidad con compressed-tensors y vLLM FusedMoE a través de las escalas globales unificadas.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue de un MoE multimodal de gran escala en clústeres con VRAM limitada: la reducción a 346,44 GB frente al checkpoint FP8 permite ejecutar el modelo en configuraciones de GPU que no admitirían el original, con la opción W4A16 para mayor fidelidad.
- Servicio de inferencia multimodal (imagen + texto): al conservar el codificador visual y el proyector en BF16, el modelo puede procesar consultas que combinen imágenes y texto en aplicaciones de análisis documental o asistencia visual.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye métricas KL y top-1 frente a RTN y al checkpoint FP8, útil para investigadores que estudian el impacto de FP4 en MoE.
- Integración en pipelines con vLLM: las escalas globales unificadas por experto y los tensores `input_global_scale` están pensados para compatibilidad con FusedMoE, lo que facilita el despliegue en producción.
- Investigación en decodificación especulativa: la capa MTP nativa permite experimentar con generación multi-token y comparar la degradación introducida por la cuantización en esa capa (96,30 % de reducción de Hessian-MSE).
- Prototipado de asistentes conversacionales de dominio general: el modelo puede usarse como backend de chat con contexto multimodal, siempre que se valide la calidad tras la cuantización en el dominio concreto.
- Generación asistida por imagen en entornos de investigación: útil para tareas de captioning o razonamiento visual donde se prioriza el tamaño reducido del checkpoint sobre la precisión máxima.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al checkpoint FP8 original (decuantizado a BF16, control de auto-KL 0,000000) sobre tres textos de evaluación compartidos (WikiText-2, Chat y Held-out, posiciones 256..510), medidas en una NVIDIA H200 (141 GB) con PyTorch y transformers.

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 346,44 GB | 0,050570 | 94,22 % | 0,022749 | 94,79 % | 0,031596 | 93,62 % | 0,034972 | 40/40 |
| Xylolabs NVFP4 (W4A4) | 346,44 GB | 0,098348 | 91,97 % | 0,038394 | 93,67 % | 0,058078 | 91,32 % | 0,064940 | 40/40 |
| RTN NVFP4 mismo tamano (W4A16) | 346,44 GB | 0,058840 | 93,81 % | 0,030728 | 93,99 % | 0,037964 | 93,26 % | 0,042511 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 346,44 GB | 0,107260 | 91,63 % | 0,045659 | 92,23 % | 0,060534 | 91,14 % | 0,071151 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 346,44 GB, por lo que no cabe en una sola GPU de consumo. El autor indica que el payload excede la memoria de una GPU individual y que las métricas se midieron haciendo streaming de los shards desde RAM del host en una H200 (141 GB).
- GPU recomendadas: NVIDIA H200 (usada en la evaluación); se requiere un despliegue multi-GPU o con offload a RAM para cargar los 346,44 GB.
- Cabe en GPU de consumo: no, ni siquiera en RTX 4090 (24 GB) ni en configuraciones de varias GPU de consumo sin offload.
- Opciones de despliegue: transformers con `trust_remote_code=True` (método usado por el autor); compatible con compressed-tensors y pensado para vLLM FusedMoE, aunque el autor no incluye una ejecución `vllm serve` multi-GPU. Existe una versión GGUF en otro repositorio (Xylolabs/Ling-3.2-flash-GGUF) para llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-NVFP4 (este) | ~572,6 mil millones | no disponible | NVFP4 W4A16/W4A4 | MIT | Hugging Face |
| inclusionAI/Ling-3.2-flash (base) | ~572,6 mil millones | no disponible | FP8 | MIT (segun repo derivado) | Hugging Face |
| RTN NVFP4 mismo tamano | ~572,6 mil millones | no disponible | NVFP4 RTN | no disponible | Referencia en benchmarks del autor |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización FP4 introduce pérdida de fidelidad respecto al checkpoint FP8: KL media de 0,034972 en W4A16 y 0,064940 en W4A4, con top-1 de 93,62–94,79 % y 91,32–93,67 % respectivamente.
- El modo W4A4 degrada más la precisión que W4A16; para producción sensible a la calidad se recomienda W4A16.
- El tamaño de 346,44 GB impide el despliegue en una sola GPU estándar; requiere multi-GPU u offload, lo que afecta a la latencia.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del modelo base en la información disponible.
- La licencia es MIT, lo que permite uso comercial, pero se recomienda revisar el fichero LICENSE y NOTICE del repositorio y la licencia del modelo base inclusionAI/Ling-3.2-flash.
- El autor no incluye una ejecución validada con `vllm serve` multi-GPU; la compatibilidad con vLLM se basa en el formato de escalas, no en una prueba publicada.
- Los benchmarks publicados son métricas de fidelidad (KL, top-1) frente al modelo original, no evaluaciones de capacidad en tareas downstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revisión upstream: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Versión GGUF: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- CSV de precisión por tamaño: accuracy-by-size.csv (en el repositorio del modelo)
- Manifiesto de checksums: MANIFEST (en el repositorio del modelo)
