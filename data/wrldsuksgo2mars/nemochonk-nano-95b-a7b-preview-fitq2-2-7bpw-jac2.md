# wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-jac2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-jac2 es una cuantización en formato FITQ 2.0 a 2,70 bits por peso (bpw) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario wrldsuksgo2mars en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidad de visión (pipeline image-text-to-text), reducido de aproximadamente 9.845 millones de parámetros en pesos completos a un paquete de 35,89 GB distribuidos en 11 shards safetensors.

La ficha técnica del autor indica que la cuantización emplea una sensibilidad basada en el jacobiano del router (router Jacobian VJP, opción 2a, r=2) con un panel de calibración orientado a cargas agenticas, un cabezal lm_head en fq4p5, limpieza de neuronas muertas (`--clean-dead zero`) y un drafter MTP y encoder de visión empaquetados. El objetivo es reducir la huella de pesos de texto a 30,998 GiB con una degradación controlada frente al modelo original, lo que permite ejecutar un MoE de gran tamaño en GPUs de gama alta con TP=1 o TP=2.

Es relevante para desarrolladores porque demuestra un enfoque de cuantización de precisión mixta con métricas de fidelidad publicadas (KL agrupada de 0,235193 y fidelidad del 79,04 %) que permite evaluar el compromiso entre tamaño y calidad antes de desplegar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atención, atención lineal, FFN y expertos compartidos; 28 capas MoE de tronco con 512 expertos cada una) |
| Parametros totales | 9.845.875.901 (metadatos del Hub) |
| Parametros activos | 7B según el sufijo A7B del nombre del modelo base; no disponible como dato explícito en la model card |
| Longitud de contexto | No disponible en la model card (la evaluación incluye documentos de 16K tokens) |
| Tipos de cuantizacion | FITQ 2.0 de precisión mixta, objetivo 2,70 bpw (expertos enrutados de 1,50 a 4,50 bpw; proyecciones densas fq4–fq6 y plain8; embeddings int8row; normas, routers y conv1d en BF16/FP32; bloque-128 con RHT) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (11 shards, 35,887 GB), acompañados de `params.json` y `LICENSE.md` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral AI con 28 capas de tronco que contienen 512 expertos enrutados cada una (28.672 matrices de expertos), además de proyecciones densas de atención, atención lineal, FFN y expertos compartidos. La cuantización FITQ 2.0 asigna bits de forma heterogénea según la sensibilidad de cada componente: los expertos enrutados usan un rango de 1,50 a 4,50 bpw (media de 2,60 bpw), mientras que las proyecciones densas críticas y el encoder de visión se mantienen en fq4–fq6 o BF16 exacto. El proceso incluye eliminación de neuronas muertas (`--clean-dead zero`), que vació 1.273.614 de 60.817.408 neuronas `zero_down` (2,09 %) en las 29 capas MoE.

La metodología de sensibilidad se denomina opción 2a y utiliza el jacobiano del router (VJP con r=2), con tau automático por token y eps=0,04, calculada sobre el panel de calibración `wrldsuksgo2mars/agentic-quant-panel-fitq-v1`. El paquete incorpora además un drafter MTP cuantizado (fq6 en el núcleo y fq3 en expertos enrutados) y un encoder de visión en fq6 con 65 tensores mantenidos en BF16 exacto por el guardián de reconstrucción. No se indica en la información disponible si el entrenamiento del modelo base utilizó RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, encoder de visión empaquetado).
- Razonamiento y matemáticas: el modelo base pertenece a la línea Nano de Mistral, pero la model card no detalla capacidades concretas.
- Generación de código: plausible por la naturaleza del modelo base; no verificable con los datos proporcionados.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el panel de calibración se denomina "agentic", lo que sugiere uso en flujos agénticos, aunque no se documentan capacidades específicas.
- Decodificación especulativa nativa mediante el drafter MTP empaquetado.
- Capacidades multilingües: la evaluación por dominios incluye una categoría "multilingual", pero no se enumeran los idiomas soportados.

## Casos de uso

- Inferencia de un MoE de ~9.800 millones de parámetros en una sola GPU de alta gama: el paquete de 30,998 GiB de pesos de texto cabe en una H100 de 80 GB con TP=1, lo que facilita el autohospedaje sin clúster.
- Despliegue de asistente multimodal en producción: el encoder de visión empaquetado permite procesar imágenes y texto en un único checkpoint de 35,9 GB, adecuado para tareas de descripción de imágenes o extracción de información de documentos escaneados.
- Experimentación con cuantización de precisión mixta: las 15.297 matrices de signos RHT y los metadatos de sensibilidad por componente permiten a investigadores reproducir y auditar el impacto de cada esquema de bits.
- Evaluación de fidelidad frente al modelo original: las métricas KL publicadas (0,235193 agrupada) permiten comparar la degradación de esta cuantización con la de cuantizaciones estándar antes de adoptarla.
- Flujos agénticos con decodificación especulativa: el drafter MTP incluido acelera la generación en aplicaciones de agentes donde el modelo debe producir múltiples pasos con baja latencia.
- Servicio con tensor parallelism TP=2: en dos GPUs de 24–48 GB cada una es posible repartir los shards y atender cargas conversacionales con contexto largo (hasta 16K tokens en la evaluación).
- Investigación sobre eliminación de neuronas muertas: la documentación de los parámetros eliminados (2,09 % de neuronas `zero_down`) sirve como caso de estudio para técnicas de pruning combinadas con cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica una evaluación de fidelidad mediante KL divergencia frente al profesor BF16 sobre un conjunto de 288 documentos multidisciplinares (247.613 tokens evaluados):

