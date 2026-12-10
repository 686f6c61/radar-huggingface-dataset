# playstonex/Qwen3-TTS-12Hz-1.7B-Base-MLX-8bit

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicada por el usuario playstonex. Su proposito es permitir la inferencia del modelo TTS de Qwen sobre hardware Apple Silicon (chips de la serie M) aprovechando el framework MLX, que esta optimizado para memoria unificada en macOS. El modelo original lo desarrolla el equipo Qwen de Alibaba.

La arquitectura combina un transformer denominado Talker, un modulo Code Predictor y el decodificador del tokenizador de voz Mimi, generando audio a una tasa de codec de 12,5 Hz y una frecuencia de muestreo de 24 kHz. El modelo base declara 1,7B de parametros, aunque el recuento real de tensores en safetensors asciende a 824.559.680 parametros, lo que sugiere que parte de los componentes (posiblemente el decodificador de audio) no se almacena en el checkpoint cuantizado o que la cifra comercial de 1,7B incluye componentes no contabilizados en el fichero de pesos.

Es relevante para desarrolladores que quieran ejecutar TTS de calidad en un Mac sin GPU dedicada: el repo ocupa 2,4 GB y la model card indica un tamano de aproximadamente 2,8 GB para la variante 8-bit. La licencia Apache 2.0 facilita su uso comercial. No obstante, el repo tiene cero descargas y cero likes en el momento de la consulta, y la model card referencia un modelId distinto (aufklarer/...) en los ejemplos de uso, lo que conviene verificar antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (transformer Talker + Code Predictor + decodificador del tokenizador de voz Mimi) |
| Parametros totales | 824.559.680 (segun safetensors); la model card declara 1,7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX, minmax) sobre Talker y Code Predictor |
| Idiomas soportados | en, zh, ja, ko, fr, de, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Frecuencia de muestreo de audio | 24 kHz |
| Tasa de codec | 12,5 Hz |
| Tamano del repo | 2,4 GB (model card: ~2,8 GB) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS, compuesta por un transformer principal (Talker) que modela la secuencia de tokens de audio, un Code Predictor que refina o predice los codigos acusticos, y el decodificador del tokenizador neural Mimi, que convierte los tokens discretos en forma de onda a 24 kHz. La tasa de codec de 12,5 Hz implica que cada segundo de audio se representa con aproximadamente 12,5 tokens, lo que reduce la longitud de secuencia frente a otros esquemas de tokenizacion de audio.

Esta publicacion concreta no aporta informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens de audio utilizados, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste fino supervisado. Tampoco se documenta la innovacion tecnica del entrenamiento original. La unica transformacion aplicada aqui es la cuantizacion a 8 bits con MLX (metodo minmax) sobre los modulos Talker y Code Predictor, orientada a reducir el uso de memoria en Apple Silicon manteniendo la fidelidad de sintesis.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en siete idiomas: ingles, chino, japones, coreano, frances, aleman y espanol.
- Generacion de audio a 24 kHz con una tasa de codec de 12,5 Hz.
- Inferencia nativa en Apple Silicon mediante MLX, con pesos cuantizados a 8 bits.
- Integracion con la libreria speech-swift a traves del modulo Qwen3TTS (API `synthesize`).
- Uso desde linea de comandos mediante `audio speak` con seleccion de variante (`--model 1.7b-8bit`).
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Narracion de contenido en macOS: generar locuciones para articulos, podcasts o audiolibros ejecutando el modelo localmente en un Mac con chip M, sin enviar texto a servicios en la nube.
- Accesibilidad: convertir texto de aplicaciones o documentos en voz sintetizada para usuarios con discapacidad visual, aprovechando la inferencia local y la licencia Apache 2.0 para integrarlo en productos propietarios.
- Asistentes de voz en apps de escritorio: el modulo speech-swift permite llamar a `synthesize` desde Swift, lo que facilita incorporar respuestas habladas en aplicaciones nativas de macOS.
- Prototipado rapido de interfaces conversacionales: la CLI `audio speak` permite generar ficheros WAV de prueba para validar guiones y flujos antes de construir la integracion final.
- Localizacion de contenido a siete idiomas: sintetizar el mismo texto en ingles, chino, japones, coreano, frances, aleman y espanol para maquetas de video o demos multilingues.
- Generacion de avisos y notificaciones por voz en entornos de escritorio: producir mensajes hablados bajo demanda en un Mac sin depender de conectividad ni de APIs externas.
- Investigacion en TTS sobre Apple Silicon: servir como punto de partida para medir latencia, calidad y consumo de memoria de un modelo Qwen3-TTS cuantizado en MLX frente al modelo original en otros backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la model card indica ~2,8 GB para la variante 8-bit; el repo pesa 2,4 GB. En Apple Silicon se usa memoria unificada, por lo que se recomienda al menos 8 GB de RAM en el equipo para dejar margen al sistema y al decodificador de audio.
- GPU compatibles: exclusivamente Apple Silicon (serie M1, M2, M3, M4 y posteriores) mediante MLX. No esta pensado para GPU NVIDIA ni AMD.
- GPU de consumo: si, cabe en cualquier Mac con chip M de gama basica; no aplica a tarjetas graficas discretas.
- Despliegue: libreria MLX y el modulo Qwen3TTS de speech-swift; CLI `audio speak`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y la tarea es TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-MLX-8bit (este) | 824,5 M en safetensors (declara 1,7B) | no disponible | 7 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3-TTS-12Hz-0.6B-Base-MLX-8bit | 0,6B (declarado) | no disponible | no disponible | Apache 2.0 (presumible, mismo autor base) | Hugging Face, formato MLX, ~1,3 GB |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base (original) | 1,7B | no disponible | 7 (segun este repo) | Apache 2.0 | Hugging Face, pesos sin cuantizar |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento ni especificaciones de modelos TTS alternativos. No se dispone de benchmarks que permitan comparar calidad de sintesis, latencia o MOS frente a otras familias.

## Limitaciones y advertencias

- El recuento real de parametros en safetensors (824,5 M) no coincide con la cifra declarada de 1,7B; conviene verificar que el checkpoint contiene todos los componentes esperados antes de usarlo en produccion.
- La model card usa en sus ejemplos el identificador `aufklarer/Qwen3-TTS-12Hz-1.7B-Base-MLX-8bit`, distinto del ID de este repo (`playstonex/...`); es posible que los ejemplos no funcionen tal cual y haya que ajustar el modelId.
- El repo registra cero descargas y cero likes, y fue creado y actualizado el mismo dia; no hay evidencia de uso comunitario ni de validacion independiente de la calidad de la cuantizacion.
- La cuantizacion a 8 bits puede introducir degradacion en la calidad de sintesis respecto al modelo original; no se aportan mediciones objetivas (MOS, WER) que lo cuantifiquen.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU generica sin conversion adicional.
- No se documentan sesgos linguisticos, de acento o de genero en la voz generada, ni riesgos de alucinacion en el sentido de texto; el riesgo principal es la produccion de audio defectuoso o ininteligible en entradas atipicas.
- No se detalla el contexto maximo de texto de entrada, lo que limita el diseno de pipelines con parrafos largos.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo de Qwen conviene revisar los terminos del modelo base por si imponen condiciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/playstonex/Qwen3-TTS-12Hz-1.7B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Variante 0.6B 8-bit: https://huggingface.co/aufklarer/Qwen3-TTS-12Hz-0.6B-Base-MLX-8bit
- Repositorio speech-swift: https://github.com/soniqo/speech-swift
- Guia de uso: https://soniqo.audio/guides/speak
- Documentacion: https://soniqo.audio
