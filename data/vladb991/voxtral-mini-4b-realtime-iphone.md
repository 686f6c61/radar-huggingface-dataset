# vladb991/voxtral-mini-4b-realtime-iphone

## Resumen

`vladb991/voxtral-mini-4b-realtime-iphone` es una adaptación podada y cuantizada del modelo de reconocimiento automático del habla (ASR) en streaming `mistralai/Voxtral-Mini-4B-Realtime-2602`, publicada por el usuario vladb991 el 29 de diciembre de 2026. Su objetivo es ejecutar transcripción de voz en tiempo real sobre hardware Apple (iOS/Metal), reduciendo el peso del modelo original hasta un repositorio de 1,5 GB y un formato optimizado para GPU integradas de iPhone.

El modelo deriva de la familia Voxtral Mini de Mistral AI, con arquitectura de tipo transformer orientada a audio y capacidades de streaming (etiqueta `voxtral_realtime`). Esta variante aplica poda (`pruned`) y cuantización (`quantized`) específicas para el backend Metal, lo que la hace relevante para desarrolladores que necesitan ASR local, sin conexión y de baja latencia en dispositivos móviles, evitando el envío de audio a la nube.

La información publicada es limitada: el modelo declara únicamente alemán (`de`) como idioma soportado, no tiene descargas registradas (0 descargas, 2 likes) y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para audio (derivada de Voxtral Mini 4B Realtime); detalles concretos no disponibles |
| Parametros totales | El nombre indica 4B en el modelo base; el número exacto tras poda y cuantización no está disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizado (tipo exacto no disponible); formato optimizado para Metal/iOS |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 1,5 GB; compatible con Metal) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del modelo base `mistralai/Voxtral-Mini-4B-Realtime-2602`, perteneciente a la familia Voxtral Mini de Mistral AI, diseñada para reconocimiento de voz en streaming con arquitectura transformer. La variante publicada aplica técnicas de poda y cuantización para reducir tamaño y coste computacional, orientadas a la ejecución mediante el framework Metal de Apple en dispositivos iOS.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá de las inherentes al modelo base (streaming en tiempo real) y a las transformaciones de poda y cuantización aplicadas. Todos estos aspectos deben considerarse "no disponibles" en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en tiempo real con capacidad de streaming, según las etiquetas del modelo.
- Orientado a ejecución local en dispositivos Apple con backend Metal (iOS), pensado para inferencia en el dispositivo.
- Soporte multilingüe limitado: solo alemán (`de`) declarado.
- Capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada (el pipeline declarado es exclusivamente ASR).
- Modo de pensamiento y otras capacidades especiales: no disponibles.

## Casos de uso

- Transcripción de voz en tiempo real en apps iOS: el modelo está optimizado para Metal y streaming, por lo que puede integrarse en aplicaciones nativas para transcribir dictado, notas de voz o reuniones sin conexión.
- Asistentes de voz locales en iPhone: al ejecutar ASR en el dispositivo, se evita enviar audio a servidores, reduciendo latencia y mejorando la privacidad en flujos de comandos de voz.
- Subtitulado en directo de contenido en alemán: su capacidad de streaming permite generar subtítulos incrementales en tiempo real en grabaciones o videollamadas en lengua alemana.
- Aplicaciones de accesibilidad: transcripción instantánea de conversaciones presenciales para usuarios con discapacidad auditiva, funcionando localmente en el móvil.
- Procesamiento de voz en entornos sin conectividad: grabadoras o apps de campo que requieren transcripción en alemán sin acceso a red, aprovechando el tamaño reducido (1,5 GB) del repositorio.
- Integración en pipelines de agentes de voz: servir como componente ASR en sistemas de voz conversacional que después procesan el texto con un LLM local en el propio dispositivo.
- Prototipado de investigación en ASR móvil: base podada y cuantizada para experimentar con despliegues en tiempo real en hardware Apple con recursos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible exactamente; el repositorio ocupa 1,5 GB, lo que sugiere un consumo de memoria significativamente menor que el modelo base de 4B.
- GPU recomendadas: diseñado específicamente para GPU Apple vía Metal (iOS); compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) no está indicada.
- Ejecución en GPU de consumo: orientado a hardware Apple integrado (iPhone), no se especifican otros formatos.
- Opciones de despliegue: backend Metal/iOS; no se confirma compatibilidad con vLLM, llama.cpp, Ollama, TGI u otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vladb991/voxtral-mini-4b-realtime-iphone | 4B (base), exacto no disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Gated, 0 descargas |
| mistralai/Voxtral-Mini-4B-Realtime-2602 (base) | 4B | No disponible | No disponible en la información | No especificada aquí | Disponible en HF (base) |

No se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Solo admite alemán (`de`); no hay soporte declarado para castellano ni otros idiomas.
- Sin benchmarks publicados: el rendimiento real tras poda y cuantización no está verificado.
- No se detallan los parámetros exactos tras la poda ni el tipo de cuantización, lo que dificulta predecir calidad y consumo de memoria.
- Modelo publicado por un usuario individual (vladb991) con 0 descargas; no hay evidencia de validación extensa en producción.
- Riesgo de alucinación y calidad de transcripción desconocidos al no haber evaluaciones publicadas.
- Licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base (no especificadas aquí) y los requisitos de acceso gated.

## Enlaces

- Hugging Face: https://huggingface.co/vladb991/voxtral-mini-4b-realtime-iphone
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
