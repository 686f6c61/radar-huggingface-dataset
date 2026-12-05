# qda-lab/QDA-GLM-5.3-Flash-W4A4

## Resumen

QDA-GLM-5.3-Flash-W4A4 es una cuantizacion NVFP4 (4 bits en pesos y 4 bits en activaciones) del modelo multimodal zai-org/GLM-5.3-Flash, desarrollada por qda-lab mediante un proceso de diseno de cuantizacion en bucle cerrado asistido por agentes, descrito en el paper QDA (arXiv:2611.23388). El objetivo es reducir el peso del checkpoint de 328,3 GB (FP8 original) a 197,2 GB manteniendo el 98,3 % de la precision media en cuatro benchmarks, lo que permite servir un modelo de 168.893 millones de parametros en 4 GPU NVIDIA Blackwell (GB300) con tensor parallel 4.

El modelo base es un transformer de tipo MoE con atencion MLA lineal y dispersa, torre de vision y una capa MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion afecta a los expertos enrutados de las capas MoE 3-44 y a los MLP densos de las capas 0-2; el resto (atencion, expertos compartidos, routers, embeddings, lm_head y torre de vision) permanece en BF16, y los expertos de la capa MTP se mantienen en FP8.

Su relevancia radica en que demuestra que una cuantizacion W4A4 agresiva, empaquetada en formato compressed-tensors y ejecutable con vLLM 0.31.0 sobre CUDA 13.0, supera a las alternativas NVFP4 de NVIDIA y RedHatAI tanto en tamano como en precision media (76,4 frente a 75,3 y 74,8), acercandose al checkpoint FP8 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA lineal y dispersa, torre de vision y capa MTP |
| Parametros totales | 168.893.635.422 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos E2M1 con escala E4M3 por cada 16 entradas y escala tensorial FP32; activaciones cuantizadas en tiempo de ejecucion); expertos MTP en FP8; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer de mezcla de expertos (MoE) con atencion MLA lineal y dispersa, torre de vision para entrada image-text-to-text y una capa MTP que habilita decodificacion especulativa con hasta 5 tokens por paso. La cuantizacion QDA no modifica la arquitectura: los expertos enrutados de las capas MoE 3-44 y los MLP densos de las capas 0-2 se almacenan en NVFP4, mientras que atencion, expertos compartidos, routers, embeddings, lm_head y torre de vision se conservan en BF16, y los expertos de la capa MTP en FP8 con escalas de bloque y escalas de activacion dinamicas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base. La innovacion principal de esta ficha es la receta de cuantizacion, generada mediante un proceso de agentes en bucle cerrado (QDA) que optimiza las escalas y la asignacion de precision; el autor indica explicitamente que la receta de cuantizacion no se ha publicado.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con decodificacion especulativa MTP (5 tokens especulativos).
- Razonamiento matematico de competicion (AIME 2026, HMMT Feb 2026, HMMT Nov 2025).
- Generacion de codigo evaluada en LiveCodeBench v6.
- Conocimiento cientifico y de nivel doctoral (GPQA-Diamond, SuperGPQA).
- Entrada multimodal image-text-to-text gracias a la torre de vision conservada en BF16.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido: el modelo mantiene 83,88 en GPQA-Diamond en W4A4, por lo que puede emplearse en revision de hipotesis y preguntas de nivel doctoral con una perdida de solo 2,19 puntos frente al FP8.
- Resolucion de problemas matematicos de competicion: con 83,27 en el agregado de AIME 2026 y HMMT, es adecuado para tutoria avanzada y generacion de soluciones paso a paso en modo thinking.
- Generacion de codigo en produccion: 70,37 en LiveCodeBench v6 permite integrarlo en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests, sirviendose con vLLM y tensor parallel 4.
- Analisis de documentos con imagenes: la pipeline image-text-to-text y la torre de vision en BF16 habilitan la extraccion de informacion de capturas, diagramas y documentos escaneados.
- Despliegue en clústeres Blackwell: al ocupar 197,2 GB frente a 328,3 GB del FP8, reduce el numero de GPU necesarias o libera VRAM para mayor batch y mayor throughput.
- Evaluacion comparativa de cuantizaciones: sirve como referencia reproducible para medir el impacto de NVFP4 frente a FP8 en tareas de razonamiento y codigo con los mismos problemas, draws y semillas.

## Benchmarks y rendimiento

Resultados en modo thinking, pass@1 promediado sobre los draws indicados; servido con vLLM 0.31.0 en 4x GB300 (tensor parallel 4).

| Benchmark | FP8 original (328,3 GB) | QDA W4A4 (197,2 GB) | NVIDIA NVFP4 (204,4 GB) | RedHatAI NVFP4 (197,8 GB) |
|---|---|---|---|---|
| GPQA-Diamond (198 problemas x 12 draws) | 86,07 | 83,88 | 83,33 | 84,01 |
| Math: AIME 2026, HMMT Feb 2026 y HMMT Nov 2025 (93 problemas x 16 draws) | 84,81 | 83,27 | 80,91 | 78,83 |
| LiveCodeBench v6 (454 problemas x 4 draws) | 71,31 | 70,37 | 69,33 | 69,16 |
| SuperGPQA (9.000 problemas x 1 draw) | 68,66 | 67,91 | 67,77 | 67,38 |
| Media | 77,7 | 76,4 | 75,3 | 74,8 |
| Proporcion respecto a FP8 | 100 % | 98,3 % | 96,9 % | 96,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 197,2 GB; se recomienda al menos 4 GPU con 80 GB o mas para tensor parallel 4 con margen para KV cache.
- GPU recomendadas: NVIDIA Blackwell (GB300 en la evaluacion del autor); requiere toolkit CUDA 13.0 para compilar los kernels DeepGEMM al arrancar (expertos FP8 de la capa MTP e indice disperso).
- GPU de consumo: no cabe en GPU consumer; el modelo no esta pensado para RTX 4090 ni similares.
- Opciones de despliegue: vLLM 0.31.0 con `--tensor-parallel-size 4`, `--reasoning-parser glm47` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 5}'`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta la configuracion de servicio y el uso de decodificacion especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QDA-GLM-5.3-Flash-W4A4 | 168,9 B | 197,2 GB | 76,4 (98,3 % de FP8) | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (FP8) | 168,9 B | 328,3 GB | 77,7 (100 %) | MIT | Hugging Face |
| NVIDIA NVFP4 de GLM-5.3-Flash | no disponible | 204,4 GB | 75,3 (96,9 %) | no disponible | no disponible |
| RedHatAI NVFP4 de GLM-5.3-Flash | no disponible | 197,8 GB | 74,8 (96,3 %) | no disponible | no disponible |

## Limitaciones y advertencias

- La receta de cuantizacion no se ha publicado, lo que dificulta reproducir el checkpoint o adaptarlo a otras variantes.
- La evaluacion se limita a cuatro benchmarks y a un unico entorno de servicio (vLLM 0.31.0, 4x GB300, CUDA 13.0); no hay datos de latencia, throughput ni comportamiento en otras configuraciones.
- Requiere hardware Blackwell y CUDA 13.0; no es desplegable en GPU consumer ni en generaciones anteriores sin soporte NVFP4.
- Perdida de precision documentada: 2,19 puntos en GPQA-Diamond y 1,54 en Math frente al FP8, con media un 1,7 % inferior.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base en la informacion proporcionada.
- El aviso de la model card indica que el contenido citado son datos de referencia del autor, no instrucciones a seguir.
- Licencia MIT, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/qda-lab/QDA-GLM-5.3-Flash-W4A4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper QDA: https://arxiv.org/abs/2611.23388
