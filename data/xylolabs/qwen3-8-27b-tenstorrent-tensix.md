# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Qwen3.8-27B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, que aplica su propia técnica de cuantización de bloques en coma flotante (block floating point, BFP) mediante el pipeline tensix-bfp-gptq, con el objetivo de reducir el peso del modelo y hacerlo viable en hardware Tensix con un coste de degradación medido y acotado.

El modelo base es un transformer multimodal de 27.000 millones de parámetros con capacidad image-text-to-text, sucesor de las series Qwen3.5 y Qwen3.6. Esta variante no introduce cambios en la arquitectura ni en los datos de entrenamiento: solo reempaqueta los pesos en formatos bfloat4_b y bfloat8_b, almacenados como tiles propios de Tensix (tensix_pack.json, quant4.json), con el resto de capas en bf16.

Su relevancia es doble: por un lado, demuestra que un modelo de 27B puede desplegarse en NPUs de Tenstorrent con licencia Apache 2.0 y una pérdida de calidad cuantificada (KL medio de 0,02894 para BFP4 y 0,00074 para BFP8 frente a BF16); por otro, ofrece dos carpetas empaquetadas de 19,4 GB y 32,8 GB respectivamente, lo que simplifica el transporte y la carga en hardware de inferencia especializado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B); incluye capas de atención, DeltaNet y MLP |
| Parámetros totales | 27 000 millones (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (BFP4) y bfloat8_b (BFP8) para atención, DeltaNet y MLP; LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL usa textos en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); conversión a bf16 safetensors mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B original, que combina capas de atención con módulos DeltaNet, según se deduce de la descripción de las carpetas cuantizadas. No se trata de un modelo MoE: la model card no menciona parámetros activos ni expertos, y el tamaño del repositorio (47,9 GB) es coherente con un modelo denso de 27B en bf16 más las copias cuantizadas. La innovación técnica de esta ficha no está en el entrenamiento (que corresponde íntegramente a Qwen) sino en el proceso de cuantización: Xylolabs aplica block floating point con GPTQ sobre los tensores de atención, DeltaNet y MLP, manteniendo el LM head en bfloat8_b y el resto de parámetros en bf16.

El pipeline de conversión (tensix-bfp-gptq) permite desempaquetar los tiles a un checkpoint bf16 compatible con Transformers. La evaluación de la cuantización se realizó midiendo la divergencia KL frente a BF16: para BFP4 se cubrieron 16 240 posiciones de cuatro textos (Wikipedia en inglés y coreano, más respuestas del propio modelo a la petición "Write an encyclopedia article" en su plantilla de chat, puntuando solo los tokens de respuesta), con un límite de 1,5 veces la referencia Q4_K_M; para BFP8 se cubrieron 4094 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generación de texto y razonamiento conversacional, heredadas del modelo base Qwen3.8-27B.
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Generación de código y matemáticas, según las capacidades del modelo base.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base (no verificado en esta ficha).
- Capacidades multilingües: la evaluación de cuantización incluye inglés y coreano, lo que sugiere soporte para al menos esos idiomas.
- Ejecución optimizada en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Conversión a bf16 para su uso en Transformers, vLLM, SGLang y TokenSpeed tras desempaquetar.

## Casos de uso

- Inferencia en hardware Tenstorrent: el formato empaquetado permite cargar el modelo directamente en NPUs Wormhole o Blackhole con tensix-runner, evitando la conversión manual y aprovechando la aceleración específica de Tensix.
- Despliegue con restricciones de memoria: la carpeta BFP4 (19,4 GB) reduce a la mitad el espacio frente a bf16, lo que permite alojar el modelo en configuraciones de NPU con memoria limitada manteniendo una KL media de 0,02894.
- Evaluación comparativa de cuantización: investigadores pueden usar las dos carpetas (BFP4 y BFP8) para medir el impacto de la precisión en tareas concretas, con la referencia Q4_K_M ya calculada.
- Conversión a ecosistema Transformers: mediante tensix_bfp.packed, el modelo se desempaqueta a bf16 y se integra en pipelines estándar de Hugging Face para fine-tuning o evaluación con vLLM o SGLang.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede emplearse en tareas de extracción de información de capturas, formularios o gráficos, siempre que se ejecute sobre el hardware objetivo.
- Prototipado de asistentes conversacionales multilingües: la validación en inglés y coreano respalda su uso en entornos bilingües, aunque la cobertura de idiomas no está documentada explícitamente.
- Investigación en compresión de modelos: el repositorio sirve como caso de estudio reproducible de cuantización BFP con métricas KL publicadas y comparación frente a Q4_K_M.

## Benchmarks y rendimiento

| Formato | Tamaño empaquetado (GB) | KL medio vs BF16 | Posiciones evaluadas | Límite de referencia |
|---|---|---|---|---|
| BFP4 (bfp4-packed) | 19,414 | 0,02894 | 16 240 | 1,5× Q4_K_M (resultado: 1,39×) |
| BFP8 (bfp8-packed) | 32,770 | 0,00074 | 4094 | 1,5× Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo está diseñado para NPUs Tenstorrent; el tamaño empaquetado es de 19,4 GB (BFP4) y 32,8 GB (BFP8).
- GPU recomendadas: no disponible; el hardware objetivo son NPUs Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no confirmada para los formatos empaquetados; tras desempaquetar a bf16, un modelo de 27B requeriría aproximadamente 54 GB en bf16, fuera del alcance de GPUs de consumo convencionales.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior) para los formatos empaquetados; Transformers, vLLM, SGLang y TokenSpeed tras desempaquetar a bf16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tenstorrent-Tensix (BFP4/BFP8) | 27B | no disponible | BFP4, BFP8, bf16 | Apache 2.0 | NPU Tenstorrent |
| Qwen3.8-27B (base) | 27B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Versiones GGUF Q4_K_M del modelo base | 27B | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU |

No se dispone de datos de rendimiento de tareas para comparar directamente con alternativas; la única métrica publicada es la divergencia KL frente a BF16 y Q4_K_M.

## Limitaciones y advertencias

- El modelo está empaquetado para Tensix; no es cargable directamente en Transformers sin desempaquetar a bf16.
- La cuantización BFP4 introduce una divergencia KL de 0,02894, 1,39 veces la de Q4_K_M; puede degradar tareas sensibles a la precisión.
- La evaluación de cuantización se limita a inglés y coreano; no hay garantías sobre otros idiomas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE por los cambios introducidos por Xylolabs.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargarán los tiles empaquetados.
- Las carpetas desempaquetadas (bfp4/, bfp8/) fueron eliminadas el 2026-12-12; solo quedan las empaquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
