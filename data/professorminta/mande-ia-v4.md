# Professorminta/mande-ia.v4

## Resumen

Mande-IA v4 es un asistente conversacional creado por Professor Issa Minta (Minta Services, Malí) orientado a responder en bambara (bamanankan), francés e inglés, con especial enfasis en el contexto maliense. No es un modelo entrenado desde cero: se distribuye como una configuracion de Ollama sobre `meta-llama/Llama-3.1-8B-Instruct`, con un system prompt especifico de Mande-IA, una respuesta de ejemplo y parametros de generacion ajustados (temperatura 0.5, contexto de 8192 tokens y penalizacion de repeticion 1.1).

Su relevancia reside en el enfoque de despliegue: un asistente para lenguas africanas de bajos recursos que funciona completamente offline, con una descarga de unos 5 GB y un requisito minimo de 8 GB de RAM (16 GB recomendados). El autor indica explicitamente que el modelo aun no ha sido fine-tuneado y que el ajuste con datos propios en bambara es el siguiente paso, por lo que las capacidades en esa lengua provienen del prompt y no de un entrenamiento adicional.

La ficha se publica en Hugging Face con 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion del 24 de diciembre de 2026 y ultima actualizacion del 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (segun configuracion de generacion del autor) |
| Tipos de cuantizacion | No disponible; la distribucion via Ollama implica cuantizacion GGUF del orden de 5 GB |
| Idiomas soportados | Bambara (bm), frances (fr), ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | No disponible en el repositorio de Hugging Face; la distribucion oficial es via Ollama (GGUF) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Pipeline | text-generation |
| Autoria | Professorminta (Professor Issa Minta, Minta Services, Mali) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct, un transformer decoder-only de 8.000 millones de parametros desarrollado por Meta. Mande-IA v4 no modifica los pesos: el autor lo describe como una configuracion (Modelfile) que anade un system prompt de Mande-IA, una respuesta de ejemplo y ajustes de generacion (temperatura 0.5, ventana de 8192 tokens, repeat penalty 1.1). El repositorio de Hugging Face aloja el `Modelfile` que define esta configuracion.

No se ha realizado fine-tuning sobre datos en bambara en esta version; el autor lo senala como el siguiente paso del proyecto. No hay informacion disponible en la documentacion consultada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.). El proyecto mantiene un dataset publico asociado, `Professorminta/mande-ia-bambara-lexicon`, destinado a la recoleccion y revision de datos en bambara.

## Capacidades

- Generacion de texto conversacional en bambara, frances e ingles, respondiendo en el idioma del mensaje del usuario.
- Estilo didactico: explica lecciones paso a paso como un profesor y plantea tres preguntas de comprobacion de comprension.
- Redaccion estructurada: propone planes numerados para informes y tesis.
- Tolerancia a entradas informales: comprende mensajes escritos rapidamente y sin acentos (por ejemplo, «bjr», «slt», «i ni ce»).
- Uso de frases cortas, vocabulario sencillo y ejemplos propios de Mali.
- Comportamiento de abstenccion: indica cuando no sabe algo, por ejemplo precios actuales, en lugar de inventar.
- Generacion de texto en general heredada de Llama 3.1 8B Instruct (razonamiento, codigo, matematicas), aunque el autor no documenta capacidades especificas de tool calling, agentes o vision en esta version.
- Modo offline: no requiere conexion a internet tras la descarga.

## Casos de uso

