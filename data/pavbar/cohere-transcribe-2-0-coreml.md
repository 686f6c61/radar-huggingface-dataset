# pavbar/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es una conversión comunitaria del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, empaquetada en formato Core ML para su ejecución local en Apple Silicon. El trabajo lo firma el usuario pavbar y se distribuye bajo licencia Apache 2.0, manteniendo la misma licencia del modelo original desarrollado por Cohere y Cohere Labs.

El objetivo del paquete es permitir la transcripción de audio corto directamente en un Mac con chip de la serie M, sin depender de servicios en la nube ni de GPUs dedicadas. La conversión separa el codificador de audio en un front end más seis paquetes de bloques Core ML, y añade un paquete independiente para la decodificación de texto.

La relevancia de esta ficha radica en que documenta una exportación con limitaciones de alcance muy marcadas: solo inglés, clips de menos de 8 segundos, sin cabeceras de marcas de tiempo ni alineación forzada, y decodificación voraz. No hay resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla; conversión Core ML con codificador dividido en front end y seis paquetes de bloques, más decodificador independiente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; límites operativos: hasta 800 fotogramas de características por clip y hasta 48 tokens en el decodificador, incluido el prompt |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes .mlpackage; no se distribuyen safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 ni su proceso de entrenamiento, número de tokens, composición del dataset o si hubo RLHF o DPO. Lo que sí se documenta es la estructura de la conversión: un front end de audio, seis paquetes Core ML que implementan los bloques del codificador y un paquete separado para el decodificador de texto.

La exportación emplea decodificación voraz y procesa cada clip de forma independiente. Se han omitido las cabeceras de marcas de tiempo por palabra y de alineación forzada presentes en el modelo original. El codificador acepta como máximo 800 fotogramas de características por clip y el decodificador admite hasta 48 tokens, incluido el prompt; el audio más largo debe dividirse antes de transcribir. La primera transcripción puede tardar más mientras Core ML prepara los paquetes.

## Capacidades

- Transcripción de voz a texto en inglés para clips cortos, inferida localmente en Apple Silicon.
- Procesamiento de audio mono en WAV a 16 kHz.
- Ejecución con el ajuste de CPU y GPU de Core ML en macOS 15 o posterior.
- Lectura de los ficheros del procesador desde el propio repositorio.
- Salida de texto plano, sin marcas de tiempo ni alineación forzada (cabeceras omitidas en la exportación).
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio de entrada distinto de la transcripción ni modo de razonamiento.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Transcripción de notas de voz cortas en un Mac: el modelo procesa clips de menos de 8 segundos y devuelve texto plano, adecuado para dictados rápidos sin salir del equipo.
- Procesamiento por lotes de fragmentos de audio: al dividir grabaciones largas en segmentos que respeten el límite de 800 fotogramas y 48 tokens de decodificación, se pueden transcribir conversaciones completas de forma local.
- Prototipado de aplicaciones de dictado en macOS: el paquete Core ML permite integrar la transcripción en apps nativas de Apple Silicon usando el ajuste CPU y GPU.
- Investigación sobre despliegue local de ASR: sirve para evaluar el rendimiento de una conversión Core ML frente al modelo original en cuanto a precisión y latencia en hardware de Apple.
- Automatización de subtitulado de clips breves en inglés: útil para generar borradores de subtítulos de vídeos cortos antes de una revisión humana, dado que no se exportan marcas de tiempo.
- Escenarios con requisitos de privacidad: al ejecutarse en local, el audio no se envía a servicios externos, lo que encaja en entornos donde la confidencialidad del contenido es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon (serie M) y macOS 15 o posterior.
- Almacenamiento: el repositorio ocupa 4,3 GB, por lo que se necesita espacio libre suficiente para los paquetes Core ML.
- Software: Python 3.12 y Git para el ejemplo de uso; dependencias instaladas mediante requirements.txt.
- VRAM: no disponible; al ejecutarse en Apple Silicon, el consumo depende de la memoria unificada del chip, no de VRAM dedicada.
- GPU recomendadas: no aplica en el sentido tradicional; se usa el ajuste de CPU y GPU de Core ML en el chip Apple.
- Opciones de despliegue: Core ML en macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles; la model card solo advierte de que la primera transcripción puede tardar más mientras Core ML prepara los paquetes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limites | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pavbar/cohere-transcribe-2.0-coreml | no disponible | 800 fotogramas de audio y 48 tokens de decodificación por clip | inglés | Apache 2.0 | Core ML |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | no disponible; incluye cabeceras de marcas de tiempo y alineación forzada | no disponible | Apache 2.0 | no disponible |
| Whisper (variantes de OpenAI) | varía según variante | varía según variante | multilingüe en varias variantes | MIT en las variantes abiertas | safetensors, GGUF, Core ML en conversiones comunitarias |
| Alternativas ASR locales en Core ML | no disponible | no disponible | no disponible | varía | Core ML |

La información disponible no permite comparar métricas de precisión ni latencia con estas alternativas.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte de otros idiomas.
- El audio debe ser mono, WAV y a 16 kHz; los clips deben durar menos de 8 segundos y respetar los límites de 800 fotogramas y 48 tokens.
- No se exportan las cabeceras de marcas de tiempo por palabra ni de alineación forzada, por lo que no se pueden obtener timestamps.
- Decodificación voraz y procesamiento independiente de cada clip, sin contexto entre segmentos.
- Requiere macOS 15 o posterior y Apple Silicon; no es portable a otras plataformas.
- La primera ejecución puede ser más lenta por la preparación de los paquetes Core ML.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; conviene revisar el fichero NOTICE para conocer los cambios introducidos en la conversión.
- Es una conversión comunitaria, no oficial de Cohere; la model card no documenta pruebas exhaustivas de calidad frente al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pavbar/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión del código fuente usada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Perfil del autor de la conversión: https://huggingface.co/pavbar
