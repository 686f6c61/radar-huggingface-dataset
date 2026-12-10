# playstonex/Qwen3-TTS-12Hz-0.6B-CustomVoice-MLX-bf16

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice es un modelo de sintesis de voz (text-to-speech) desarrollado originalmente por el equipo Qwen de Alibaba, que combina un transformer generador de tokens de audio con un codec neuronal Mimi para producir voz de alta calidad. Esta ficha concreta corresponde a la conversion a formato MLX en precision bf16 realizada por el usuario playstonex, pensada para inferencia nativa en chips Apple Silicon (M1/M2/M3/M4) mediante el framework MLX de Apple.

El modelo resuelve el problema de generar voz natural y controlable en siete idiomas (ingles, chino, japones, coreano, frances, aleman y espanol) con una huella de memoria reducida: los pesos sin cuantizar ocupan aproximadamente 1,7 GB, lo que permite ejecutarlo en portatiles y equipos de sobremesa con GPU integrada de Apple. Incluye nueve voces predefinidas y control de estilo basado en instrucciones, lo que lo hace util para aplicaciones de lectura de texto, asistentes por voz y generacion de audio bajo demanda.

La relevancia actual del modelo radica en su tamano compacto (905 millones de parametros reales segun safetensors) combinado con una tasa de codec de 12,5 Hz y una frecuencia de muestreo de salida de 24 kHz, lo que reduce el coste computacional frente a sistemas TTS de mayor tamano manteniendo una fidelidad alta al no aplicar cuantizacion. Es una variante especializada en voces personalizadas (CustomVoice) frente a otras variantes del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (Talker transformer + Code Predictor + decoder del tokenizador de voz Mimi) |
| Parametros totales | 905.788.672 (0,6B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguna en este repo (pesos bf16/fp16 sin cuantizar) |
| Idiomas soportados | en, zh, ja, ko, fr, de, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 1,8 GB |
| Frecuencia de muestreo de salida | 24 kHz |
| Tasa de codec | 12,5 Hz |
| Voces predefinidas | 9 (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric, dylan) |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice |

## Arquitectura y entrenamiento

La arquitectura Qwen3-TTS se compone de tres bloques principales: un transformer denominado Talker que genera tokens de audio a partir del texto de entrada, un modulo Code Predictor que refina la secuencia de tokens y un decoder del tokenizador de voz Mimi que convierte esos tokens en forma de onda a 24 kHz. La tasa de codec de 12,5 Hz implica que cada segundo de audio se representa con aproximadamente 12,5 tokens, lo que reduce la longitud de secuencia frente a codecs de mayor frecuencia y aligera la carga del transformer.

Esta publicacion concreta no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se trata de una conversion de pesos del modelo original de Qwen a formato MLX en bf16, sin cuantizacion, orientada a maximizar la fidelidad de la sintesis en hardware Apple. No se documentan innovaciones adicionales de decodificacion especulativa ni attention linear en la informacion disponible.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en siete idiomas: ingles, chino, japones, coreano, frances, aleman y espanol.
- Generacion de audio a 24 kHz con codec a 12,5 Hz.
- Seleccion entre nueve voces predefinidas (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric, dylan).
- Control de estilo basado en instrucciones (instruction-based style control), segun la model card.
- Inferencia nativa en Apple Silicon mediante MLX.
- Integracion con el modulo Qwen3TTS del proyecto speech-swift y con la CLI `audio speak`.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Lectura de articulos y documentos en voz alta: el modelo convierte texto plano en audio a 24 kHz con voces naturales, adecuado para aplicaciones de accesibilidad en macOS e iOS gracias a su ejecucion local con MLX.
- Asistentes de voz en aplicaciones de escritorio: la CLI `audio speak` permite generar respuestas habladas en tiempo de ejecucion sin depender de servicios en la nube, con seleccion de voz por parametro (`--speaker ryan`).
- Generacion de audiolibros y podcasts: la combinacion de nueve voces y control de estilo por instrucciones permite asignar voces distintas a personajes o secciones y ajustar el tono.
- Localizacion de contenido multimedia: al cubrir siete idiomas, el modelo puede doblar o narrar contenido en ingles, chino, japones, coreano, frances, aleman y espanol desde una unica instalacion.
- Prototipado de interfaces conversacionales: desarrolladores que trabajan con Swift pueden integrar el modulo `Qwen3TTSModel` en apps nativas y probar variantes de voz sin infraestructura adicional.
- Generacion de avisos y notificaciones habladas en dispositivos Apple: el tamano de 1,7 GB permite empaquetar el modelo en entornos de escritorio y portatiles con memoria unificada.
- Investigacion en TTS: al ser pesos bf16 sin cuantizar, sirve como referencia de maxima fidelidad para comparar con variantes cuantizadas del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,7 GB para los pesos en bf16, mas overhead de inferencia (no cuantificado en la model card).
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX.
- GPU NVIDIA (A100, H100, RTX 4090) no son el objetivo de esta conversion MLX; para esos entornos habria que usar los pesos originales de Qwen en otro formato.
- Cabe en GPU de consumo de Apple con memoria unificada de 8 GB o superior, segun el tamano de pesos indicado.
- Opciones de despliegue: MLX, el modulo Qwen3TTS de speech-swift y la CLI `audio speak`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice (MLX bf16, esta ficha) | 0,6B (905,8M reales) | no disponible | 7 | Apache 2.0 | safetensors MLX |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (original) | 0,6B | no disponible | 7 | Apache 2.0 | no disponible en esta busqueda |
| Otras variantes Qwen3-TTS del mismo autor | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo se ejecuta en hardware Apple Silicon mediante MLX; no es portable a CUDA sin conversion adicional.
- Al no estar cuantizado, el consumo de memoria es mayor que el de variantes cuantizadas del mismo modelo base.
- No se documentan sesgos especificos ni tasas de alucinacion para esta variante.
- La calidad de la sintesis en idiomas distintos del ingles y el chino no esta cuantificada en la model card.
- El control de estilo por instrucciones puede comportarse de forma distinta segun el idioma y la voz elegida; no hay evaluacion publicada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base original de Qwen antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- No se documentan limitaciones de longitud de contexto para el texto de entrada.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/playstonex/Qwen3-TTS-12Hz-0.6B-CustomVoice-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Guia de uso: https://soniqo.audio/guides/speak
- Documentacion: https://soniqo.audio
- Repositorio GitHub: https://github.com/soniqo/speech-swift
