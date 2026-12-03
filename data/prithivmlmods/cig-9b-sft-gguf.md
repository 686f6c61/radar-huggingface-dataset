# prithivMLmods/CIG-9B-SFT-GGUF

## Resumen

CIG-9B-SFT-GGUF es la distribucion cuantizada en formato GGUF de CIG-9B-SFT, un modelo de generacion de imagen basada en codigo desarrollado por el equipo CodeImageGen (publicado en Hugging Face por prithivMLmods). El modelo parte de Qwen/Qwen3.5-9B y se afina mediante supervised fine-tuning (SFT) sobre el dataset CIG-SFT-35k, sin recompensas de reinforcement learning. Su particularidad es que no sintetiza pixeles directamente: traduce un prompt de texto a un programa JavaScript que despues se ejecuta en Chrome headless para renderizar la imagen final.

Con 9.197.094.384 parametros (aproximadamente 9B), el modelo esta pensado para entornos con aceleracion NVIDIA moderna: la version NVFP4 aprovecha los Tensor Cores FP4 de la arquitectura Blackwell. Incluye una cabeza opcional de Multi-Token Prediction (MTP) que habilita decodificacion especulativa integrada en los propios pesos, sin necesidad de un modelo draft separado.

La relevancia actual del modelo reside en su enfoque poco comun (text-to-image via generacion de codigo ejecutable) y en el empaquetado para inferencia local acelerada: cuantizaciones GGUF desde Q3_K_M hasta BF16, soporte de llama.cpp y llama-cli, y pesos publicados bajo licencia Apache 2.0. El autor reporta en GenEval2 una puntuacion GM de 26,4 y AM de 57,5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B), con cabeza opcional de Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 9.197.094.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de la prueba publicada; el maximo nativo no se especifica) |
| Tipos de cuantizacion | NVFP4, BF16, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye tambien en safetensors FP16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 9B parametros construido sobre Qwen/Qwen3.5-9B. Se entrena mediante SFT sobre el dataset CIG-SFT-35k, complementado con HuggingFaceH4/ultrachat_200k, y sin etapa de reinforcement learning con recompensas. La tarea aprendida es la traduccion de prompt a programa JavaScript: el texto generado se ejecuta despues en Chrome headless mediante el pipeline de renderizado publicado en el repositorio codeimagegen/codeimagegen.

La innovacion tecnica destacable es el soporte de Multi-Token Prediction (MTP) como mecanismo de decodificacion especulativa embebido en los pesos: en lugar de requerir un modelo draft independiente, la arquitectura incorpora cabezas adicionales que predicen varios tokens futuros en un unico forward pass. La distribucion GGUF incluye ademas una variante NVFP4 orientada a hardware NVIDIA Blackwell (SM120, GB202, B200, B300, RTX Pro 6000 y serie RTX 50), con cuantizacion pack-quantized generada con llm-compressor e imatrix.

## Capacidades

- Generacion de imagen basada en codigo: convierte prompts de texto en programas JavaScript que, ejecutados en Chrome headless, producen la imagen final.
- Generacion de codigo en JavaScript orientada a renderizado grafico.
- Razonamiento multi-paso con modo thinking habilitable (`--reasoning on`).
- Decodificacion especulativa mediante MTP (`--spec-type draft-mtp`), con aceleracion de inferencia local.
- Generacion de texto conversacional (herencia del afinado sobre ultrachat_200k y de la base Qwen3.5).
- Capacidades multimodales declaradas en las etiquetas del repositorio (la model card no detalla el alcance exacto).
- Soporte en llama.cpp / llama-cli con offloading completo a GPU, Flash Attention y KV cache configurable.
- Idioma: ingles unicamente.

## Casos de uso

- Generacion de ilustraciones tecnicas reproducibles: el modelo emite JavaScript que puede versionarse, auditarse y reejecutarse, lo que permite regenerar exactamente la misma imagen a partir del codigo en lugar de depender de una semilla opaca.
- Prototipado rapido de graficos para documentacion: diagramas, esquemas y visualizaciones simples generados como codigo ejecutable e integrados en pipelines de documentacion estatica.
- Educacion y demostraciones de programacion grafica: el par prompt-codigo resultante sirve como material didactico para ensenar Canvas o SVG en JavaScript.
- Generacion de assets en lote sobre infraestructura propia: al ejecutarse en local con llama.cpp y un navegador headless, el coste marginal por imagen es bajo y no depende de APIs externas.
- Investigacion en generacion de imagen alternativa: linea de trabajo que sustituye la difusion por generacion de programas, util para estudiar controlabilidad y verificabilidad del resultado.
- Evaluacion de hardware Blackwell: la variante NVFP4 con MTP sirve como banco de pruebas de rendimiento FP4 y decodificacion especulativa en GPUs RTX Pro 6000, B200 o B300.
- Asistente de codigo para tareas de renderizado: dado su origen Qwen3.5 y el afinado en JavaScript, puede emplearse para generar snippets de dibujo y animacion en navegador.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GenEval2 | GM score | 26,4 |
| GenEval2 | AM score | 57,5 |

