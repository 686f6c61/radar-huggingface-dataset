# Z3NN001/VoxCPM2-Castilian-Spanish

## Resumen

VoxCPM2-Castilian-Spanish es un ajuste fino (finetune) de openbmb/VoxCPM2 que desvía el acento por defecto del modelo base (latinoamericano o inglés) hacia el castellano de España, con pronunciación de /θ/ en z y c y vibrante múltiple. Lo publica Z3NN001 como derivado de VoxCPM2, una arquitectura de síntesis de voz (TTS) con clonación de voz que acepta un audio de referencia para condicionar timbre y acento.

El modelo se distribuye en dos formatos: pesos fusionados en MLX bfloat16 en la raíz del repositorio, para Apple Silicon, y el adaptador LoRA por separado para usar con el paquete PyTorch `voxcpm`. El repositorio ocupa 5,0 GB. Es una versión temprana y el propio autor la describe como una mejora clara pero no garantizada.

Su relevancia práctica es acotada: es un ajuste de acento para TTS en español peninsular con licencia Apache 2.0, útil para proyectos que necesiten voz castellana sin entrenar desde cero, pero con rendimiento dependiente de que la voz de referencia sea en español o castellano. No publica especificaciones formales de parámetros ni longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de VoxCPM2; se usa con audio VAE CausalConv1d y decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (pesos MLX fusionados); LoRA en precisión del adaptador |
| Idiomas soportados | español (es-ES); solo español probado tras el finetune |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) + adaptador LoRA |

## Arquitectura y entrenamiento

Se trata de un finetune LoRA de openbmb/VoxCPM2, un modelo de texto a voz con clonación de voz que genera audio condicionado a un audio de referencia (`ref_audio`) y texto. La arquitectura interna del modelo base no se detalla en la model card; sí aparece que la librería de inferencia es `mlx-audio` y que el pipeline incluye un `audio_vae.CausalConv1d`. Los pesos publicados en la raíz del repositorio son los pesos fusionados en MLX bfloat16, mientras que `lora/` contiene únicamente el adaptador para el paquete PyTorch `voxcpm`.

El entrenamiento se realizó sobre datos de voz que el autor atribuye al dataset CML-TTS (CC BY 4.0) y a VoxPopuli (grabaciones del Parlamento Europeo), ambos filtrados y procesados. No se informa sobre el número de pasos de entrenamiento, el dataset exacto tras el filtrado, ni si se empleó RLHF o DPO (no es habitual en TTS, pero tampoco se documenta). El detalle técnico destacable es la corrección manual de una discrepancia de padding en `mlx-audio 0.6.13`: las capas encoder de stride impar se rellenan de forma distinta al VoxCPM2 original, y la model card proporciona un parche de `CausalConv1d.__call__` que restaura el comportamiento original. Existe un bug conocido del encoder que degrada la percepción de la voz de referencia.

## Capacidades

- Síntesis de voz (texto a habla) en español peninsular con acento castellano de España.
- Clonación de voz: condiciona la salida al audio de referencia (`ref_audio`).
- Pronunciación de /θ/ en grafías z y c y vibrante múltiple en r fuerte cuando la referencia es castellana.
- Generación determinista mediante control de semilla (`mx.random.seed`), útil para reproducir intentos.
- Control de longitud mediante `max_tokens`.
- Inferencia en Apple Silicon vía MLX (formato nativo) y en el ecosistema PyTorch vía LoRA y el paquete `voxcpm`.
- No se documentan capacidades de tool calling, razonamiento ni visión; es exclusivamente TTS.
- No se ha probado su comportamiento en idiomas distintos del español tras el finetune.

## Casos de uso

- Generación de locuciones en castellano de España para audiolibros, cursos y vídeos: el modelo pronuncia z y c como /θ/ cuando la referencia es castellana, lo que evita el acento latinoamericano del modelo base.
- Clonación de voz autorizada para proyectos personales o de marca: se aporta un audio de referencia en español y el modelo mantiene el timbre y el acento deseado.
- Prototipado rápido en Mac con Apple Silicon: los pesos MLX bfloat16 permiten cargar y generar audio sin GPU CUDA ni entorno CUDA/PyTorch.
- Integración en entornos PyTorch existentes con `voxcpm`: el adaptador LoRA se carga sobre `openbmb/VoxCPM2` sin necesidad de fusionar pesos, lo que facilita el despliegue si ya se dispone del paquete.
- Accesibilidad y lectura de texto en español: conversión de texto a voz para lectores de pantalla o asistencia a personas con discapacidad visual.
- Doblaje y prototipado de contenido audiovisual con control de acento: sirve para pruebas preliminares con voces de referencia en castellano, aunque el resultado debe revisarse manualmente por las limitaciones documentadas.

