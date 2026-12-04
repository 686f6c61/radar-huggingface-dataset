# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo experimental de generación de texto desarrollado por el usuario independiente reaperdoesntknow (bajo la etiqueta Convergent Intelligence LLC: Research Division). Se trata de un híbrido construido mediante fusión a nivel de pesos de dos arquitecturas distintas: el cuerpo MLP de Gemma-3-1B-it de Google y el mecanismo de atención de Qwen3-14B de Alibaba, proyectados y alineados a la dimensión oculta de Gemma. El resultado se somete después a un ajuste supervisado (SFT) orientado a razonamiento paso a paso.

El modelo se presenta como un ejercicio de investigación sobre fusión cruzada de arquitecturas, apoyado en una formulación matemática propia denominada Discrepancy Calculus (DISC) y su operador Gap Envelope Integral (GEI), que el autor describe como una herramienta para medir las discontinuidades introducidas en las fronteras de capas al fusionar dos geometrías de pesos diferentes. Incluye además escalado RoPE de tipo YaRN.

Es relevante ahora por su carácter poco convencional: no es un modelo entrenado desde cero ni un fine-tuning al uso, sino un experimento de empalme de pesos entre un modelo de 1B y otro de 14B. Conviene señalar una discrepancia importante: el recuento real de parámetros en safetensors es de 1.009.478.016 (aproximadamente 1B), coherente con el backbone Gemma-3-1B, pese a la denominación "Q14B" y a la referencia a Qwen3-14B como base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido por fusión de pesos: backbone Gemma-3 (MLP/cuerpo) + atención estilo Qwen3 proyectada a la dimensión oculta de Gemma |
| Parametros totales | 1.009.478.016 (según safetensors); el nombre comercial "Q14B" no coincide con el recuento real |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_position_embeddings = 524288 con escalado RoPE YaRN (ratio 1:*); contexto efectivo no verificado |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; sin GGUF publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | osl-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone Gemma-3 de 26 capas con hidden size 1152 y MLP de 6912, sobre el que se injerta una atención de estilo Qwen con cabezas reagrupadas a la configuración 4×256 de Gemma (head_dim=128, hidden=5120, intermediate_size=17408, 40 cabezas de atención, 8 cabezas KV y 40 capas ocultas según la model card). El tokenizador y la plantilla de chat son los de Gemma-3. La fusión se realiza a nivel de pesos, sin adaptadores, con proyección y alineación de embeddings posterior a la fusión. Esta variante añade escalado RoPE basado en YaRN con max_position_embeddings de 524288.

El entrenamiento consiste en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda corta de post-fusión de 8 pasos para favorecer la realineación de embeddings, y unos 256 pasos de SFT con TIGER-Lab/MathInstruct más ultrachat_200k. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se documenta RLHF ni DPO. El autor menciona una actualización de la lógica de fusión para permitir fusión por capas y alineación de embeddings posterior.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento paso a paso, con plantilla de chat que emplea etiquetas think y marcadores de paso de razonamiento.
- Resolución de problemas matemáticos, apoyada por el ajuste sobre MathInstruct.
- Ayuda y análisis de código según la model card (uso previsto: "code/help, analysis").
- Seguimiento de instrucciones multi-turno gracias al ajuste sobre ultrachat_200k.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: parcial, vía razonamiento paso a paso; sin infraestructura de agentes documentada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: contexto extendido mediante YaRN; sin visión ni audio.

## Casos de uso

- Investigación sobre fusión de arquitecturas: el modelo sirve como banco de pruebas para estudiar la alineación de representaciones entre dos familias de pesos distintas y validar la formulación DISC/GEI del autor.
- Experimentos de razonamiento paso a paso en inglés: útil para comparar la calidad del razonamiento inducido por SFT sobre un backbone híbrido frente a modelos estándar del mismo tamaño.
- Generación de texto asistida en prototipos: al ejecutarse con transformers y pesos bf16 de ~1B, encaja en cuadernos y entornos de investigación para tareas de instrucción simples.
- Ajuste fino posterior (SFT/RLHF): la model card lo declara como base para ulteriores ajustes, por lo que puede emplearse como punto de partida en pipelines de TRL.
- Evaluación de contexto largo: con YaRN y max_position_embeddings de 524288, permite probar la degradación de calidad en ventanas extendidas (siempre con verificación empírica, dado que el contexto efectivo no está validado).
- Docencia y divulgación: ejemplo didáctico de empalme de pesos y de las discontinuidades que introduce en las fronteras de capas.
- No se recomienda para atención al cliente en producción, generación de código crítica ni tareas multilingües, dada su naturaleza experimental y su limitación al inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 2 GB de pesos (1.009 millones de parámetros), más overhead de activaciones y caché KV; en la práctica, entre 4 y 8 GB según longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 en contexto moderado; A100/H100 no son necesarias para el tamaño del modelo, pero facilitan pruebas de contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores.
- Opciones de despliegue: transformers (ruta oficial documentada); text-generation-inference figura en los tags; llama.cpp, Ollama y vLLM no están confirmados para esta arquitectura híbrida y requerirían conversión y validación propias.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q14B | ~1,01B (safetensors) | 524288 (YaRN, no verificado) | osl-3.0 | Hugging Face, transformers | Fusión híbrida Gemma-3-1B + atención Qwen3-14B, SFT |
| google/gemma-3-1b-it | ~1B | 32768 (según variante) | Gemma Terms of Use | Hugging Face, amplio ecosistema | Modelo base del backbone; soporte multilingüe amplio |
| Qwen/Qwen3-14B | ~14B | 32768 (extensible) | Apache 2.0 | Hugging Face, vLLM, llama.cpp | Fuente de la atención; mucho mayor y con benchmarks publicados |
| Meta Llama 3.2 1B Instruct | ~1,2B | 131072 | Llama 3.2 Community License | Hugging Face, ecosistema amplio | Alternativa de tamaño similar con benchmarks y soporte de producción |

## Limitaciones y advertencias

- Modelo experimental de investigación: no hay benchmarks publicados que respalden su calidad frente a alternativas consolidadas.
- Discrepancia entre el nombre "Q14B" y el recuento real de parámetros (~1B): conviene no asumir capacidades de un modelo de 14B.
- Riesgo de alucinación explícitamente reconocido por el autor; no apto para decisiones críticas de seguridad, médicas, legales o financieras.
- Idiomas: solo inglés; sin soporte multilingüe documentado.
- Contexto: el valor de 524288 procede de la configuración YaRN y no está validado empíricamente; el contexto efectivo puede ser muy inferior.
- Licencia OSL-3.0: permite uso comercial, pero impone obligaciones de divulgación del código fuente de las obras derivadas distribuidas; revisar compatibilidad antes de integrar en productos propietarios. Además, los términos de los modelos base (Gemma Terms of Use y licencia de Qwen) pueden imponer condiciones adicionales sobre obras derivadas.
- Arquitectura híbrida no estándar: puede no ser compatible con herramientas de inferencia optimizadas (vLLM, llama.cpp) sin trabajo de adaptación.
- Datos de entrenamiento limitados (~512 pasos de warm-start + ~256 de SFT) y sesgos no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
- Referencia teórica citada: "On the Formal Analysis of Discrepancy Calculus" (CIx, 2026; Convergent Intelligence LLC: Research Division); sin enlace público disponible en la información proporcionada.
