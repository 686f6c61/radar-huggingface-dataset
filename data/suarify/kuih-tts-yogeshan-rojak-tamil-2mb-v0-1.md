# Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yogeshan v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Genera audio mono a 24 kHz para Singlish, Manglish, malayo, mandarín y situaciones de cambio de código (*code-switching*) entre estos idiomas. El modelo se distribuye como un único fichero ONNX de 1.998.395 bytes (aproximadamente 2 MB), lo que supone una reducción del 78,4 % frente a la versión original Yogeshan v1 de 9 MB.

La propuesta principal es el tamaño extremadamente reducido del predictor, pensado para despliegues con recursos muy limitados (navegador, dispositivos embebidos o servicios ligeros). El modelo conserva los bloques del decodificador con pesos de baja precisión calibrados y aprende duración, tono y energía a partir de 800 *prompts*. El tamil se incluye de forma experimental: el texto en escritura tamil se romaniza y se enruta por las reglas de pronunciación del malayo, y queda fuera de la comprobación de tiempos realizada sobre 60 entradas.

La relevancia actual radica en su combinación de licencia permisiva, formato ONNX portable y soporte de mezcla de idiomas del sudeste asiático, un nicho poco cubierto por los motores TTS comerciales habituales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Predictor compacto con bloques de decodificador de pesos de baja precisión calibrados (detalles internos no disponibles) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no maneja contexto de texto en el sentido de un LLM) |
| Tipos de cuantización | Pesos de baja precisión calibrados en el decodificador; no se detallan los formatos exactos |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh), tamil (ta, experimental) |
| Licencia | Apache-2.0 (con posibles restricciones heredadas de fuentes upstream: CC BY-SA 4.0 Wiktionary, CC BY 4.0 fuentes cantonés) |
| Formato de pesos | ONNX (fichero `kuih-tts-2m-yogeshan-0.1.onnx`, 1.998.395 bytes) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS cuya pieza característica es un predictor compacto que aprende la duración, el tono y la energía a partir de 800 *prompts*. Sobre esa señal se conservan los bloques del decodificador con pesos de baja precisión calibrados, lo que permite reducir el fichero ONNX a menos de 2 MB sin perder la estructura del decodificador original.

No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset. Sí se indica que el predictor compacto recibió 60 *prompts* adicionales de tamil, y que el tamil es experimental. El frontend en Python procesa el texto antes de la inferencia y aplica ecualización después de la síntesis. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de voz a 24 kHz mono con control de tono (semitonos), rango (variación de tono), velocidad y ecualización (modos `match`, `bright`, `off`).
- Soporte de Singlish y Manglish, incluyendo cambio de código entre inglés, malayo y mandarín dentro de una misma frase.
- Romanización de texto en escritura tamil y enrutado por reglas de pronunciación del malayo (experimental).
- Procesamiento de texto previo a la inferencia mediante un frontend en Python con dependencias como spaCy (`en_core_web_sm`).
- Ejecución local mediante ONNX runtime, sin necesidad de token de Hugging Face ni acceso privado.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Atención al cliente en Singapur y Malasia: el modelo puede sintetizar respuestas conversacionales que mezclan inglés, malayo y mandarín en una misma frase, algo habitual en centros de atención de la región.
- Anuncios y avisos en transporte público: frases cortas multilingües generadas en tiempo de ejecución con control de velocidad y ecualización para adaptarse a altavoces ambientales.
- Sistemas de megafonía en comercios: mensajes promocionales en Manglish o Singlish con cambio de código natural, desplegables en dispositivos embebidos por el tamaño reducido del ONNX.
- Integración en aplicaciones web: al ser ONNX de ~2 MB, puede cargarse en el navegador o en un servidor ligero sin gran huella de memoria, útil para avisos accesibles o lectores de pantalla.
- Prototipado de asistentes de voz regionales: permite evaluar pronunciación y naturalidad de voces singapurenses/malayas antes de invertir en modelos mayores.
- Generación de audiolibros o contenidos cortos en mandarín y malayo: control de tono y velocidad facilita ajustar el ritmo narrativo sin reentrenamiento.
- Pruebas de calidad de pronunciación tamil: aunque experimental, sirve para validar el pipeline de romanización y enrutado por reglas malayas en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de validación reportada es una comprobación de tiempos sobre 60 entradas: todas renderizaron audio finito y no silencioso, con una diferencia media absoluta de duración del 2,90 % respecto al modelo original. Esta comprobación no mide pronunciación ni naturalidad, y excluye el tamil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero ONNX ocupa ~2 MB, pero el consumo real depende del runtime ONNX, diccionarios de pronunciación, dependencias de Python y memoria de trabajo.
- GPU recomendadas: no disponibles; el modelo es lo suficientemente pequeño para ejecutarse en CPU, aunque no se especifican requisitos concretos.
- Cabe en GPU de consumo: sí, por el tamaño del fichero, aunque no hay datos de rendimiento por GPU.
- Opciones de despliegue: ONNX runtime (librería `onnx`), ejecución local con Python y `synth.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 2MB · Yogeshan v0.1 | ~2 MB (ONNX) | en, ms, zh, ta (experimental) | Apache-2.0 | ONNX | Hugging Face |
| Kuih TTS Yogeshan v1 (9 MB) | 9 MB | en, ms, zh (según la comparación del autor) | Apache-2.0 (según el autor) | no disponible | Hugging Face |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es la versión original Yogeshan v1 de 9 MB, de la que este modelo reduce el tamaño un 78,4 % con una diferencia media de duración del 2,90 % en la comprobación de 60 entradas. No se dispone de comparativas con otros motores TTS de código abierto en la información proporcionada.

## Limitaciones y advertencias

- El tamil es experimental: el texto se romaniza y se procesa con reglas de pronunciación del malayo, lo que puede producir pronunciaciones inexactas; además queda fuera de la validación de tiempos.
- La comprobación de validación (60 entradas, 2,90 % de diferencia media de duración) no mide pronunciación ni naturalidad; el rendimiento percibido no está cuantificado.
- No se documentan sesgos conocidos, pero al entrenar con 800 *prompts* la cobertura de acentos, hablantes y dominios es limitada.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de errores de pronunciación en entradas fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de posibles restricciones heredadas de fuentes upstream (Wiktionary CC BY-SA 4.0, fuentes de cantonés CC BY 4.0, léxicos de hokkién), que deben revisarse en `LICENSE` y `NOTICE` del repositorio de GitHub.
- El tamaño de 2 MB excluye diccionarios de pronunciación, dependencias de Python y memoria del runtime, por lo que la huella real de despliegue es mayor.
- No hay información sobre latencia, throughput ni requisitos de hardware específicos, lo que dificulta estimar su viabilidad en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1
- Modelo original Yogeshan v1 (9 MB): https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestra compacta: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1/resolve/main/samples/Yogeshan_2M.wav
- Comparativa A/B: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1/resolve/main/samples/Yogeshan_AB.wav
- Resultados de validación: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-2mb-v0.1/blob/main/validation.json
