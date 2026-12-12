# Younicorn/opus-mt-fr-en-CT2

## Resumen

opus-mt-fr-en-CT2 es una conversión a formato CTranslate2 del modelo de traducción automática Helsinki-NLP/opus-mt-fr-en, publicado por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el autor toma los pesos originales del modelo OPUS-MT (francés a inglés) y los convierte al formato optimizado de CTranslate2, con dos carpetas que almacenan los pesos en float16 e int8_float16 respectivamente. El objetivo es facilitar la inferencia eficiente en CPU y GPU sin necesidad de realizar la conversión por cuenta propia.

El modelo hereda la arquitectura del OPUS-MT original: un transformer encoder-decoder de tipo MarianNMT, diseñado específicamente para traducción automática. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las de dicha licencia.

Es relevante para desarrolladores que necesiten un motor de traducción francés-inglés ligero, desplegable en entornos con recursos limitados mediante CTranslate2, con la ventaja de que el tipo de cómputo se elige en tiempo de carga entre múltiples opciones sin necesidad de descargar conversiones distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianNMT, heredada de Helsinki-NLP/opus-mt-fr-en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (desde la carpeta float16); tipos int8 desde la carpeta int8_float16 |
| Idiomas soportados | francés a inglés (par de traducción del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16 e int8_float16) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Helsinki-NLP/opus-mt-fr-en, un transformer encoder-decoder de la familia MarianNMT desarrollada por el grupo Language Technology Research Group de la Universidad de Helsinki. Estos modelos se entrenaron sobre corpus paralelos del proyecto OPUS, con un vocabulario compartido y optimización específica para traducción automática. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste fino adicionales en la información proporcionada.

La contribución de este repositorio no es el entrenamiento, sino la conversión a CTranslate2. El autor almacena dos conjuntos de pesos: `float16/` (154 MB) y `int8_float16/` (80 MB). La carpeta float16 puede cargarse con cualquiera de los tipos de cómputo float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último orientado a CPU Intel), mientras que la carpeta int8_float16 ocupa la mitad de descarga y carga únicamente los tipos int8. Esta flexibilidad permite elegir precisión y rendimiento en tiempo de carga sin duplicar artefactos.

## Capacidades

- Traducción automática de francés a inglés, tarea principal y única para la que fue entrenado el modelo base.
- Generación de texto condicionada a la secuencia fuente, con decodificación autoregresiva propia de un encoder-decoder.
- Ejecución en CPU y GPU mediante CTranslate2, con selección de tipo de cómputo en tiempo de carga.
- No dispone de soporte de tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al par francés-inglés.
- No incluye modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías del francés al inglés en pipelines por lotes, aprovechando la conversión int8 para reducir el consumo de memoria en servidores modestos.
- Localización de sitios web y aplicaciones: integrado en un servicio de traducción bajo demanda, permite convertir cadenas de interfaz y contenido del francés al inglés con latencia baja gracias a CTranslate2.
- Procesamiento de correos y comunicaciones internas: en una empresa con equipos francófonos y anglófonos, el modelo puede traducir hilos de correo de forma automática antes de su entrega.
- Subtitulado y transcripción: combinado con un sistema de reconocimiento de voz, traduce transcripciones francesas a inglés para generar subtítulos.
- Análisis de corpus y minería de textos: traducción previa de documentos franceses a inglés para alimentar herramientas de búsqueda o clasificación que operan en inglés.
- Despliegue en dispositivos con recursos limitados: la variante int8_float16 (80 MB) permite ejecutar traducción en entornos de borde o contenedores pequeños donde un modelo de traducción de mayor tamaño no cabría.
- Prototipado rápido de sistemas de traducción: al cargar directamente en CTranslate2, sirve como base para evaluar calidad y latencia antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; la carpeta int8_float16 ocupa 80 MB y la float16 154 MB en disco, por lo que la memoria necesaria en ejecución es del orden de cientos de MB, no disponible con precisión.
- GPU recomendadas: cualquier GPU con soporte CUDA puede ejecutar el modelo; no se requiere una GPU de gama alta. Una RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo e incluso en CPU. La variante int16 está pensada específicamente para CPU Intel.
- Opciones de despliegue: CTranslate2 (librería nativa del formato), con integración posible en servidores de traducción basados en CTranslate2. No se distribuye en formato GGUF ni safetensors, por lo que llama.cpp, Ollama o TGI no son aplicables directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/opus-mt-fr-en-CT2 | no disponible | no disponible | Apache 2.0 | CTranslate2 | Conversión del modelo OPUS-MT fr-en |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | Apache 2.0 (según modelo base) | safetensors/PyTorch | Modelo original sin conversión |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | Apache 2.0 | safetensors/PyTorch | Dirección inversa del par |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo traduce de francés a inglés; no soporta otras direcciones ni otros pares de idiomas.
- Al ser una conversión del modelo base, hereda sus sesgos y limitaciones de calidad, incluidas posibles traducciones inexactas en dominios especializados.
- Riesgo de alucinación y de traducciones literales en frases idiomáticas o contextos ambiguos, propio de los modelos MarianNMT.
- No se dispone de información sobre la longitud máxima de contexto soportada; conviene validar con secuencias largas antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Helsinki-NLP/opus-mt-fr-en.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validación por parte de la comunidad.
- El formato CTranslate2 limita las opciones de despliegue a herramientas compatibles con dicha librería.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- CTranslate2 (documentación): https://github.com/OpenNMT/CTranslate2
