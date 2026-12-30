# purpleoaktree/amethyst-model

## Resumen

Amethyst es una versión local del asistente PURPLE de OakTree AI Studios, distribuida como un único archivo GGUF de 5,7 GB con 8.953.803.264 parámetros según los metadatos del Hub. Está orientada a conversación y generación de código en inglés, y según el autor funciona sin conexión a internet una vez descargado el archivo. La ficha del modelo indica que es un ajuste fino (fine-tune) de un modelo abierto de terceros, no un entrenamiento desde cero.

El modelo es relevante porque ejemplifica la tendencia de asistentes de código empaquetados en formato GGUF para ejecución local en equipos de consumo, con la prompt del asistente ya integrada. La información técnica publicada es mínima: no se documentan arquitectura base, longitud de contexto, tipos de cuantización disponibles ni datos de entrenamiento, por lo que la evaluación en producción queda condicionada a pruebas propias.

Los datos disponibles incluyen 1.470 descargas, 0 likes, licencia Apache 2.0, idioma declarado inglés y compatibilidad con endpoints. Todo lo demás debe tratarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica que es un ajuste fino de un modelo abierto de terceros) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el archivo publicado es de 5,7 GB; no se detalla el esquema de cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura base: ni el tipo de transformer, ni el número de capas, ni mecanismos de atención, ni si emplea técnicas como decodificación especulativa o atención lineal. El autor solo confirma que Amethyst es un ajuste fino de un modelo abierto de otra empresa, que OakTree AI Studios no construyó el modelo original y que este material de crédito figura en NOTICE-I.txt del repositorio.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otro método de alineación. Toda la información técnica adicional que pueda necesitarse para evaluar el modelo debe obtenerse de las pruebas empíricas o de los archivos LICENSE.txt y NOTICE-I.txt incluidos en el repositorio.

## Capacidades

- Generación de texto y conversación en inglés (pipeline text-generation, etiqueta conversational).
- Generación de código, según la etiqueta code de la ficha del Hub y el propósito declarado "chatting and coding".
- Asistente tipo chat con la prompt de PURPLE integrada en el archivo: no requiere configuración adicional de system prompt.
- Ejecución local sin conexión a internet tras la descarga.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), por lo que puede servir detrás de una API compatible.
- No se documenta explícitamente soporte de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente de programación local: el modelo está ajustado para chatting and coding y se ejecuta como archivo GGUF sin red, adecuado para entornos con requisitos de privacidad o air-gapped donde no se quiere enviar código a APIs externas.
- Chat de escritorio con la aplicación oficial: en Windows, la app "Amethyst Model" descarga el archivo y abre una interfaz de chat con la prompt de PURPLE ya incorporada, lo que minimiza la configuración para usuarios finales.
- Integración en herramientas compatibles con GGUF: el archivo puede abrirse en versiones recientes de llama.cpp u otros runners GGUF, de modo que el modelo se puede enchufar en pipelines existentes de generación de texto.
- Servicio de texto detrás de una API compatible con endpoints: la etiqueta endpoints_compatible sugiere que puede exponerse como endpoint de inferencia para prototipos internos de generación de texto y código.
- Generación de fragmentos de código en entornos de desarrollo con GPU de consumo: el tamaño de 5,7 GB en GGUF permite cargar el modelo en equipos modestos, útil para autocompletado o explicación de código en local.
- Pruebas de sustitución de asistentes conversacionales: dado que es un ajuste fino de un modelo abierto, puede usarse como banco de pruebas para comparar la calidad de respuestas de un asistente preajustado frente a un modelo base sin fine-tuning.
- Evaluación acotada a inglés: para equipos que solo trabajan en inglés y prefieren inferencia 100 % local, el modelo ofrece una alternativa bajo licencia Apache 2.0 sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento recogido es cualitativo y viene del propio autor: en una prueba con un ordenador en la nube pequeño, sin GPU, el modelo generó aproximadamente 2 tokens por segundo. No se proporcionan datos de throughput ni latencia con GPU.

## Requisitos de hardware

- El archivo publicado ocupa 5,7 GB en formato GGUF, cargado en memoria completa; el autor indica que Full Power I está pensado para ordenadores con 16 GB de RAM.
- Para las variantes futuras (Amethyst on Lap II para portátiles de 8 GB, Amethyst Pocket III para móviles y PCs pequeños, Amethyst Lite para equipos antiguos) no hay archivos disponibles ni requisitos detallados.
- Inferencia en CPU: posible, pero lenta. El dato del autor es de unos 2 tokens por segundo en una máquina pequeña en la nube sin GPU, lo que limita la viabilidad para uso interactivo en esos entornos.
- Inferencia en GPU: no se publican VRAM estimadas por cuantización ni GPU recomendadas (A100, H100, RTX 4090 u otras). Con 8,95 mil millones de parámetros en un archivo de 5,7 GB, cabría en GPUs de consumo actuales con memoria suficiente, pero no hay confirmación del autor.
- Despliegue: llama.cpp u otras aplicaciones que ejecuten GGUF, y la aplicación oficial Amethyst Model en Windows. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: solo el dato ya citado (~2 tokens/s sin GPU en un test del autor). No hay mediciones con GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base sobre el que se hizo el ajuste fino, ni aporta benchmarks que permitan situarlo frente a alternativas de su categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Amethyst (purpleoaktree/amethyst-model) | 8.953.803.264 | No disponible | Apache 2.0 | GGUF en el Hub, app Windows |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede cometer errores: hay que revisar las respuestas importantes y probar el código antes de usarlo.
- Riesgo de alucinación relevante: sin herramientas externas, el modelo no puede consultar la web y algunas respuestas pueden estar desactualizadas.
- Solo soporta inglés, según la etiqueta de idiomas del Hub; no hay garantías de calidad en castellano u otros idiomas.
- No se documenta la longitud de contexto, lo que impide estimar su comportamiento en conversaciones largas o repositorios extensos.
- La información de entrenamiento y del modelo base es opaca: el autor no construyó el modelo original, y los datos están solo en NOTICE-I.txt y LICENSE.txt del repositorio.
- En CPU el rendimiento puede ser muy bajo (~2 tokens/s según el test del autor), lo que desaconseja su uso interactivo en equipos sin GPU.
- Licencia Apache 2.0: permite uso comercial y modificación sin grandes restricciones, pero conservar el aviso de licencia y los archivos de notificación del repositorio.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas de tamaño similar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/purpleoaktree/amethyst-model
- Descarga del archivo GGUF: https://huggingface.co/purpleoaktree/amethyst-model/resolve/main/Amethyst-Full-Power-I.gguf?download=true
- Aplicación de escritorio Amethyst Model: https://purple.oaktreeaistudios.com/download/amethyst
- Licencia y notificaciones en el repositorio: LICENSE.txt y NOTICE-I.txt
