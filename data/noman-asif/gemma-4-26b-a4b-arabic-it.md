# noman-asif/Gemma-4-26B-A4B-Arabic-It

## Resumen

Gemma-4-26B-A4B-Arabic-It es un ajuste fino del modelo google/gemma-4-26B-A4B-it desarrollado por Noman Asif, orientado a mejorar el rendimiento en arabe (incluyendo dialecto saudí) y en razonamiento especializado en dominios legal y medico, manteniendo las capacidades STEM y de generacion de codigo del modelo base. Se distribuye como un modelo de arquitectura Sparse Mixture-of-Experts (MoE) con 128 expertos enrutados mas un experto compartido, con 25.805.936.206 parametros totales segun los pesos en safetensors y aproximadamente 3.8B parametros activos por token.

El modelo parte de la familia Gemma 4 de Google y anade un proceso de ajuste en dos etapas: un SFT sobre 30.000 filas del dataset noman-asif/Arabic-Reasoning-Instruct-30k y un DPO posterior sobre 6.000 pares del dataset noman-asif/Arabic-Preference-DPO-6k. El resultado es un modelo bilingue arabe-ingles con modo de razonamiento (thinking) que mejora ligeramente sobre el base en pruebas arabes como ArabicMMLU, MadinahQA y AlGhafa, y que mantiene los resultados de referencia en pruebas STEM como GPQA-Diamond, AIME-2026 y LiveCodeBench-v6.

