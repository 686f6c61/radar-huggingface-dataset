# XB82/parakeet-ultra-gguf

## Resumen
Parakeet Ultra (GGUF Q8_0) es un modelo de reconocimiento automático del habla (ASR) multilingüe, publicado por el usuario XB82 en Hugging Face como una copia cuantizada de moondream/parakeet-ultra, versión post-entrenada de nvidia/parakeet-tdt-0.6b-v3. El modelo resuelve la transcripción de voz a texto en local, pensado para ejecutarse en CPU dentro de la aplicación PseudoCraft mediante la librería transcribe.cpp.

El modelo cuenta con 627.265.543 parámetros y un archivo GGUF en cuantización Q8_0 de 740.363.168 bytes (aproximadamente 0,7 GB), con hash SHA-256 documentado. No es una publicación oficial de Moondream, NVIDIA ni handy-computer, sino una redistribución con licencia CC-BY-4.0 y atribuciones registradas en el archivo NOTICE.

Su relevancia actual reside en la posibilidad de ejecutar transcripción multilingüe en CPU sin GPU ni conexión a servicios en la nube, aunque con las limitaciones propias de un modelo ASR no orientado a streaming y con errores documentados en nombres propios y palabras inventadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR derivado de nvidia/parakeet-tdt-0.6b-v3; arquitectura interna no especificada en la información disponible) |
| Parametros totales | 627.265.543 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en este repositorio) |
| Idiomas soportados | Multilingüe (francés listado explícitamente; resto no detallado) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (archivo `parakeet-ultra-Q8_0.gguf`) |

## Arquitectura y entrenamiento
La información disponible indica que el modelo es una versión post-entrenada de nvidia/parakeet-tdt-0.6b-v3, base de la familia Parakeet de NVIDIA, distribuida por moondream/parakeet-ultra y cuantizada por handy-computer en formato GGUF Q8_0. No se detallan en la información proporcionada la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La única innovación técnica documentada es el empaquetado en GGUF Q8_0 para su uso con transcribe.cpp, lo que permite inferencia en CPU. El autor advierte explícitamente que no es una publicación oficial de Moondream, NVIDIA ni handy-computer, y remite a las fichas de origen para las mediciones de calidad.

## Capacidades
- Reconocimiento automático del habla (transcripción de voz a texto) en formato de archivo, no en streaming.
- Soporte multilingüe declarado, con francés listado explícitamente.
- Ejecución en CPU mediante la librería transcribe.cpp y el formato GGUF.
- Integración con la aplicación PseudoCraft, según indica el autor.
- No se documentan en la información disponible capacidades de tool calling, agentes, reasoning multi-paso, visión ni audio generativo.

## Casos de uso
- Transcripción local en escritorio: uso en PseudoCraft para convertir grabaciones de voz en texto íntegramente en CPU, sin depender de servicios en la nube.
- Dictado por voz sin conexión: el modelo permite transcribir notas de voz en equipos sin GPU, aprovechando la cuantización Q8_0 de aproximadamente 0,7 GB.
- Procesamiento por lotes de archivos de audio cortos: el modelo no es de streaming, por lo que se adecúa a grabaciones segmentadas que se procesan una a una.
- Transcripción de contenido en francés: su soporte explícito de francés y multilingüe lo hace apto para grabaciones en esos idiomas, siempre con revisión humana posterior.
- Automatización en entornos de recursos limitados: su tamaño y formato GGUF permiten integrarlo en pipelines ligeros donde no hay GPU disponible.
- Preprocesado de audio para búsqueda interna: útil para generar borradores textuales de grabaciones, teniendo en cuenta que el autor advierte que no debe usarse como base fiable para detectar datos personales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente en la model card que no se proporciona ninguna cifra de calidad y remite a las fichas de los modelos de origen.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica de forma directa, ya que el autor lo destina a reconocimiento de voz en CPU; el archivo GGUF Q8_0 ocupa 740.363.168 bytes (aproximadamente 0,7 GB).
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en CPU.
- Cabe en consumer GPU: no se documenta compatibilidad con GPU; el despliegue previsto es en CPU.
- Opciones de despliegue: transcribe.cpp (librería declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XB82/parakeet-ultra-gguf | 627.265.543 | No disponible | No disponible | CC-BY-4.0 | GGUF Q8_0 en Hugging Face |
| handy-computer/parakeet-ultra-gguf | No disponible | No disponible | No disponible | No disponible en la informacion | Origen de la copia (revisión a1539be1b849ea7463b88343e5277b373d0c4ea9) |
| moondream/parakeet-ultra | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo base en Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo origen en Hugging Face |

## Limitaciones y advertencias
- Calidad de transcripción imperfecta: el autor advierte de palabras omitidas, modificadas e inventadas, y de que los nombres propios suelen aparecer mal escritos; requiere revisión humana.
- No es un modelo de streaming: las grabaciones largas deben cortarse en segmentos.
- Riesgo de alucinación en la transcripción textual: al inventar palabras, el resultado no debe tratarse como fuente fiable.
- No debe usarse como base fiable para detectar datos personales: un nombre mal escrito puede escapar a búsquedas posteriores.
- Licencia CC-BY-4.0: uso comercial permitido con atribución y registro de cambios (consultar LICENSE y NOTICE).
- No es una publicación oficial de Moondream, NVIDIA ni handy-computer.
- No se documentan cifras de calidad ni benchmarks en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/XB82/parakeet-ultra-gguf
- Repositorio de origen (GGUF): https://huggingface.co/handy-computer/parakeet-ultra-gguf (revisión `a1539be1b849ea7463b88343e5277b373d0c4ea9`)
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo origen NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
