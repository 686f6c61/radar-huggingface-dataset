# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo híbrido de generación de texto desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo MLP de Gemma-3 (1B) de Google y el mecanismo de atención y cabeza de Qwen3-1.7B. La fusión se proyecta y alinea al tamaño oculto de Gemma, sin uso de adaptadores, y después se somete a ajuste fino supervisado (SFT) para instrucciones y razonamiento paso a paso.

El modelo se distribuye en formato nativo de Hugging Face (transformers + safetensors) bajo el pipeline de text-generation, con etiquetas que indican compatibilidad con text-generation-inference y endpoints. Su licencia es Open Software License 3.0 (OSL-3.0), lo que condiciona su uso comercial.

Con algo menos de 1.000 millones de parámetros según los metadatos del Hub, es un modelo pequeño orientado a investigación y experimentación en técnicas de fusión de pesos, no al despliegue en producción de alta exigencia. La model card también lo enmarca dentro del marco teórico propietario del autor, Discrepancy Calculus (DISC), y menciona un esquema de escalado RoPE basado en YaRN.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: backbone Gemma-3 (MLP/cuerpo) + atención estilo Qwen3; fusión a nivel de pesos |
| Parámetros totales | 999.891.712 (~1,0B según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 242.144 posiciones con YaRN RoPE scaling (según model card; max_position_embeddings del modelo) |
| Tipos de cuantización | No disponible de forma explícita; pesos en safetensors, probable conversión a GGUF/bfloat16 viable |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (repo de 8,1 GB) |

Detalles arquitectónicos declarados en la model card:
- Backbone Gemma-3: 26 capas, hidden 1152, MLP 6912.
- Atención estilo Qwen reagrupada a 4×256 cabezas de Gemma (head_dim 128, hidden 2048, intermediate_size 6144, 16 cabezas de atención, 8 KV heads, 28 capas).
- Tokenizador y plantilla de chat de Gemma-3.

## Arquitectura y entrenamiento

El modelo se construye mediante fusión de pesos entre Qwen/Qwen3-1.7B y google/gemma-3-1b-it. Concretamente, se toma el cuerpo MLP y la estructura general de Gemma-3 y se combina con la atención y la cabeza de Qwen3, proyectando y alineando al tamaño oculto de Gemma. La fusión incluye lógica por capas y alineación posterior de embeddings. Esta variante "Redux" añade además una segunda fusión entre Qemma-redux y Qwen3-1.7B, junto con escalado RoPE tipo YaRN (ratio 1:1 respecto a max_position_embeddings = 242144).

El entrenamiento se realizó con TRL 0.25.0 sobre Transformers 4.57.1 y PyTorch 2.8.0. Según la tarjeta:
- ~512 pasos de warm-start con HuggingFaceH4/ultrachat_200k.
- ~8 pasos adicionales tras la fusión para realinear embeddings.
- ~256 pasos de SFT con TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k.

No se menciona RLHF ni DPO. La innovación técnica central es la fusión híbrida a nivel de pesos sin adaptadores, así como el marco DISC (Discrepancy Calculus) con el que el autor describe su metodología (operador de discrepancia, conjuntos de salto, ghost imprinting). El autor menciona además una formulación matemática propietaria ("Gap Envelope Integral") para medir discontinuidades en funciones no diferenciables, sin que se detallen resultados empíricos verificables.

## Capacidades

- Generación de texto en inglés orientada a instrucciones, con plantilla de chat de Gemma-3.
- Razonamiento paso a paso mediante modo de razonamiento con etiquetas think (la model card muestra un ejemplo de prompt con etiquetas think dentro de la plantilla).
- Seguimiento de instrucciones ajustado por SFT.
- Capacidad matemática básica gracias al entrenamiento con MathInstruct.
- Conversación multi-turno.
- Capacidad de contexto extendido hasta la longitud declarada con YaRN, aunque no se verifican resultados en rangos largos reales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modalidad de visión ni audio; aunque el base model Gemma-3-1b-it es multimodal, esta ficha no confirma soporte multimodal en Qemma-Q1.7B.
- Capacidades multilingües: limitadas a inglés según el campo language.

## Casos de uso

- Investigación sobre fusión de pesos: comparar este modelo con sus bases (Qwen3-1.7B y Gemma-3-1b-it) para estudiar cómo interactúan cuerpo MLP y atención cuando provienen de arquitecturas distintas.
- Experimentación en técnicas DISC y análisis de discontinuidades: usar el modelo como caso de estudio en el marco teórico del autor, midiendo comportamiento en puntos de salto.
- Razonamiento paso a paso en prototipos: utilizable como estudiante pequeño en pipelines de investigación sobre cadenas de razonamiento con etiquetas think.
- Educación e investigación en NLP: modelo ligero (~1B) para laboratorios que necesitan inferir en GPUs modestas y estudiar dinámicas de fine-tuning.
- Chatbot experimental de bajo coste: conversaciones cortas en inglés con plantilla de chat, útil en demos internas o pruebas de concepto.
- Fine-tuning posterior: base para SFT/RLHF adicional en tareas concretas, aprovechando que el modelo ya ha sido entrenado para instrucciones y matemáticas básicas.
- Generación asistida de código o análisis textual de nivel medio: no es un modelo especializado en código, pero puede servir en prototipos con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB de pesos más overhead de contexto y activaciones; en la práctica, entre 3 y 4 GB según longitud de contexto.
- VRAM estimada en cuantizaciones de 8 bits o 4 bits: en torno a 1-2 GB, aunque no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: RTX 3060 12GB, RTX 4070, RTX 4090, A100, H100; el modelo cabe holgadamente en cualquier GPU consumer con más de 6 GB.
- Cabe en GPU consumer: sí, incluso en GPUs de gama entrada con cuantización.
- Opciones de despliegue: transformers (según la tarjeta), text-generation-inference (etiqueta endpoints_compatible), y conversión a GGUF para llama.cpp o Ollama mediante herramientas estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qemma-Q1.7B | ~1,0B (metadatos) | 242.144 declarados con YaRN | OSL-3.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B | 32.768 nativo (hasta 131.072 con extensiones) | Apache 2.0 | Hugging Face |
| google/gemma-3-1b-it | 1B | 32.768 | Gemma Terms of Use | Hugging Face |
| Gemma-2-2B-it | 2B | 8.192 | Gemma Terms of Use | Hugging Face |

La comparativa es cualitativa: Qemma hereda la ventana nominalmente mayor gracias al escalado YaRN, pero no hay benchmarks que confirmen rendimiento efectivo. Frente a Qwen3-1.7B y Gemma-3-1b-it, sus modelos base, Qemma no ha sido evaluado publícamente con métricas estándar.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente en la model card.
- No apto para decisiones críticas: sanidad, legal, finanzas o sistemas de seguridad, según el propio autor.
- Idioma: solo inglés; no se garantiza calidad en español ni en otros idiomas.
- Licencia OSL-3.0: implica obligaciones de copyleft/reciprocidad para redistribución y uso comercial, con cláusulas distintas a Apache 2.0 o MIT; revisar compatibilidad antes de uso comercial.
- Tamaño pequeño (~1B parámetros): capacidades limitadas de razonamiento complejo, código y matemáticas avanzadas frente a modelos de mayor escala.
- Fusión por pesos entre arquitecturas distintas: puede introducir degradaciones no documentadas; no se aportan evaluaciones comparativas frente a los modelos base.
- Contexto largo nominal (242.144): la ventana efectiva con YaRN no está verificada empíricamente.
- Etiquetas think: el modelo espera el formato específico mostrado en la tarjeta; prompts fuera de plantilla pueden dar resultados erráticos.
- Repositorio grande (8,1 GB) para un modelo de 1B: probablemente contiene múltiples copias de pesos; revisar antes de descargar.
- Uso de marco teórico propietario (DISC) sin validación independiente publicada.
- No se documenta soporte de tool calling ni agentes; no asumir estas capacidades.
- Sin métricas de sesgo, toxicidad ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
