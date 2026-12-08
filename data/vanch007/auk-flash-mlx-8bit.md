# vanch007/AuK-Flash-MLX-8bit

## Resumen

AuK-Flash MLX 8-bit es una conversión cuantizada a 8 bits del modelo tencent/AuK-Flash, un sistema de texto a voz y edición de voz desarrollado originalmente por Tencent. La conversión la mantiene el usuario vanch007 y está pensada para ejecutarse sobre Apple Silicon mediante el framework MLX. El modelo resuelve dos tareas principales: la síntesis de voz zero-shot con clonación de timbre a partir de un audio de referencia y la edición de voz, es decir, la modificación de fragmentos de audio existentes conservando la identidad vocal del hablante.

La arquitectura combina un transformer de difusión denominado Flux2Edit (el componente generativo principal), un VAE de audio BigVGAN-Flow para la decodificación a forma de onda y un codificador semántico externo basado en Qwen2.5-Omni-3B-Thinker, que aporta la representación del contenido y de la referencia de voz. El muestreo se realiza en 4 pasos fijos sin classifier-free guidance, lo que reduce el coste computacional de la inferencia.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de síntesis y edición de voz de última generación en hardware de consumo Apple sin GPU dedicada; por otro, conviene advertir de que la licencia MIT de este repositorio no cubre el pipeline completo, ya que el codificador semántico Qwen2.5-Omni-3B-Thinker está bajo licencia de investigación de Qwen, lo que restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion Flux2Edit + VAE BigVGAN-Flow + codificador semantico Qwen2.5-Omni-3B-Thinker |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (group size 64) en las capas lineales de los bloques del transformer; resto en bf16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT para los archivos del repositorio; el codificador Qwen2.5-Omni-3B-Thinker usa Qwen Research License (no comercial) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se organiza como un pipeline de tres etapas. El codificador semántico Qwen2.5-Omni-3B-Thinker (7,46 GB en bf16) procesa el texto de entrada y el audio de referencia para extraer una representación compartida de contenido e identidad vocal. Sobre esa representación opera el transformer Flux2Edit, cuyos pesos ocupan 1,65 GB y que aplica un proceso de difusión con 4 pasos fijos de muestreo y sin classifier-free guidance. Finalmente, el VAE BigVGAN-Flow en bf16 convierte la salida latente del transformer en la forma de onda final.

La cuantización se aplicó únicamente a las capas lineales internas de los bloques del transformer, con tamaño de grupo 64, manteniendo el resto de componentes en bf16. Los pesos se derivaron de la conversión mlx-community/AuK-Flash-bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original. Es importante señalar que la versión publicada el 12 de septiembre de 2026 quedó reemplazada el 27 de noviembre de 2026: los archivos anteriores no contenían bloques del transformer por un error del script de cuantización, que guardó un modelo inicializado aleatoriamente. Cualquier descarga previa a esa fecha debe eliminarse.

## Capacidades

- Síntesis de voz zero-shot con clonación de timbre a partir de un audio de referencia de pocos segundos.
- Edición de voz: modificación de fragmentos de audio preservando la identidad del hablante.
- Generación multilingüe limitada a chino e inglés.
- Control de duración de la generación mediante el parámetro gen_seconds.
- Reproducibilidad mediante semilla (seed) fija en el muestreo.
- Ejecución nativa en Apple Silicon a través de MLX.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes; el modelo es específicamente de audio.
- No se documentan capacidades de visión ni de audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Clonación de voz para doblaje de contenido breve: con un audio de referencia de pocos segundos, el modelo genera una locución en la voz del hablante original, lo que resulta adecuado para prototipos de doblaje en inglés y chino sobre un Mac.
- Edición de locuciones ya grabadas: permite corregir o sustituir fragmentos de una grabación manteniendo el timbre del hablante, útil en postproducción de pódcast y vídeo donde no se puede volver a citar al locutor.
- Generación de voces para prototipos de asistentes conversacionales: el modelo puede producir respuestas habladas con una identidad vocal fija definida por referencia, lo que facilita pruebas de experiencia de usuario antes de contratar un servicio de TTS comercial.
- Investigación en síntesis de voz: al ser una implementación MLX de un modelo reciente, sirve para estudiar el comportamiento de la cuantización a 8 bits en pipelines de difusión de audio comparando contra la versión bf16.
- Accesibilidad y lectura de textos: generación de audio en inglés o chino a partir de texto con una voz personalizada, ejecutable localmente sin enviar datos a servicios en la nube.
- Desarrollo de herramientas de audio offline para macOS: al no requerir GPU dedicada ni conexión, encaja en aplicaciones de escritorio que necesitan TTS o edición de voz con privacidad de datos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye una comparación controlada bf16 frente a 8 bits sobre 20 prompts de clonación de Seed-TTS-Eval, lo que lo convierte en un banco de pruebas útil para estudiar la degradación por cuantización en modelos de audio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la comparación entre la versión bf16 y la cuantizada a 8 bits sobre 20 prompts de clonación zero-shot (10 en inglés y 10 en chino) de Seed-TTS-Eval, con la misma semilla y transcripción mediante Qwen3-ASR 1.7B:

