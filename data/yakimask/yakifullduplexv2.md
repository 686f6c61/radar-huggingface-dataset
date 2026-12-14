# Yakimask/yakifullduplexv2

## Resumen

YAKISFULL-DUPLEX V2 es una aplicación de conversación por voz full-duplex para Android y Windows desarrollada por Yakimask, no un modelo de lenguaje en el sentido estricto. El repositorio distribuye binarios (APK de 121 MB y ZIP de 92 MB) que integran un pipeline completo de voz: reconocimiento de habla en japonés con Moonshine, detección de fin de turno, gestión de interrupciones y retroalimentación conversacional, y síntesis de voz mediante VOICEVOX. Toda la inferencia se ejecuta localmente en el dispositivo, sin conexión a servicios en la nube.

El componente de generación de texto no se incluye en el paquete: el usuario debe descargar por separado un modelo GGUF compatible, como Qwen3 0.6B (Q8, unos 640 MB) o Gemma 4 E2B IT (Q4, unos 3,1 GB), y cargarlo desde la aplicación. La lógica de conversación (turn-taking, filtrado de interjecciones, restricción de la salida a caracteres japoneses) es idéntica en ambas plataformas.

La relevancia de esta ficha es limitada: se trata de un proyecto personal con cero descargas y cero likes en el momento de la consulta, orientado exclusivamente al idioma japonés, y que no publica pesos propios ni resultados de benchmarks. Su interés técnico reside en la ingeniería de sistemas de voz de baja latencia en dispositivos móviles, no en las capacidades del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicación; el LLM subyacente es externo y variable: Qwen3 0.6B o Gemma 4 E2B IT) |
| Parametros totales | No disponible (depende del GGUF cargado por el usuario) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (Qwen3 0.6B) y Q4_K_M (Gemma 4 E2B IT) en los ejemplos documentados |
| Idiomas soportados | Japones (ja); la salida del LLM se restringe a caracteres japoneses |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene APK y ZIP; los pesos del LLM se cargan como GGUF externo) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor. Lo que se distribuye es una aplicación que orquesta varios componentes: Moonshine como modelo de reconocimiento automático de habla en japonés (incluido dentro del APK y del ZIP), un motor de inferencia GGUF para el LLM conversacional (cargado por el usuario) y VOICEVOX CORE 0.17.1 con ONNX Runtime 1.23.2 para la síntesis de voz (descargado aparte, unos 100 MB en total, junto con el modelo de voz 0.vvm y el diccionario Open JTalk 1.11).

La innovación técnica documentada está en la capa de control conversacional, no en el modelo. El sistema monitoriza la transcripción parcial de Moonshine: si el texto restante tras eliminar la interjección inicial supera los cinco caracteres durante 0,4 segundos, se interrumpe la respuesta del asistente antes de que el hablante termine; si vuelve a bajar de cuatro caracteres, se reinicia la espera. Las interjecciones iniciales («うんうん、», «なるほど。») se eliminan tanto del texto enviado al LLM como del mostrado en pantalla, preservando continuaciones discursivas como «そうなんだけど». Además, se fuerza al LLM a responder únicamente con caracteres japoneses para evitar que modelos pequeños generen texto en inglés que el sintetizador no puede vocalizar. Tras cargar el GGUF se procesa primero el system prompt, y la síntesis de VOICEVOX se solapa con la generación del LLM, reproduciendo desde el primer bloque de audio confirmado.

## Capacidades

- Conversación por voz full-duplex en japonés con detección de fin de turno e interrupciones.
- Reconocimiento de habla local mediante Moonshine, sin necesidad de descarga adicional.
- Síntesis de voz local con VOICEVOX, con selección de voces a partir de los modelos .vvm importados.
- Retroalimentación conversacional (相づち) como «うん» o «へー» durante el turno del usuario.
- Generación de respuestas de texto mediante LLM GGUF cargado manualmente (Qwen3 0.6B o Gemma 4 E2B IT en los ejemplos).
- Modo de texto para probar la conversación sin micrófono.
- Modo thinking opcional para Qwen 3 y Gemma 4, desactivado por defecto.
- Aceleración Vulkan experimental para el LLM en Android (CPU por defecto); en Windows el LLM se ejecuta siempre en CPU.
- Panel de métricas con recuento de vaciados de la cola de reproducción, pausa más larga y tiempos de silencio antes y después de la confirmación de frase.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio de entrada más allá del reconocimiento de voz.

## Casos de uso

