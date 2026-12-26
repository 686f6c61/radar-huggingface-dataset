# Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yashini v0.1 es un modelo de text-to-speech (TTS) extremadamente compacto publicado por Suarify, orientado a la sintesis de voz en Singlish, Manglish, malayo, mandarin y situaciones de code-switching. El modelo se distribuye unicamente como un archivo ONNX de 1.998.267 bytes (aproximadamente 2 MB), lo que representa un 78,4% menos de tamano que la version Yashini v1 de 9 MB del mismo autor.

Genera audio mono a 24 kHz e incorpora un frontend en Python que procesa el texto antes de la inferencia (romanizacion del tamil y enrutado por reglas de pronunciacion malayas, normalizacion, etc.) y aplica ecualizacion posterior a la sintesis. La propuesta principal es ofrecer una voz TTS de calidad razonable con un peso minimo, adecuada para despliegues en dispositivos con recursos muy limitados o entornos donde el tamano del artefacto es critico.

La relevancia actual radica en su publicacion bajo licencia Apache-2.0 sin necesidad de token ni acceso privado, y en el soporte explicito de code-switching entre ingles, malayo, mandarin y tamil. El tamil debe considerarse experimental: se romaniza y se procesa con reglas de pronunciacion malayas, y queda fuera de la comprobacion de tiempos de 60 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor compacto con bloques decoder de pesos de baja precision calibrados (detalles de arquitectura no disponibles) |
| Parametros totales | No disponible (tamano del archivo ONNX: 1.998.267 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS) |
| Tipos de cuantizacion | Pesos de baja precision en bloques decoder (esquema exacto no disponible) |
| Idiomas soportados | Ingles (Singlish), malayo (Manglish/malayo), mandarin, tamil (experimental); tags adicionales: en, ms, zh, ta |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`kuih-tts-2m-yashini-0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo se compone de un predictor compacto que aprendio timing, pitch y energia a partir de 800 prompts, junto con bloques decoder cuyos pesos se han calibrado a baja precision. El frontend en Python se encarga del preprocesamiento de texto (romanizacion del tamil, reglas de pronunciacion, normalizacion) y de la ecualizacion posterior a la sintesis. La salida es audio mono a 24 kHz.

En cuanto al entrenamiento, la model card indica que el predictor compacto vio 60 prompts adicionales de tamil, aunque el tamil se considera experimental. No se detallan el numero total de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La validacion reportada es de tipo temporal: los 60 inputs de validacion generaron audio finito y no silencioso, con una diferencia media absoluta de duracion del 3,50% respecto al modelo original; esta comprobacion no mide pronunciacion ni naturalidad.

## Capacidades

- Sintesis de voz (TTS) mono a 24 kHz a partir de texto.
- Soporte de Singlish, Manglish, malayo y mandarin.
- Soporte de code-switching entre los idiomas anteriores (por ejemplo, frases que mezclan ingles, malayo y mandarin).
- Tamil experimental: el texto en escritura tamil se romaniza y se procesa con reglas de pronunciacion malayas.
- Control de prosodia mediante parametros: `--pitch` (semitones), `--range` (variacion de pitch) y `--speed` (velocidad).
- Opciones de ecualizacion post-sintesis: `match`, `bright` y `off`.
- Frontend en Python para preprocesamiento de texto y ecualizacion.
- No dispone de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Asistentes de voz locales en dispositivos con recursos limitados: con un ONNX de ~2 MB, el modelo puede integrarse en moviles, Raspberry Pi o navegadores para leer respuestas sin depender de la nube.
- Aplicaciones de atencion al cliente en Singapur y Malasia: el soporte de code-switching Singlish/Manglish/malayo/mandarin permite leer respuestas que mezclan idiomas de forma natural, habitual en esos mercados.
- Sistemas de navegacion o avisos por voz en vehiculos: las opciones de pitch, range y speed permiten ajustar la prosodia para mensajes cortos y repetitivos; el bajo tamano facilita el despliegue embebido.
- Accesibilidad y lectura de pantalla: sintetizar contenido de aplicaciones o paginas en varios idiomas y con code-switching, donde el modelo ligero reduce el consumo de memoria.
- Generacion de locuciones para prototipos, demos y pruebas de interfaz en desarrollo: la licencia Apache-2.0 y la ausencia de token permiten uso inmediato en pipelines de CI o entornos de prueba.
- Educacion de idiomas: generar ejemplos auditivos de pronunciacion malaya, mandarina o Singlish para ejercicios de escucha, con la advertencia de que el tamil es experimental.
- Experimentacion con TTS extremadamente compacto: util como referencia para investigacion en cuantizacion de pesos y destilacion de predictores de prosodia, dado el reportado 78,4% de reduccion de tamano frente a la v1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reporta una validacion temporal: 60 inputs de validacion generaron audio finito y no silencioso, con una diferencia media absoluta de duracion del 3,50% respecto al modelo original. Esta metrica no evalua pronunciacion ni naturalidad.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos ONNX ocupan ~2 MB, por lo que la inferencia cabe en CPU y en cualquier GPU consumer. La memoria efectiva depende de las dependencias de Python y del runtime, no del modelo en si (el tamano indicado excluye diccionarios de pronunciacion, dependencias y memoria de ejecucion).
- GPU recomendadas: no requiere GPU; es funcional en CPU. Cualquier GPU consumer (integrada o dedicada) sirve sin restricciones.
- Cabe en GPU consumer: si, en todas las gamas actuales, al ser un modelo de ~2 MB.
- Opciones de despliegue: el repositorio proporciona un frontend en Python con `synth.py` y `requirements.txt`; el archivo es ONNX, de modo que puede ejecutarse con ONNX Runtime. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un TTS).
- Dependencias: `python -m pip install -r requirements.txt` y `python -m spacy download en_core_web_sm`, lo que anade peso de runtime mas alla del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 2MB · Yashini v0.1 | ONNX de ~2 MB (1.998.267 bytes) | No aplica (TTS) | Singlish, Manglish, malayo, mandarin, tamil experimental; code-switching | Apache-2.0 | Hugging Face, acceso publico |
| Yashini v1 (Kuih TTS 9MB) | ONNX de ~9 MB | No aplica (TTS) | Similar, sin tamil explicito en el nombre | Apache-2.0 (segun el autor) | Hugging Face |
| Otros TTS open source multilingues (p. ej. Piper, Coqui XTTS) | No disponibles en la informacion proporcionada | No aplica (TTS) | No disponibles en la informacion proporcionada | No disponibles en la informacion proporcionada | No disponibles en la informacion proporcionada |

La comparativa cuantitativa con otros sistemas TTS no esta disponible en la informacion proporcionada; la unica referencia directa es la version v1 del propio modelo, con un 78,4% mas de tamano.

## Limitaciones y advertencias

- El tamil es experimental: el texto en escritura tamil se romaniza y se procesa con reglas de pronunciacion malayas, lo que puede degradar la pronunciacion real. Ademas, queda excluido de la comprobacion temporal de 60 prompts.
- La validacion reportada solo cubre duracion y generacion de audio no silencioso; no hay metricas publicas de naturalidad (MOS), inteligibilidad ni pronunciacion.
- Riesgo de errores de pronunciacion en code-switching complejo y en palabras fuera de los diccionarios de pronunciacion del frontend.
- El tamano de 1.998.267 bytes excluye diccionarios de pronunciacion, dependencias de Python y memoria de runtime: el artefacto desplegable completo es mayor que 2 MB.
- La licencia global es Apache-2.0 y permite uso comercial, pero la model card advierte de licencias upstream declaradas para ciertos recursos (por ejemplo CC BY-SA 4.0 para Wiktionary o lexicones de hokkien, y CC BY 4.0 para fuentes de cantonés), cuyos terminos aparecen en `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts`; conviene revisar esos creditos antes de un uso comercial.
- No hay datos publicados sobre sesgos, rendimiento por idioma, latencia ni throughput.
- No se documentan capacidades de streaming ni de control fino de fonemas/SSML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1
- Version original Yashini v1 (9 MB): https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio compacta: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1/resolve/main/samples/Yashini_2M.wav
- Comparativa emparejada A/B: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1/resolve/main/samples/Yashini_AB.wav
- Resultados de validacion y checksums: `validation.json` en el repositorio del modelo (https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-2mb-v0.1/blob/main/validation.json)
