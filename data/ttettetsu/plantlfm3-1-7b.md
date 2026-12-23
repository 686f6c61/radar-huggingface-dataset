# ttettetsu/PlantLFM3-1.7B

## Resumen

PlantLFM3-1.7B es un modelo de lenguaje de 1,73 mil millones de parametros especializado en cultivo de plantas, horticultura y botanica, desarrollado por el usuario ttettetsu como un ajuste fino experimental de LiquidAI/LFM3-1.7B. Se presenta como un modelo solo de texto, orientado a conversacion, disponible en ingles y japones, con pesos en BF16 safetensors y licencia LFM Open License v1.0.

El modelo parte de la arquitectura tri-hibrida densa de 24 capas de LFM3-1.7B (13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global) y aplica una adaptacion LoRA en dos etapas: preentrenamiento continuado (CPT) sobre documentos curados de PMC OA, USDA NRCS/NAL/PLANTS, MAFF y Wikidata, seguido de ajuste fino supervisado (SFT) con ejemplos bilingues. La ventana de contexto de 256K es una especificacion del modelo base y no se ha validado a longitud completa en este modelo ajustado.

Su relevancia radica en ser un caso practico de adaptacion de dominio de bajo coste: el entrenamiento completo se realizo en local sobre un Apple M6 de 32 GiB de memoria unificada, con una reduccion notable de perplejidad en textos de dominio botanico (hasta un 47,4 % en japones con llama.cpp Q8_0) y mejoras en preguntas de perfil USDA para plantas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido denso de 24 capas (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K (especificacion del modelo base; no validada a longitud completa en este ajuste) |
| Tipos de cuantizacion | BF16 safetensors; GGUF disponible en repositorio separado (llama.cpp/Vulkan/CUDA/Metal); MLX disponible en repositorio separado |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (BF16, ~3,2 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura tri-hibrida de LFM3-1.7B: 24 capas densas que combinan convoluciones cortas con compuerta (13 capas), atencion de ventana deslizante (5 capas) y atencion global (6 capas). Esta combinacion busca reducir el coste computacional de la atencion completa manteniendo el modelado de dependencias de largo alcance. Los archivos de codigo (configuration_lfm3.py, modeling_lfm3.py, lfm3_conv.py, chat_template.jinja, generation_config.json, tokenizer.json, tokenizer_config.json) se mantienen byte a byte identicos al modelo base, verificado por SHA-256.

El ajuste se realizo en dos etapas con LoRA (r=16, alpha=32, dropout=0,05) sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, w1, w3, w2, in_proj y out_proj, con los adaptadores fusionados en los pesos BF16. La etapa 1 (CPT) uso 688 documentos y 2.778.149 tokens de fuentes curadas (PMC OA, USDA NRCS/NAL/PLANTS, MAFF y Wikidata bilingue), con 160 pasos de optimizacion, seq_len=2048, LR coseno de 5e-5 y warmup del 6 %. La etapa 2 (SFT) uso 721 ejemplos (487 en ingles, 234 en japones) con enmascaramiento de perdida solo en la respuesta, 2 epocas y 180 pasos, LR 1e-4, seleccionando el paso 90 (val_loss de 1,6917 a 0,6292). Todo el proceso se ejecuto sin conexion en un Apple M6 (PyTorch 2.11.0 MPS, micro_batch=1, gradient_checkpointing=True).

## Capacidades

- Generacion de texto conversacional en ingles y japones, con especializacion en cultivo de plantas, horticultura y botanica.
- Respuestas sobre taxonomia vegetal, perfiles de plantas USDA y datos de Wikidata en pares de idiomas.
- Razonamiento de dominio limitado: el modelo esta ajustado para preguntas y respuestas botanicas, no para razonamiento general ni matematicas avanzadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Modelo solo de texto: sin vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas a ingles y japones.

## Casos de uso

- Asistente de jardineria domestica: el modelo puede responder consultas sobre cuidados de plantas, riego y sustratos en ingles o japones, aprovechando el ajuste SFT sobre fuentes horticultura.
- Consulta de perfiles USDA: para preguntas sobre requisitos de plantas concretas, el modelo muestra una precision del 71,4 % en el conjunto de evaluacion de plantas no vistas (10/14), util como primera linea de respuesta en herramientas de jardineria.
- Clasificacion y descripcion taxonomica bilingue: puede generar descripciones de especies a partir de nombres en japones, ingles o latin, aunque la precision en el conjunto wikidata_* fue baja (1/57), por lo que requiere revision humana.
- Base para un chatbot de vivero o centro de jardineria: el modelo cabe en un portatil con 1,89 GiB de memoria en Q8_0 con llama.cpp, lo que permite desplegarlo en local para atencion al cliente de bajo coste.
- Generacion de fichas de cultivo: puede redactar resumenes de requisitos de cultivo a partir de datos estructurados, como apoyo en la creacion de contenido editorial.
- Prototipado de asistentes agricolas en japones: el ajuste reduce la perplejidad en japones de 46,7 a 24,6 (llama.cpp Q8_0), lo que lo hace mas util que el base para conversaciones en ese idioma.
- Evaluacion de tecnicas de adaptacion de dominio: como caso reproducible de LoRA en dos etapas sobre un modelo hibrido, sirve de referencia para experimentos de ajuste en dominios verticales.

## Benchmarks y rendimiento

Los benchmarks se obtuvieron con llama.cpp 1.2.0 (b13368) y MLX 0.33.0 / mlx-vlm 0.8.6, comparando el modelo base con el ajustado. La reproducibilidad exacta no es posible para terceros porque los textos de evaluacion no se redistribuyen.

| Motor / Formato | Modelo | PPL EN | PPL JA | PP512 (tok/s) | TG128 (tok/s) | Memoria pico |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp b13368 (Q8_0, -fa 1) | LiquidAI/LFM3-1.7B | 13,1859 ± 0,521 | 46,7390 ± 3,200 | 3992,61 ± 2,83 | 80,11 ± 0,02 | no disponible |
| llama.cpp b13368 (Q8_0, -fa 1) | PlantLFM3-1.7B | 11,2966 ± 0,418 (-14,3 %) | 24,5943 ± 1,457 (-47,4 %) | 4006,17 ± 2,89 | 80,04 ± 0,04 | 1,89 GiB (RSS, c=1024) |
| MLX 0.33.0 (BF16) | LiquidAI/LFM3-1.7B | 16,8321 | 63,3842 | 4786,02 ± 7,24 | 42,99 ± 0,03 | 3,62 GiB |
| MLX 0.33.0 (BF16) | PlantLFM3-1.7B | 13,0142 (-22,7 %) | 27,5575 (-56,5 %) | 4779,65 ± 12,15 | 42,95 ± 0,04 | 3,62 GiB |

Evaluacion QA en hold-out (eval_qa_test.jsonl, 71 elementos, PyTorch MPS):

| Metrica | Base | Stage 1 CPT | Stage 2 CPT+SFT (final) |
|---|---:|---:|---:|
| Precision QA global | 5/71 (7,0 %) | 10/71 (14,1 %) | 11/71 (15,5 %) |
| usda_profile (EN, plantas no vistas) | 2/14 (14,3 %) | 9/14 (64,3 %) | 10/14 (71,4 %) |
| wikidata_* (ja↔en/latin no vistas) | 3/57 (5,3 %) | 1/57 (1,8 %) | 1/57 (1,8 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,89 GiB en Q8_0 con llama.cpp (RSS, c=1024); ~3,62 GiB en BF16 con MLX.
- GPU recomendadas: no se especifican GPU de datacenter; el autor valido en Apple M6 (memoria unificada), AMD Radeon RX 7800 XT con Vulkan 1.4.359 y NVIDIA Tesla T4 con CUDA.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GiB de VRAM en BF16 o 2 GiB en cuantizacion Q8_0; el RX 7800 XT es un ejemplo validado.
- Opciones de despliegue: transformers (con codigo personalizado), llama.cpp (GGUF, Vulkan/CUDA/Metal), MLX en Apple Silicon. No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: PP512 de ~4006 tok/s y TG128 de ~80 tok/s en llama.cpp Q8_0 sobre Apple M6; en MLX BF16, PP512 de ~4780 tok/s y TG128 de ~43 tok/s.
- Nota: ROCm/HIP no esta verificado en AMD; solo Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL JA (Q8_0) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PlantLFM3-1.7B | 1,73B | 256K (base) | 24,59 | LFM Open License v1.0 | Hugging Face (safetensors, GGUF, MLX) |
| LiquidAI/LFM3-1.7B | 1,73B | 256K | 46,74 | LFM Open License v1.0 | Hugging Face |
| Otros modelos de dominio botanico de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra la ganancia del ajuste: la perplejidad en japones cae un 47,4 % en llama.cpp Q8_0 y un 56,5 % en MLX BF16, mientras que en ingles la mejora es del 14,3 % y 22,7 % respectivamente. No se dispone de datos de modelos alternativos especializados en botanica de tamano comparable.

## Limitaciones y advertencias

- Proyecto experimental e independiente: no esta afiliado, respaldado ni patrocinado por Liquid AI ni por el Ministerio de Agricultura, Silvicultura y Pesca de Japon (MAFF).
- La ventana de 256K es una especificacion del modelo base y no se ha validado a longitud completa en PlantLFM3-1.7B.
- Precision QA global baja (15,5 % en 71 elementos); el rendimiento en consultas wikidata_* es especialmente debil (1,8 %), por lo que no es fiable para tareas taxonomicas multilingues sin revision.
- Riesgo de alucinacion en datos botanicos concretos, especialmente en nombres cientificos y atributos de especies.
- Sesgos conocidos: no documentados por el autor; el modelo hereda los sesgos del base y de las fuentes de entrenamiento (USDA, MAFF, Wikidata).
- Restricciones de licencia: LFM Open License v1.0; el autor modifico los pesos segun la seccion 4(b), por lo que se deben revisar las condiciones de uso comercial y redistribucion en LICENSE y NOTICE.
- Los datos de entrenamiento y evaluacion no se redistribuyen, por lo que los resultados numericos no son reproducibles por terceros sin un corpus propio.
- Compatibilidad: con transformers 5.27.1 y modeling_lfm3.py puede haber problemas de ejecucion (la model card muestra una advertencia al respecto).
- Solo texto; no apto para tareas de vision, audio o razonamiento general.
- AMD validado solo en Vulkan; ROCm/HIP sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/ttettetsu/PlantLFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GGUF: https://huggingface.co/ttettetsu/PlantLFM3-1.7B-GGUF
- Repositorio MLX: https://huggingface.co/ttettetsu/PlantLFM3-1.7B-MLX
- Licencia: https://huggingface.co/ttettetsu/PlantLFM3-1.7B/blob/main/LICENSE
- Atribuciones de datos: https://huggingface.co/ttettetsu/PlantLFM3-1.7B/blob/main/DATA_ATTRIBUTIONS.md
