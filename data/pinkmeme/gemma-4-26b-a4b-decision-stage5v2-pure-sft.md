# pinkmeme/gemma-4-26b-a4b-decision-stage5v2-pure-sft

## Resumen

El modelo `gemma-4-26b-a4b-decision-stage5v2-pure-sft` es un ajuste fino completo (*full fine-tuning*) del modelo base `google/gemma-4-26B-A4B-it` de Google, especializado en tareas de decisión. Lo desarrolla el usuario independiente `pinkmeme` y su propósito es convertir un modelo de lenguaje generativo en un clasificador de decisiones con 255 opciones posibles, gestionadas mediante una cabeza de lectura lineal (`linear_readout`) entrenada sobre el modelo completo. La atención se ha modificado a un esquema bidireccional no causal (`noncausal_full_attention`), lo que lo aleja de la generación autoregresiva convencional y lo orienta a la evaluación de contexto completo.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 25.805.936.206 parámetros totales según los pesos en safetensors, aunque la model card no detalla el número de parámetros activos por token. El repositorio ocupa 51,6 GB y se distribuye en formato safetensors bajo licencia Gemma. Es relevante porque ejemplifica un patrón de especialización agresiva: reutilizar un modelo grande con mezcla de expertos como base para una tarea muy concreta (clasificación de decisiones y tool calling), con métricas internas de evaluación propias y verificación multi-semilla.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card; no hay resultados de benchmarks externos ni documentación adicional del autor. Muchos parámetros técnicos (idiomas, cuantizaciones, contexto) no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Gemma 4), con atención bidireccional no causal (`noncausal_full_attention`) y cabeza de lectura lineal |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (+ `readout.safetensors` para la cabeza de lectura) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-26B-A4B-it`, una arquitectura de mezcla de expertos (MoE) de la familia Gemma 4. El ajuste fino es completo (*full-FT*, no LoRA ni adaptadores) y se aplica sin fusionar pesos (*unmerged*, `alpha = 0.0`), es decir, no hay *model soup* ni WiSE-FT: los pesos resultantes son el producto directo del entrenamiento. La innovación principal es la sustitución del esquema de atención por uno bidireccional no causal, lo que permite al modelo ver el contexto completo de forma simétrica, algo típico de tareas de clasificación y decisión en lugar de generación secuencial.

El entrenamiento se realizó en dos fases: primero un SFT con *gentle-LR* sobre 520.000 filas curadas (`stage5a_v2_520k.parquet`), seguido de un pulido con 40.000 filas de élite (`stage5b_v2_elite_40k.parquet`). La salida se gestiona con una cabeza de lectura lineal de 255 opciones codificadas como tokens únicos (`stage5_option_codes.json`), con temperatura `T = 1.0`. No se detalla si hubo RLHF o DPO, ni la composición exacta del dataset más allá de los nombres de los ficheros y el recuento de filas. La model card indica un estado de salud del router MoE (`HEALTHY`) y una inferencia sin tokens en modo offline (`K=150`) que pasa la verificación.

## Capacidades

- Clasificación de decisiones entre 255 opciones mediante cabeza de lectura lineal, en lugar de generación libre de texto.
- Tool calling y decisión sobre cuándo invocar herramientas (métrica When2Call reportada en la model card).
- Razonamiento de contexto completo gracias a la atención bidireccional no causal.
- Recuperación de información y evaluación de relevancia (métrica de área de retrieval en la model card).
- Detección de alucinaciones en contexto RAG (RAGTruth).
- Clasificación de intenciones (Banking77 con K=77 y CLINC150 con K=150).
- Conocimiento general evaluado con MMLU-Pro.
- Capacidades multilingües: no disponibles (la model card no las detalla).
- Modo de pensamiento (*thinking*): no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar la intención del usuario entre 150 categorías (CLINC150) o 77 (Banking77) con precisión reportada del 87,05% y 76,86% respectivamente, lo que lo hace adecuado como clasificador de primer nivel en un pipeline de soporte.
- Decisión de invocación de herramientas en agentes: con una precisión de 82,41% en el área de herramientas y 64,00% en When2Call, puede integrarse como módulo que decide si un agente debe llamar a una API externa o responder directamente.
- Filtrado de alucinaciones en sistemas RAG: la métrica RAGTruth (50,66%) indica que puede evaluar si una respuesta generada está respaldada por el contexto recuperado, útil como verificador previo a la entrega al usuario.
- Clasificación de documentos y tickets: al operar con 255 códigos de opción y atención bidireccional, puede asignar etiquetas a textos completos (correos, incidencias, formularios) sin necesidad de generar texto libre, reduciendo latencia y coste.
- Evaluación de relevancia en motores de búsqueda internos: la métrica de retrieval (85,97%) sugiere su uso para puntuar pares consulta-documento y reordenar resultados en un buscador corporativo.
- Moderación y triaje de contenido: como clasificador de decisiones con temperatura fija y salida lineal, puede integrarse en flujos donde se requiere una etiqueta determinista y auditable, con una calibración reportada (ECE-15 de 0,0376) que facilita umbrales de confianza.
- Evaluación comparativa de modelos: su naturaleza de *decision model* con métricas multi-semilla (42, 43, 44) lo hace útil como referencia en experimentos de clasificación y decisión dentro de la investigación.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor, con evaluación a 3 semillas (42, 43, 44) y `T = 1.0`. No son benchmarks independientes.

| Métrica | Resultado | Notas |
|---|---:|---|
| Composite (0,50·DI15 + 0,30·OD + 0,20·JB) | 77,92 | Sin fusionar (`alpha = 0.0`) |
| Decision Index 15-Task Matched-All | 69,92% | |
| Decision Index 12-Task Strict Non-Proxy | 64,69% | |
| JevBench Accuracy | 91,12% | Récord del autor |
| Tools Area (DI-15) / When2Call | 82,41% / 64,00% | Récord del autor |
| Retrieval Area (DI-15) | 85,97% | Récord del autor |
| Banking77 (K=77) / CLINC150 (K=150) | 76,86% / 87,05% | Récord del autor |
| RAGTruth Official Skill | 50,66% | Récord del autor |
| MMLU-Pro Official Skill | 64,01% | |
| DI-15 ECE-15 | 0,0376 | `T = 1.0` nativo |
| MoE Router Health | HEALTHY | |
| Offline Tokenless Inference (K=150) | PASS | |

No se han publicado resultados de benchmarks independientes ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parámetros totales y pesos safetensors de 51,6 GB, en precisión completa (fp16/bf16) se requieren aproximadamente 52 GB de VRAM solo para pesos, más overhead de activaciones y contexto. En cuantización de 8 bits bajaría a unos 26 GB y en 4 bits a unos 13-14 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para fp16/bf16 sin cuantizar; A100 40 GB o L40S 48 GB podrían no ser suficientes en precisión completa.
- GPU de consumo: una RTX 4090 (24 GB) no puede cargar el modelo en fp16; sería necesario cuantizar a 4 bits, y aun así el margen es ajustado. Varias GPUs de consumo en paralelo (por ejemplo, 2× RTX 4090) podrían abordar el modelo cuantizado.
- Opciones de despliegue: al ser un modelo con cabeza de lectura lineal y atención no causal modificada, no es compatible directamente con vLLM, llama.cpp u Ollama estándar; requiere el código de inferencia específico del autor (no publicado en la información disponible). TGI tampoco está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de decisión ni con alternativas de la misma categoría. El modelo base `google/gemma-4-26B-A4B-it` podría servir como referencia, pero no se dispone de sus métricas en esta información.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un modelo generativo de propósito general, sino un clasificador de 255 opciones con atención bidireccional; su uso fuera de tareas de decisión está limitado por diseño.
- Cambio de atención no causal: la modificación `noncausal_full_attention` rompe la compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, Ollama), lo que dificulta el despliegue en producción sin código a medida.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluye restricciones de uso aceptable y obligaciones de atribución; conviene revisarla antes de integrarlo en productos.
- Métricas autopublicadas: todos los resultados provienen de la model card del autor y no han sido verificados de forma independiente; los "récords" indicados son del propio autor.
- Sesgos: no disponibles; la model card no documenta sesgos conocidos ni evaluaciones de equidad.
- Riesgo de alucinación: aunque el modelo incluye una métrica RAGTruth, al ser un clasificador de opciones el riesgo se traslada a la selección incorrecta de categoría, no a la invención de texto.
- Idiomas: no disponibles; no se especifica si conserva las capacidades multilingües del modelo base.
- Contexto: no disponible; se desconoce la longitud máxima de entrada soportada tras la modificación de atención.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni de soporte activo del autor.
- Cuantizaciones: no se publican versiones GGUF ni AWQ/GPTQ, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/pinkmeme/gemma-4-26b-a4b-decision-stage5v2-pure-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/pinkmeme/gemma-4-decision-stage5-v3-datasets
- Cabeza de lectura: `readout.safetensors` (incluida en el repositorio del modelo)
- Códigos de opción: `stage5_option_codes.json` (incluido en el dataset)
