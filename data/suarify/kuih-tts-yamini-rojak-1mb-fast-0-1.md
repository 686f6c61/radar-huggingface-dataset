# Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1

## Resumen

Yamini · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) publicado por Suarify el 24 de diciembre de 2026 en Hugging Face. Su particularidad es el tamaño: el fichero de pesos ONNX ocupa 987.449 bytes (menos de 1 MB) y genera audio mono a 24 kHz. Deriva de Suarify/kuih-tts-yamini-rojak-1mb-v0.1, un modelo anterior de la misma familia, del que conserva los pesos del hablante mientras simplifica el grafo de inferencia.

El modelo está orientado a variantes del inglés y el malayo habladas en el sudeste asiático (Singlish, Manglish, malayo y mandarín), incluyendo texto mezclado entre idiomas. Es relevante precisamente por su huella mínima: un TTS de menos de 1 MB puede ejecutarse en dispositivos con recursos muy limitados (navegador, móvil o microcontrolador), algo poco habitual en sistemas de síntesis neuronal.

No se dispone de información sobre arquitectura interna, número de parámetros, datos de entrenamiento ni resultados de benchmarks más allá de la validación técnica descrita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX; la model card menciona pesos de hablante, banco armónico sustituido por suma cerrada, normalización de solapamiento precalculada y limitador simplificado) |
| Parametros totales | No disponible (tamaño del fichero de pesos: 987.449 bytes) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos como grafo ONNX) |
| Idiomas soportados | Inglés (incluye Singlish y Manglish), malayo (ms), mandarín (zh); texto mezclado entre idiomas |
| Licencia | Apache-2.0 (con posibles restricciones heredadas de fuentes upstream: CC BY-SA 4.0 para Wiktionary/Hokkien y CC BY 4.0 para fuentes en cantonés) |
| Formato de pesos | ONNX (fichero `kuih-tts-yamini-rojak-1mb-fast-0.1.onnx`); runtime y activos de pronunciación en ficheros adicionales |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base. La model card indica que este modelo deriva de Suarify/kuih-tts-yamini-rojak-1mb-v0.1 (revisión `e4f5a05df6e1b40992c374f52210f4d57a4f7cda`) y que la variante Fast 0.1 introduce tres cambios en el grafo de inferencia: conserva los pesos del hablante, reemplaza el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión "Fast" es independiente de la versión de entrenamiento.

No se han publicado datos sobre volumen de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones adicionales. La salida es audio mono a 24 kHz y la síntesis se controla con parámetros de tono (en semitonos), rango de variación de tono y velocidad.

## Capacidades

- Síntesis de voz a partir de texto en inglés (incluyendo Singlish y Manglish), malayo y mandarín.
- Manejo de texto mezclado entre idiomas (por ejemplo, inglés con partículas malayas).
- Control del tono en semitonos (`--pitch`), rango de variación de tono (`--range`) y velocidad de lectura (`--speed`).
- Generación de audio mono a 24 kHz en formato WAV.
- Ejecución en local mediante script de Python (`synth.py`) y runtime ONNX; también existe una demo en navegador que gestiona streaming por separado.
- No se indica soporte de tool calling, agentes, visión, ni modo de razonamiento.

## Casos de uso

- Aplicaciones web ligeras de lectura en voz alta: al ocupar menos de 1 MB, el modelo puede cargarse en el cliente y sintetizar texto sin depender de un servicio TTS en la nube, reduciendo latencia y costes.
- Asistentes en dispositivos con recursos limitados (móviles, Raspberry Pi, altavoces inteligentes): la huella mínima permite integrarlo en firmware o apps sin GPU.
- Contenido multilingüe para el sudeste asiático: locuciones en Singlish, Manglish, malayo o mandarín a partir de un único modelo, útil para anuncios, tutoriales o avisos locales.
- Prototipado rápido de interfaces conversacionales: el script `synth.py` permite generar clips de prueba con control de tono y velocidad para validar UX de voz antes de invertir en un TTS más pesado.
- Accesibilidad en aplicaciones móviles: lectura de notificaciones o mensajes en inglés y malayo con un modelo que se empaqueta dentro de la app.
- Doblaje o locución de bajo coste para vídeos cortos y demos: el control de semitonos y velocidad permite ajustar el ritmo a distintos formatos.
- Educación lingüística del sudeste asiático: generar ejemplos hablados de Singlish o Manglish para materiales de aprendizaje de variantes regionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una validación técnica: 60 comprobaciones de síntesis produjeron salida finita, no silenciosa y por debajo del nivel máximo; las duraciones de las demos coincidieron con las del modelo compacto de origen. El propio autor advierte que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero de pesos ocupa 987.449 bytes, aunque el runtime y los activos de pronunciación requieren almacenamiento adicional.
- GPU recomendadas: no disponible; por el tamaño, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU (e incluso en CPU), aunque no hay cifras oficiales de consumo.
- Opciones de despliegue: runtime ONNX con script Python (`synth.py`), demo en navegador con streaming, y repositorio GitHub `suarify/kuih-tts`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un TTS).
- Latencia y throughput: no disponibles; la model card aclara que la velocidad depende del dispositivo.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables de la misma categoría (TTS de menos de 1 MB o TTS multilingüe del sudeste asiático) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La validación publicada (60 comprobaciones) solo verifica salida finita y no silenciosa; no garantiza precisión de pronunciación ni calidad perceptiva.
- No se han documentado sesgos del modelo ni evaluación de alucinaciones (en TTS, errores de pronunciación o entonación).
- Cobertura lingüística limitada a inglés (Singlish/Manglish), malayo y mandarín; no se indica soporte de otros idiomas.
- La licencia Apache-2.0 puede estar supeditada a licencias upstream (CC BY-SA 4.0 de Wiktionary/Hokkien, CC BY 4.0 de fuentes en cantonés); es necesario revisar `LICENSE` y `NOTICE` en el repositorio GitHub antes de uso comercial.
- El número de versión "Fast" no refleja la versión de entrenamiento, lo que puede complicar el seguimiento de cambios.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La demo en navegador gestiona el streaming de forma separada del modelo; su comportamiento puede diferir del script local.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.1/tree/e4f5a05df6e1b40992c374f52210f4d57a4f7cda
- Repositorio GitHub: https://github.com/suarify/kuih-tts
