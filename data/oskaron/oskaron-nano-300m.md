# Oskaron/Oskaron-Nano-300M

## Resumen

Oskaron Nano 300M es un modelo de lenguaje conversacional de pequeno tamano desarrollado por Oskaron, entrenado desde cero sobre texto web con licencia abierta. Con 298,2 millones de parametros, esta disenado especificamente para seis lenguas europeas (ingles, aleman, frances, espanol, italiano y portugues) y para ejecutarse en un portatil convencional sin tarjeta grafica. Su propuesta de valor es la transparencia: cada fuente de datos y su licencia estan documentadas, y el modelo se distribuye bajo Apache 2.0.

La arquitectura sigue el linaje Qwen3 (tag `qwen3` en el repositorio), con una ventana de contexto de 2.048 tokens, lo que lo situa en el segmento de modelos ultraligeros orientados a tareas cortas: respuestas breves, listas, JSON simple, traduccion y reescritura. El modelo emplea un template de chat ChatML con los tokens `<|im_start|>` y `<|im_end|>`, y no fue entrenado con mensajes de sistema.

Su relevancia actual radica en dos factores. Por un lado, demuestra que es posible entrenar un modelo multilingue europeo competitivo con solo 108.000 millones de tokens, muy por debajo de los billones usados por modelos de tamano similar. Por otro, su licencia Apache 2.0 y su formato GGUF lo convierten en una opcion atractiva para despliegues locales con requisitos estrictos de privacidad y para servir como base de fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Qwen3) |
| Parametros totales | 298.230.016 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bf16 (original); GGUF disponible para llama.cpp y Ollama |
| Idiomas soportados | en, de, fr, es, it, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

Oskaron Nano 300M es un transformer decoder-only de 298 millones de parametros, alineado con la familia Qwen3 segun los tags del repositorio. El modelo fue entrenado desde cero (from-scratch) sobre 108.000 millones de tokens de texto web con licencia abierta, una cifra notablemente inferior a la de modelos comparables como SmolLM2-360M (4 billones de tokens) o Granite 4.0 350M (aproximadamente 15 billones). El autor documenta cada fuente de datos y su licencia, lo que constituye una practica poco habitual en modelos de este tamano.

El entrenamiento combina datos multilingues europeos con tareas de tipo conversacional generadas por un modelo profesor abierto, segun se desprende de la seccion de evaluacion de la model card. El template de chat es ChatML (`<|im_start|>` / `<|im_end|>`) y el modelo no fue entrenado con mensajes de sistema. La configuracion de generacion recomendada incluye temperatura 0,7, top-p 0,95 y una penalizacion de repeticion de 1,1; sin esta ultima, el modelo tiende a repetir frases completas. No se detalla en la informacion disponible si se aplicaron tecnicas de RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional breve en seis lenguas europeas.
- Respuestas en formato de listas de vinetas y JSON simple.
- Traduccion y reescritura entre los seis idiomas soportados.
- Respuesta a preguntas sobre un texto proporcionado en el contexto.
- Tareas de formato controlado: empezar por una palabra concreta, evitar una palabra, responder solo en mayusculas.
- Respuestas cortas y concisas.
- Capacidad aritmetica muy limitada (aproximadamente un tercio de calculos simples correctos).
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No dispone de vision ni audio.
- No fue entrenado con mensajes de sistema.

## Casos de uso

- Asistente local con privacidad estricta: el modelo se ejecuta integramente en el ordenador del usuario mediante llama.cpp u Ollama, por lo que los datos no salen del dispositivo. Adecuado para entornos sanitarios, legales o de investigacion con datos sensibles.
- Traduccion ligera entre lenguas europeas: con 2.048 tokens de contexto puede traducir parrafos cortos entre en, de, fr, es, it y pt, util para preprocesar contenido o para herramientas internas de bajo coste.
- Generacion de JSON simple en pipelines: el modelo produce estructuras JSON basicas que pueden validarse y consumirse en integraciones ligeras, aunque requiere validacion posterior por su tasa de error.
- Reescritura y resumen de textos cortos: ideal para reformular parrafos, generar listas de vinetas o condensar notas breves en cualquiera de los seis idiomas.
- Base para fine-tuning especifico: sus 298 millones de parametros y su licencia Apache 2.0 lo convierten en un punto de partida economico para adaptar el modelo a dominios concretos (atencion al cliente, clasificacion, extraccion) con recursos limitados.
- Docencia e investigacion: permite experimentar con tecnicas de entrenamiento, evaluacion y despliegue de LLM en hardware de consumo, con trazabilidad completa de las fuentes de datos.
- Respuesta a preguntas sobre documentos cortos: puede responder preguntas sobre un texto incluido en el contexto de 2.048 tokens, util para extraccion de informacion en fragmentos breves.
- Chatbot de escritorio sin GPU: con 8 nucleos de CPU genera entre 25 y 30 tokens por segundo, suficiente para interacciones conversacionales fluidas en un portatil.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 600 tareas (100 por idioma) con comprobaciones automaticas: vinetas, JSON, idioma de respuesta, preguntas sobre un texto, traduccion, capitales, aritmetica, empezar por una palabra, evitar una palabra, solo mayusculas y respuestas cortas. Los resultados se expresan como porcentaje de tareas resueltas, sin muestreo y con una variacion aleatoria de aproximadamente ±2 puntos.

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