| Metrica | bf16 | 8 bits |
|---|---|---|
| Tasa de error de palabra en ingles | 0,00 % | 0,00 % |
| Tasa de error de caracter en chino | 0,46 % | 1,38 % |
| Factor de tiempo real (un Mac, indicativo) | 0,98 | 0,76 |

El autor advierte que la muestra de 20 clips es pequeña y que no se compararon la similitud de hablante ni las tareas de edición. Un paso del transformer difiere de los pesos originales en un 2,8 % en norma L2 relativa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de audio.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos del transformer cuantizado ocupan 1,65 GB y el VAE en bf16 se suma a esa cifra; el codificador semántico Qwen2.5-Omni-3B-Thinker añade 7,46 GB. En total, el pipeline completo requiere del orden de 10 GB de memoria, aunque la cifra exacta de pico no está publicada.
- Hardware objetivo: Apple Silicon con MLX. No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en equipos Apple con memoria unificada de 16 GB o superior; con 8 GB el margen es muy ajustado por el codificador semántico.
- Opciones de despliegue: el repositorio oficial vanch007/mlx-AuK con la librería mlx, más soundfile, numpy, torch, torchaudio, transformers, qwen-omni-utils y huggingface_hub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el factor de tiempo real medido es 0,76 en la versión de 8 bits y 0,98 en bf16, sobre un Mac no especificado y con carácter indicativo. Un valor inferior a 1 implica generación más rápida que el tiempo real del audio producido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuK-Flash MLX 8-bit (esta ficha) | no disponible | no disponible | zh, en | MIT en el repo; pipeline no comercial por Qwen Research License | Hugging Face, MLX |
| tencent/AuK-Flash (bf16 original) | no disponible | no disponible | zh, en | no disponible en la informacion proporcionada | Hugging Face |
| mlx-community/AuK-Flash-bf16 | no disponible | no disponible | zh, en | no disponible en la informacion proporcionada | Hugging Face, MLX |
| Qwen2.5-Omni-3B-Thinker | 3B (aproximado por el nombre) | no disponible | no disponible | Qwen Research License (no comercial) | Hugging Face, MLX |

No se dispone de datos de benchmarks comparativos frente a otros sistemas de TTS como F5-TTS, CosyVoice o XTTS en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia MIT de este repositorio no habilita el uso comercial del pipeline completo: el codificador Qwen2.5-Omni-3B-Thinker está bajo Qwen Research License, de carácter no comercial. Cualquier despliegue en producción debe revisarse legalmente.
- Los dígitos arábigos dentro de texto en chino se leen mal con frecuencia; se recomienda escribir los números con letras.
- Solo se soportan chino e inglés; no hay evidencia de calidad en otras lenguas.
- La evaluación publicada se limita a 20 clips de clonación; no se compararon similitud de hablante ni tareas de edición entre bf16 y 8 bits, por lo que la degradación real en esos aspectos es desconocida.
- La versión anterior de los pesos (dit_8bit.safetensors) era inservible por un error del script de cuantización; deben eliminarse las descargas anteriores al 27 de noviembre de 2026.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos, prosodia incorrecta o contenido no presente en la referencia, especialmente en pasos de difusión con pocas iteraciones.
- Sesgos de hablante: al derivar de un modelo entrenado principalmente con datos en chino e inglés, la clonación puede degradarse en acentos o variedades dialectales poco representadas.
- Dependencia estricta de Apple Silicon y MLX; no hay ruta documentada para CUDA ni para servidores x86.
- El factor de tiempo real publicado corresponde a un único Mac no especificado y es meramente indicativo; el rendimiento real variará según el chip y la memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/AuK-Flash-MLX-8bit
- Modelo base original: https://huggingface.co/tencent/AuK-Flash
- Conversión bf16 de referencia: https://huggingface.co/mlx-community/AuK-Flash-bf16
- Codificador semántico: https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-bf16
- Repositorio de inferencia: https://github.com/vanch007/mlx-AuK
