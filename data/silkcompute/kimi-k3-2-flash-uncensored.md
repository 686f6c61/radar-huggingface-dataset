# silkcompute/Kimi-K3.2-Flash-Uncensored

## Resumen

Kimi K3.2 Flash Uncensored es una entrada de Hugging Face publicada por silkcompute que anuncia una version "abliterated" (sin mecanismos de rechazo) del modelo Kimi K3.2 Flash de Moonshot AI, distribuida exclusivamente como API gestionada y no como pesos descargables. La ficha corresponde a un lanzamiento marcado como "coming soon": en el momento de la consulta el repositorio no contiene pesos, no tiene descargas ni likes y su model card remite a la plataforma de silkcompute para el acceso.

El modelo base, segun la model card, es la variante ligera "Flash" de Kimi K3.2, con una ventana de contexto de 1.048.576 tokens, entrada multimodal de texto, imagen y video, y niveles de esfuerzo de razonamiento seleccionables (low, high y max). La propuesta de silkcompute es ofrecer ese modelo con el comportamiento de rechazo eliminado y sin filtro de contenido adicional, orientado a agentes de programacion y flujos de razonamiento con tool calling.

Su relevancia practica es limitada por ahora: al tratarse de un anuncio sin pesos publicados ni resultados de evaluacion, no es posible desplegarlo localmente ni verificarlo tecnicamente. La unica via de uso prevista es la API compatible con OpenAI y Anthropic de silkcompute, con precios y disponibilidad que la propia model card remite a consultar en su web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kimi K3.2 Flash de Moonshot AI; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos; servicio solo via API) |
| Idiomas soportados | ingles (tag de idioma: en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (silkcompute indica que no aloja pesos descargables en este repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La model card identifica el modelo base como Kimi K3.2 Flash de Moonshot AI y describe unicamente caracteristicas de producto: ventana de contexto de 1M tokens, entrada de texto, imagen y video, y niveles de esfuerzo de razonamiento low, high y max. No se detalla si emplea transformer denso, mezcla de expertos, atencion lineal u otra variante, ni el numero de parametros.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni sobre el proceso de "abliteration" aplicado para eliminar el comportamiento de rechazo. La model card solo afirma que "se elimina el comportamiento de rechazo y Silk Compute no anade ningun filtro de contenido encima". No se especifica que tecnica de abliteration se uso, sobre que checkpoint se aplico ni si se verifico la degradacion de capacidades resultante.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de hasta 1.048.576 tokens.
- Entrada multimodal: texto, imagen y video (pipeline declarado: image-text-to-text).
- Razonamiento con esfuerzo configurable en tres niveles: low, high y max.
- Soporte de tool calling y function calling, segun los tags del repositorio.
- Orientado a agentes de programacion ("coding-agents") y razonamiento multi-paso.
- Comportamiento sin rechazo ("uncensored", "abliterated") y sin filtro de contenido anadido por el proveedor.
- Compatibilidad de API con los formatos de OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Integracion con Claude Code, Codex, OpenCode, Cursor y Hermes Agent mediante el CLI `npx silkcompute`.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Agentes de programacion autonoma: el modelo esta etiquetado como "coding-agents" y admite tool calling, por lo que puede integrarse en bucles de edicion de codigo, ejecucion de comandos y correccion de errores dentro de entornos como Claude Code o Cursor mediante el CLI de silkcompute.
- Analisis de repositorios completos: con 1M tokens de contexto puede cargar arboles de codigo extensos, historiales de commits o documentacion tecnica completa en una sola peticion, util para auditorias de seguridad o revisiones de arquitectura.
- Revision de capturas y grabaciones de interfaz: al aceptar imagen y video como entrada, sirve para depurar fallos de UI a partir de grabaciones de pantalla o para extraer texto de capturas en pipelines de soporte tecnico.
- Razonamiento de varios pasos con presupuesto ajustable: los niveles low, high y max permiten usar el nivel bajo en tareas de clasificacion o extraccion y el maximo en problemas de planificacion o matematicas, controlando coste y latencia.
- Investigacion sobre comportamiento de modelos sin rechazo: util para estudios de seguridad, evaluacion de sesgos o analisis de como cambia la utilidad al eliminar los mecanismos de refusal, siempre que se acepten las advertencias legales y eticas.
- Procesamiento de documentos largos en ingles: contratos, informes o articulos de decenas de miles de tokens que requieren resumen, extraccion de entidades o preguntas y respuestas sobre el contenido completo.
- Migracion de integraciones existentes: al exponer endpoints compatibles con OpenAI y Anthropic, un equipo puede cambiar el proveedor de un pipeline ya existente cambiando solo la URL base y la clave de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica despliegue local: silkcompute indica explicitamente que sirve los modelos por API y no aloja pesos descargables en este repositorio.
- VRAM estimada para inferencia: no disponible, al no existir pesos ni datos de parametros.
- GPU recomendadas: no disponible; el calculo lo realiza la infraestructura del proveedor.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente API gestionada en `https://api.silkcompute.com`, con SDK de OpenAI y formatos compatibles con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages; integracion con agentes mediante `npx silkcompute`.
- Latencia y throughput estimados: no disponibles. La model card solo publica precios por millon de tokens de los modelos ya activos (por ejemplo, Kimi K3.1 Pro Uncensored a 2,80 USD de entrada, 0,28 USD en cache y 8,00 USD de salida), no del modelo objeto de esta ficha.

## Comparativa con modelos similares

La model card incluye una tabla de los modelos que silkcompute sirve actualmente, que sirve como referencia de la misma familia de servicio. Kimi K3.2 Flash Uncensored no aparece en esa tabla porque esta marcado como "coming soon"; sus precios y disponibilidad no estan publicados.

| Modelo | Contexto | Modalidades | Entrada / Cache / Salida por 1M (USD) | Estado |
|---|---|---|---|---|
| Kimi K3.2 Flash Uncensored (esta ficha) | 1.048.576 | Texto, imagen, video | no disponible | Anunciado, sin pesos ni API activa |
| Kimi K3.1 Pro Uncensored | 1.048.576 | Texto, imagen, video | 2,80 / 0,28 / 8,00 | Disponible en API |
| DeepSeek-V4.1-Flash-1214-Uncensored | 1.048.576 | Texto, imagen | 0,24 / 0,038 / 0,90 | Disponible en API |
| GLM-5.3-Flash-Uncensored | 1.048.576 | Texto, imagen | 0,24 / 0,06 / 1,00 | Disponible en API |
| Qwen4-35B-A3B-Uncensored | 1.048.576 | Texto, imagen, video | 0,10 / 0,012 / 0,30 | Disponible en API |

Los precios corresponden a diciembre de 2026 segun la model card. No se dispone de comparativa tecnica (parametros, benchmarks, licencia) frente a estos modelos ni frente a alternativas fuera de silkcompute.

## Limitaciones y advertencias

- El repositorio esta marcado como "coming soon": no contiene pesos, no tiene descargas y no hay API activa para este modelo concreto en el momento de la consulta.
- Licencia no disponible: no se especifican terminos de uso comercial, redistribucion ni restricciones derivadas del modelo base de Moonshot AI.
- Modelo "abliterated" sin filtro de contenido: al eliminar los mecanismos de rechazo, puede generar contenido inapropiado, peligroso o ilegal segun el contexto, lo que traslada toda la responsabilidad de moderacion al desarrollador que lo integra.
- La abliteration suele degradar capacidades: no hay evaluaciones publicadas que confirmen que el rendimiento en codigo, razonamiento o tool calling se mantenga respecto al Kimi K3.2 Flash original.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni model card tecnica no es posible estimar la fiabilidad factual.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Dependencia de un unico proveedor: al no haber pesos descargables, no existe alternativa de autoalojamiento ni de portabilidad si el servicio cambia de precios o desaparece.
- Privacidad: la model card afirma que silkcompute no almacena prompts ni salidas, pero no se aportan detalles sobre retencion, jurisdiccion ni cumplimiento normativo.
- Trazabilidad limitada: el autor del repositorio es silkcompute, no Moonshot AI, y no se documenta que checkpoint exacto de Kimi K3.2 Flash se utilizo como base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/Kimi-K3.2-Flash-Uncensored
- Pagina de modelos de Silk Compute: https://silkcompute.com/models
- Alta y clave de API: https://platform.silkcompute.com/signup
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Documentacion del CLI: https://silkcompute.com/docs/cli
- Modelos activos de la misma familia en Hugging Face:
  - https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored
  - https://huggingface.co/silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored
  - https://huggingface.co/silkcompute/GLM-5.3-Uncensored
  - https://huggingface.co/silkcompute/GLM-5.3-Flash-Uncensored
  - https://huggingface.co/silkcompute/Qwen4-35B-A3B-Uncensored
  - https://huggingface.co/silkcompute/Hy4-Uncensored
  - https://huggingface.co/silkcompute/Ergo-1.0-Cyber
