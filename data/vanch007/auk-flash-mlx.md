# vanch007/AuK-Flash-MLX

## Resumen

AuK-Flash MLX es la conversión a formato MLX (bf16) del modelo de síntesis de voz y edición de habla tencent/AuK-Flash, publicada por el usuario vanch007 para que funcione con su implementación mlx-AuK sobre Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de un espejo de la conversión mlx-community/AuK-Flash-bf16, distribuido con el objetivo de que el repositorio de inferencia mlx-AuK encuentre los pesos en el formato y la estructura de directorios que espera.

El modelo resuelve dos tareas relacionadas: clonación de voz zero-shot a partir de un audio de referencia y edición de habla (speech editing), es decir, modificar el contenido de un audio manteniendo la identidad vocal del hablante original. La pipeline combina un transformer Flux2Edit con fusión de capas del encoder, un VAE BigVGAN-Flow y un encoder semántico externo basado en Qwen2.5-Omni-3B-Thinker, lo que condiciona tanto los requisitos de memoria como las restricciones de licencia.

Es relevante ahora porque permite ejecutar localmente en hardware Apple Silicon un sistema de clonación y edición de voz que originalmente se distribuye en PyTorch, con un muestreo de solo 4 pasos fijos y sin CFG, y porque la model card documenta explícitamente una sustitución de archivos en noviembre de 2026 tras detectarse que la versión anterior no era una conversión real. El soporte de idiomas se limita a chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Flux2Edit (con fusión de capas del encoder) + VAE BigVGAN-Flow + encoder semántico Qwen2.5-Omni-3B-Thinker |
| Parametros totales | no disponible (pesos: dit.safetensors 3,06 GB, vae.safetensors 0,29 GB, encoder externo 7,46 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (este repo); 8-bit disponible en vanch007/AuK-Flash-MLX-8bit |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT para los pesos AuK-Flash; el encoder Qwen2.5-Omni-3B-Thinker usa Qwen Research License (no comercial), por lo que la pipeline completa es solo para investigación |
| Formato de pesos | safetensors (MLX), config.json; repo de 10,1 GB |

## Arquitectura y entrenamiento

La pipeline no es un único transformer generativo de audio, sino una composición de tres piezas. El componente principal es un transformer Flux2Edit que incorpora pesos de fusión de capas del encoder y se encarga de la generación/edición propiamente dicha; le sigue un VAE BigVGAN-Flow que convierte la representación latente en forma de onda. La tercera pieza es un encoder semántico externo, Qwen2.5-Omni-3B-Thinker en bf16, que aporta la representación lingüística y semántica del texto y del audio de referencia.

El muestreo está fijado en 4 pasos con seed configurable y sin classifier-free guidance, lo que reduce el coste de inferencia frente a esquemas de difusión con decenas de pasos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; la model card de esta conversión no los detalla y remite al modelo base tencent/AuK-Flash. La innovación técnica destacable en este repositorio es la propia conversión a MLX con pesos bf16 y la integración con el código mlx-AuK, que permite ejecutar la pipeline en Apple Silicon sin PyTorch para el transformer y el VAE.

## Capacidades

- Clonación de voz zero-shot: genera habla con la identidad vocal de un audio de referencia proporcionado en el mensaje.
- Edición de habla: modifica el contenido lingüístico de un audio preservando las características del hablante.
- Síntesis texto-a-voz condicionada por referencia, con control de duración mediante el parámetro gen_seconds.
- Salida de audio con frecuencia de muestreo devuelta por la API (wav, sr) y guardado a disco mediante save_audio.
- Generación determinista con seed fija y muestreo de 4 pasos sin CFG.
- Soporte bilingüe chino-inglés, incluyendo texto mixto con dígitos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de propósito general.
- No se documenta capacidad de visión ni de audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Clonación de voz para doblaje de contenido corto: se pasa un fragmento de referencia de pocos segundos y el texto a sintetizar; el modelo reproduce el timbre del hablante, útil para localizar vídeos entre chino e inglés sin contratar locutores.
- Edición de locuciones existentes: corregir una palabra mal pronunciada o cambiar una frase de una grabación manteniendo la voz original, lo que evita regrabar la toma completa.
- Prototipado de asistentes de voz en Mac: gracias a la conversión MLX, un desarrollador puede iterar sobre la pipeline en un portátil con Apple Silicon sin GPU dedicada ni acceso a la nube.
- Generación de audiolibros y pódcast de demostración: con un audio de referencia del narrador se pueden producir capítulos en chino o inglés de forma local, controlando la duración por fragmento con gen_seconds.
- Investigación en evaluación de TTS: el repositorio incluye un procedimiento de comprobación con 20 prompts de clonación zero-shot de Seed-TTS-Eval y transcripción con Qwen3-ASR 1.7B, replicable para medir WER y CER.
- Pruebas de accesibilidad y lectura en voz alta: sintetizar contenido textual en la voz del propio usuario a partir de una muestra grabada, ejecutándose íntegramente en local.
- Evaluación comparativa de cuantizaciones: al existir versión bf16 y 8-bit, sirve para medir el compromiso entre calidad (CER 0,46 % frente a 1,38 %) y uso de memoria.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la comprobación de la model card: 20 prompts de clonación zero-shot de Seed-TTS-Eval (10 en inglés, 10 en chino), transcritos con Qwen3-ASR 1.7B.

| Metrica | bf16 | 8-bit |
|---|---|---|
| Word error rate (inglés) | 0,00 % | no disponible |
| Character error rate (chino) | 0,46 % | 1,38 % |

El propio autor advierte que se trata de una muestra pequeña. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible, y las cifras de velocidad de la tarjeta anterior fueron retiradas por no haberse medido con este código.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos del transformer y el VAE suman unos 3,35 GB en bf16; el encoder Qwen2.5-Omni-3B-Thinker añade 7,46 GB, por lo que la pipeline completa ronda los 11 GB de pesos, más overhead de activaciones y audio.
- Hardware objetivo: Apple Silicon con MLX (el repositorio está pensado para Macs); no se documentan requisitos para GPU NVIDIA en esta conversión.
- Cabe en equipos Apple con memoria unificada de 16 GB o superior; con 8 GB es probable que no quepa la pipeline completa con el encoder semántico.
- Despliegue: exclusivamente mediante el repositorio mlx-AuK (pip install mlx soundfile numpy torch torchaudio transformers qwen-omni-utils huggingface_hub y descarga con hf download). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor retiró las cifras anteriores por no corresponder a este código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AuK-Flash MLX (este repo) | no disponible (3,35 GB transformer+VAE, encoder 7,46 GB) | no disponible | zh, en | MIT en pesos AuK; pipeline con encoder no comercial | safetensors MLX bf16 |
| tencent/AuK-Flash | no disponible | no disponible | zh, en | MIT (pesos) | PyTorch fp32 |
| mlx-community/AuK-Flash-bf16 | idénticos a este repo | no disponible | zh, en | MIT | safetensors MLX bf16 |
| vanch007/AuK-Flash-MLX-8bit | idénticos, cuantizados | no disponible | zh, en | MIT | safetensors MLX 8-bit |

No se dispone de información sobre otros modelos de clonación de voz comparables (por ejemplo, de la familia XTTS, F5-TTS o CosyVoice) en los datos proporcionados, por lo que la comparación de rendimiento con alternativas queda como no disponible.

## Limitaciones y advertencias

- La pipeline completa es solo para investigación: el encoder Qwen2.5-Omni-3B-Thinker está bajo Qwen Research License (no comercial), lo que condiciona el uso comercial aunque los pesos AuK-Flash sean MIT.
- La versión anterior de este repositorio contenía copias byte a byte de los pesos oficiales en fp32, no una conversión MLX, y el código actual no puede cargarlas; deben usarse los archivos publicados el 27 de noviembre de 2026.
- Los dígitos arábigos dentro de texto chino se leen mal con frecuencia; se recomienda escribir los números con letras.
- Solo chino e inglés; no hay soporte documentado de otros idiomas.
- La evaluación se basa en 20 prompts, una muestra pequeña; el CER chino sube de 0,46 % a 1,38 % en la versión 8-bit.
- Riesgo de alucinación y de artefactos prosódicos inherente a los sistemas TTS; no se documentan sesgos específicos de género, acento o etnia.
- Riesgo de uso indebido para suplantación de identidad: la clonación zero-shot exige consentimiento explícito del hablante y controles de acceso en producción.
- No se documentan límites de longitud de contexto ni de duración máxima de audio; gen_seconds controla la duración generada.
- Dependencia de un stack concreto (mlx, torch, torchaudio, transformers, qwen-omni-utils); no hay soporte para servidores de inferencia estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/AuK-Flash-MLX
- Versión 8-bit: https://huggingface.co/vanch007/AuK-Flash-MLX-8bit
- Conversión original de mlx-community: https://huggingface.co/mlx-community/AuK-Flash-bf16
- Modelo base: https://huggingface.co/tencent/AuK-Flash
- Encoder semántico: https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-bf16
- Código de inferencia mlx-AuK: https://github.com/vanch007/mlx-AuK
