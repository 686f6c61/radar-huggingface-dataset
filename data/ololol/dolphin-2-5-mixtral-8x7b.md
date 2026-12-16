# ololol/dolphin-2.5-mixtral-8x7b

## Resumen

Dolphin 2.5 Mixtral 8x7B es un ajuste fino (fine-tuning) del modelo Mixtral-8x7B de Mistral AI, desarrollado por Eric Hartford (Cognitive Computations) y publicado en el Hub bajo el identificador `ololol/dolphin-2.5-mixtral-8x7b`. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 46.700 millones de parametros totales, de los cuales aproximadamente 12.900 millones se activan por token, y una ventana de contexto nativa de 32.000 tokens (el ajuste se realizo con 16.000).

El modelo se presenta como una variante "uncensored": el autor filtro los datasets de instrucciones para eliminar capas de alineamiento y sesgo, lo que produce un asistente muy obediente pero sin salvaguardas integradas. Esta orientacion lo hace relevante para investigadores que necesitan un modelo base sin rechazos para estudiar comportamiento, para tareas de generacion creativa sin restricciones o como punto de partida para aplicar capas de alineamiento propias.

La version 2.5 incorpora cambios respecto a iteraciones anteriores: se eliminaron los datasets Samantha y WizardLM, y se anadieron Synthia, OpenHermes, PureDove, Dolphin-Coder y Magicoder. El entrenamiento se realizo con qLoRA y Axolotl sobre 4 GPU A100 durante 3 dias, a 1,5 epocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Mixtral-8x7B |
| Parametros totales | 46.702.809.088 (~46,7 mil millones) |
| Parametros activos | ~12,9 mil millones por token (8 expertos, top-2 routing) |
| Longitud de contexto | 32.000 tokens nativos; ajuste realizado con 16.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato de pesos safetensors; cuantizaciones GGUF/AWQ no documentadas en la ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch); tamano del repo 186,8 GB |
| Requiere `trust_remote_code` | Si |
| Formato de prompt | ChatML (`<|im_start|>`, `<|im_end|>`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Mixtral-8x7B: ocho bloques de expertos por capa con enrutamiento top-2, de modo que cada token activa dos expertos. Esto permite un rendimiento cercano a un modelo denso de ~47B con un coste computacional de inferencia mas proximo a un modelo de ~13B. El ajuste se realizo con qLoRA (cuantizacion de 4 bits en el adaptador) usando el framework Axolotl, sobre 4 GPU A100 durante 3 dias y 1,5 epocas.

Los datos de entrenamiento combinan ocho datasets publicos de instrucciones: `ehartford/dolphin`, `jondurbin/airoboros-2.2.1`, `ehartford/dolphin-coder`, `migtissera/Synthia-v1.3`, `teknium/openhermes`, `ise-uiuc/Magicoder-OSS-Instruct-75K`, `ise-uiuc/Magicoder-Evol-Instruct-110K` y `LDJnr/Pure-Dove`. El autor destaca una fuerte carga de datos de programacion (Dolphin-Coder y Magicoder) y senala que el modelo no ha sido ajustado con DPO, por lo que puede requerir refuerzo explicito en el system prompt para seguir instrucciones de formato. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta por dataset.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Programacion: el autor indica que el modelo es especialmente competente en codigo, con entrenamiento intensivo en datasets de codigo (Dolphin-Coder, Magicoder OSS y Evol-Instruct).
- Resolucion de problemas de matematicas y logica derivados de Airoboros y Synthia.
- Conversacion multi-turno con contexto de hasta 32.000 tokens (16.000 durante el ajuste).
- Cumplimiento de instrucciones muy alto (comportamiento "obediente"), sin capas de rechazo.
- Capacidad de seguir formatos estructurados y system prompts detallados.
- No se documenta soporte de tool calling, function calling, modo "thinking", vision ni audio en la informacion disponible.
- Multilingue: solo ingles declarado; no hay evidencia de capacidades en castellano u otros idiomas.

## Casos de uso

- **Investigacion sobre alineamiento y seguridad**: el modelo sirve como base sin censura para estudiar comportamientos de rechazo, sesgo y cumplimiento, comparando respuestas antes y despues de aplicar capas de alineamiento propias.
- **Generacion de codigo en pipelines internos**: su entrenamiento con Magicoder y Dolphin-Coder lo hace adecuado para tareas de autocompletado, generacion de tests y refactorizacion en entornos controlados donde no se requiere filtrado de contenido.
- **Asistente de desarrollo con contexto largo**: los 32.000 tokens permiten cargar repositorios o ficheros extensos en el prompt para tareas de analisis de codigo y explicacion de modulos completos.
- **Generacion creativa sin restricciones**: escritura de ficcion, guiones o role-playing donde los modelos alineados suelen rechazar tematicas sensibles; el modelo mantiene coherencia en conversaciones largas.
- **Prototipado de agentes conversacionales**: como base para construir asistentes con system prompts muy detallados, aprovechando su alta obediencia a instrucciones (aunque sin tool calling nativo documentado).
- **Destilacion y generacion de datos sinteticos**: util para producir datasets de instrucciones en ingles que luego se filtran y se usan para entrenar modelos mas pequenos.
- **Evaluacion comparativa de MoE**: referencia practica para medir el rendimiento de arquitecturas MoE frente a densas en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un ejemplo cualitativo de resolucion de un problema LeetCode en Kotlin mediante `ollama run dolphin-mixtral`, sin metricas numericas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en precision completa (bf16/fp16) los ~46,7B parametros requieren aproximadamente 93-95 GB de VRAM, lo que exige multiples GPU. En cuantizacion de 8 bits, ~47 GB; en 4 bits (GPTQ/AWQ/GGUF Q4), ~24-27 GB.
- **GPU recomendadas**: 2x A100 80GB o 2x H100 80GB para precision completa; una A100 80GB o H100 80GB para cuantizacion de 8 bits; una RTX 4090 (24 GB) o RTX A6000 (48 GB) para cuantizacion de 4 bits con contexto reducido.
- **Consumer GPU**: cabe en una RTX 4090 con cuantizacion de 4 bits y contexto moderado; en GPUs de 16 GB o menos no es viable en configuraciones practicas.
- **Opciones de despliegue**: vLLM, TGI, llama.cpp (con GGUF), Ollama (la model card menciona explicitamente `ollama run dolphin-mixtral`), Transformers con `trust_remote_code=True`. El autor indica que se requiere `trust_remote_code`.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dolphin 2.5 Mixtral 8x7B | ~46,7B totales / ~12,9B activos | 32k | Apache 2.0 | Fine-tuning sin censura de Mixtral-8x7B |
| Mixtral-8x7B Instruct (Mistral AI) | ~46,7B totales / ~12,9B activos | 32k | Apache 2.0 | Base oficial con alineamiento y salvaguardas |
| Dolphin 2.2.1 Mixtral 8x7B | ~46,7B totales | 32k | Apache 2.0 | Version anterior del mismo autor; datasets distintos (incluia Samantha y WizardLM) |
| Llama 3 70B Instruct | ~70B densos | 8k | Licencia Llama 3 | Mayor tamano y menor contexto nativo; alineamiento estricto |

La ventaja principal frente a Mixtral-8x7B Instruct es la ausencia de rechazos y una mayor obediencia; la desventaja es la falta de salvaguardas y de ajuste DPO. Frente a Dolphin 2.2.1, la version 2.5 mejora la cobertura de codigo con Magicoder y Dolphin-Coder.

## Limitaciones y advertencias

- **Modelo sin censura**: el autor filtro los datos para eliminar alineamiento y sesgo; el modelo cumplira peticiones eticas y no eticas por igual. Es imprescindible aplicar una capa de alineamiento propia antes de exponerlo como servicio.
- **Riesgo de alucinacion**: como todo LLM sin DPO, puede inventar hechos, citas o APIs; no hay datos de evaluacion de fidelidad.
- **Solo ingles**: no se garantiza calidad en castellano ni en otros idiomas.
- **Contexto efectivo**: aunque la ventana nativa es de 32k, el ajuste se hizo con 16k, por lo que el rendimiento puede degradarse mas alla de esa longitud.
- **Sin tool calling documentado**: no se menciona soporte de function calling ni agentes multi-paso; el autor lo incluye en planes futuros para Dolphin 3.0.
- **Licencia Apache 2.0**: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- **Requiere `trust_remote_code`**: implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.
- **Sin benchmarks**: no hay metricas publicadas que permitan comparar objetivamente su rendimiento.
- **Repo de gran tamano**: 186,8 GB, lo que complica el almacenamiento y la distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ololol/dolphin-2.5-mixtral-8x7b
- Blog del autor sobre Dolphin 2.5 Mixtral: https://erichartford.com/dolphin-25-mixtral-8x7b
- Blog del autor sobre modelos sin censura: https://erichartford.com/uncensored-models
- Discord de Cognitive Computations: https://discord.gg/tCMkMDDHwm
- Framework Axolotl: https://github.com/OpenAccess-AI-Collective/axolotl
- Mistral AI (autores de Mixtral-8x7B): https://mistral.ai/
- Patrocinador Convai: https://www.convai.com/
- Apoyo al autor: https://ko-fi.com/erichartford
