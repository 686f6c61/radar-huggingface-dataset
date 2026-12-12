# Younicorn/whisper-large-v3-turbo-CT2

## Resumen

whisper-large-v3-turbo-CT2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el mismo conjunto de pesos de Whisper large-v3-turbo empaquetado en el formato optimizado de CTranslate2 para inferencia eficiente en CPU y GPU. El repositorio incluye dos variantes almacenadas, `float16/` (1.624 MB) e `int8_float16/` (820 MB), y el tipo de cómputo concreto se elige en el momento de la carga entre una lista amplia de precisiones.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3-turbo, orientada a transcripción y traducción de voz, con un decodificador reducido respecto a large-v3 para acelerar la inferencia manteniendo una calidad cercana. Su relevancia práctica reside en la facilidad de despliegue: CTranslate2 permite ejecutar el modelo con cuantización int8 en hardware modesto y con buen rendimiento en CPU, algo útil para servicios de transcripción autoalojados.

La licencia declarada es MIT, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base original. El repositorio no incluye información sobre datos de entrenamiento, idiomas soportados ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 solo en CPUs Intel) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder para voz entrenado de forma supervisada sobre pares audio-texto a gran escala. La variante turbo reduce el número de capas del decodificador respecto a large-v3 para disminuir la latencia de decodificación, manteniendo el encoder de large-v3. Esta publicación concreta no aporta información sobre el conjunto de datos de entrenamiento, el número de tokens de audio ni si hubo etapas de ajuste fino adicionales; se limita a la conversión de formato.

La contribución técnica del repositorio es la conversión a CTranslate2, que aplica optimizaciones de inferencia (fusión de operaciones, cuantización y kernels específicos) y permite seleccionar el tipo de cómputo al cargar. La carpeta `float16/` admite cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16, mientras que `int8_float16/` ocupa la mitad y se carga con los tipos int8. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en el pipeline estándar de Whisper.
- Traducción de voz a texto hacia inglés, capacidad nativa de Whisper.
- Detección de idioma y transcripción multilingüe, según las capacidades del modelo base (no detalladas en esta ficha).
- Ejecución en CPU y GPU mediante CTranslate2, con selección de precisión en carga.
- Cuantización int8 para reducir huella de memoria y acelerar inferencia.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones autoalojada: desplegar la variante `int8_float16/` en un servidor CPU para transcribir audio de reuniones por segmentos de 30 s, sin depender de servicios en la nube.
- Subtitulado de vídeo por lotes: procesar ficheros de audio con CTranslate2 en GPU para generar subtítulos, aprovechando la variante float16 para mayor calidad.
- Servicio de dictado en aplicaciones de escritorio: integrar el modelo en una app local con la versión int8, que ocupa 820 MB y cabe en equipos sin GPU dedicada.
- Pipeline de transcripción en CI/CD o backend: usar la API de CTranslate2 para incorporar la transcripción como paso de procesamiento de audio dentro de un flujo mayor.
- Traducción de contenido hablado a inglés: emplear la tarea de traducción de Whisper para generar texto en inglés a partir de audio en otros idiomas.
- Prototipado e investigación en ASR: comparar precisiones de cómputo (float16 frente a int8) sobre el mismo modelo para medir el equilibrio calidad/latencia en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante `float16/` ocupa 1.624 MB en disco; `int8_float16/` ocupa 820 MB. La memoria en ejecución depende del tipo de cómputo elegido y del tamaño de lote.
- GPU recomendadas: cualquier GPU CUDA compatible con CTranslate2; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- CPU: la variante int8 está pensada para ejecución en CPU; la variante float16 admite int16 en CPUs Intel.
- Cabe en GPU de consumo: sí, por el reducido tamaño de pesos (1,6 GB en float16), aunque no se detallan requisitos mínimos.
- Opciones de despliegue: CTranslate2 (librería nativa), con posibilidad de integrarse en servidores de inferencia compatibles con CTranslate2; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-CT2 (este) | no disponible | no disponible | MIT | CTranslate2 | Conversión optimizada; dos variantes de precisión |
| openai/whisper-large-v3-turbo | no disponible | no disponible | MIT (según modelo base) | safetensors/PyTorch | Modelo original sin conversión; requiere Transformers |
| openai/whisper-large-v3 | no disponible | no disponible | MIT | safetensors/PyTorch | Decodificador completo, mayor latencia que turbo |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: la calidad y los sesgos son los del modelo base Whisper large-v3-turbo; esta conversión no los modifica.
- Riesgo de alucinación inherente a Whisper, especialmente en audio con ruido, silencios o segmentos ambiguos.
- No se documentan idiomas soportados ni cobertura lingüística en esta ficha; debe consultarse la model card del modelo base.
- La licencia MIT se declara en el repositorio, pero conviene verificar las condiciones del modelo original de OpenAI para uso comercial.
- El repositorio tiene cero descargas y cero likes, por lo que no hay validación comunitaria de la conversión.
- La selección del tipo de cómputo en carga puede afectar a la calidad; int8 introduce una pérdida de precisión no cuantificada en la información disponible.
- No se ofrecen garantías de mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-turbo-CT2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- CTranslate2 (librería): https://github.com/OpenNMT/CTranslate2
