# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo de lenguaje experimental de tipo híbrido, desarrollado por reaperdoesntknow dentro del portafolio de Convergent Intelligence LLC (Research Division). Se construye mediante la fusión a nivel de pesos de dos modelos: el cuerpo y MLP de Gemma-3 (1B) y el mecanismo de atención y cabeza de Qwen-3 (0.6B), proyectados y alineados al tamaño oculto de Gemma. Sobre esa base se aplica un ajuste supervisado (SFT) orientado a razonamiento paso a paso, y una segunda ronda de fusión con Qwen3-0.6B añadiendo escalado de RoPE tipo YaRN.

El modelo tiene 999.891.712 parámetros (aproximadamente 1B) y se distribuye en formato safetensors para la librería transformers. Su relevancia es fundamentalmente de investigación: explora la fusión de arquitecturas heterogéneas (Gemma + Qwen) y el marco teórico Discrepancy Calculus (DISC) del autor, que trata las singularidades del entrenamiento como señales estructurales. No es un modelo de producción: su licencia OSL-3.0, su entrenamiento limitado (~512 pasos de warm-start y ~256 pasos de SFT) y su naturaleza experimental lo sitúan como una pieza de estudio más que como un asistente listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a 4x256 cabezas |
| Parametros totales | 999.891.712 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; usa RoPE scaling tipo YaRN con ratio 1:1 respecto a max_position_embeddings |
| Tipos de cuantizacion | no disponible (no se publican variantes GGUF ni cuantizaciones en la información proporcionada) |
| Idiomas soportados | inglés (en) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura parte del backbone de Gemma-3 (1B): 26 capas, dimensión oculta de 1152 y MLP de 6912. Sobre ese cuerpo se injerta la atención de Qwen-3 (0.6B), reagrupada a 4 cabezas de 256 dimensiones para encajar en el tamaño oculto de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. La fusión se realiza a nivel de pesos, sin adaptadores, e incluye lógica de fusión por capa y alineación de embeddings posterior a la fusión. La variante GEI añade escalado de RoPE basado en YaRN con ratio 1:1 respecto a `max_position_embeddings`.

El entrenamiento consta de dos fases: aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda corta de 8 pasos para favorecer la realineación de embeddings tras la fusión, y unos 256 pasos de SFT sobre TIGER-Lab/MathInstruct combinado con ultrachat_200k. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. El modelo emplea etiquetas think para el modo de razonamiento paso a paso, según se observa en el ejemplo de la model card.

## Capacidades

- Generación de texto en inglés con plantilla de chat de Gemma-3.
- Razonamiento paso a paso mediante etiquetas think y marcadores de paso de razonamiento.
- Seguimiento de instrucciones básico, entrenado con SFT sobre ultrachat_200k.
- Resolución de problemas matemáticos elementales, entrenado con TIGER-Lab/MathInstruct.
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación sobre fusión de arquitecturas heterogéneas: el modelo sirve como banco de pruebas para estudiar cómo se comportan pesos fusionados de Gemma y Qwen sin adaptadores, comparando la alineación de embeddings antes y después de la ronda de realineación.
- Estudio del marco Discrepancy Calculus: permite reproducir experimentos sobre conjuntos de salto y operadores de discrepancia descritos en la documentación del autor, usando el modelo como sujeto de medida.
- Experimentos de ajuste fino posterior: al ser un modelo de ~1B con licencia OSL-3.0 y plantilla de chat conocida, puede usarse como base para SFT o RLHF en entornos de investigación con recursos limitados.
- Generación de texto conversacional en inglés para prototipos internos: con 1B de parámetros y safetensors, se puede cargar en una GPU de consumo para pruebas de diálogo y evaluación cualitativa.
- Evaluación de escalado de contexto con YaRN: la configuración de RoPE scaling con ratio 1:1 permite experimentar con extrapolación de longitud de contexto en un modelo pequeño.
- Docencia y divulgación: como ejemplo práctico de fusión de pesos y de entrenamiento SFT con TRL, resulta útil en talleres y cursos sobre ingeniería de modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos (1B parámetros x 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 2,5 y 4 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en bfloat16; con cuantización a 8 bits o 4 bits (si se generara) cabría en GPUs de 2-3 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints de Hugging Face. No se publican variantes GGUF, por lo que llama.cpp y Ollama no están soportados de forma directa sin conversión manual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-GEI | ~1B | no disponible (YaRN 1:1) | OSL-3.0 | Hugging Face, safetensors | Fusión Gemma-3 + Qwen-3, experimental |
| Gemma-3 1B | ~1B | 32K (según documentación pública de Gemma-3) | Gemma Terms of Use | Hugging Face, safetensors, GGUF | Modelo base original, ampliamente soportado |
| Qwen3-0.6B | ~0.6B | 32K (según documentación pública de Qwen3) | Apache 2.0 | Hugging Face, safetensors, GGUF | Modelo base original, con modo thinking |
| Qwen3-1.7B | ~1.7B | 32K (según documentación pública de Qwen3) | Apache 2.0 | Hugging Face, safetensors, GGUF | Alternativa de tamaño similar con mejor soporte |

## Limitaciones y advertencias

- Modelo experimental de investigación: entrenado con solo ~512 pasos de warm-start y ~256 pasos de SFT, por lo que su calidad de instrucciones y razonamiento será limitada frente a modelos afinados a mayor escala.
- Riesgo de alucinación: la propia model card advierte de que puede alucinar y no debe usarse para decisiones críticas de seguridad, médicas, legales o financieras.
- Solo inglés: el modelo está entrenado y etiquetado únicamente para inglés; no hay soporte multilingüe documentado.
- Licencia OSL-3.0: es una licencia Open Software License 3.0, con obligaciones de copyleft que conviene revisar antes de cualquier uso comercial o distribución derivada.
- Longitud de contexto no especificada: aunque se menciona YaRN con ratio 1:1, no se publica el valor efectivo de contexto máximo.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas en el repositorio, lo que complica el despliegue en entornos con llama.cpp u Ollama.
- Fusión de arquitecturas heterogéneas: al combinar cuerpo Gemma con atención Qwen, pueden aparecer incompatibilidades numéricas o degradaciones no documentadas en tareas fuera del dominio de entrenamiento.
- Sin benchmarks públicos: no hay datos objetivos de rendimiento que permitan comparar con modelos establecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base (Qemma-redux): https://huggingface.co/reaperdoesntknow/Qemma-redux
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