| Métrica | FITQ 2.70 bpw estándar (`fq4p5`) | Opción 2a 2.70 bpw (`fq4p5`) | Delta |
| --- | ---: | ---: | ---: |
| KL agrupada (pooled) | 0,246509 | 0,235193 | -4,59 % (IC 95 % [-6,11 %, -3,07 %]) |
| KL macro | 0,215693 | 0,207605 | -3,75 % (IC 95 % [-6,34 %, -1,05 %]) |
| Fidelidad (`exp(-KL)`) | 78,15 % | 79,04 % | +0,89 pp |
| KL inversa | 0,252620 | 0,239497 | -5,19 % |
| Coincidencia Top-1 / Top-5 | 86,79 % / 97,01 % | 86,55 % / 97,20 % | -0,24 pp / +0,19 pp |
| Test de Wilcoxon pareado | -- | p = 0,03624 | 137 ganancias / 151 pérdidas |

Mejoras por dominio con la opción 2a: multilingüe -7,13 %, chat -6,94 %, estructurado -3,88 %, código -3,19 %, contexto largo 16K -1,69 %, STEM -1,09 %; empeora en dos dominios de KL baja, entre ellos agentic (+5,13 %, 0,044675 frente a 0,042495).

## Requisitos de hardware

- VRAM estimada para pesos de texto: 30,998 GiB (31,009 GiB con cabeceras de shard); añadir 1,214 GiB de drafter MTP y 1,200 GiB de encoder de visión si se usan ambos componentes.
- Almacenamiento: 35,887 GB en 11 shards safetensors; 35,910 GB en disco incluyendo manifiesto.
- GPU recomendadas: H100 de 80 GB para TP=1; dos A100 o L40S de 48 GB en TP=2; no cabe en GPUs de consumo de 24 GB ni de 48 GB en TP=1 por el tamaño de pesos.
- Compatibilidad nativa: TP=1 y TP=2 documentados por el autor.
- Opciones de despliegue: el formato FITQ 2.0 propio no es GGUF ni GPTQ; la model card no especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI, por lo que se requiere un runtime capaz de interpretar FITQ 2.0 (activación A8 dinámica por bloque de 128 o desviación exacta A16 BF16).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- |
| NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-jac2 (este) | 9.845.875.901 | FITQ 2.0, 2,70 bpw, 30,998 GiB de texto | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original BF16) | ~95B según el nombre; no confirmado en la información | Sin cuantizar | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| FITQ 2.70 bpw estándar (línea base del autor) | 9.845.875.901 | FITQ 2.0, 2,70 bpw (sin opción 2a) | no disponible | No disponible públicamente según la información |
| Alternativas GGUF/AWQ de la misma línea | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 2,70 bpw introduce pérdida de fidelidad: la fidelidad medida es del 79,04 %, con un KL agrupado de 0,235193 frente al profesor BF16.
- La opción 2a empeora el dominio agentic en un +5,13 % respecto al FITQ estándar, lo que es relevante si el uso previsto son flujos agénticos.
- Las neuronas muertas eliminadas (2,09 % de `zero_down`) pueden afectar a capacidades poco representadas en el panel de calibración.
- No hay datos sobre sesgos, idiomas soportados, longitud de contexto oficial ni alucinación en la información proporcionada.
- La licencia es `mistral-5-ecosystem-open-weight-license` con etiqueta `license: other`: es obligatorio revisar `LICENSE.md` antes de cualquier uso comercial; los términos no se detallan en la model card.
- El formato FITQ 2.0 es propietario del autor y no es estándar en toolchains como llama.cpp o vLLM; la portabilidad a producción depende de disponer de un runtime compatible.
- El repositorio tiene 0 descargas y 0 "likes", creado y actualizado el mismo día (31 de diciembre de 2026): no hay validación externa de terceros.
- El pipeline declarado es `image-text-to-text`, pero no se documenta el rendimiento del encoder de visión cuantizado en tareas específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.7bpw-jac2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Panel de calibración: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-fitq-v1
- Dataset de sensibilidad y H_out: https://huggingface.co/datasets/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-sensitivity-FITQ-2.0.3-agentic-v1
- Licencia (dentro del repo): LICENSE.md
