# OppaAI/OmniRice-0.1-E4B-GGUF

## Resumen

OmniRice-0.1-E4B es un prototipo experimental de OppaAI que empaqueta en un unico archivo GGUF un cerebro de lenguaje Gemma 4 E4B y una voz de sintesis Irodori-TTS, junto con una voz por defecto original incrustada como tensor de embedding. El objetivo es demostrar que un asistente de voz puede "pensar y hablar" desde un solo artefacto de pesos, sin ficheros de audio de referencia ni servicios externos. La version 0.1 no incluye entrenamiento ni ajuste fino: los pesos de Gemma 4 E4B y de Irodori-TTS son los originales de sus respectivos autores, simplemente reagrupados en un GGUF con la voz por defecto incrustada.

El proyecto es relevante para quien explore despliegue local de asistentes conversacionales con salida de audio, pero su estado es muy incipiente: no se ha publicado el motor de inferencia necesario (OmniRice.cpp), las etiquetas de entrega de Irodori no estan verificadas de extremo a extremo y el repositorio no contiene archivos de pesos en el momento de redactar esta ficha (tamano 0.0 GB). El model card menciona un modelo base `google/gemma-4-E4B-it`, cuyo identificador no aparece confirmado fuera de esta fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Empaquetado GGUF que combina un LLM base (Gemma 4 E4B) y un modulo de texto a voz (Irodori-TTS) en un solo archivo; el motor de inferencia previsto es OmniRice.cpp |
| Parametros totales | no disponible (el nombre indica E4B, sin cifra oficial publicada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion tipo Q4_K_M mencionada en los ejemplos de uso (etiqueta `i1-Q4_K_M`); se planifica una cuantizacion GSQ-RCO para dispositivos tipo Jetson, aun no publicada |
| Idiomas soportados | Salida de voz en ingles y japones; el cerebro Gemma 4 reconoce mas idiomas en texto segun el autor, pero la sintesis de voz solo esta en en/ja |
| Licencia | Apache-2.0 (con componentes de terceros MIT y Apache-2.0; ver NOTICE) |
| Formato de pesos | GGUF (archivo unico con tensores del cerebro y de la voz) |

## Arquitectura y entrenamiento

No hay entrenamiento ni ajuste fino propio. OmniRice 0.1 es un reempaquetado: el cerebro (Gemma 4 E4B) redacta la respuesta e incluye etiquetas de entrega para la voz; la boca (Irodori-TTS) convierte el texto etiquetado en audio. La voz por defecto es una voz original creada especificamente para el proyecto e incrustada como tensor de embedding, de modo que el modelo "habla" sin audio de referencia. El motor OmniRice.cpp, aun en desarrollo (primero en Python y despues en C++), separa las etiquetas de entrega del texto socializable, enruta los tensores de Gemma a libllama y los de Irodori a libspeech (ambos sobre ggml) y reproduce la sintesis.

Puntos tecnicos destacables y pendientes: el particionado de tensores entre dos runtimes ggml dentro de un mismo GGUF; la verificacion extremo a extremo de las etiquetas de entrega (no confirmada en 0.1); la cuantizacion GSQ-RCO para dispositivos pequenos (planteada, no entregada); y la clonacion de voz local que genera un `*.voice.gguf` a partir de un wav de referencia, sin subirlo a ningun servidor. No se han publicado datos de dataset, numero de tokens, RLHF/DPO ni detalles de entrenamiento porque no los hay en esta version.

## Capacidades

- Generacion de texto conversacional multi-turno mediante el cerebro Gemma 4 E4B.
- Sintesis de voz integrada (texto a habla) en ingles y japones con una voz por defecto basada en embedding.
- Clonacion de voz local a partir de un archivo wav de referencia, con la opcion de guardar el embedding como `*.voice.gguf` y usarlo despues.
- Modo solo texto (`--no-voice`) que emplea unicamente el cerebro.
- Etiquetas de entrega (delivery tags) dirigidas a Irodori-TTS, aun sin verificar de extremo a extremo.
- Entrada por microfono prevista (`--mic`, con push-to-talk/VAD) o por texto escrito.
- Idiomas: comprension de texto en varios idiomas segun el autor; salida de voz limitada a ingles y japones.

## Casos de uso

- Asistente de voz local en escritorio: el archivo GGUF unico junto con OmniRice.cpp permitiria conversar por microfono sin enviar audio a servicios externos, util para entornos con requisitos de privacidad estrictos.
- Pruebas de concepto de sintesis de voz en lengua japonesa: es una de las dos salidas soportadas y sirve para validar calidad de Irodori-TTS en esos idiomas antes de desplegar en produccion.
- Evaluacion de la clonacion de voz local: generar embeddings propios desde un wav de referencia y comparar latencia y naturalidad frente a la voz por defecto.
- Integracion en prototipos de dispositivo embebido tipo Jetson: el tamano E4B se ha elegido pensando en dispositivos pequenos y el autor planea una cuantizacion GSQ-RCO especifica (aun no publicada).
- Investigacion sobre empaquetado de modelos multimodales en GGUF: el repositorio es un artefacto de referencia para estudiar como conviven tensores de lenguaje y de audio en un unico contenedor.
- Modo solo texto para tareas de generacion rapida: con `--no-voice` se evita cargar la parte de voz y se usa unicamente el cerebro Gemma, apto para pruebas de razonamiento en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano indicado (E4B) y la cuantizacion Q4_K_M mencionada, cabe previsiblemente en GPU de consumo, pero no hay medicion publicada.
- GPU recomendadas: no disponible; el autor apunta a dispositivos pequenos (tipo Jetson) como objetivo futuro, sin datos de rendimiento.
- Compatibilidad con GPU de consumo: plausible segun la etiqueta `i1-Q4_K_M`, sin confirmacion empirica.
- Despliegue: **requiere el motor OmniRice.cpp** (en desarrollo). No funciona en llama.cpp, Ollama ni LM Studio estandar porque esos runtimes no cargan los tensores de voz de Irodori.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Rol | Empaquetado | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OmniRice-0.1-E4B | LLM + TTS en un GGUF | Un solo GGUF (brain + voice + embedding de voz) | Apache-2.0 | Prototipo, sin motor de inferencia publicado | Version 0.1, sin benchmarks |
| Gemma 4 E4B (base) | LLM de texto | Un solo GGUF estandar | Segun Google | Publicado por Google | Solo texto, sin voz |
| Irodori-TTS | TTS | Modelo separado | Proyecto original | Publicado por sus autores | Solo voz, sin cerebro LLM |
| Llama.cpp / Ollama con LLM + TTS externo | LLM + TTS en dos procesos | Varios archivos | Segun cada componente | Ampliamente disponible | Requiere orquestacion manual, no empaquetado unico |

Dentro de la categoria "asistente de voz empaquetado en un solo archivo", no se conocen alternativas directas publicadas; la comparativa se hace frente a la pieza por separado.

## Limitaciones y advertencias

- Prototipo 0.1: el autor declara explicitamente que falta entrenamiento, ajuste fino y verificacion end-to-end de las etiquetas de entrega de Irodori.
- No existe todavia un binario de OmniRice.cpp publicado; el repositorio es un artefacto de pesos/prototipo, no un modelo listo para usar.
- Tamaño del repositorio: 0.0 GB, sin archivos de pesos visibles en el momento de la ficha.
- No funciona en llama.cpp, Ollama ni LM Studio estandar.
- Salida de voz limitada a ingles y japones; la comprension de texto adicional no esta garantizada en esta version.
- Sin benchmarks publicados; no es posible estimar calidad ni rendimiento con datos.
- Riesgo de alucinacion propio de un LLM de ese tamano, agravado por la falta de evaluacion.
- Restricciones eticas: la voz por defecto es original y no debe presentarse como clon de una persona real; no se permite impersonacion ni clonacion sin consentimiento.
- La cuantizacion GSQ-RCO para dispositivos pequenos esta planificada, no entregada.
- Uso comercial: la licencia Apache-2.0 lo permite, pero los componentes de terceros (MIT y Apache-2.0) deben respetarse segun el NOTICE.
- Recomendado no usar en produccion hasta que el motor OmniRice.cpp y la verificacion de etiquetas esten disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/OppaAI/OmniRice-0.1-E4B-GGUF
- Modelo base citado: google/gemma-4-E4B-it (sin URL directa en la informacion proporcionada)
- Irodori-TTS: no disponible
- OmniRice.cpp (motor de inferencia): no disponible
- Paper tecnico: no disponible