- Educacion offline en escuelas y zonas rurales de Mali: el modelo puede usarse desde un ordenador sin conexion para explicar materias paso a paso y verificar la comprension con preguntas, gracias a su estilo docente y a la ventana de 8192 tokens.
- Apoyo a estudiantes universitarios en la redaccion de informes y tesis: propone planes numerados y estructuras de seccion, con la opcion de responder en frances o bambara segun el idioma del alumno.
- Atencion a usuarios poco familiarizados con el frances escrito: al tolerar mensajes abreviados y sin acentos («bjr», «slt»), reduce la friccion en consultas informales en contextos administrativos o de servicios.
- Difusion de contenidos bilingues en organizaciones locales: traduccion y reformulacion de mensajes entre bambara, frances e ingles con vocabulario sencillo y ejemplos locales.
- Formacion en alfabetizacion digital y modelos de IA: el proyecto incluye un modulo de curso (Minta Academy, modulo 8) para instalar Ollama y construir un asistente propio, usando este modelo como ejemplo practico.
- Despliegue en entornos con hardware modesto y sin internet: con 8 GB de RAM minimos y una descarga de unos 5 GB, puede ejecutarse en portatiles convencionales, lo que facilita su uso en contextos con conectividad intermitente.
- Base para investigacion en lenguas africanas de bajos recursos: el `Modelfile` y el dataset `mande-ia-bambara-lexicon` sirven como punto de partida para fine-tuning y evaluacion en bambara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: 8 GB de RAM como minimo; 16 GB recomendados, segun la model card.
- Tamano de descarga: aproximadamente 5 GB (una sola vez).
- VRAM estimada para inferencia: no disponible de forma explicita; una cuantizacion GGUF de unos 5 GB encaja en GPUs consumer con 8 GB de VRAM o mas, aunque la model card no detalla requisitos de GPU.
- GPU recomendadas: no disponibles. El proyecto esta pensado para ejecucion via Ollama en CPU o GPU, sin recomendaciones de modelo concretas.
- Opciones de despliegue: Ollama es el metodo documentado (`ollama run professor-minta/mande-ia.v4`). No se mencionan vLLM, llama.cpp directo ni TGI, aunque al ser un GGUF sobre Llama 3.1 8B son tecnicamente aplicables; no hay datos publicados al respecto.
- Latencia y throughput estimados: no disponibles.
- Funcionamiento offline: si, tras la descarga inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mande-IA v4 | 8B | 8192 tokens | bm, fr, en | Llama 3.1 Community License | Ollama, Hugging Face |
| Mande-IA v3 | 3B (Llama 3.2 3B Instruct) | No disponible | bm, fr, en | No disponible en la informacion; por base, licencia Llama 3.2 | Ollama, Hugging Face, Space de chat |
| Llama 3.1 8B Instruct | 8B | 131072 tokens (modelo base) | Multilingue (sin bambara documentado) | Llama 3.1 Community License | Hugging Face, Ollama, vLLM |

La diferencia principal frente al modelo base es el prompt y la orientacion cultural en bambara, no los pesos; frente a v3, v4 ofrece un modelo base mayor (8B frente a 3B) a cambio de descarga y memoria superiores. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El bambara aun esta en desarrollo y puede contener errores; el autor solicita contribuciones en data.mintaservices.com.
- No es un modelo fine-tuneado: las capacidades en bambara dependen del prompt y la respuesta de ejemplo, no de entrenamiento adicional.
- Modo offline: no conoce noticias, el tiempo meteorologico ni precios actuales.
- Riesgo de alucinacion: el autor advierte de que puede equivocarse y recomienda consultar con un profesional en temas de salud, dinero o legales.
- Sesgos conocidos: no documentados en la model card; al heredar los pesos de Llama 3.1 8B Instruct, arrastra los sesgos del modelo base.
- Restricciones de licencia: Llama 3.1 Community License; uso comercial sujeto a los terminos de dicha licencia, no a una licencia permisiva como Apache 2.0 o MIT.
- Advertencia de produccion: el modelo se publica con 0 descargas y 0 likes, sin evaluaciones independientes publicadas; conviene validar su comportamiento en bambara antes de un despliegue real.
- Los pesos no se alojan en el repositorio de Hugging Face; la ejecucion oficial es via Ollama, lo que condiciona la integracion con otros servidores de inferencia.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Professorminta/mande-ia.v4)
- [Version v3 del modelo](https://huggingface.co/Professorminta/mande-ia.v3)
- [Mande-IA Chat (Space)](https://huggingface.co/spaces/Professorminta/mande-ia-chat)
- [Dataset de lexico en bambara](https://huggingface.co/datasets/Professorminta/mande-ia-bambara-lexicon)
- [Pagina en Ollama](https://ollama.com/professor-minta/mande-ia.v4)
- [Repositorio de codigo en GitHub](https://github.com/Professor-minta/Mande-IA)
- [Version online (voz, fotos, llamadas)](https://ia.mintaservices.com)
- [Minta Services](https://mintaservices.com)
- [Curso: Minta Academy, modulo 8](https://mintaservices.com/academy/08-ollama-mande-ia.html)
- [Licencia Llama 3.1 Community License](https://www.llama.com/llama3_1/license/)
- [Recogida y revision de datos en bambara](https://data.mintaservices.com)