Resultados por tarea (todos los idiomas): vinetas 100, JSON 100, preguntas sobre un texto 90, capitales 90, idioma de respuesta 90, traduccion 60, empezar por una palabra (dato truncado en la informacion disponible).

Advertencia del autor: Oskaron Nano fue entrenado con los mismos tipos de tareas que evalua este benchmark (generadas por un modelo profesor abierto). Aunque las tareas concretas se eliminaron de los datos de entrenamiento, las formas son las mismas, por lo que el benchmark favorece a Oskaron Nano frente a modelos que no practicaron esos formatos. Todos los modelos se ejecutaron con el mismo codigo sobre GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en bf16 (597 MB de pesos); menos de 0,5 GB en cuantizaciones GGUF de 8 bits o inferiores.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060, RTX 4090, e incluso en iGPU modernas.
- Despliegue: transformers (probado con transformers 5.22.1 y torch 2.15), llama.cpp, Ollama (via `Oskaron/Oskaron-Nano-300M-GGUF` y `Modelfile`), text-generation-inference y endpoints compatibles.
- Rendimiento en CPU: entre 25 y 30 tokens por segundo en un portatil con 8 nucleos de CPU.
- Latencia y throughput en GPU: no disponibles en la informacion proporcionada.
- Instalacion simplificada: la app de Oskaron instala llama.cpp y la interfaz de chat en la carpeta del usuario mediante un unico comando en macOS o Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Entrenamiento | Benchmark global (autor) |
|---|---|---|---|---|---|---|
| Oskaron Nano 300M | 298M | 2.048 | 6 | Apache 2.0 | 108B tokens | 67,8 |
| Granite 4.0 350M | 352M | no disponible | 12 | no disponible | ~15T tokens | 43,7 |
| SmolLM2-360M-Instruct | 362M | no disponible | Ingles | no disponible | 4T tokens | 34,8 |
| FloatLM 390M | 392M | no disponible | Ingles | no disponible | 300B tokens | 14,0 |

Oskaron Nano destaca en el benchmark propio del autor por su cobertura multilingue europea, pero conviene interpretar la comparacion con cautela: el benchmark fue disenado por el mismo autor y evalua formatos de tarea que el modelo practico durante el entrenamiento. Granite 4.0 350M obtiene mejor resultado en ingles (82 frente a 75) y soporta 12 idiomas. SmolLM2-360M-Instruct esta orientado exclusivamente al ingles. FloatLM 390M es un modelo base sin entrenamiento de chat, por lo que su baja puntuacion refleja principalmente su falta de alineacion conversacional.

## Limitaciones y advertencias

- Alto riesgo de alucinacion: con 298 millones de parametros el modelo conoce poco y a menudo produce frases fluidas pero falsas. No debe usarse para hechos sin verificacion.
- Aritmetica deficiente: acierta aproximadamente un tercio de los calculos simples.
- Contexto limitado a 2.048 tokens (aproximadamente 1.200-1.500 palabras), insuficiente para documentos largos.
- Solo soporta seis idiomas; cualquier otra lengua queda fuera de su alcance.
- No fue entrenado con mensajes de sistema, lo que limita el control del comportamiento mediante instrucciones de sistema.
- Tiende a repetir frases completas si no se aplica la penalizacion de repeticion de 1,1.
- No apto para consejos medicos, legales o financieros ni para tomar decisiones sobre personas.
- El benchmark publicado por el autor favorece al modelo por el diseno de las tareas; no debe compararse directamente con resultados de benchmarks independientes.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque al entrenarse sobre texto web abierto es probable que herede sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oskaron/Oskaron-Nano-300M
- Repositorio GGUF: https://huggingface.co/Oskaron/Oskaron-Nano-300M-GGUF
- Sitio web del autor: https://oskaron.com
- Repositorio de la app de escritorio: https://github.com/Oskaron/oskaron-app
- Contacto: oskaron.ai@gmail.com
