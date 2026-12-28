# Xylolabs/SingVL_S1_27B-MLX-4bit

## Resumen
SingVL_S1_27B es un modelo multimodal de decisión construido sobre Qwen3.5-27B, desarrollado por inclusionAI. No es un modelo generativo al uso: responde preguntas con nombre sobre texto, JSON y hasta cuatro imágenes, devolviendo probabilidades sobre etiquetas candidatas en lugar de texto libre. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada mediante atención bidireccional completa y un mecanismo causal Gated DeltaNet (GDN).

La versión analizada aquí es una cuantización de 4 bits en MLX (formato propietario de Apple para Apple Silicon) publicada por Xylolabs, con el tower de visión mantenido en BF16 para su uso con `mlx-vlm`. El repo ocupa 16,1 GB y las instrucciones de la model card indican que se ha probado en NVIDIA H200 con MLX CUDA 0.33.0, sin verificación todavía en Mac.

Su relevancia radica en que cubre tres tareas de decisión estructurada (choice, yes/no y score) sobre entradas multimodales, con un índice público de decisión de 75,76 en texto y 84,34 en visión, lo que lo hace útil para pipelines de clasificación, moderación y evaluación automatizada donde se necesita una probabilidad calibrada por etiqueta en lugar de una generación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal sobre Qwen3.5-27B; atención bidireccional completa para la codificación de la pregunta y Gated DeltaNet (GDN) causal; tower de visión en BF16 |
| Parametros totales | 27B (según el nombre del modelo y el modelo base inclusionAI/SingVL_S1_27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (también existen versiones 3-bit, 6-bit y 8-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 16,05 GB en 4-bit |

## Arquitectura y entrenamiento
El modelo se apoya en Qwen3.5-27B y añade un tower de visión. La innovación técnica clave es el modo de decisión: en lugar de generar texto, codifica la pregunta completa como un prompt y puntúa las etiquetas candidatas en la última posición de entrada. Para ello combina atención bidireccional completa (necesaria para que la representación final vea toda la pregunta) con un mecanismo causal Gated DeltaNet (GDN), un tipo de atención lineal recurrente que reduce coste frente a la atención cuadrática clásica.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta que las prompts de evaluación provienen del código de inclusionAI y que el modelo base es `inclusionAI/SingVL_S1_27B` en la revisión `4e42b47570d4`. La cuantización 4-bit de Xylolabs mantiene el tower de visión en BF16 y se ejecuta con `mlx-vlm==0.8.6`.

## Capacidades
- Decisión de tipo choice: selecciona una opción entre candidatas y devuelve una probabilidad por cada una.
- Decisión de tipo yes/no (noul): devuelve la probabilidad de que una proposición sea verdadera.
- Decisión de tipo score: puntúa la entrada contra 2-10 niveles ordenados de menor a mayor y devuelve la probabilidad de cada nivel y el nivel esperado indexado desde cero.
- Entrada multimodal: texto, JSON y hasta cuatro imágenes por petición.
- Procesamiento de preguntas nombradas con etiquetas candidatas (no generación libre).
- Soporte de tool calling y agentes: no disponible como capacidad declarada del modelo; la model card menciona únicamente el uso desde agentes de código para ejecutar el quickstart.
- Multilingüismo: no disponible.

## Casos de uso
- Moderación de contenido multimodal: el modelo puntúa memes y publicaciones con imágenes frente a niveles de toxicidad (benchmark Hateful Memes con 85,49 de precisión) devolviendo probabilidad por nivel, lo que permite fijar umbrales de revisión humana.
- Clasificación de intención en atención al cliente: con BANKING77 (macro-F1 94,09) y CLINC150+OOS (macro-F1 97,71), se usa para enrutar tickets a categorías con probabilidad calibrada por etiqueta.
- Extracción de información de documentos (KIE): sobre CORD y FUNSD obtiene 96,55 de precisión, útil para pipelines de digitalización de facturas y formularios con decisión por campo.
- Evaluación de agentes y navegación web: Mind2Web con 95,79 permite puntuar si una acción propuesta es correcta en tareas de automatización de navegador.
- Selección de herramientas en agentes: BFCL con 97,70 de exactitud por caso y API-Bank con 86,42 sirven para decidir qué función invocar o si una llamada es válida.
- Control de calidad de descripciones de imagen: Winoground con 95,50 y BLINK con 88,66 permiten verificar correspondencias imagen-texto en datasets de anotación.
- Filtrado de candidatos en búsqueda y ranking: ToolRet con nDCG@10 de 73,14 y R-Bench-M con 63,61 para decidir relevancia entre opciones ordenadas.

## Benchmarks y rendimiento
Índice público de decisión 0.3 del modelo base (no de la cuantización):

| Panel | Índice público | Peticiones correctas |
|---|---:|---:|
| Texto | 75,76 | 140.178 / 140.178 |
| Visión | 84,3352 | 12.210 / 12.210 |

Precisión de la cuantización 4-bit de Xylolabs sobre 900 decisiones de ocho datasets públicos:

| Cuantización | Tamaño | Correctas (atención causal) | Correctas con `decide.py` |
|---|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 88,6% | 90,6% |
| MLX 4-bit | 16,05 GB | 89,4% | 91,6% |
| MLX 6-bit | 22,78 GB | 89,6% | 91,7% |
| MLX 8-bit | 29,50 GB | 89,6% | 91,9% |

Resultados por benchmark del modelo base:

| Benchmark | Métrica | Valor |
|---|---|---:|
| CV-Bench | precisión | 90,48 |
| BLINK | precisión | 88,66 |
| RealWorldQA | precisión | 87,27 |
| CharXiv | precisión | 88,16 |
| InfographicVQA | precisión | 99,59 |
| Mind2Web | precisión | 95,79 |
| Winoground | precisión | 95,50 |
| KIE (CORD+FUNSD) | precisión | 96,55 |
| Hateful Memes | precisión | 85,49 |
| R-Bench-M | precisión | 63,61 |
| MMMU-Pro vision | precisión | 61,04 |
| BFCL | exactitud por caso | 97,70 |
| ToolRet | nDCG@10 | 73,14 |
| API-Bank | precisión | 86,42 |
| BANKING77 | macro-F1 | 94,09 |
| CLINC150+OOS | macro-F1 | 97,71 |

## Requisitos de hardware
- VRAM estimada: los pesos 4-bit ocupan 16,05 GB, más el tower de visión en BF16 y el estado de atención; el repo completo pesa 16,1 GB.
- GPU recomendadas: la model card indica que los archivos se ejecutaron en una NVIDIA H200 con MLX CUDA 0.33.0; no se ha verificado en Mac.
- Cabe en GPU de consumo: no confirmado; 16 GB de pesos más overhead excede tarjetas de 16 GB y encaja en tarjetas de 24 GB o superiores, pero no hay medición publicada.
- Opciones de despliegue: `mlx-vlm==0.8.6` (comandos `generate`, `chat`, `server` con atención causal) y el script `decide.py` del repo para atención bidireccional; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de comparativas con modelos alternativos de la misma categoría en la información proporcionada. La única comparación disponible es entre cuantizaciones del mismo modelo (3-bit, 4-bit, 6-bit y 8-bit), con precisiones entre 88,6% y 91,9% y tamaños entre 13,93 GB y 29,50 GB.

## Limitaciones y advertencias
- No es un modelo generativo: solo responde preguntas con etiquetas candidatas predefinidas; no produce texto libre ni razonamiento abierto.
- Diferencia de precisión según el modo de atención: con atención causal (comandos estándar de mlx-vlm) obtiene 89,4% en 900 decisiones frente a 91,6% con `decide.py` (atención bidireccional); usar el script correcto es determinante.
- El modelo solo ha sido probado en NVIDIA H200 con MLX CUDA; no hay verificación en Apple Silicon pese a ser un formato MLX.
- El índice público de decisión y los benchmarks corresponden al modelo base BF16, no a la cuantización 4-bit; la cuantización degrada ligeramente el rendimiento.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe.
- Licencia Apache-2.0, permisiva para uso comercial; el archivo NOTICE documenta la revisión fuente y las modificaciones.
- El alcance del recuento de parámetros no está verificado; el tamaño de pesos y la VRAM no deben inferirse a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/4e42b47570d43d46cb45b5e1e5f11a3caa2c8920
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/singvl_s1_27b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Cuantización 3-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Cuantización 8-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Resultados del índice de decisión (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Resultados del índice de decisión (visión): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
