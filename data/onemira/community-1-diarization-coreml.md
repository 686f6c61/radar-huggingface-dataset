# onemira/community-1-diarization-coreml

## Resumen

Community-1 Core ML assets for OneMira es un repositorio de artefactos (assets) de diarizacion de hablantes ya convertidos a formato Core ML, publicados por OneMira para su uso en su pipeline de etiquetado de hablantes offline. No se trata de un modelo entrenado por OneMira, sino de un espejo (mirror) byte a byte de los pesos originales del modelo pyannote/speaker-diarization-community-1, convertidos a Core ML por FluidInference y empaquetados para ejecucion nativa en macOS mediante el runtime de Apple Core ML.

El proposito del repositorio es servir como artefacto de inferencia local para la funcionalidad de identificacion de hablantes (Speaker ID) de los productos OneMira (aplicacion de escritorio, iOS y grabadora C1). Segun la model card, el modelo corre en local tras la descarga inicial, sin subida obligatoria a la nube ni limite de minutos. Incluye un grafo de embeddings que expone caracteristicas crudas antes de la normalizacion L2, de modo que OneMira pueda preservar la semantica de centrado PLDA del pipeline original de pyannote.

La relevancia actual es acotada: es un artefacto de integracion para un ecosistema de producto concreto, no un modelo generalista. No hay datos publicados sobre arquitectura interna, numero de parametros ni ventana de contexto, y el tamano del repositorio aparece como 0.0 GB en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de pyannote/speaker-diarization-community-1, convertido a Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de diarizacion, no de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en el repo; la model card del producto menciona 99 idiomas para la funcionalidad Speaker ID |
| Licencia | cc-by-4.0 |
| Formato de pesos | Core ML (artefactos .mlmodel/.mlpackage segun conversion de FluidInference) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento en la informacion proporcionada. El repositorio no incluye entrenamiento ni actualizacion de pesos: es un espejo de los pesos originales de pyannote/speaker-diarization-community-1 (contribuidores de pyannote, licencia CC BY 4.0), convertidos a Core ML por FluidInference en la revision `1ed7a662fdc7109e36d822db793ee6eebdaf8594`.

La innovacion tecnica destacable es la exposicion de caracteristicas crudas antes de la normalizacion L2 en el grafo de embeddings convertido, lo que permite a OneMira replicar el centrado PLDA del pipeline upstream. El repositorio incluye `SOURCE.json` con procedencia upstream y tamano/SHA-256 de cada artefacto, y `NOTICE.txt` con atribucion y textos de licencia, incluido el aviso Apache-2.0 del pipeline nativo FluidAudio. La propia model card advierte que la conversion historica presenta limitaciones de procedencia descritas por FluidInference y que este espejo no garantiza una conversion upstream reproducible.

## Capacidades

- Diarizacion de hablantes (separacion y etiquetado de hablantes en audio).
- Ejecucion local en dispositivo (on-device) mediante el runtime Apple Core ML en macOS.
- Funcionamiento offline tras la descarga inicial, sin subida obligatoria a la nube.
- Integracion como etapa del pipeline de Speaker ID de OneMira (desktop macOS 12+, Windows 10/11, iOS 18.0+ y grabadora C1).
- Preservacion de la semantica de centrado PLDA del pipeline pyannote original.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Etiquetado de hablantes en reuniones grabadas localmente: el artefacto Core ML se ejecuta en macOS para separar y etiquetar intervenciones de multiples hablantes sin enviar el audio a la nube.
- Transcripcion con identificacion de hablante en la grabadora C1: el modelo aporta la etapa de diarizacion sobre el audio capturado por el dispositivo, manteniendo el procesamiento en local.
- Entrevistas y llamadas en aplicaciones de escritorio: permite distinguir entrevistador y entrevistado en la transcripcion offline de OneMira Desktop.
- Flujos con requisitos de privacidad: al ejecutarse en dispositivo, encaja en escenarios donde el audio no puede salir del equipo (entornos sanitarios, legales o corporativos con politicas estrictas).
- Procesamiento por lotes de archivos de audio en macOS: integrable en scripts o pipelines que invoquen Core ML para diarizar colecciones de grabaciones sin coste por minuto.
- Integracion en productos derivados sobre el ecosistema OneMira: desarrolladores que construyan sobre las herramientas abiertas (CLI, MCP, OKF) pueden reutilizar el artefacto como componente de diarizacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no aplica en el sentido tradicional; el artefacto esta pensado para el runtime Apple Core ML en macOS, que puede usar CPU, GPU o Neural Engine del chip Apple.
- Compatibilidad con GPU de consumo: no disponible; depende del soporte de Core ML en el hardware Apple concreto.
- Opciones de despliegue: Apple Core ML (macOS). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Notas |
|---|---|---|---|---|
| onemira/community-1-diarization-coreml | Diarizacion de hablantes (Core ML) | CC BY 4.0 | Core ML | Espejo de pyannote convertido; enfocado a OneMira |
| pyannote/speaker-diarization-community-1 | Diarizacion de hablantes (upstream) | CC BY 4.0 | Pesos originales | Modelo fuente del que deriva este repositorio |
| FluidInference/speaker-diarization-coreml | Diarizacion de hablantes (Core ML) | no disponible | Core ML | Conversion original de la que procede este espejo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un repositorio de artefactos, no una aplicacion ni un servicio de transcripcion en la nube; requiere integracion en un runtime Core ML.
- La model card reconoce limitaciones de procedencia en la conversion historica y no garantiza una conversion upstream reproducible.
- No hay informacion publicada sobre sesgos, tasas de error de diarizacion ni comportamiento en condiciones acusticas adversas.
- La cobertura de idiomas (99 segun la model card del producto) se refiere a la funcionalidad de producto, no a una especificacion tecnica del artefacto.
- Licencia CC BY 4.0: permite uso comercial con atribucion; deben respetarse los avisos de `NOTICE.txt`, incluida la atribucion a pyannote y el aviso Apache-2.0 de FluidAudio.
- Dependencia de la plataforma Apple Core ML; no es portable directamente a otros runtimes sin conversion adicional.
- El tamano del repositorio figura como 0.0 GB, dato que no permite estimar el peso real de los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemira/community-1-diarization-coreml
- Modelo upstream pyannote: https://huggingface.co/pyannote/speaker-diarization-community-1
- Conversion Core ML de FluidInference: https://huggingface.co/FluidInference/speaker-diarization-coreml
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- Comparativas OneMira: https://onemira.com/compare
- Guia de grabadora sin suscripcion: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset TCO: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- Servidor MCP OKF Wiki: https://github.com/onemira-space/okf-wiki-mcp
- Registro MCP: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- MCP Server Card: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de reuniones: https://onemira.com/meeting-minutes-templates
