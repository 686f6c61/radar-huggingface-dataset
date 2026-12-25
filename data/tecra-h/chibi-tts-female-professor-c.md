# tecra-H/chibi-tts-female-professor-c

## Resumen

chibi-tts-female-professor-c es un modelo de texto a voz (text-to-speech) en japonés desarrollado por tecra-H, consistente en un ajuste fino de chibi-tts con una voz sintética femenina con perfil de profesora universitaria (patrón C: tono bajo, dicción clara, con pausas y énfasis). El modelo está pensado para una aplicación de práctica de entrevistas de admisión universitaria en Japón, un caso de uso donde la naturalidad prosódica y la claridad del habla resultan críticas.

La voz es completamente sintética: fue generada con Irodori-TTS Voice Design y no imita a ninguna persona real. El modelo se distribuye en formato GGUF para el runtime chibi-runtime, lo que permite ejecutarlo en entornos con recursos muy limitados. Con 4.533.451 parámetros (aproximadamente 4,5 millones) y una variante cuantizada en int4 de unos 3 MB, es un modelo extremadamente ligero orientado a despliegue en local o en dispositivos con poca memoria.

Su relevancia actual reside en la combinación de tamaño mínimo, licencia permisiva CC BY 4.0 y un caso de uso muy específico (práctica de entrevistas), que lo hace adecuado para aplicaciones educativas embebidas o para desarrolladores que necesitan TTS en japonés sin infraestructura GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto a voz; runtime chibi-runtime) |
| Parámetros totales | 4.533.451 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (variante female-professor-c de ~3,0 MB); otras no disponibles |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, componentes de encoder/decoder o vocoder). Se sabe que es un ajuste fino de chibi-tts, un modelo de texto a voz ejecutado mediante el runtime chibi-runtime y distribuido en formato GGUF. El tamaño de 4,5 millones de parámetros indica un modelo muy compacto, coherente con la variante int4 de aproximadamente 3 MB documentada en la model card.

El entrenamiento consistió en un ajuste fino supervisado usando como voz docente una voz femenina sintética generada con Irodori-TTS Voice Design, configurada según el patrón C (voz grave, clara, con pausas y énfasis). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card advierte que las condiciones de la licencia del modelo base (chibi-tts) y de las herramientas de generación de la voz docente podrían aplicarse además de la licencia CC BY 4.0 del propio modelo.

## Capacidades

- Síntesis de voz en japonés a partir de texto.
- Voz femenina con estilo de profesora universitaria (patrón C: tono bajo, claridad, pausas y énfasis).
- Multivoz: la model card enumera tres voces disponibles (yamato, mio y female-professor-c), con la variante int4 de aproximadamente 3 MB.
- Ejecución mediante el runtime chibi-runtime en formato GGUF.
- Diseñado específicamente para práctica de entrevistas de admisión universitaria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Práctica de entrevistas de admisión universitaria: el modelo genera las preguntas o respuestas de un entrevistador con voz de profesora, permitiendo al estudiante ensayar la interacción oral en japonés con una prosodia clara y pausada.
- Aplicaciones educativas embebidas: gracias a sus ~3 MB en int4, puede integrarse en aplicaciones móviles o de escritorio con recursos de memoria muy limitados para leer instrucciones o feedback en japonés.
- Sistemas de lectura en voz alta en japonés: lectura de textos breves, avisos o contenidos educativos con una voz consistente y clara.
- Prototipado rápido de interfaces de voz: su licencia CC BY 4.0 y su ligereza permiten incorporarlo en pruebas de concepto de asistentes o chatbots sin infraestructura GPU.
- Generación de material de audio para cursos o simulacros: producción de clips de voz sintética para ejercicios de comprensión oral o entrevistas simuladas.
- Evaluación de cadenas TTS: útil como referencia ligera para comparar prosodia y claridad frente a modelos TTS más grandes en japonés.
- Integración en pipelines de audio offline: al no requerir GPU y ejecutarse en GGUF con chibi-runtime, puede formar parte de flujos de generación de audio por lotes en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa ~3 MB en int4 y 4,5 millones de parámetros, por lo que debería caber holgadamente en cualquier entorno con pocos recursos.
- GPU recomendadas: no disponible en la información proporcionada. Por su tamaño, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, cualquier GPU de consumo e incluso CPU; no se especifican modelos concretos.
- Opciones de despliegue: runtime chibi-runtime con pesos GGUF; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de alternativas comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chibi-tts-female-professor-c | 4.533.451 | no disponible | CC BY 4.0 | Hugging Face (GGUF) |
| chibi-tts (base) | no disponible | no disponible | no disponible | no disponible |
| Otras alternativas TTS en japonés | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta japonés; no se documenta capacidad multilingüe.
- Modelo muy pequeño (4,5 millones de parámetros): es previsible una calidad de síntesis limitada frente a modelos TTS de mayor tamaño, aunque no hay benchmarks que lo cuantifiquen.
- No se dispone de información sobre sesgos, riesgo de alucinación o fidelidad prosódica.
- La voz es completamente sintética y no imita a ninguna persona real, según la model card; conviene evitar usos que sugieran identidad de una persona concreta.
- Restricción de licencia: CC BY 4.0 permite uso comercial, redistribución y modificación con atribución (nombre del autor y enlace a la página del modelo).
- Advertencia de la model card: las condiciones del modelo base (chibi-tts) y de las herramientas de generación de la voz docente podrían aplicarse además; deben revisarse sus licencias antes de producción.
- No se especifican requisitos de contexto, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- [Hugging Face: tecra-H/chibi-tts-female-professor-c](https://huggingface.co/tecra-H/chibi-tts-female-professor-c)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Licencia CC BY 4.0 en japonés](https://creativecommons.org/licenses/by/4.0/deed.ja)
