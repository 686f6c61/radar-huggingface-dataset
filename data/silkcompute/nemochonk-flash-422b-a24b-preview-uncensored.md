# silkcompute/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una entrada de repositorio de Hugging Face publicada por silkcompute que anuncia una version "abliterated" (sin mecanismos de rechazo) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview. Segun la model card, el modelo base es un Mixture-of-Experts de 422B parametros totales con 24B parametros activos, ventana de contexto de 1M tokens, entrada de texto e imagen y niveles de esfuerzo de razonamiento configurables (`low`, `high`, `max`).

La relevancia de esta ficha es limitada: el repositorio no aloja pesos descargables. silkcompute distribuye el modelo exclusivamente a traves de su API compatible con OpenAI y Anthropic, y en el momento de la publicacion el modelo figura como "coming soon". El repositorio actua como pagina de anuncio y punto de entrada comercial, no como artefacto tecnico reproducible.

Para desarrolladores e investigadores, la ficha sirve para documentar que existe una oferta comercial de inferencia sobre una variante sin filtros de un MoE de 422B/24B con contexto de 1M, pero no permite evaluacion local, auditoria de pesos ni verificacion independiente de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); detalles de capas y atencion no disponibles |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (solo servicio API; no se publican pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio no aloja pesos, solo acceso via API |

## Arquitectura y entrenamiento

La model card describe el modelo base como un Mixture-of-Experts de 422B parametros totales y 24B activos, con soporte multimodal de entrada (texto e imagen, pipeline `image-text-to-text`) y una ventana de contexto de 1M tokens. No se proporcionan detalles sobre numero de capas, dimensiones ocultas, numero de expertos, mecanismo de atencion ni estrategia de enrutamiento.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica intervencion documentada es la "abliteration", que segun la model card elimina el comportamiento de rechazo del modelo base; no se especifica la metodologia (direccion de abliteracion, capas afectadas, impacto medido en benchmarks). Tampoco se documenta el proceso de entrenamiento del modelo base original ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento, con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Entrada multimodal de imagen y texto (pipeline declarado `image-text-to-text`).
- Soporte de tool calling / function calling, segun las etiquetas del repositorio.
- Orientado a agentes de programacion (`coding-agents`) y razonamiento multi-paso.
- Comportamiento sin rechazo ("uncensored", "abliterated"): la model card indica que el comportamiento de rechazo se ha eliminado y que silkcompute no anade filtros de contenido.
- Idiomas: solo ingles declarado.
- Compatibilidad de API: OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- No se documentan capacidades de audio, video ni modo "thinking" explicito mas alla de los niveles de esfuerzo de razonamiento.

## Casos de uso

- Agentes de programacion integrados en IDE y CLI: la model card indica compatibilidad con Claude Code, Codex, OpenCode, Cursor y Hermes Agent mediante `npx silkcompute`. El contexto de 1M tokens permite mantener repositorios completos o historiales largos de edicion en la ventana.
- Pipelines de generacion de codigo via API: al exponer una interfaz compatible con OpenAI, puede sustituir al endpoint de OpenAI en scripts existentes cambiando `base_url` y la clave, sin reescribir el cliente.
- Analisis de imagenes con contexto textual largo: el pipeline `image-text-to-text` y la ventana de 1M habilitan tareas como revision de capturas de pantalla junto a documentacion extensa o extraccion de datos de diagramas con instrucciones largas.
- Razonamiento multi-paso con esfuerzo configurable: los niveles `low`, `high` y `max` permiten ajustar coste y latencia segun la tarea, por ejemplo `low` para clasificacion y `max` para depuracion de codigo compleja.
- Investigacion sobre comportamiento sin rechazo: util para estudiar diferencias de respuesta entre el modelo base y la variante abliterated en tareas de seguridad y alineacion, siempre que se acepte la ausencia de acceso a pesos.
- Prototipado rapido de aplicaciones conversacionales: el acceso por API evita aprovisionar GPU para un modelo de 422B parametros, lo que reduce la barrera para pruebas de concepto.
- Evaluacion comparativa de proveedores: al soportar los formatos de OpenAI y Anthropic, puede incluirse en harnesses de evaluacion existentes como un endpoint adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni para el modelo base ni para la variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia local: no aplica directamente, ya que el repositorio no publica pesos descargables. Como referencia teorica, un MoE de 422B parametros en precision BF16 requeriria del orden de 844 GB de memoria solo para pesos, lo que exige nodos multi-GPU; con cuantizacion agresiva (por ejemplo 4 bits) se situaria en torno a 210-230 GB, todavia fuera de GPU de consumo.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, el despliegue self-hosted requeriria clusters con H100/H200 o A100 de 80 GB en configuracion multi-nodo.
- GPU de consumo: no cabe en RTX 4090, RTX 3090 ni similares, ni siquiera con cuantizacion, dado el tamano total de parametros.
- Opciones de despliegue: exclusivamente API gestionada por silkcompute en `https://api.silkcompute.com`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una tabla de modelos servidos por silkcompute con precios de diciembre de 2026. Se reproduce como referencia comparativa de la oferta del mismo proveedor, no como comparativa tecnica verificada:

| Modelo | Contexto | Modalidades | Entrada / Cacheado / Salida por 1M |
|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored | 1.048.576 | Texto, imagenes | no disponible (coming soon) |
| DeepSeek-V4.1-Flash-1214-Uncensored | 1.048.576 | Texto, imagenes | $0,24 / $0,038 / $0,90 |
| Kimi-K3.1-Pro-Uncensored | 1.048.576 | Texto, imagenes, video | $2,80 / $0,28 / $8,00 |
| GLM-5.3-Uncensored | 1.048.576 | Texto | $1,50 / $0,30 / $3,00 |
| GLM-5.3-Flash-Uncensored | 1.048.576 | Texto, imagenes | $0,24 / $0,06 / $1,00 |
| Qwen4-35B-A3B-Uncensored | 1.048.576 | Texto, imagenes, video | $0,10 / $0,012 / $0,30 |
| Hy4-Uncensored | 1.048.576 | Texto, imagenes | $1,60 / $0,30 / $3,20 |
| Ergo-1.0-Cyber | 1.048.576 | Texto | $1,20 / $0,036 / $3,60 |

No hay datos publicados de parametros, benchmarks ni licencia para estos modelos alternativos en la informacion disponible, por lo que la comparativa se limita a contexto, modalidades y precio.

## Limitaciones y advertencias

- El modelo figura como "coming soon": no hay pesos, no hay endpoint activo y no hay fecha de disponibilidad confirmada.
- No se publica licencia. El uso comercial a traves de la API depende de los terminos de servicio de silkcompute, no verificables desde el repositorio.
- La abliteration elimina el comportamiento de rechazo; no se documenta el impacto en calidad, coherencia ni seguridad. Es esperable mayor probabilidad de generar contenido danino o no deseado, y no hay evaluaciones publicadas que cuantifiquen la degradacion.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones de fidelidad.
- Al ser un servicio API propietario, no hay reproducibilidad, auditoria de pesos ni posibilidad de ejecucion offline o en entornos con requisitos de soberania de datos.
- La model card indica que silkcompute no almacena prompts ni salidas, pero esta afirmacion no es verificable de forma independiente.
- Los precios de la tabla corresponden a diciembre de 2026 y pueden variar; la propia model card remite a la pagina de modelos para tarifas vigentes.
- La informacion tecnica disponible procede unicamente de la model card del proveedor; no hay paper, informe tecnico ni evaluacion de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Pagina de modelos de silkcompute: https://silkcompute.com/models
- Alta y clave de API: https://platform.silkcompute.com/signup
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Documentacion de la CLI: https://silkcompute.com/docs/cli
- Sitio principal: https://silkcompute.com
