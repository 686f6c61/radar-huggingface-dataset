# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo de lenguaje de tipo híbrido publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) y alojado en Hugging Face. Se construye fusionando a nivel de pesos dos modelos abiertos: el cuerpo MLP de Gemma-3 (1B) y la atención de Qwen-3 (0.6B), proyectando y alineando las dimensiones ocultas a la arquitectura de Gemma-3. El resultado se somete después a un ajuste supervisado (SFT) orientado a instrucciones y razonamiento paso a paso.

El modelo tiene 999.891.712 parámetros (aproximadamente 1B), una arquitectura de 26 capas con dimensión oculta de 1152 y MLP de 6912, y atención estilo Qwen reorganizada en 4 cabezas de 256 dimensiones. Incluye RoPE scaling de tipo YaRN con ratio 1:1 respecto a `max_position_embeddings`. El repositorio ocupa 8,0 GB y se distribuye en formato safetensors, con licencia OSL-3.0.

Su relevancia es limitada pero ilustrativa: se trata de un experimento de fusión de pesos entre dos familias de modelos (Gemma y Qwen) con entrenamiento posterior mínimo (alrededor de 512 pasos de warm-start y 256 pasos de SFT), lo que lo convierte en un caso de estudio de técnicas de merge y alineación de embeddings más que en un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reorganizada en 4 cabezas de 256 dimensiones |
| Parametros totales | 999.891.712 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (usa RoPE scaling YaRN 1:1 respecto a `max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors |
| Tokenizer | Gemma-3 tokenizer con plantilla de chat propia (`chat_template.jinja`) |
| Modelo base | reaperdoesntknow/Qemma-redux |
| Librería | transformers |
| Tamaño del repositorio | 8,0 GB |
| Descargas | 2.290 |
| Likes | 1 |
| Creado | 2025-11-09 |
| Actualizado | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo es una fusión a nivel de pesos (sin adaptadores) entre Gemma-3 (1B) y Qwen-3 (0.6B). El diseño toma el cuerpo MLP y el backbone de Gemma-3 y sustituye la atención por la de Qwen, reorganizada para encajar en las 4 cabezas de 256 dimensiones de Gemma. Las proyecciones se alinean a la dimensión oculta de Gemma-3. Sobre esta base se aplica RoPE scaling de tipo YaRN con ratio 1:1 respecto a `max_position_embeddings`, y se actualiza la lógica de fusión para permitir fusión por capa y alineación de embeddings posterior a la fusión.

El entrenamiento es muy ligero: aproximadamente 512 pasos de warm-start sobre `HuggingFaceH4/ultrachat_200k`, una ronda corta de post-fusión de 8 pasos para favorecer la realineación de embeddings, y alrededor de 256 pasos de SFT sobre `TIGER-Lab/MathInstruct` combinado con `HuggingFaceH4/ultrachat_200k`. No se documenta RLHF ni DPO. El autor enmarca el modelo dentro de su marco teórico "Discrepancy Calculus" (DISC), una propuesta matemática propia sobre operadores de discrepancia y conjuntos de salto en funciones no diferenciables; esta parte es una elaboración conceptual del autor y no una técnica de entrenamiento estándar verificable.

## Capacidades

- Generación de texto en inglés con plantilla de chat basada en etiquetas de rol (`<|user|>`, `<|assistant|>`).
- Razonamiento paso a paso mediante etiquetas think en la plantilla de chat, orientado por el SFT sobre MathInstruct y UltraChat.
- Seguimiento de instrucciones básico, adquirido en las ~256 iteraciones de SFT.
- Resolución de problemas matemáticos elementales, dado el conjunto MathInstruct empleado en el ajuste.
- Conversación multi-turno en inglés, limitada por la ventana de contexto no documentada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autónomo más allá del formato de razonamiento paso a paso.
- No se documentan capacidades de visión, audio ni multimodalidad, pese a que el backbone Gemma-3 las admite en su versión original.
- Capacidad multilingüe: solo inglés declarado.

## Casos de uso

- Investigación sobre fusión de pesos entre familias de modelos: el modelo sirve como referencia reproducible para estudiar cómo se comporta un merge Gemma-3 + Qwen-3 con alineación de embeddings por capa y RoPE scaling YaRN.
- Experimentos de SFT ligero: con ~256 pasos de ajuste sobre MathInstruct y UltraChat, el modelo es un banco de pruebas para evaluar cuánto razonamiento se transfiere con presupuestos de entrenamiento muy reducidos.
- Generación de respuestas conversacionales en inglés para prototipos de chatbot: la plantilla de chat con etiquetas de rol permite integrarlo en pipelines de `transformers` con `AutoModelForCausalLM`.
- Evaluación de técnicas de realineación de embeddings: la ronda de post-fusión de 8 pasos está diseñada específicamente para medir el efecto de la realineación tras el merge.
- Docencia y divulgación sobre arquitecturas híbridas: al combinar atención de Qwen con MLP de Gemma en un modelo de ~1B, es útil para explicar cómo se construyen y alinean bloques de distintas familias.
- Base para ajuste posterior (SFT/RLHF): el autor lo declara explícitamente como punto de partida para experimentos adicionales de ajuste, no como modelo final de producción.
- Pruebas de inferencia en entornos con recursos limitados: con ~1B de parámetros en bfloat16, cabe en GPUs de consumo para experimentación cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos (999.891.712 parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5-2 GB; en 4 bits, alrededor de 1-1,5 GB (no se publican variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está claramente orientado a GPUs de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con 4 GB o más.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (método documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (`endpoints_compatible`). No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-GEI | ~1B (999.891.712) | No disponible (YaRN 1:1) | OSL-3.0 | Hugging Face, safetensors | Merge Gemma-3 1B + Qwen-3 0.6B, SFT ligero |
| Gemma-3 1B (Google) | ~1B | No disponible en esta ficha | Términos de Gemma | Hugging Face | Modelo original del backbone; soporta multimodalidad |
| Qwen-3 0.6B (Alibaba) | ~0,6B | No disponible en esta ficha | Apache 2.0 (según familia Qwen-3) | Hugging Face | Modelo original de la atención fusionada |
| Qemma-redux | No disponible | No disponible | OSL-3.0 | Hugging Face | Modelo base directo de Qemma-GEI |

No se dispone de datos de benchmarks comparativos publicados para Qemma-GEI frente a estos modelos.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor lo advierte explícitamente en la model card.
- No apto para decisiones críticas: el autor lo excluye de usos sanitarios, legales, financieros o de seguridad.
- Entrenamiento muy limitado: ~512 pasos de warm-start y ~256 pasos de SFT, lo que implica una cobertura estrecha de dominios y estilos.
- Solo inglés: no hay soporte multilingüe declarado.
- Longitud de contexto no documentada: aunque se aplica RoPE scaling YaRN 1:1, no se especifica la ventana efectiva, lo que dificulta planificar despliegues con contexto largo.
- Licencia OSL-3.0: es una licencia de software libre con cláusulas de copyleft y obligaciones de distribución; conviene revisar su compatibilidad antes de uso comercial o de integrarla en productos propietarios.
- Fusión experimental: al combinar pesos de dos familias distintas con proyecciones y realineación de embeddings, el comportamiento puede ser inestable fuera de los dominios de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Marco teórico DISC: las afirmaciones sobre "Discrepancy Calculus" y "Ghost Imprinting" provienen del autor y no cuentan con validación independiente en la información disponible.
- No se documentan variantes cuantizadas oficiales ni recetas para motores de inferencia distintos de `transformers` y TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base (Qemma-redux): https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor / Convergent Intelligence LLC: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
