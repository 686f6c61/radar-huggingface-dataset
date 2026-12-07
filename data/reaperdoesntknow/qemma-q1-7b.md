# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo experimental de generación de texto creado por el desarrollador independiente reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un híbrido construido mediante fusión de pesos (weight-level merge) entre Google Gemma-3-1b-it y Qwen3-1.7B, sin uso de adaptadores. El resultado es un transformer de aproximadamente 1.000 millones de parámetros efectivos (999.891.712 según safetensors) que combina el cuerpo y MLP de Gemma-3 con atención de estilo Qwen, proyectada y alineada al tamaño oculto de Gemma.

El modelo se presenta como una propuesta de investigación dentro del marco teórico propio del autor, denominado Discrepancy Calculus (DISC), y ha recibido un ajuste supervisado (SFT) orientado a seguir instrucciones y razonamiento paso a paso. Incorpora RoPE scaling de tipo Yarn con una relación 1:* declarada sobre una longitud máxima de 242.144 posiciones, aunque esta cifra debe tratarse con cautela dado que el modelo base Gemma-3-1b tiene un contexto nativo mucho menor.

Es relevante ahora por su carácter poco convencional: los merges entre arquitecturas distintas (Gemma y Qwen) son raros y técnicamente delicados, y el modelo documenta un proceso de alineación de embeddings posterior a la fusión. No obstante, carece de benchmarks publicados y su uso está pensado para investigación, no para producción crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (cuerpo/MLP Gemma-3 + atención estilo Qwen, alineado a hidden size de Gemma) |
| Parametros totales | 999.891.712 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | declarada hasta 242.144 posiciones mediante Yarn RoPE scaling (relación 1:*); valor no verificado |
| Tipos de cuantizacion | no disponible (repo en safetensors bfloat16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 8,1 GB |
| Descargas | 2.231 |
| Fecha de creacion | 2025-11-10 |

## Arquitectura y entrenamiento

La arquitectura es un híbrido a nivel de pesos. El backbone procede de Gemma-3-1b (26 capas, hidden 1.152, MLP 6.912), mientras que la atención sigue el estilo de Qwen, reorganizada a las 4×256 cabezas de Gemma con head_dim=128, hidden=2.048, intermediate_size=6.144, 16 cabezas de atención y 8 cabezas KV, sobre 28 capas ocultas declaradas. El tokenizador y la plantilla de chat son los de Gemma-3. La fusión se realizó con proyección y alineación de embeddings, y el autor menciona una actualización de la "fusion logic" para permitir fusión por capas y alineación de embeddings posterior a la fusión.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda corta de post-fusión de 8 pasos para realinear embeddings, y unos 256 pasos de SFT con TIGER-Lab/MathInstruct más ultrachat_200k. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se documenta RLHF ni DPO. La innovación declarada es el marco DISC (Discrepancy Calculus) y el uso de Yarn RoPE scaling, si bien no se aportan métricas que validen el contexto extendido.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento paso a paso mediante SFT sobre MathInstruct (etiquetas think para trazas de razonamiento).
- Resolución de problemas matemáticos básicos derivada del dataset de entrenamiento.
- Seguimiento de instrucciones multi-turno (formato de chat Gemma-3).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de razonamiento con etiquetas think; sin visión ni audio (a pesar de heredar del linaje Gemma-3, no se documenta soporte multimodal).

## Casos de uso

- Investigación sobre fusión de modelos: sirve como caso de estudio reproducible de merge entre arquitecturas distintas (Gemma y Qwen) para estudiar alineación de embeddings y atención.
- Experimentación con marcos teóricos: útil para validar o refutar las hipótesis del marco DISC sobre "jump sets" y "ghost imprinting" en entornos controlados.
- Generación de texto en inglés para prototipos: adecuado para pruebas de concepto de chatbots simples donde no se requiera alta fiabilidad.
- Razonamiento matemático elemental: puede emplearse en demos de resolución paso a paso de problemas aritméticos o algebraicos sencillos.
- Base para SFT/RLHF posterior: al ser un modelo pequeño (~1B) y con licencia OSL-3.0, puede servir de punto de partida para ajustes finos académicos.
- Evaluación comparativa de tokenizadores: permite estudiar el comportamiento del tokenizador Gemma-3 sobre un cuerpo de atención Qwen en tareas de generación.
- Docencia y divulgación: ejemplo práctico de cómo se construye un modelo híbrido mediante merge de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~2 GB para los pesos (1B parámetros) más overhead de activaciones y KV cache; en la práctica, 4-6 GB en GPU para contextos moderados.
- En cuantización de 8 bits: ~1,2-1,5 GB; en 4 bits: ~0,7-1 GB (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; RTX 3060/4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta endpoints_compatible), potencialmente llama.cpp/Ollama si se generan GGUF (no publicados).
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q1.7B | ~1B | declarado 242.144 (no verificado) | OSL-3.0 | Hugging Face | Híbrido Gemma+Qwen, sin benchmarks |
| google/gemma-3-1b-it | ~1B | 32.768 | Gemma Terms | Hugging Face | Base instruct oficial, benchmarks publicados |
| Qwen/Qwen3-1.7B | 1,7B | 32.768 (extensible) | Apache 2.0 | Hugging Face | Modelo oficial con benchmarks y tool calling |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community | Hugging Face | Alternativa oficial con contexto largo |

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real es desconocido y no debe asumirse comparable a los modelos base.
- Riesgo elevado de alucinación: el autor lo advierte explícitamente y el ajuste SFT es muy corto (~256 pasos).
- El contexto declarado de 242.144 posiciones mediante Yarn RoPE scaling no está validado empíricamente; podría degradar la calidad en secuencias largas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No apto para decisiones críticas: el autor excluye usos médicos, legales, financieros o de seguridad.
- Licencia OSL-3.0: permite uso comercial pero impone obligaciones de copyleft sobre distribuciones del software; conviene revisar compatibilidad antes de integrar en productos propietarios.
- El merge entre arquitecturas distintas puede introducir inestabilidades numéricas o comportamientos erráticos no documentados.
- No hay versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.
- Proyecto de un solo autor sin revisión por pares; el marco DISC no cuenta con validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (paper): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma-3-1b-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
