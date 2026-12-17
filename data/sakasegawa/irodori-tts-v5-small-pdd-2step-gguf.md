# sakasegawa/Irodori-TTS-v5-Small-PDD-2step-GGUF

## Resumen

Irodori-TTS-v5-Small-PDD-2step-GGUF es una cuantizacion en formato GGUF del modelo de sintesis de voz Irodori-TTS-v5-Small-PDD-2step de DeNA, preparada por el usuario sakasegawa para su uso exclusivo en el runtime speech.cpp (version 0.19.0 o superior). El modelo original parte de Irodori-TTS v5-Small de Aratako, destilado mediante Parallel Decoding Distillation (PDD) a solo 2 pasos de muestreo, e incorpora el codec Semantic-DACVAE-Japanese-32dim junto con dos decodificadores destilados por DeNA a partir del decodificador original del codec.

El modelo sintetiza voz en japones a partir de texto, permitiendo controlar la voz mediante una grabacion de referencia, una descripcion textual o una voz elegida por el propio modelo, asi como dirigir la prosodia de cada fragmento mediante etiquetas escritas en el texto. Con 1.304.949.174 parametros y un enfoque de 2 pasos con guiado aprendido en el modelo, esta pensado para escenarios donde la latencia importa y el texto es corto, a costa de una calidad ligeramente inferior al modelo de 4 pasos.

Es relevante porque demuestra la portabilidad de modelos TTS modernos a entornos ligeros mediante GGUF y speech.cpp, con archivos que van de 1,22 GB (Q4_K) a 2,85 GB (F16), y porque el formato es propio de speech.cpp: no es compatible con llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con codec Semantic-DACVAE-Japanese-32dim y decodificadores destilados; destilacion PDD a 2 pasos) |
| Parametros totales | 1.304.949.174 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta parrafos de hasta un minuto como una peticion) |
| Tipos de cuantizacion | Q8_0, F16, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japones (ja) |
| Licencia | MIT (el modelo, el codec y los decodificadores destilados); Apache 2.0 para el modelo base del codec |
| Formato de pesos | GGUF (layout propio de speech.cpp 0.19.0+) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. Lo que si se documenta es el proceso de destilacion: Irodori-TTS v5-Small de Aratako fue destilado mediante Parallel Decoding Distillation (PDD) en 2 pasos de muestreo, con el guiado (guidance) aprendido dentro del modelo. El modelo se empaqueta junto al codec Semantic-DACVAE-Japanese-32dim (modelo base de Aratako) y dos decodificadores destilados por DeNA a partir del decodificador del codec, con salida a 48 kHz.

En los archivos cuantizados Q6_K, Q5_K y Q4_K, las matrices cuyas filas no son bloques completos de 256 valores se almacenan en Q8_0, y las proyecciones FFN down de los codificadores de hablante y prefijo, cuyas filas no son bloques completos de 32, se almacenan en F16. Los archivos incluyen el modelo, el codec a 48 kHz y sus dos decodificadores destilados en F32. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en japones con 2 pasos de muestreo y guiado aprendido en el modelo.
- Clonacion de voz a partir de una grabacion de referencia: se genera un archivo de voz (`speech voice`) que luego se usa en la sintesis.
- Control de la voz mediante descripcion textual (`--voice-caption`), por ejemplo "voz femenina joven, alegre y energetica".
- Seleccion de voz por parte del propio modelo (`--voice none`).
- Control de la prosodia mediante etiquetas escritas en el texto, por ejemplo `[cheerful, animated]`, y mediante instrucciones de estilo (`--instructions`).
- Continuacion de una grabacion en su misma voz.
- Procesamiento de parrafos de hasta un minuto como una unica peticion.
- Salida de audio a 48 kHz mediante el codec y los decodificadores destilados.
- Servidor HTTP con API compatible con la API de voz de OpenAI (`speech serve`).
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Atencion al cliente automatizada en japones: el modelo puede generar respuestas habladas con una voz de marca fija, clonada una sola vez a partir de una grabacion de referencia y reutilizada en cada peticion mediante `--add-voice`, con control de estilo por instrucciones para adaptar el tono al contexto.
- Asistentes de voz de baja latencia: al requerir solo 2 pasos de muestreo, es adecuado para respuestas cortas que deben llegar cuanto antes, como confirmaciones, avisos o respuestas de un asistente conversacional.
- Generacion de audiolibros y narracion de parrafos: con soporte de hasta un minuto por peticion y etiquetas de prosodia en el texto, permite narrar parrafos completos marcando cambios de tono o emocion por fragmento.
- Prototipado de voces sinteticas: la combinacion de voz descrita en palabras y voz elegida por el modelo permite explorar estilos de voz sin grabar referencias, util en demos y pruebas de concepto.
- Integracion en pipelines de produccion de audio: el servidor HTTP compatible con la API de voz de OpenAI permite sustituir un backend TTS existente sin cambiar el codigo cliente.
- Continuacion de locuciones existentes: la capacidad de continuar una grabacion en su misma voz sirve para completar o ampliar locuciones ya grabadas sin regrabar todo el material.
- Ejecucion en entornos con recursos limitados: los archivos Q4_K (1,22 GB) y Q5_K (1,35 GB) permiten desplegar el modelo en maquinas con poca memoria, algo relevante para aplicaciones de escritorio o edge.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es una medicion de tasa de error de caracteres (CER) sobre un parrafo de 30 frases cuyos fragmentos posteriores continuan el habla anterior, con la voz `none`, semillas 1 a 6, cuantizacion Q8_0 y evaluado con Qwen3-ASR 1.7B:

