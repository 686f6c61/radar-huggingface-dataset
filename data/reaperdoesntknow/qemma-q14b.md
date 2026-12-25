# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo experimental de generación de texto publicado por el usuario de Hugging Face reaperdoesntknow (Convergent Intelligence LLC: Research Division). Se trata de un modelo híbrido (denominado "merge") que fusiona a nivel de pesos dos arquitecturas distintas: el cuerpo MLP y el backbone de Gemma-3-1B-it (26 capas, hidden 1152, MLP 6912) y la atención de Qwen3-14B (head_dim 128, hidden 5120, intermediate_size 17408, 40 cabezas de atención y 8 cabezas KV), proyectada y alineada al tamaño oculto de Gemma. El resultado se somete a un ajuste supervisado (SFT) para seguir instrucciones y razonamiento paso a paso.

El modelo se presenta como un ejercicio de investigación sobre fusión entre arquitecturas incompatibles, apoyado en una formulación matemática propia del autor ("Gap Envelope Integral" dentro de su marco de "Discrepancy Calculus") para medir la discontinuidad en las fronteras de fusión. Esta variante añade además escalado de RoPE de tipo YaRN con una relación 1:* a partir de `max_position_embeddings = 524288`.

Es relevante ahora como caso de estudio de técnicas de model merging no convencionales y de ajuste posterior, pero debe tratarse como un modelo de investigación con escasa validación pública (3 likes, 2320 descargas en el momento de la consulta) y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida por fusión de pesos: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) + atención estilo Qwen (head_dim 128, hidden 5120, intermediate_size 17408, 40 cabezas de atención, 8 cabezas KV, 40 capas) |
| Parametros totales | 1.009.478.016 según metadatos del Hub (el nombre del modelo indica Q14B y el repo ocupa 24,3 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | `max_position_embeddings = 524288` con escalado RoPE YaRN (relación 1:*) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card sugiere bfloat16 en la carga) |
| Idiomas soportados | inglés (en) |
| Licencia | osl-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es una fusión a nivel de pesos sin adaptadores: el cuerpo MLP de Gemma-3-1B-it se combina con la atención de Qwen3-14B, que se reagrupa a las 4×256 cabezas de Gemma y se alinea al tamaño oculto de Gemma mediante proyecciones. El tokenizador y la plantilla de chat son los de Gemma-3 (`chat_template.jinja`). Esta variante (Redux) incorpora una fusión adicional entre Qemma-redux y Qwen3-14B, con lógica de fusión actualizada para permitir fusión por capas y alineación de embeddings posterior a la fusión.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, una pequeña ronda posterior a la fusión de 8 pasos para favorecer la realineación de embeddings, y aproximadamente 256 pasos de SFT con TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. La model card menciona etiquetas think en la plantilla de chat para inducir razonamiento paso a paso.

## Capacidades

- Generación de texto conversacional en inglés.
- Seguimiento de instrucciones y razonamiento paso a paso, con etiquetas think en la plantilla de chat.
- Razonamiento matemático básico, favorecido por el SFT con MathInstruct.
- Uso como base para investigación en fusión de arquitecturas y para posteriores rondas de SFT o RLHF.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multimodales.
- Capacidad multilingüe: solo inglés según los metadatos.

## Casos de uso

- Investigación en model merging: el modelo sirve como banco de pruebas para estudiar el efecto de fusionar atención de un modelo grande con el cuerpo de uno pequeño y medir la degradación en las fronteras de fusión.
- Experimentos de alineación posterior: al ser un modelo pequeño en número de parámetros según el Hub, se puede usar como base para probar rondas adicionales de SFT o DPO con recursos limitados.
- Generación de texto conversacional en inglés para prototipos internos: su plantilla de chat de Gemma y su entrenamiento en ultrachat_200k permiten conversaciones multi-turno sencillas en entornos de prueba.
- Evaluación de escalado de contexto con RoPE YaRN: la configuración de 524.288 posiciones permite experimentar con ventanas largas y medir la degradación real de la atención fusionada.
- Docencia y formación técnica: es un ejemplo ilustrativo de fusión por capas y realineación de embeddings para explicar conceptos de arquitectura de transformers.
- Pruebas de pipelines de transformers: el modelo se carga con `AutoTokenizer` y `AutoModelForCausalLM` en bfloat16 y funciona con transformers 4.57.1, lo que permite integrarlo en pruebas de integración de tuberías de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 1.009.478.016 parámetros según el Hub, en bfloat16 (2 bytes por parámetro) se necesitarían aproximadamente 2 GB de pesos, más memoria para el contexto y la caché KV; el tamaño del repo (24,3 GB) sugiere que puede contener otros ficheros o precisiones.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí por número de parámetros, pero no está confirmado por el autor.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM` en bfloat16); los metadatos indican compatibilidad con text-generation-inference y endpoints. No se documenta soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-Q14B | 1.009.478.016 (metadatos) | 524288 (YaRN) | sin benchmarks publicados | osl-3.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B (según nombre) | no disponible en esta ficha | sin datos en esta ficha | no disponible en esta ficha | Hugging Face |
| google/gemma-3-1b-it (base) | 1B (según nombre) | no disponible en esta ficha | sin datos en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de riesgo de alucinación.
- No debe usarse para decisiones críticas de seguridad, médicas, legales o financieras.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La licencia OSL-3.0 tiene condiciones específicas; conviene revisarlas antes de uso comercial.
- La fusión entre arquitecturas es experimental y no hay evaluación pública de calidad; el número de likes (3) y descargas (2320) es reducido.
- Existe una discrepancia entre el nombre del modelo (Q14B), los parámetros de los metadatos (1.009.478.016) y el tamaño del repo (24,3 GB), que debe verificarse antes de planificar el despliegue.
- Los datos de hardware, cuantización y latencia no están documentados.

## Enlaces

- [reaperdoesntknow/Qemma-Q14B en Hugging Face](https://huggingface.co/reaperdoesntknow/Qemma-Q14B)
- [Qwen/Qwen3-14B](https://huggingface.co/Qwen/Qwen3-14B)
- [google/gemma-3-1b-it](https://huggingface.co/google/gemma-3-1b-it)
- [HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)
- [TIGER-Lab/MathInstruct](https://huggingface.co/datasets/TIGER-Lab/MathInstruct)
- [TRL en GitHub](https://github.com/huggingface/trl)
- [Perfil de Convergent Intelligence en Hugging Face](https://huggingface.co/reaperdoesntknow)