Prueba de inferencia publicada (NVFP4, RTX PRO 6000 Blackwell Server Edition, 96 GB VRAM, llama-cli, Flash Attention on, reasoning on, MTP con `draft_n_max=2`, contexto 16.384, KV cache f16, 5 ejecuciones):

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 197,71 tokens/s |
| Velocidad media de generacion | 230,61 tokens/s |
| Tiempo total de ejecucion | 74,4 s |
| VRAM pico | 7,59 GiB |
| Utilizacion pico de GPU | 90% |
| Capas offloaded | 99 (`-ngl 99`) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q3_K_M 4,8 GB; Q3_K_L 5,15 GB; Q4_K_S 5,49 GB; Q4_K_M 5,83 GB; Q5_K_S 6,47 GB; Q5_K_M 6,67 GB; Q6_K 7,56 GB; Q8_0 9,79 GB; NVFP4 8,46 GB; BF16 18,4 GB. A estas cifras hay que sumar la KV cache (en la prueba publicada, VRAM pico de 7,59 GiB con contexto de 16.384 y Q4/NVFP4).
- Cabe en GPU de consumo: si, las cuantizaciones Q3 a Q6 caben en tarjetas de 8-12 GB; Q8_0 y BF16 requieren 12-24 GB.
- NVFP4 requiere hardware Blackwell (RTX Pro 6000, serie RTX 50, B200, B300) para aprovechar la aceleracion FP4 nativa.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (referencia de la prueba), B200/B300 para servidor, RTX 4090/5090 para local con cuantizaciones Q4-Q8.
- Despliegue: llama.cpp / llama-cli con `-ngl 99`, Flash Attention y KV cache f16; el repositorio tambien declara compatibilidad con vLLM y text-generation-inference para el modelo base.
- Rendimiento medido: 230,61 tokens/s de generacion y 197,71 tokens/s de prompt processing en RTX PRO 6000 Blackwell con NVFP4 y MTP.
- Latencia en GPU de consumo: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-9B-SFT-GGUF | 9,2B | 16.384 (config. probada) | Text-to-image via codigo JS | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B (base) | ~9B | no disponible | LLM generalista | no disponible en la informacion | HF |
| Modelos de difusion text-to-image (p. ej. SDXL) | no disponible | no aplica | Sintesis directa de pixeles | varía | amplia |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; los prompts en otros idiomas pueden degradar la calidad del codigo generado.
- El resultado final depende de un pipeline externo (Chrome headless y el repositorio codeimagegen/codeimagegen); sin ese entorno el modelo solo produce codigo, no imagenes.
- Riesgo de alucinacion en el codigo JavaScript generado: puede producir APIs inexistentes o errores de ejecucion que requieren validacion y sandboxing antes de ejecutarse en produccion.
- El modelo se entrena solo con SFT, sin RLHF ni DPO, por lo que la alineacion y el control de estilo son mas limitados que en modelos con etapas de preferencia.
- Las puntuaciones GenEval2 (GM 26,4 / AM 57,5) son notablemente inferiores a las de los modelos de difusion especializados en fidelidad fotografica; el enfoque esta orientado a composiciones programables, no a realismo.
- El rendimiento NVFP4 y MTP esta ligado a hardware Blackwell; en GPUs anteriores se pierde la aceleracion FP4.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B y del pipeline de renderizado.
- El modelo ha sido renombrado por el equipo CodeImageGen a Pictor-9B-SFT; conviene referenciar el nombre nuevo para evitar confusiones.
- El tamano del repositorio (78,6 GB) implica descargas grandes si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/CIG-9B-SFT-GGUF
- Modelo base (nuevo nombre): https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Pipeline de renderizado: https://github.com/codeimagegen/codeimagegen
- Dataset de entrenamiento: https://huggingface.co/datasets/CodeImageGen/CIG-SFT-35k
- Dataset auxiliar: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Log de la prueba NVFP4: https://huggingface.co/buckets/prithivMLmods/cig-9b-sft-nvfp4-11-27-2026/tree/session_20261127_230502_IST