## Benchmarks y rendimiento

El autor publica una evaluación propia basada en un reconocedor fonético automático que cuenta si z y c se pronuncian como /θ/. Seis frases cortas, dos intentos por frase, mismas semillas, sin selección de resultados:

| Voz de referencia | Modelo base | Este modelo |
|---|---|---|
| Voz sintética hablando castellano | 2 de 32 | 19 de 32 |
| Voz masculina hablando inglés | 1 de 32 | 19 de 32 |
| Voz sintética femenina hablando inglés | 0 de 32 | 5 de 32 |
| Voz masculina grave hablando inglés | 0 de 32 | 6 de 32 |

El autor menciona además 47 de 48 en un conjunto distinto de frases más largas usando referencia castellana, y que en 24 frases verificadas con Whisper no se cambió ninguna palabra. No se publican métricas estándar como MMLU, HumanEval o MOS; no aplican a un modelo TTS y no se han publicado resultados de benchmarks formales en la información disponible.

## Requisitos de hardware

- Repositorio de 5,0 GB con pesos MLX en bfloat16; el tamaño exacto de la VRAM/memoria unificada necesaria para inferencia no está detallado.
- Perfil de uso principal: Apple Silicon con MLX (los pesos raíz son MLX bfloat16).
- Alternativa PyTorch: `voxcpm` con openbmb/VoxCPM2 más el adaptador LoRA; no se especifican requisitos de GPU CUDA.
- No se informa explícitamente de compatibilidad con GPU consumer (RTX, etc.) ni de cuantizaciones GGUF o int8/int4.
- Opciones de despliegue documentadas: `mlx-audio` (ruta MLX) y el paquete `voxcpm` (ruta PyTorch + LoRA). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Base / ajuste | Idioma | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z3NN001/VoxCPM2-Castilian-Spanish | Finetune LoRA de VoxCPM2 | es-ES | Sí | Apache 2.0 | Hugging Face (0 descargas) |
| openbmb/VoxCPM2 | Modelo base | Multilingüe (no detallado) | Sí | Apache 2.0 | Hugging Face |
| Otros TTS en castellano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que en la información proporcionada no hay alternativas equivalentes con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El acento depende de la voz de referencia: con referencias en inglés, muchos intentos salen sin /θ/, sobre todo en frases cortas (0–6 de 32 en las pruebas del autor).
- Recomendación del autor: generar varios intentos con semillas distintas y quedarse con el mejor; usar un intento bueno en inglés como nueva referencia mejora los resultados (de 6 a 22 de 32 en voz masculina grave, de 5 a 12 en femenina).
- Puede aparecer un clic corto seguido de silencio al inicio del audio; hay que recortarlo.
- Clona la voz, no la interpretación: la emoción de la referencia solo se conserva parcialmente.
- Solo se probó español tras el finetune; no hay garantía de comportamiento en otros idiomas.
- Es una versión temprana: mejora clara pero sin garantía de calidad uniforme.
- Riesgo de uso indebido en suplantación, fraude o desinformación; el autor pide clonar solo voces con permiso y declarar que el audio es generado por IA.
- El modelo base (OpenBMB/ModelBest) tiene licencia Apache 2.0, compatible con uso comercial, pero estos pesos son una modificación independiente no afiliada a OpenBMB.
- Existe una discrepancia conocida en `mlx-audio 0.6.13` en el padding de capas encoder de stride impar que degrada la percepción de la voz de referencia; sin aplicar el parche documentado, la calidad cae.
- Riesgo de alucinación fonética o de errores de pronunciación no cuantificado más allá de la verificación con Whisper sobre 24 frases.
- Sesgos: no se documentan sesgos de género, acento o etnia en la información disponible; los datos de entrenamiento provienen parcialmente de grabaciones del Parlamento Europeo y de CML-TTS, con las sesgos que eso pueda implicar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/VoxCPM2-Castilian-Spanish
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Dataset CML-TTS: https://huggingface.co/datasets/ylacombe/cml-tts
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
