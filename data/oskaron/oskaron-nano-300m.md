# Oskaron/Oskaron-Nano-300M

## Resumen

Oskaron Nano 300M es un modelo de lenguaje conversacional de pequeno tamano (298,2 millones de parametros) desarrollado por Oskaron y entrenado desde cero sobre texto web con licencias abiertas. Su proposito es ofrecer un chat multilingue funcional en seis lenguas europeas (ingles, aleman, frances, espanol, italiano y portugues) que pueda ejecutarse en un portatil convencional sin tarjeta grafica, manteniendo la privacidad de los datos al no requerir conexion a servicios externos.

El modelo emplea una arquitectura transformer de tipo Qwen3 adaptada a escala reducida, con una ventana de contexto de 2.048 tokens y pesos en formato safetensors (bf16) y GGUF. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, modificacion y redistribucion tanto de codigo como de tokenizer y pesos. La version actual es la 1.2 (hasta diciembre de 2026 denominada "Oskaron Nano 1.2").

Su relevancia radica en dos factores: por un lado, cubre un nicho poco atendido de modelos ultra pequenos con soporte real para varias lenguas europeas, donde alternativas como SmolLM2 o FloatLM estan centradas casi exclusivamente en ingles; por otro, documenta de forma explicita todas las fuentes de datos y sus licencias, lo que facilita la trazabilidad y el cumplimiento normativo en entornos corporativos y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only) |
| Parametros totales | 298.230.016 (298,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (aprox. 1.200-1.500 palabras) |
| Tipos de cuantizacion | bf16 (pesos oficiales); GGUF para llama.cpp y Ollama (cuantizaciones adicionales no detalladas) |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano, portugues |
| Licencia | Apache 2.0 (codigo, tokenizer y pesos) |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de la familia Qwen3, escalada a 298,2 millones de parametros. Se entreno desde cero (from-scratch) sobre texto web con licencias abiertas, con un volumen total de 108.000 millones de tokens de entrenamiento, una cifra notablemente inferior a la de modelos comparables como SmolLM2-360M (4 billones de tokens) o Granite 4.0 350M (aproximadamente 15 billones). Cada fuente de datos y su licencia estan documentadas por el autor.

El ajuste conversacional se realizo mediante tareas generadas por un modelo profesor abierto, incluyendo tareas de formato (vinetas, JSON, restricciones de estilo), traduccion, preguntas sobre textos, capitales y aritmetica sencilla. El modelo utiliza ChatML con los tokens `<|im_start|>` y `<|im_end|>` y no fue entrenado con mensajes de sistema. La configuracion de generacion recomendada es muestreo con temperatura 0,7, top-p 0,95 y penalizacion por repeticion de 1,1; sin esta ultima, el modelo tiende a repetir frases completas.

## Capacidades

- Generacion de texto conversacional en seis lenguas europeas con respuestas cortas y coherentes.
- Produccion de listas con vinetas, JSON simple y respuestas con restricciones de formato (por ejemplo, comenzar por una palabra concreta, evitar una palabra, usar solo mayusculas).
- Traduccion y reescritura entre los seis idiomas soportados.
- Respuesta a preguntas sobre un texto proporcionado en el contexto (hasta 2.048 tokens).
- Conocimiento factual basico (capitales, autores, datos elementales).
- Aritmetica muy limitada: acierta aproximadamente un tercio de los calculos sencillos.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de modo de razonamiento multi-paso ni de agentes.
- No soporta vision, audio ni otras modalidades.
- No fue entrenado con mensajes de sistema, por lo que no admite instrucciones de sistema en el prompt.
- Punto de partida adecuado para fine-tuning en tareas especificas.

## Casos de uso

- **Asistente local con privacidad estricta**: el modelo se ejecuta integramente en el ordenador del usuario mediante llama.cpp u Ollama, sin enviar datos a la nube. Es adecuado para entornos sanitarios, juridicos o industriales donde la informacion no puede salir de la maquina.
- **Traduccion y reescritura ligera entre lenguas europeas**: puede traducir frases y parrafos cortos entre ingles, aleman, frances, espanol, italiano y portugues, asi como reescribir textos con un tono o formato determinado, gracias a su cobertura equilibrada de las seis lenguas.
- **Generacion de JSON simple en pipelines locales**: con instrucciones claras y ejemplos en el prompt, produce estructuras JSON basicas para prototipos de extraccion de datos o clasificacion, sin necesidad de GPU.
- **Educacion y ensenanza de IA**: su tamano reducido (597 MB en bf16) y su entrenamiento desde cero documentado lo convierten en un caso de estudio accesible para cursos sobre transformers, tokenizacion y ajuste conversacional.
- **Base para fine-tuning de tareas concretas**: al estar bajo Apache 2.0 y con un repositorio ligero, sirve como punto de partida para adaptar el modelo a dominios especificos (atencion al cliente interna, clasificacion de tickets, respuestas FAQ) con recursos modestos.
- **Respuestas sobre documentos cortos**: puede responder preguntas acerca de un texto de hasta 2.048 tokens, util para resumir correos, notas o fragmentos de documentacion tecnica en local.
- **Chat integrado en aplicaciones de escritorio**: mediante la aplicacion Oskaron (instalacion con un solo comando en macOS y Windows) o la integracion con Ollama, se puede incorporar un chat funcional en herramientas de escritorio sin dependencias de red.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 600 tareas (100 por idioma) con comprobaciones automaticas: vinetas, JSON, idioma de respuesta, preguntas sobre un texto, traduccion, capitales, aritmetica, restricciones de formato y respuestas cortas. Los resultados se obtuvieron sin muestreo, con una variacion aleatoria de aproximadamente ±2 puntos.

| Modelo | Oskaron Nano | Granite 4.0 350M | SmolLM2-360M-Instruct | FloatLM 390M |
|---|---|---|---|---|
| Parametros | 298M | 352M | 362M | 392M |
| Tokens de entrenamiento | 108B | ~15T | 4T | 300B |
| Idiomas | 6 | 12 | Ingles | Ingles |
| Ingles | 75 | **82** | 54 | 21 |
| Aleman | **60** | 31 | 26 | 10 |
| Frances | **74** | 36 | 24 | 13 |
| Espanol | **67** | 41 | 30 | 13 |
| Italiano | **64** | 34 | 39 | 15 |
| Portugues | **67** | 38 | 36 | 12 |
| **Global** | **67,8** | 43,7 | 34,8 | 14,0 |

Tareas resueltas en porcentaje. El mejor valor de cada fila en negrita. FloatLM 390M es un modelo base sin entrenamiento de chat, por lo que rara vez sigue instrucciones. Los tokens de entrenamiento e idiomas de los demas modelos proceden de sus model cards.

Advertencia del autor: Oskaron Nano se entreno con el mismo tipo de tareas que comprueba este benchmark (generadas por un modelo profesor abierto). Las tareas del benchmark se eliminaron de los datos de entrenamiento, pero el resultado debe interpretarse con cautela por esta cercania entre entrenamiento y evaluacion.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de 298,2 M de parametros, los pesos en bf16 ocupan aproximadamente 597 MB. En cuantizaciones GGUF de 8 bits o 4 bits el consumo se reduce a unos 300-400 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100. El modelo no aprovecha el paralelismo de GPUs de gama alta, por lo que su uso en A100/H100 solo tiene sentido en despliegues masivos.
- **CPU**: funciona en CPU sin tarjeta grafica. En un portatil con 8 nucleos genera entre 25 y 30 tokens por segundo con llama.cpp u Ollama.
- **Opciones de despliegue**: transformers (probado con transformers 5.22.1 y torch 2.15), llama.cpp, Ollama (mediante el GGUF de `Oskaron/Oskaron-Nano-300M-GGUF`), text-generation-inference y endpoints compatibles.
- **Latencia y throughput**: aproximadamente 25-30 tokens/s en CPU de 8 nucleos; en GPU consumer la latencia es inferior al segundo por respuesta tipica, aunque el autor no publica cifras concretas de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento global (benchmark del autor) |
|---|---|---|---|---|---|
| Oskaron Nano 300M | 298M | 2.048 | 6 europeos | Apache 2.0 | 67,8 |
| Granite 4.0 350M | 352M | No disponible en la informacion | 12 | No disponible en la informacion | 43,7 |
| SmolLM2-360M-Instruct | 362M | No disponible en la informacion | Ingles | No disponible en la informacion | 34,8 |
| FloatLM 390M | 392M | No disponible en la informacion | Ingles | No disponible en la informacion | 14,0 |

Oskaron Nano destaca en el benchmark propio del autor por su cobertura multilingue equilibrada, mientras que Granite 4.0 350M obtiene mejores resultados en ingles y SmolLM2-360M-Instruct esta centrado en ingles. FloatLM 390M es un modelo base sin ajuste conversacional. Las cifras de contexto y licencia de los modelos comparables no se detallan en la informacion disponible.

## Limitaciones y advertencias

- **Conocimiento factual muy limitado**: con 298 M de parametros el modelo conoce poco y tiende a escribir frases fluidas pero falsas; no debe usarse para hechos no verificados.
- **Aritmetica deficiente**: solo acierta aproximadamente un tercio de los calculos sencillos.
- **Riesgo de alucinacion elevado**: el autor advierte explicitamente de que el modelo inventa contenido con fluidez, lo que exige supervision humana en cualquier uso en produccion.
- **Contexto corto**: 2.048 tokens (unas 1.200-1.500 palabras), insuficiente para documentos largos o conversaciones extensas.
- **Solo seis idiomas**: fuera de ingles, aleman, frances, espanol, italiano y portugues el rendimiento no esta garantizado.
- **Sin soporte de mensajes de sistema**: el modelo no fue entrenado con ellos, por lo que las instrucciones de sistema no funcionan de forma fiable.
- **Sin tool calling ni agentes**: no dispone de function calling ni de razonamiento multi-paso, lo que limita su integracion en pipelines automatizados complejos.
- **Benchmark autoevaluado**: las tareas de evaluacion son del mismo tipo que las de entrenamiento, por lo que los resultados pueden estar sobreestimados.
- **No apto para consejos medicos, legales o financieros ni para decisiones sobre personas**, segun indica el propio autor.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones adicionales, pero no exime de las obligaciones de transparencia y responsabilidad sobre los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oskaron/Oskaron-Nano-300M
- Version GGUF: https://huggingface.co/Oskaron/Oskaron-Nano-300M-GGUF
- Sitio web del autor: https://oskaron.com
- Repositorio de la aplicacion Oskaron: https://github.com/Oskaron/oskaron-app
- Contacto del autor: oskaron.ai@gmail.com
