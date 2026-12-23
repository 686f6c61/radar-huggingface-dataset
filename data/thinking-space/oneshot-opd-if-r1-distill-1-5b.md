# Thinking-Space/OneShot-OPD-IF-R1-Distill-1.5B

## Resumen

OneShot-OPD-IF-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (OPD) de un unico ejemplo de entrenamiento. Parte del modelo base DeepSeek-R1-Distill-Qwen-1.5B (arquitectura Qwen2) y utiliza como profesor a UltraData-IF-1.5B, destilando su comportamiento de seguimiento de instrucciones con una sola prompt multi-turno muestreada aleatoriamente del subconjunto IF del dataset openbmb/UltraData-SFT-2605.

El modelo resuelve el problema del ajuste fino costoso para mejorar el seguimiento de instrucciones (instruction following) en modelos pequenos de razonamiento: en lugar de entrenar con miles de ejemplos, demuestra que 300 pasos de destilacion on-policy con una unica prompt y 64 rollouts por paso bastan para mejorar de forma medible los benchmarks de instruction following. Es relevante ahora porque cuestiona la necesidad de grandes volumenes de datos en la destilacion on-policy y ofrece una receta reproducible y de bajo coste para modelos de 1.5B que caben en GPU de consumo.

El modelo esta orientado a generacion de texto conversacional en ingles y chino, con licencia MIT, y se distribuye en formato safetensors compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (1.777B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max prompt de entrenamiento: 4.096; max response: 7.680) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.777 millones de parametros con mecanismo de atencion estandar y sin mezcla de expertos. El ajuste se realiza mediante destilacion on-policy (sampled-token OPD): el estudiante genera rollouts y se alinea token a token con las distribuciones del profesor UltraData-IF-1.5B.

El entrenamiento utiliza una unica prompt multi-turno de instruction following muestreada aleatoriamente de openbmb/UltraData-SFT-2605 (exportada en el paso 300 del profesor), con 300 pasos, 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y limites de 4.096 tokens de prompt y 7.680 tokens de respuesta. La innovacion principal es demostrar que la destilacion on-policy con un solo ejemplo de entrenamiento produce mejoras consistentes en instruction following, lo que reduce drasticamente el coste computacional y de datos frente a recetas OPD convencionales. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con etiquetas think heredadas del modelo base DeepSeek-R1-Distill-Qwen-1.5B (modo de razonamiento paso a paso).
- Seguimiento de instrucciones complejas (instruction following), incluyendo restricciones de formato y contenido, evaluado en Multi-IF e IFBench.
- Capacidad multilingue limitada a ingles y chino.
- Soporte de plantilla de chat via `apply_chat_template` de transformers.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la model card.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Asistentes conversacionales ligeros en produccion: el modelo puede gestionar conversaciones multi-turno con seguimiento estricto de instrucciones de formato, adecuado para despliegues en GPU de consumo o CPU con cuantizacion.
- Generacion de respuestas con restricciones de formato: util para tareas donde se exige cumplir multiples instrucciones simultaneas (longitud, estructura, idioma), gracias a las mejoras medidas en IFBench (de 10.33 a 16.67 en prompt-level strict).
- Razonamiento en entornos con recursos limitados: su tamano de 1.777B permite ejecutar cadenas de razonamiento con etiquetas think en hardware modesto, como estaciones de trabajo con una RTX 4090 o incluso GPUs de 8-12 GB con cuantizacion.
- Prototipado rapido de pipelines de instruction following: al ser un fine-tune de bajo coste con licencia MIT, sirve como punto de partida para experimentos academicos de destilacion on-policy y reproduccion de resultados del paper.
- Evaluacion comparativa de metodos de destilacion: util como modelo de referencia en estudios que comparan OPD con un solo ejemplo frente a ajuste fino supervisado clasico.
- Aplicaciones en chino e ingles: generacion de contenido, resumenes y reescritura en ambos idiomas, con la ventaja de un checkpoint pequeno y de licencia permisiva.
- Integracion en text-generation-inference: compatible con endpoints y TGI, lo que facilita su despliegue como servicio HTTP en infraestructura existente.

## Benchmarks y rendimiento

| Benchmark | Student Base | OneShot-OPD-IF-R1-Distill-1.5B | Teacher (UltraData-IF-1.5B) |
|---|---:|---:|---:|
| Multi-IF (8-lang, final turn) | 20.84 | 25.07 | 28.58 |
| Multi-IF (8-lang, 3-turn mean) | 28.56 | 34.26 | 40.39 |
| IFBench (prompt-level strict) | 10.33 | 16.67 | 17.00 |
| IFBench (prompt-level loose) | 15.00 | 21.00 | 22.00 |
| IFBench (instruction-level strict) | 12.79 | 18.60 | 18.90 |
| IFBench (instruction-level loose) | 19.19 | 23.55 | 24.71 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3.6 GB de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 6-8 GB de VRAM.
- Con cuantizacion de 8 bits: alrededor de 2 GB de pesos; con 4 bits: aproximadamente 1 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100, H100 y L40S para despliegues de servidor; RTX 4090, RTX 3090 y RTX 4080 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas en FP16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama y vLLM no se mencionan en la informacion disponible, aunque al ser arquitectura Qwen2 son compatibles en principio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-OPD-IF-R1-Distill-1.5B | 1.777B | no disponible | Destilacion OPD con un ejemplo para instruction following | MIT | Hugging Face (190 descargas, 0 likes) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.777B | no disponible | Modelo base de razonamiento destilado de R1 | MIT (segun el repositorio base) | Hugging Face, ampliamente usado |
| UltraData-IF-1.5B | no disponible | no disponible | Profesor de instruction following usado en la destilacion | no disponible | Hugging Face (Thinking-Space) |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se han encontrado datos de otros modelos comparables de instruction following de 1.5B en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar de DeepSeek-R1-Distill-Qwen-1.5B, es previsible que arrastre los sesgos del modelo base y de los datos de entrenamiento, pero no hay analisis publicado en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; el modelo es pequeno (1.777B) y esta optimizado para instruction following, no para verificacion factual.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el contexto maximo no se especifica, aunque el entrenamiento uso 4.096 tokens de prompt y 7.680 de respuesta. El rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el modelo se entreno con una unica prompt y 300 pasos; las mejoras en benchmarks son modestas (por ejemplo, +5.85 puntos en Multi-IF final turn) y pueden no generalizar a dominios fuera del instruction following. No hay cuantizaciones oficiales publicadas ni datos de latencia/throughput. El modelo tiene muy poca traccion en el Hub (190 descargas, 0 likes), lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-IF-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Dataset: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