- Asistente conversacional local en Android: el pipeline completo (ASR, LLM y TTS) se ejecuta en el dispositivo con un GGUF de 640 MB a 3,1 GB, adecuado para escenarios de privacidad donde no se desea enviar audio a la nube.
- Práctica de conversación en japonés: la restricción de salida a caracteres japoneses y la síntesis con VOICEVOX permiten sesiones de práctica oral con retroalimentación hablada, útil para estudiantes del idioma.
- Investigación en interacción humano-máquina: el código de control de turnos (umbral de 5 caracteres durante 0,4 s, reinicio con 4 caracteres) sirve como referencia para experimentos de barge-in y solapamiento de habla.
- Evaluación comparativa de LLM pequeños en dispositivos: la aplicación permite intercambiar GGUF (Qwen3 0.6B frente a Gemma 4 E2B IT) y medir latencia y fluidez con el panel de métricas integrado.
- Demostraciones de voz en ferias o entornos sin conectividad: al funcionar íntegramente offline tras la descarga inicial de VOICEVOX, es apto para quioscos o presentaciones en red aislada.
- Integración en prototipos de accesibilidad: la conversación por voz con interrupciones naturales puede servir de base para interfaces habladas destinadas a usuarios con movilidad reducida, aunque requeriría trabajo adicional de adaptación.
- Referencia de ingeniería para desarrolladores de apps de voz: la estructura de importación de VOICEVOX (dos bibliotecas .so, modelo .vvm y diccionario Open JTalk) documenta un proceso reproducible de empaquetado de TTS en Android ARM64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Android 10 o superior con ARM64; Windows 10 (1903 o posterior) o Windows 11 en x64 con CPU compatible con AVX2.
- Almacenamiento: APK de 121 MB (Android) o ZIP de 92 MB (Windows), más el GGUF del LLM (640 MB para Qwen3 0.6B Q8_0; 3,1 GB para Gemma 4 E2B IT Q4_K_M) y unos 100 MB adicionales para VOICEVOX.
- VRAM: no aplica en el caso documentado; la inferencia del LLM se ejecuta en CPU tanto en Windows como en Android por defecto. En Android existe una opción experimental de procesamiento Vulkan por GPU, sin cifras de VRAM publicadas.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU dedicada.
- Cabe en hardware de consumo: sí, en teléfonos Android ARM64 y PC x64 convencionales; no se especifican modelos de GPU concretos.
- Opciones de despliegue: aplicación propia con motor GGUF integrado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; el panel de métricas permite medir la pausa más larga y los tiempos de silencio, pero no se incluyen valores de referencia en la documentación.

## Comparativa con modelos similares

| Proyecto | Tipo | Idiomas | Ejecución local | Licencia | Pesos incluidos | Benchmarks |
|---|---|---|---|---|---|---|
| YAKISFULL-DUPLEX V2 | Aplicación de voz full-duplex | Japonés | Sí (Android/Windows) | MIT | No (GGUF externo) | No disponibles |
| Moshi (Kyutai) | Modelo de voz full-duplex | Inglés principalmente | Parcial (requiere GPU) | No disponible en la información | Sí | No disponibles en la información |
| Qwen3 0.6B | LLM de texto | Multilingüe | Sí | No disponible en la información | Sí | No disponibles en la información |

La comparación es aproximada: YAKISFULL-DUPLEX V2 no es un modelo sino un integrador de componentes, por lo que la comparación directa con modelos de voz o LLM no es homogénea. No se dispone de datos de benchmarks de ninguno de los proyectos citados en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo propios; el rendimiento depende enteramente del GGUF que cargue el usuario.
- Proyecto con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Soporte exclusivo del idioma japonés en la interfaz y en la lógica de conversación; la restricción de salida a caracteres japoneses degrada la utilidad para otros idiomas.
- La licencia MIT cubre el repositorio, pero VOICEVOX, los modelos de voz .vvm y el diccionario Open JTalk tienen sus propias condiciones de uso que el usuario debe aceptar por separado; el uso comercial de las voces de VOICEVOX está sujeto a sus términos específicos.
- La aceleración Vulkan en Android es experimental y el valor por defecto es CPU; el rendimiento en dispositivos de gama baja no está documentado.
- Riesgo de alucinación inherente a los LLM pequeños (0,6 B a 2 B de parámetros) empleados en los ejemplos, agravado por la restricción de vocabulario a caracteres japoneses.
- No se documentan mecanismos de filtrado de contenido, moderación ni evaluación de sesgos.
- El cambio de clave de firma entre versiones impide la actualización sobre instalaciones anteriores; requiere desinstalación previa.
- No hay soporte documentado de tool calling, agentes ni integración con APIs externas, lo que limita su uso en pipelines de producción más allá de la conversación por voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yakimask/yakifullduplexv2
- Qwen3 0.6B GGUF (Q8_0): https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/resolve/main/Qwen3-0.6B-Q8_0.gguf
- Gemma 4 E2B IT GGUF (Q4_K_M): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/resolve/main/gemma-4-E2B-it-Q4_K_M.gguf
- VOICEVOX CORE 0.17.1 (Android ARM64): https://github.com/VOICEVOX/voicevox_core/releases/download/0.17.1/voicevox_core-android-arm64-0.17.1.zip
- VOICEVOX ONNX Runtime 1.23.2 (Android ARM64): https://github.com/VOICEVOX/onnxruntime-builder/releases/download/voicevox_onnxruntime-1.23.2/voicevox_onnxruntime-android-arm64-1.23.2.tgz
- Modelo de voz VOICEVOX 0.vvm: https://github.com/VOICEVOX/voicevox_vvm/releases/download/0.17.1/0.vvm
- Diccionario Open JTalk 1.11: https://github.com/r9y9/open_jtalk/releases/download/v1.11.1/open_jtalk_dic_utf_8-1.11.tar.gz
- Guía de instalación de APK en Android: https://support.google.com/pixelphone/answer/7391672
