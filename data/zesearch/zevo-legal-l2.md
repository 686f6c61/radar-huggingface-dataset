# Zesearch/Zevo-Legal-L2

## Resumen

Zevo-Legal-L2 es un adaptador LoRA de tipo SFT publicado por Zesearch sobre el modelo base meta-llama/Llama-3.1-8B-Instruct, especializado en tareas de derecho en ingles. Forma parte de la línea Zevo de "evolución autónoma de modelos" en nivel de autonomía L2: el sistema Zevo elige los datos de entrenamiento y los detalles de ejecución, mientras que el usuario especifica el método de entrenamiento y el modelo base. El checkpoint liberado es la iteración 10, seleccionada por validación, no necesariamente la última entrenada.

El modelo resuelve tareas de razonamiento jurídico evaluadas con benchmarks como MMLU-Law, MMLU-Pro-Law y CaseHOLD, donde obtiene un promedio de suite de 60,26 % en test frente a un baseline inicial de 51,27 % y una referencia humana de 48,63 % según la comparativa del paper. Su relevancia actual es doble: por un lado, demuestra la aplicación de un pipeline de evolución autónoma a un dominio vertical regulado; por otro, ofrece un adaptador ligero (0,7 GB en el repositorio) que se monta sobre Llama 3.1 8B Instruct sin duplicar los pesos base.

Al ser un adaptador PEFT, no es un modelo autónomo: requiere cargar los pesos de Llama-3.1-8B-Instruct y aplicar el adaptador mediante la librería `peft`. La licencia heredada es llama3.1 y el único idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 8B; el repo ocupa 0,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.1 8B, 128K tokens segun el modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Iteracion seleccionada | 10 |
| Metodo de entrenamiento | SFT |
| Run ID | a691a4f9-3a17-4a74-9519-b56da9ff1f03 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) entrenado mediante SFT sobre meta-llama/Llama-3.1-8B-Instruct. La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atención por grupos (GQA) y RoPE, sin modificaciones estructurales en el adaptador. El repositorio contiene únicamente el adaptador, el tokenizer y los ficheros de configuración; no incluye copia de los pesos base ni el estado del optimizador.

El entrenamiento se enmarca en el paradigma de evolución autónoma de Zevo en nivel L2: el sistema selecciona datos y detalles de ejecución, mientras que el usuario fija el método (SFT) y el modelo base. El checkpoint publicado es la iteración 10, elegida por validación; los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto en ingles con foco en razonamiento jurídico y preguntas de opción múltiple legales.
- Resolución de preguntas tipo MMLU-Law y MMLU-Pro-Law, con formato de respuesta final estructurado ("Final Answer: X") según el ejemplo de carga.
- Clasificación y holding de casos (benchmark CaseHOLD), orientado a identificar la regla jurídica aplicable.
- Conversación multi-turno mediante el chat template de Llama 3.1 incluido en el repositorio.
- Soporte de system prompt para fijar rol de asistente experto legal y formato de salida.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de razonamiento jurídico en investigación: el adaptador sirve para reproducir los benchmarks MMLU-Law, MMLU-Pro-Law y CaseHOLD bajo el protocolo del paper, comparando el efecto del SFT autónomo frente al baseline y a la referencia humana.
- Asistente de estudio para estudiantes de Derecho en ingles: con el system prompt de "legal expert assistant" del ejemplo, el modelo explica el principio jurídico aplicable y justifica la opción correcta en preguntas de opción múltiple.
- Clasificación de holdings en corpus de sentencias: CaseHOLD (87,93 % en test) lo hace adecuado para etiquetar automáticamente la regla jurídica sostenida en fragmentos de decisiones judiciales en ingles.
- Generación de borradores de explicaciones legales breves: el modelo produce razonamientos concisos con una línea final de respuesta, útil como primer borrador que un jurista revisa después.
- Investigación sobre evolución autónoma de modelos: el run público y el journal de entrenamiento permiten estudiar cómo el sistema Zevo selecciona datos y checkpoints en un dominio vertical.
- Prototipado de pipelines de evaluación legal: al ser un adaptador ligero sobre Llama 3.1 8B, se puede integrar en harness de evaluación existentes con `peft` y `transformers` sin duplicar pesos.
- Filtrado y pre-anotación de consultas legales en ingles: el modelo puede priorizar o descartar preguntas antes de que un profesional las revise, siempre con supervisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; los promedios de suite ponderan por igual cada benchmark dentro del split):

| Metrica | Valor (%) |
|---|---:|
| Promedio suite validacion | 59,08 |
| Promedio suite test | 60,26 |
| Baseline inicial test (comparativa del paper) | 51,27 |
| Referencia humana test (comparativa del paper) | 48,63 |

Benchmarks de validacion:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 58,24 |
| MMLU-Pro-Law | 31,15 |
| CaseHOLD | 87,84 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 61,35 |
| MMLU-Pro-Law | 31,50 |
| CaseHOLD | 87,93 |

Notas: validacion y test usan conjuntos distintos y no son intercambiables. El baseline y la referencia humana siguen las tablas del paper; los baselines compartidos se promedian entre evaluaciones de referencia y se excluye el baseline marcado de Medicine L2. "Human Ref." designa un checkpoint de referencia entrenado por humanos, no precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Llama 3.1 8B. En fp16/bf16, en torno a 16 GB de VRAM; en cuantizacion 8 bits, aproximadamente 8-10 GB; en 4 bits, alrededor de 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,7 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con holgura; RTX 3090/4080 o GPUs de 12-16 GB para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion 4 bits del base.
- Opciones de despliegue: `transformers` + `peft` (flujo del ejemplo de la model card), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del base, la cuantizacion y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L2 | Adaptador LoRA sobre 8B | No disponible (heredado del base) | Derecho en ingles, SFT | llama3.1 | Hugging Face (54 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K tokens | Instrucciones generales | llama3.1 | Hugging Face |
| Baseline inicial del paper (Zevo) | No disponible | No disponible | Referencia de comparacion | No disponible | Comparativa del paper |
| Human Ref. del paper (Zevo) | No disponible | No disponible | Checkpoint de referencia humano | No disponible | Comparativa del paper |

No se dispone de datos de otros adaptadores legales comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: sin cargar exactamente meta-llama/Llama-3.1-8B-Instruct no funciona, y el acceso al base exige aceptar sus términos en Hugging Face.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Los resultados publicados corresponden a la suite de evaluación del paper y no garantizan fiabilidad en entradas arbitrarias; el propio autor advierte de salidas incorrectas o sesgadas.
- No sustituye el juicio profesional legal; cualquier uso en producción debe ir acompañado de revisión humana.
- MMLU-Pro-Law se queda en torno al 31,5 %, lo que indica margen claro de mejora en preguntas legales complejas.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución heredadas del modelo base.
- El repositorio excluye el estado del optimizador y los logs internos de ejecución; solo contiene pesos de inferencia, tokenizer, configuración y metadatos de evaluación.
- El número de descargas (54) y likes (0) es bajo, por lo que la validación comunitaria es escasa.
- No se declaran capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L2
- Paper: https://arxiv.org/pdf/2612.22933
- Run publico: https://console.zevoai.dev/runs/a691a4f9-3a17-4a74-9519-b56da9ff1f03?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
