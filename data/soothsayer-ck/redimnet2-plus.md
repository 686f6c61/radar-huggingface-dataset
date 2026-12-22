# Soothsayer-CK/redimnet2-plus

## Resumen

ReDimNet2+ es un modelo de clasificación de audio orientado a la identificación y verificación de hablantes (voiceprints), es decir, la generación de representaciones biométricas de voz que permiten distinguir y reconocer locutores. El modelo original ha sido desarrollado por lab260, y esta variante concreta es una conversión a formato GGUF publicada por el usuario Soothsayer-CK para su uso en el proyecto Soothsayer Saga, que la descarga desde este repositorio.

Con 13.573.216 parámetros (aproximadamente 13,6 millones) y un tamaño de repositorio de 0,1 GB, se trata de un modelo compacto de inferencia de audio, pensado para ejecutarse en entornos con recursos limitados. El repositorio incluye un único archivo de pesos en formato GGUF de precisión completa (F32, 54,3 MB), con la ventana de Hamming y los filtros mel embebidos en el propio archivo.

Su relevancia radica en que empaqueta un modelo de voiceprint en GGUF, lo que facilita su despliegue en aplicaciones de reconocimiento de hablante y pipelines de audio sin depender de frameworks de deep learning pesados. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de audio, base ReDimNet2+) |
| Parametros totales | 13.573.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (redimnet2-plus-F32.gguf, 54,3 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, más allá de que deriva de ReDimNet2+ de lab260 y de que se trata de un modelo de clasificación de audio para voiceprints. La conversión a GGUF incluye la ventana de Hamming y los filtros mel calculados por el propio código del modelo, lo que indica que el preprocesado de características de audio (espectrogramas mel) está integrado en el archivo de pesos.

No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia conversión a GGUF.

## Capacidades

- Clasificación de audio orientada a identificación de hablante (voiceprints).
- Generación de representaciones de voz que permiten distinguir y reconocer locutores.
- Inferencia en formato GGUF, compatible con runtimes ligeros de audio.
- Preprocesado de audio integrado (ventana de Hamming y filtros mel embebidos).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta soporte multilingüe.

## Casos de uso

- Verificación de hablante en sistemas de control de acceso: el modelo genera un voiceprint del audio entrante que se compara con la plantilla registrada del usuario para autenticar su identidad.
- Identificación de locutor en grabaciones forenses: permite agrupar segmentos de audio por hablante y reconocer voces conocidas en material grabado.
- Diarización de reuniones y transcripciones: combinado con un sistema de transcripción, asigna cada intervención a un locutor concreto mediante las representaciones de voz generadas.
- Detección de suplantación en atención telefónica: compara la voz del cliente con su voiceprint registrado para detectar intentos de fraude.
- Indexación y búsqueda de archivos de audio: genera voiceprints para buscar grabaciones por locutor en archivos grandes de audio.
- Autenticación biométrica en aplicaciones móviles o embebidas: su tamaño compacto (13,6 M de parámetros, 54,3 MB en F32) permite ejecutarlo en dispositivos con recursos limitados.
- Anonimización y control de privacidad en datasets de audio: identifica hablantes para etiquetar o separar voces antes de publicar conjuntos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (pesos de 54,3 MB más buffers de activación y preprocesado de audio).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es lo suficientemente pequeño para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: runtimes compatibles con GGUF; la model card no especifica un runtime concreto para audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDimNet2+ (esta variante GGUF) | 13,6 M | no disponible | Clasificación de audio / voiceprints | Apache-2.0 | Hugging Face (Soothsayer-CK) |
| ReDimNet2+ original (lab260) | no disponible | no disponible | Clasificación de audio / voiceprints | Apache-2.0 | Hugging Face (lab260) |
| Alternativas de speaker verification | no disponible | no disponible | Verificación de hablante | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- No se documenta el riesgo de alucinación (en clasificación de audio el riesgo relevante es la tasa de error en la identificación de hablante, no disponible).
- No se especifican limitaciones de contexto ni de idioma; al ser un modelo de audio, el idioma no aplica directamente, pero no se detalla el dominio de audio de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial; debe conservarse el aviso de licencia y el texto de LICENSE.
- Esta variante es una conversión de terceros (Soothsayer-CK) del modelo original de lab260; lab260 no respalda esta copia según la propia model card.
- Solo se ofrece cuantización F32; no hay versiones cuantizadas (Q4, Q8, etc.) publicadas.
- La model card no documenta el formato de entrada de audio esperado (frecuencia de muestreo, duración, canales), lo que puede requerir consultar el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soothsayer-CK/redimnet2-plus
- Modelo base original: https://huggingface.co/lab260/redimnet2-plus