| Metrica | Irodori-TTS-v5-Small-PDD-2step | Irodori-TTS-v5-Small (4 pasos) |
|---|---|---|
| CER (parrafo de 30 frases, continuacion) | 19,9 % | 5,61 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el tamano de los archivos va de 1,22 GB (Q4_K) a 2,85 GB (F16), a lo que hay que sumar el codec y los decodificadores en F32 y las estructuras de ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita, pero los tamanos de archivo (1,22-2,85 GB) indican que el modelo cabe en GPU de consumo con memoria suficiente para el archivo mas los decodificadores y el estado del runtime.
- Opciones de despliegue: exclusivamente speech.cpp 0.19.0 o superior (linea de comandos `speech tts`, servidor `speech serve` con API compatible con OpenAI). No es compatible con llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-PDD-2step-GGUF (este) | 1.304.949.174 | 2 | japones | MIT | GGUF para speech.cpp |
| Irodori-TTS-v5-Small-PDD-2step (DeNA, modelo base) | no disponible | 2 | japones | no disponible | Hugging Face (formato original) |
| Irodori-TTS v5-Small (Aratako, 4 pasos) | no disponible | 4 | japones | no disponible | Hugging Face / GitHub |
| Semantic-DACVAE-Japanese-32dim (Aratako, codec) | no disponible | no aplica (codec) | japones | no disponible | Hugging Face |

El modelo de 4 pasos presenta un CER de 5,61 % frente al 19,9 % del modelo de 2 pasos en la prueba de continuacion de habla, por lo que la comparativa principal es calidad frente a latencia. No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo sintetiza japones; no se documenta soporte de otros idiomas.
- Calidad inferior al modelo de 4 pasos: suena ligeramente menos natural y arrastra palabras cuando continua una locucion larga, con un CER de 19,9 % frente a 5,61 % en la prueba de 30 frases.
- Orientado a textos cortos que deben llegar cuanto antes; no es la opcion recomendada para locuciones largas de alta calidad.
- El formato GGUF es propio de speech.cpp: no funciona en llama.cpp, LM Studio, Ollama ni otras herramientas compatibles con GGUF.
- Requiere speech.cpp 0.19.0 o superior.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia MIT para el modelo, el codec y los decodificadores destilados, con Apache 2.0 para el modelo base del codec; no se documentan restricciones adicionales para uso comercial.
- Los archivos cuantizados Q6_K, Q5_K y Q4_K mezclan precisiones (Q8_0 y F16 en matrices concretas), lo que puede afectar ligeramente a la calidad frente a Q8_0 o F16.

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-PDD-2step-GGUF
- Modelo base (DeNA): https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- Decodificadores destilados (DeNA): https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Codec base (Aratako): https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio Irodori-TTS (Aratako): https://github.com/Aratako/Irodori-TTS
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalacion de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentacion de Irodori-TTS en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/irodori-tts.md#irodori-tts-v5
- Documentacion de la linea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentacion del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
