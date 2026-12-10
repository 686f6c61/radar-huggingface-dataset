# OpenFormosa/BlueMagpie-TTS-v2

## Resumen

BlueMagpie-TTS-v2 es un modelo de síntesis de voz (text-to-speech) desarrollado por OpenFormosa, orientado específicamente al ecosistema lingüístico de Taiwán. Su rasgo diferencial es el soporte nativo de code-switching entre mandarín taiwanés, hokkien taiwanés (min nan) e inglés, un escenario poco cubierto por los motores TTS convencionales, que suelen tratar cada idioma como un dominio aislado. El modelo se distribuye bajo licencia Apache 2.0, aunque con acceso restringido (gated) en Hugging Face.

La información pública disponible es limitada: no se detallan el número de parámetros, la longitud de contexto ni los datos de entrenamiento. La model card lo etiqueta como un sistema de TTS controlable basado en flow matching, una técnica de generación que modela la transformación entre ruido y espectrograma mediante un campo de velocidades continuo, en lugar de la difusión estándar. El repositorio ocupa 2,6 GB e incluye pesos en PyTorch y ONNX.

Es relevante para equipos que construyen asistentes de voz, subtitulado o doblaje dirigidos a audiencias taiwanesas, donde la alternancia de lenguas dentro de una misma frase es la norma y no la excepción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con flow matching (detalles del backbone no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch y ONNX) |
| Idiomas soportados | zh (mandarín taiwanés), en, nan (hokkien taiwanés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El modelo se presenta como un sistema TTS controlable basado en flow matching, una familia de modelos generativos que aprenden un campo vectorial que transporta una distribución simple (ruido gaussiano) hacia la distribución objetivo (representaciones acústicas). Frente a la difusión clásica, el flow matching suele requerir menos pasos de muestreo y ofrece trayectorias más rectas, lo que se traduce en menor latencia de síntesis. No se especifica el tipo de backbone (transformer, convolucional o híbrido), el vocoder asociado ni el esquema de representación acústica empleado.

No hay información publicada sobre el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de alineamiento preferencial (RLHF/DPO). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. La etiqueta "controllable-tts" sugiere que el modelo acepta algún tipo de condicionamiento sobre prosodia, estilo o hablante, pero los parámetros concretos de control no están documentados en la información disponible.

## Capacidades

- Síntesis de voz en mandarín taiwanés, inglés y hokkien taiwanés.
- Code-switching intra-frase: alternancia de lenguas dentro de una misma emisión, capacidad poco frecuente en motores TTS.
- TTS controlable (la naturaleza exacta de los controles no está documentada).
- Generación basada en flow matching, con muestreo potencialmente más eficiente que la difusión estándar.
- Exportación a ONNX, lo que facilita el despliegue en entornos sin PyTorch.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Asistentes de voz para el mercado taiwanés: el modelo puede sintetizar respuestas que mezclan mandarín y hokkien según el registro del usuario, algo habitual en conversaciones reales en Taiwán.
- Doblaje y localización de contenido audiovisual: permite generar pistas de voz que respetan la alternancia de lenguas presente en guiones originales, evitando el efecto de "doblaje plano".
- Lectura de noticias y artículos con nombres propios en inglés: el code-switching integrado evita la pronunciación forzada de términos extranjeros.
- Sistemas de accesibilidad (lectores de pantalla) para usuarios taiwaneses que alternan lenguas en su día a día.
- Generación de audiolibros y pódcasts con voces sintéticas en registros coloquiales de hokkien taiwanés, un recurso escaso en el ecosistema TTS.
- Prototipado rápido de interfaces de voz: la exportación ONNX permite integrar el modelo en aplicaciones de escritorio o web sin depender del stack de PyTorch.
- Investigación lingüística: generación de estímulos controlados para estudios de percepción del code-switching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 2,6 GB, lo que sugiere que la inferencia podría caber en GPUs consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del repo (2,6 GB) es compatible con tarjetas de 8 GB o más, pero el dato no está verificado.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime (según los formatos publicados). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Code-switching | Licencia | Acceso |
|---|---|---|---|---|
| BlueMagpie-TTS-v2 | zh (Taiwán), en, nan | Sí (intra-frase) | Apache 2.0 | Gated |
| Modelos TTS multilingües genéricos (p. ej. XTTS, Bark) | Múltiples | Limitado o no documentado | Varía | Abierto |
| Motores TTS comerciales (Azure, Google) | Múltiples | Parcial, según configuración | Propietaria | API |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Documentación escasa: no se publican parámetros, contexto, datos de entrenamiento ni benchmarks, lo que dificulta la evaluación previa.
- Cobertura lingüística acotada: aunque soporta tres lenguas, está especializado en variantes de Taiwán; su comportamiento en mandarín continental o hokkien de otras regiones no está documentado.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir prosodia incorrecta o artefactos en entradas fuera de distribución.
- Sesgos de hablante: no se documenta la diversidad de voces del corpus de entrenamiento, por lo que puede reproducir sesgos de género, edad o acento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated.
- Sin garantías de producción: la ausencia de benchmarks y de informes de latencia hace recomendable una validación propia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/BlueMagpie-TTS-v2
- Organización OpenFormosa en Hugging Face: https://huggingface.co/OpenFormosa
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
