# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo de lenguaje de aproximadamente 1.000 millones de parámetros publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos modelos base: google/gemma-3-1b-it y Qwen/Qwen3-1.7B. No se trata de un modelo entrenado desde cero, sino de un híbrido construido combinando el backbone MLP/cuerpo de Gemma-3 con la atención y la cabeza de Qwen, proyectados y alineados al tamaño oculto de Gemma. Posteriormente se aplicó un ajuste supervisado (SFT) orientado a instrucciones y razonamiento paso a paso.

El modelo emplea el tokenizador y la plantilla de chat de Gemma-3 y una arquitectura tipo transformer con atención al estilo Qwen. Su contexto máximo declarado alcanza los 242.144 tokens mediante RoPE scaling basado en YaRN, lo que lo sitúa en un rango de ventana muy amplio para su tamaño. Se distribuye en formato safetensors bajo licencia OSL-3.0 y está orientado a investigación, seguimiento de instrucciones y análisis.

Su relevancia radica en ser un experimento de fusión de pesos entre dos familias distintas (Gemma y Qwen) con un marco teórico propio, el Discrepancy Calculus (DISC), y en ofrecer una ventana de contexto inusualmente grande para un modelo de ~1B parámetros. No obstante, se trata de un modelo de nicho, con escasa validación pública (0 likes en el Hub) y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) + atención estilo Qwen (head_dim 128, hidden 2048, intermediate_size 6144, 16 cabezas de atención, 8 KV heads, 28 capas) |
| Parametros totales | 999.891.712 (~1.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 242.144 tokens (max_position_embeddings con RoPE scaling YaRN) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una fusión a nivel de pesos (sin adaptadores) entre Gemma-3 1B y Qwen-3 1.7B. Según la model card, el diseño combina el cuerpo MLP de Gemma con la atención y la cabeza de Qwen, proyectados y alineados al tamaño oculto de Gemma. La atención se reorganiza en 4×256 cabezas al estilo Gemma (head_dim 128), con 16 cabezas de atención y 8 KV heads. Emplea el tokenizador y la plantilla de chat de Gemma-3. La variante Q incorpora RoPE scaling basado en YaRN con ratio 1:* desde max_position_embeddings = 242.144, y una lógica de fusión actualizada para fusión por capas y alineamiento de embeddings posterior a la fusión.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una pequeña ronda posterior a la fusión (8 pasos) para favorecer el realineamiento de embeddings, y unos 256 pasos de SFT con TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. El marco de entrenamiento fue TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. El modelo forma parte del marco teórico Discrepancy Calculus (DISC) del autor, una aproximación de teoría de la medida para analizar la brecha entre el comportamiento esperado y el observado del modelo. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones.
- Razonamiento paso a paso (stepwise reasoning), con plantilla de chat que incluye etiquetas think y reasoning_step en el prompt de ejemplo.
- Resolución de problemas matemáticos, dado el entrenamiento con MathInstruct.
- Capacidad conversacional multi-turno gracias al entrenamiento con ultrachat_200k.
- Ventana de contexto muy amplia (242.144 tokens declarados) mediante RoPE scaling YaRN.
- Uso como base para SFT o RLHF adicional.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación en fusión de modelos: el modelo sirve como caso de estudio reproducible de fusión de pesos entre dos familias (Gemma y Qwen), útil para investigadores que estudian técnicas de merge y alineamiento de embeddings.
- Experimentos de contexto largo: con una ventana declarada de 242.144 tokens, puede emplearse para probar técnicas de RoPE scaling y evaluar el comportamiento en tareas de recuperación dentro de contexto extenso.
- Asistente conversacional en inglés para prototipos: el entrenamiento con ultrachat_200k y la plantilla de chat de Gemma permiten integrarlo en demos de chat multi-turno de bajo coste computacional.
- Resolución de problemas matemáticos básicos: el SFT con MathInstruct lo hace adecuado para experimentos de razonamiento aritmético paso a paso en entornos de investigación.
- Base para ajuste fino adicional: al ser un modelo de ~1B parámetros en safetensors y con licencia OSL-3.0, puede servir como punto de partida para SFT o RLHF en tareas específicas.
- Evaluación de marcos teóricos: útil para validar experimentalmente las hipótesis del Discrepancy Calculus (operador de discrepancia, jump sets, ghost imprinting) en un modelo pequeño y controlable.
- Despliegue en hardware modesto para pruebas: su tamaño permite inferencia en GPU de consumo, adecuado para laboratorios que necesitan un modelo ligero para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 2 GB para los pesos (~1.000 millones de parámetros); en cuantización de 8 bits, en torno a 1 GB; en 4 bits, alrededor de 0,5-0,7 GB (estimación a partir del número de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers (safetensors) y text-generation-inference según los tags del Hub; no se documentan variantes GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qemma-Q1.7B | ~1.000 M | 242.144 tokens (declarado) | OSL-3.0 | Hugging Face (2455 descargas) |
| Qwen/Qwen3-1.7B | ~1.700 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| google/gemma-3-1b-it | ~1.000 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |

El modelo se sitúa entre sus dos progenitores en número de parámetros y hereda el tokenizador de Gemma-3. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Riesgo de alucinación: la propia model card advierte de que el modelo puede alucinar.
- No apto para decisiones críticas: el autor lo desaconseja explícitamente para usos safety-critical, médicos, legales o financieros.
- Solo inglés: el modelo está etiquetado únicamente para el idioma inglés.
- Validación escasa: 0 likes y sin benchmarks publicados; el rendimiento real no está verificado de forma independiente.
- Licencia OSL-3.0: es una licencia de código abierto con obligaciones de reciprocidad; conviene revisar sus términos antes de uso comercial.
- Contexto declarado no verificado: la ventana de 242.144 tokens procede de la configuración de RoPE scaling, pero no hay evidencia publicada de que el modelo mantenga calidad en contextos tan largos.
- Fusión experimental: al ser una fusión de pesos entre arquitecturas distintas, pueden aparecer comportamientos impredecibles no documentados.
- Restricciones de los modelos base: deben respetarse las licencias de Qwen3-1.7B y Gemma-3-1b-it además de la del propio modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma-3-1b-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
