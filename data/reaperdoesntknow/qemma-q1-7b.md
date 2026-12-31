# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo de lenguaje de tipo híbrido creado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos existentes: el backbone de Gemma-3 (1B) de Google y la atención de Qwen3-1.7B de Alibaba. El resultado es un transformer de aproximadamente 1.000 millones de parámetros (999.891.712 según los metadatos del Hub) que combina el cuerpo MLP de Gemma con la atención de Qwen, proyectada y alineada al tamaño oculto de Gemma, seguido de un ajuste SFT para razonamiento paso a paso.

El modelo se presenta como una alternativa experimental de bajo coste computacional para instrucciones, análisis y código, con una ventana de contexto nominal de 242.144 tokens gracias a un escalado RoPE de tipo YaRN. Su relevancia radica en que explora la fusión de arquitecturas heterogéneas sin adaptadores (weight-level merge) y en que se publica bajo una licencia OSL-3.0, lo que exige revisar con cuidado las condiciones de uso comercial. Es un modelo de nicho, orientado a investigación y experimentación más que a despliegues de producción críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (backbone MLP de Gemma-3 + atención estilo Qwen, fusionados a nivel de pesos); 26 capas en el backbone Gemma, 28 capas en la rama de atención Qwen según la model card |
| Parametros totales | 999.891.712 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 242.144 tokens (max_position_embeddings con RoPE scaling YaRN) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | osl-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido construido por fusión de pesos: se toma el backbone de Gemma-3 (26 capas, hidden 1152, MLP 6912) y se le injerta una atención de estilo Qwen reagrupada a las 4×256 cabezas de Gemma (head_dim=128, hidden=2048, intermediate_size=6144, 16 cabezas de atención, 8 cabezas KV, 28 capas). El tokenizador y la plantilla de chat son los de Gemma-3. La fusión se realiza sin adaptadores, con proyección y alineación posteriores al tamaño oculto de Gemma, y se aplica un escalado RoPE de tipo YaRN con ratio 1:* sobre max_position_embeddings = 242.144.

El entrenamiento consiste en aproximadamente 512 pasos de warm-start con HuggingFaceH4/ultrachat_200k, una ronda corta de 8 pasos de post-fusión para favorecer la realineación de embeddings, y aproximadamente 256 pasos de SFT con TIGER-Lab/MathInstruct más HuggingFaceH4/ultrachat_200k. El autor menciona además una fusión adicional entre Qemma-redux y Qwen3-1.7B con RoPE scaling y una lógica de fusión actualizada para fusión por capas y alineación de embeddings. No se documentan datos sobre RLHF, DPO ni número total de tokens de entrenamiento más allá de las épocas implícitas en los pasos indicados.

## Capacidades

- Generación de texto en inglés con plantilla de chat de Gemma-3 (etiquetas de rol `user`/`assistant`).
- Razonamiento paso a paso mediante SFT específico en instrucciones y matemáticas (MathInstruct).
- Modo de razonamiento con etiquetas think, usado en el ejemplo de la model card.
- Seguimiento de instrucciones conversacionales multi-turno, entrenado sobre UltraChat 200k.
- Capacidades matemáticas básicas derivadas del ajuste con MathInstruct.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autónomo más allá del formato de razonamiento paso a paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta visión, audio ni otras modalidades (aunque el backbone Gemma-3 sea multimodal, esta variante es text-only según los tags `gemma3_text`).

## Casos de uso

- Investigación sobre fusión de arquitecturas: el modelo sirve como caso de estudio reproducible de merge a nivel de pesos entre Gemma-3 y Qwen3, útil para quienes estudian técnicas de model merging y alineación de embeddings.
- Experimentación con ventanas de contexto largas: con 242.144 tokens nominales vía YaRN, permite probar tareas de resumen o recuperación de información sobre documentos extensos en entornos de investigación con presupuesto de VRAM reducido.
- Generación de código y asistencia básica de programación: el ajuste SFT sobre UltraChat 200k incluye diálogo técnico, por lo que puede usarse como asistente de código en prototipos y pruebas internas, siempre con revisión humana.
- Resolución de problemas matemáticos guiados: el entrenamiento con MathInstruct permite usarlo para ejercicios de matemáticas de nivel escolar o universitario básico con razonamiento paso a paso, como banco de pruebas de prompting con etiquetas think.
- Ajuste fino adicional (SFT/RLHF): la model card lo declara explícitamente como base para further SFT/RLHF, por lo que es adecuado como punto de partida para experimentos de alineación en inglés con datasets conversacionales.
- Evaluación comparativa de modelos pequeños: con ~1.000 millones de parámetros y licencia OSL-3.0, sirve como baseline en estudios que comparan modelos de menos de 2B en tareas de instrucción y razonamiento.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo con cuantización (aunque no se publican GGUF oficiales), puede usarse en demos locales de generación de texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los ~1.000 millones de parámetros ocupan aproximadamente 2 GB de pesos; con overhead de KV cache y activaciones, se estiman entre 3 y 5 GB para contextos moderados. Para contextos cercanos a los 242.144 tokens, la KV cache crece de forma significativa y puede requerir decenas de GB, por lo que el contexto máximo práctico depende de la GPU.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para contextos cortos (RTX 3060, RTX 4060, RTX 4090); A100/H100 solo si se necesita contexto muy largo o throughput alto.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB o más en bfloat16 o fp16; con cuantización a 4 bits cabría en GPUs de 4 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (soporte nativo según la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); no se documenta soporte oficial de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-Q1.7B | ~1.000 M | 242.144 tokens (YaRN) | Sin benchmarks publicados | OSL-3.0 | Hugging Face (2.448 descargas) |
| Qwen3-1.7B (base) | ~1.700 M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Gemma-3-1B-it (base) | ~1.000 M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparativa se limita a los dos modelos base declarados, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: la propia model card advierte de que el modelo puede alucinar; no debe usarse para decisiones críticas de seguridad, médicas, legales o financieras.
- Solo inglés: el tag de idioma es `en`; no hay garantía de calidad en castellano ni en otros idiomas.
- Licencia OSL-3.0: es una licencia de software open source con obligaciones específicas (incluida la distribución del código fuente de obras derivadas); conviene revisar su compatibilidad antes de cualquier uso comercial.
- Modelo experimental de investigación: la fusión de arquitecturas heterogéneas y el ajuste con pocos pasos (512 + 8 + 256) sugieren un modelo poco entrenado en comparación con los base, con posible degradación en tareas fuera de las distribuciones de UltraChat y MathInstruct.
- Contexto nominal de 242.144 tokens: el escalado YaRN con ratio 1:* no garantiza calidad real en toda la ventana; el rendimiento en contextos muy largos no está evaluado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a los modelos base.
- Sin cuantizaciones oficiales: no se ofrecen GGUF ni versiones cuantizadas, lo que limita el despliegue en hardware muy ajustado.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que requieran function calling.
- Tamaño del repo de 8,1 GB: inusualmente grande para un modelo de ~1.000 millones de parámetros, lo que puede indicar checkpoints adicionales o artefactos de entrenamiento; conviene verificar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