Es relevante para quienes necesitan un modelo abierto con licencia Apache 2.0, capacidad de servir en una sola GPU A100 80GB con vLLM y soporte de entrada image-text-to-text heredado del base, con un sesgo claro hacia el arabe y el dialecto saudí. El repositorio ocupa 51.6 GB y esta pensado para despliegue en produccion multi-usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (128 expertos enrutados + 1 experto compartido), transformer |
| Parametros totales | 25.805.936.206 (segun safetensors; la model card indica 25.2B) |
| Parametros activos | 3.8B por token (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | arabe (incluye dialecto saudí) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Sparse Mixture-of-Experts que combina 128 expertos enrutados con un experto compartido, activando aproximadamente 3.8B parametros por token sobre un total de 25.2B. Hereda del base google/gemma-4-26B-A4B-it la capacidad multimodal image-text-to-text, aunque el ajuste se centra en generacion de texto y razonamiento. El pipeline de entrenamiento se estructura en dos etapas: primero un SFT sobre 30.000 filas del dataset Arabic-Reasoning-Instruct-30k, y despues un DPO sobre 6.000 pares de preferencia del dataset Arabic-Preference-DPO-6k. La model card menciona el uso de QLoRA en las etiquetas, aunque no se detalla la configuracion exacta de cuantizacion durante el entrenamiento ni el numero total de tokens vistos.

Entre las innovaciones tecnicas destacadas esta el modo thinking (razonamiento con etiquetas think) evaluado en los benchmarks oficiales de Gemma 4, y la integracion con vLLM para servir en produccion con tensor_parallel_size=1 sobre una unica GPU A100 80GB. La model card reporta mediciones de TTFT, throughput por usuario y throughput total del sistema para 1, 10, 30, 40 y 50 usuarios concurrentes.

## Capacidades

- Generacion de texto bilingue arabe-ingles con enfasis en dialecto saudí y arabe estandar moderno (MSA).
- Razonamiento con modo thinking (chain-of-thought) activable, evaluado en MMLU-Pro, GPQA-Diamond, AIME-2026 y LiveCodeBench-v6.
- Razonamiento especializado en dominios legal, medico y contable en arabe (MMMLU-Ar).
- Generacion de codigo con resultados de referencia en LiveCodeBench-v6 (pass@1 de 73.14 en modo thinking).
- Matematicas de competicion (AIME-2026 con avg@4 de 91.67 en modo thinking).
- Capacidad image-text-to-text heredada del modelo base (etiqueta image-text-to-text).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a arabe e ingles segun la model card.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue con vLLM.

## Casos de uso

- Atencion al cliente en arabe y dialecto saudí: el modelo puede gestionar conversaciones multi-turno en MSA y dialecto, con mejoras medidas en AlGhafa (77.41 en Arabic-It frente a 76.92 del base) y AraTrust (91.69 frente a 91.65), lo que lo hace adecuado para entornos de soporte regional.
- Asistencia legal y medica en arabe: el rendimiento en MMMLU-Ar (90.29 en Arabic-It frente a 90.04 del base) y el enfasis del ajuste en dominios legal y medico permiten usarlo como asistente de consulta documental y resumen de textos tecnicos en arabe.
- Generacion de codigo en produccion: con LiveCodeBench-v6 pass@1 de 73.14 en modo thinking, puede integrarse en pipelines de CI/CD para sugerencia de parches, generacion de tests y revision de codigo, siempre con supervision humana.
- Tutoria y evaluacion educativa en arabe: los resultados en ArabicMMLU (76.81), MadinahQA (68.20) y EXAMS-AR (59.96) lo hacen util para generar preguntas, explicaciones gramaticales y material de estudio en arabe.
- Razonamiento STEM y matematicas de competicion: con GPQA-Diamond de 83.33 y AIME-2026 de 91.67 en modo thinking, sirve para resolver problemas cientificos y matematicos complejos con traza de razonamiento.
- Despliegue multi-usuario en una sola GPU: las mediciones con vLLM en A100 80GB muestran 131.0 tok/s con 1 usuario y 2,372.3 tok/s totales con 40 usuarios, lo que permite servir una API interna de asistencia en arabe con un solo nodo.
- Procesamiento de documentos con imagen y texto: al heredar la capacidad image-text-to-text del base, puede emplearse para extraer y razonar sobre contenido de facturas, formularios o capturas en arabe.

## Benchmarks y rendimiento

Resultados de benchmarks reportados en la model card (modo thinking donde se indica):

| Benchmark | Metrica | Modo | Gemma-4-26B-A4B-it | Gemma-4-26B-A4B-Arabic-It | Gemma-4-26B-A4B-Arabic-Max-It |
|---|---|---|---|---|---|
| ArabicMMLU (40 materias) | acc_norm | 0-shot | 76.51 | 76.81 | 77.05 |
| MadinahQA (lengua y gramatica) | acc_norm | 0-shot | 65.98 | 68.20 | 81.95 |
| AlGhafa (MSA, dialectos y QA) | acc_norm | 0-shot | 76.92 | 77.41 | 77.12 |
| ACVA (cultura arabe y saudí) | acc_norm | 5-shot | 81.82 | 81.81 | 82.04 |
| EXAMS-AR | acc_norm | 0-shot | 59.96 | 59.96 | 59.78 |
| AraTrust (seguridad y etica) | acc_norm | 0-shot | 91.65 | 91.69 | 89.90 |
| MMMLU-Ar (derecho, medicina, contabilidad) | accuracy | 0-shot (thinking) | 90.04 | 90.29 | 90.42 |
| MMLU-Pro | exact_match | 5-shot (thinking) | 79.44 | 78.96 | 78.02 |
| GPQA-Diamond | accuracy | 0-shot (thinking) | 79.29 | 83.33 | 83.33 |
| AIME-2026 | avg@4 | 0-shot (thinking) | 89.17 | 91.67 | 89.17 |
| LiveCodeBench-v6 | pass@1 | 0-shot (thinking) | 73.14 | 73.14 | 73.14 |

Rendimiento de servicio con vLLM en 1x NVIDIA A100 80GB PCIe (bfloat16, 512 tokens de prompt en arabe, 256 tokens generados, prefill sin cache):

| Usuarios concurrentes | Modelo | TTFT mediana | Velocidad por usuario | Throughput total | VRAM activa / 80 GB |
|---|---|---|---|---|---|
| 1 | 26B-A4B (3.8B activos MoE) | 48.4 ms | 131.0 tok/s | 131.0 tok/s | 49.9 GB (63.0%) |
| 10 | 26B-A4B (3.8B activos MoE) | 258.6 ms | 70.0 tok/s | 699.5 tok/s | 51.5 GB (65.0%) |
| 30 | 26B-A4B (3.8B activos MoE) | 688.6 ms | 53.3 tok/s | 1,600.1 tok/s | 55.1 GB (69.5%) |
| 40 | 26B-A4B (3.8B activos MoE) | 909.1 ms | 59.3 tok/s | 2,372.3 tok/s | 56.9 GB (71.8%) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 49.9 GB en A100 80GB con vLLM, segun las mediciones de la model card.
- GPU recomendadas: NVIDIA A100 80GB PCIe (medida oficialmente); H100 80GB como alternativa de mayor ancho de banda; no se han publicado mediciones en otras GPU.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el tamano del repo (51.6 GB) y la VRAM medida en bfloat16 sugieren que no cabe en GPU consumer de 24 GB sin cuantizacion, y no se han publicado pesos cuantizados.
- Opciones de despliegue: vLLM (soportado y medido), transformers (libreria declarada); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: TTFT mediana de 48.4 ms con 1 usuario y 1,078.1 ms con 50 usuarios; throughput total de 131.0 tok/s con 1 usuario y hasta 2,372.3 tok/s con 40 usuarios en A100 80GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros totales / activos | Contexto | ArabicMMLU | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Arabic-It | Sparse MoE (128 expertos) | 25.2B / 3.8B | no disponible | 76.81 | 83.33 | Apache 2.0 | Hugging Face |
| Gemma-4-26B-A4B-it (base) | Sparse MoE (128 expertos) | 25.2B / 3.8B | no disponible | 76.51 | 79.29 | Apache 2.0 (segun base) | Hugging Face |
| Gemma-4-26B-A4B-Arabic-Max-It | Sparse MoE (128 expertos) | 25.2B / 3.8B | no disponible | 77.05 | 83.33 | Apache 2.0 | Hugging Face |
| Gemma-4-E4B-Arabic-It | Dense | 4.5B / 4.0B | no disponible | 67.51 | 57.07 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El ajuste se limita a arabe e ingles; no se declaran otros idiomas y el rendimiento fuera de esos dos idiomas no esta documentado.
- Los benchmarks arabes muestran mejoras moderadas sobre el base en varias pruebas (por ejemplo, ArabicMMLU 76.81 frente a 76.51), por lo que el salto de calidad respecto al base es pequeno en algunas tareas.
- En MMLU-Pro el modelo ajustado obtiene 78.96 frente a 79.44 del base, lo que indica una ligera regresion en razonamiento general en ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de tasa de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan analisis de sesgo en la model card; el enfasis en dialecto saudí y cultura arabe puede introducir sesgo regional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base google/gemma-4-26B-A4B-it, que pueden incluir condiciones adicionales de uso aceptable.
- La longitud de contexto no esta publicada en la informacion disponible, lo que impide planificar cargas con documentos largos.
- No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ) en la informacion disponible, lo que limita el despliegue en hardware de menor VRAM.
- Las mediciones de vLLM se limitan a una A100 80GB PCIe; el rendimiento en otras GPU no esta verificado.
- El modelo tiene 0 likes y 919 descargas en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-It
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SFT: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Repositorio de codigo y pipeline (referenciado en la model card): https://github.com/nnoman-asif/Gemma-4-Arabic
- Variante Gemma-4-E4B-Arabic-It: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-It
- Variante Gemma-4-E4B-Arabic-Max-It: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-Max-It
- Variante Gemma-4-26B-A4B-Arabic-Max-It: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-Max-It
