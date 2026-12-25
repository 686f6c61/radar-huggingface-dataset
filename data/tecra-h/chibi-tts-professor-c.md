# tecra-H/chibi-tts-professor-c

## Resumen

chibi-tts-professor-c es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por tecra-H para el entorno de ejecución chibi-runtime. Se trata de un ajuste fino (fine-tuning) del modelo base simulacra-inc/chibi-tts mediante el procedimiento add-voice del propio runtime, y da lugar a la voz `professor-c`: un personaje masculino tranquilo, concebido como un profesor universitario de unos 50 años, totalmente sintético y pensado para prácticas de entrevistas con IA. No imita ni se basa en ninguna persona real.

El modelo resuelve un problema muy concreto: disponer de una voz japonesa ligera y desplegable en cliente (navegador o Node.js vía chibi-runtime) para aplicaciones interactivas de conversación y entrenamiento de entrevistas, sin depender de servicios de TTS en la nube. Con 4.533.451 parámetros totales y un fichero GGUF cuantizado en int4 de aproximadamente 3,1 MB, es un modelo extremadamente pequeño y de baja latencia, adecuado para entornos con recursos muy limitados.

Su relevancia actual radica en que ilustra el ecosistema emergente de TTS compactos en formato GGUF ejecutables con runtimes ligeros en JavaScript, frente a alternativas basadas en servicios externos. La licencia CC BY 4.0 permite uso comercial con atribución, lo que facilita su integración en productos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de chibi-tts; arquitectura interna no especificada en la información proporcionada) |
| Parámetros totales | 4.533.451 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (fichero GGUF `chibi-tts-int4.gguf`, ~3,1 MB) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (incluye además las voces originales `yamato` y `mio`) |
| Pipeline | text-to-speech |
| Tipo de voz | voz sintética masculina, profesor universitario de unos 50 años |

## Arquitectura y entrenamiento

La arquitectura interna no viene detallada en la información disponible; el modelo se apoya en el sistema chibi-tts de simulacra-inc y se ejecuta mediante chibi-runtime. Se trata de un modelo de conversión texto-a-audio (TTS) con soporte para múltiples voces seleccionables mediante el parámetro `voice`. El fichero GGUF entregado incluye la voz nueva `professor-c` junto con las voces originales `yamato` y `mio`.

El entrenamiento consistió en 1.000 pasos de ajuste fino partiendo de simulacra-inc/chibi-tts, utilizando una voz profesora sintética (teacher voice) como referencia y el procedimiento add-voice de chibi-runtime. La lectura del japonés (componente chibi-yomi) se obtiene del modelo oficial del runtime. No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto de entrada.
- Voz seleccionable: `professor-c` (nueva) además de las voces heredadas `yamato` y `mio`.
- Integración mediante la API de chibi-runtime (`load` y `speak`), que devuelve audio y frecuencia de muestreo.
- Ejecución local ligera en entornos JavaScript (Node.js/navegador), sin depender de la nube.
- La lectura del japonés (chibi-yomi) se delega al modelo oficial del runtime.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Prácticas de entrevista con IA: el modelo se diseñó específicamente para este escenario, proporcionando la voz del entrevistador (profesor universitario) en sesiones de simulación conversacional.
- Aplicaciones de conversación interactiva en japonés: integración de la voz en chatbots o asistentes que necesitan una voz masculina calmada y consistente con baja latencia.
- Herramientas de aprendizaje de idiomas: generación de audio en japonés para ejercicios de comprensión auditiva o repetición de frases.
- Prototipos y demos en navegador: al pesar ~3,1 MB en int4, puede cargarse en clientes web con chibi-runtime para demos rápidas sin servidor.
- Contenido accesible y locuciones: generación de narraciones en japonés para aplicaciones de accesibilidad o guiones de audio.
- Integración en juegos o experiencias interactivas: personajes con voz NPC en japonés ejecutables en cliente.
- Pipelines de datos sintéticos: uso de la voz `professor-c` como fuente de audio para pruebas de sistemas ASR o generación de datasets de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula en términos de requisitos; el fichero GGUF int4 ocupa ~3,1 MB, por lo que es apto para CPU.
- GPU recomendadas: no se especifica ninguna; dado el tamaño, se ejecuta sin GPU en CPU/móvil/entornos ligeros.
- Compatibilidad con GPU de consumo: sí, cabe con enorme margen en cualquier GPU de consumo y también en dispositivos sin GPU.
- Opciones de despliegue: chibi-runtime (`chibi-runtime/tts`, método `load` + `speak`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el tamaño int4 sugiere latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada, más allá de su relación con el modelo base del que deriva.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tecra-H/chibi-tts-professor-c | 4.533.451 | no disponible | CC BY 4.0 | Hugging Face | Voz `professor-c`, fine-tune de chibi-tts |
| simulacra-inc/chibi-tts | no disponible | no disponible | no disponible | Hugging Face | Modelo base; voces `yamato` y `mio` |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance de idioma: solo japonés; no soporta otros idiomas.
- Calidad fonética: algunos sonidos palatalizados (por ejemplo 「にゅ」 en 「入学後」) pueden sonar amortiguados en comparación con las voces originales.
- Sesgos: la voz está diseñada como personaje sintético; no hay información sobre sesgos.
- Riesgo de alucinación: no aplica en el sentido textual de un LLM, pero el TTS puede producir una pronunciación incorrecta de kanji o términos ambiguos (la lectura depende de chibi-yomi).
- Licencia: CC BY 4.0 permite uso comercial, redistribución y modificación con atribución (nombre del autor y enlace a la página). Deben revisarse además las condiciones del modelo base (chibi-tts) y de las herramientas de generación de la voz profesora, que podrían aplicarse igualmente.
- Producción: solo hay 147 descargas y 0 likes; es un modelo reciente, con solapamiento de licencias pendiente de verificar.
- No hay datos de rendimiento ni benchmarks que permitan garantizar calidad en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tecra-H/chibi-tts-professor-c
- chibi-runtime (npm): https://www.npmjs.com/package/chibi-runtime
- Modelo base chibi-tts: https://huggingface.co/simulacra-inc/chibi-tts
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY 4.0 (japonés): https://creativecommons.org/licenses/by/4.0/deed.ja
