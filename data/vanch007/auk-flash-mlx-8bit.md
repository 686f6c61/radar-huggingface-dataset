# vanch007/AuK-Flash-MLX-8bit

## Resumen

AuK-Flash-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo tencent/AuK-Flash, un sistema de texto a voz y edición de habla desarrollado originalmente por Tencent. La conversión la mantiene vanch007 y está pensada para ejecutarse en Apple Silicon mediante la librería MLX y el repositorio mlx-AuK. El modelo resuelve dos tareas: síntesis de voz con clonación zero-shot a partir de un audio de referencia y edición de habla, es decir, modificar un audio existente siguiendo instrucciones en lenguaje natural.

La arquitectura combina un transformer de edición denominado Flux2Edit (1,65 GB en este repositorio) con un VAE BigVGAN-Flow en bf16, y requiere además un codificador semántico externo basado en Qwen2.5-Omni-3B-Thinker. El pipeline completo ocupa aproximadamente 3,2 GB para los pesos de este repositorio más 7,46 GB del codificador semántico. Es relevante ahora porque permite ejecutar localmente en Mac un sistema de TTS y edición de voz de alta fidelidad con una penalización mínima en calidad frente a los pesos bf16 originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de edición Flux2Edit + VAE BigVGAN-Flow + codificador semántico Qwen2.5-Omni-3B-Thinker |
| Parámetros totales | No disponible (pesos del transformer: 1,65 GB; VAE en bf16; codificador semántico externo de 3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (group size 64) en capas lineales de los bloques del transformer; resto en bf16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT para los archivos del repositorio; el pipeline completo es solo para investigación por la Qwen Research License del codificador semántico |
| Formato de pesos | safetensors (dit.safetensors, vae.safetensors) en formato MLX |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas: un transformer de edición Flux2Edit que procesa las instrucciones y el audio de referencia, un VAE BigVGAN-Flow que decodifica la representación latente a forma de onda, y un codificador semántico Qwen2.5-Omni-3B-Thinker que extrae las características del audio de entrada. La cuantización a 8 bits se aplica únicamente a las capas lineales dentro de los bloques del transformer (group size 64), manteniendo el resto de componentes en bf16. Los pesos se derivaron de la conversión bf16 de mlx-community/AuK-Flash-bf16.

El muestreo utiliza 4 pasos fijos sin CFG (classifier-free guidance). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Una innovación destacable es la capacidad de edición de habla mediante instrucciones en lenguaje natural, además de la clonación zero-shot de voz. El autor advierte que la cuantización introduce una diferencia del 2,8 % (L2 relativo) en un paso del transformer respecto a los pesos originales.

## Capacidades

- Síntesis de voz (text-to-speech) con clonación zero-shot a partir de un audio de referencia.
- Edición de habla: modificación de audios existentes siguiendo instrucciones en lenguaje natural.
- Soporte multilingüe limitado a chino e inglés.
- Muestreo determinista con 4 pasos fijos y sin CFG, lo que reduce el coste computacional.
- Ejecución local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (el modelo es de audio, no de texto generativo general).

## Casos de uso

- Clonación de voz para doblaje local: el modelo genera voz con el timbre de un audio de referencia, útil para prototipos de doblaje en inglés o chino sin depender de servicios en la nube.
- Edición de locuciones: modificar un audio existente (cambiar una palabra, ajustar el tono) mediante instrucciones en texto, adecuado para retoques de podcast o audiolibros.
- Accesibilidad y lectura de textos: convertir documentos en inglés o chino a audio en un Mac, aprovechando la ejecución local y la privacidad de los datos.
- Investigación en síntesis de voz: el pipeline permite experimentar con clonación zero-shot y edición de habla en entornos académicos, dado que la licencia del codificador semántico restringe el uso a investigación.
- Generación de voces para prototipos de videojuegos o aplicaciones: crear muestras de voz rápidas en local para pruebas de concepto antes de contratar un servicio de TTS comercial.
- Evaluación comparativa de cuantización: el repositorio sirve para medir el impacto de la cuantización 8-bit frente a bf16 en tareas de TTS, con métricas de WER/CER ya publicadas por el autor.

## Benchmarks y rendimiento

Evaluación con 20 prompts de clonación zero-shot (10 en inglés, 10 en chino) de Seed-TTS-Eval, misma semilla, transcritos con Qwen3-ASR 1.7B:

| Métrica | bf16 | 8-bit |
|---|---|---|
| Tasa de error de palabras (inglés) | 0,00 % | 0,00 % |
| Tasa de error de caracteres (chino) | 0,46 % | 1,38 % |
| Factor de tiempo real (un Mac, orientativo) | 0,98 | 0,76 |

El autor señala que la muestra de 20 clips es pequeña y que no se compararon la similitud de hablante ni las tareas de edición. Un paso del transformer difiere de los pesos originales en un 2,8 % (L2 relativo).

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 3,2 GB para los pesos de este repositorio más 7,46 GB del codificador semántico Qwen2.5-Omni-3B-Thinker, es decir, en torno a 11 GB en total.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; el autor no especifica un modelo concreto de chip.
- No está pensado para GPU NVIDIA: el formato es MLX, exclusivo de Apple Silicon.
- Opciones de despliegue: librería MLX con el repositorio vanch007/mlx-AuK; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,76 en 8-bit y 0,98 en bf16 (orientativo, medido en un Mac no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuK-Flash-MLX-8bit | Transformer 1,65 GB + codificador 3B | No disponible | WER inglés 0,00 %, CER chino 1,38 % | MIT (repo); pipeline solo investigación | Hugging Face, MLX |
| tencent/AuK-Flash (bf16 original) | No disponible | No disponible | WER inglés 0,00 %, CER chino 0,46 % | No disponible | Hugging Face |
| mlx-community/AuK-Flash-bf16 | No disponible | No disponible | Base de la cuantización | No disponible | Hugging Face |

No se dispone de datos de otros modelos de TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Los dígitos arábigos dentro de texto chino se leen mal con frecuencia; se recomienda escribir los números con letras.
- La evaluación se limita a 20 clips; la similitud de hablante y las tareas de edición no se compararon.
- El pipeline completo es solo para investigación debido a la Qwen Research License (no comercial) del codificador semántico Qwen2.5-Omni-3B-Thinker, aunque los archivos del repositorio sean MIT.
- Los archivos subidos antes del 27 de noviembre de 2026 eran inutilizables (no contenían bloques del transformer); hay que borrar cualquier descarga anterior.
- Solo soporta chino e inglés.
- Exclusivo de Apple Silicon (MLX); no hay soporte documentado para CUDA.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- La cuantización 8-bit degrada la tasa de error de caracteres en chino (de 0,46 % a 1,38 %).

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/AuK-Flash-MLX-8bit
- Modelo base: https://huggingface.co/tencent/AuK-Flash
- Conversión bf16: https://huggingface.co/mlx-community/AuK-Flash-bf16
- Codificador semántico: https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-bf16
- Repositorio de código: https://github.com/vanch007/mlx-AuK
- X (Twitter) del autor: https://x.com/vanchYe
- Perfil del autor: https://huggingface.co/vanch007
