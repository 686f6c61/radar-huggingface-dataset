# savealamb/Ministral-3-3B-Instruct-2512-L15-Pilot-Q4_K_M

## Resumen
Este repositorio contiene una cuantizacion GGUF Q4_K_M experimental de Ministral 3 3B Instruct 2512, el modelo de lenguaje de 3.429 millones de parametros desarrollado por Mistral AI. La modificacion, realizada por el usuario savealamb, aplica una edicion temprana de direccion de rechazo (refusal-direction edit) estimada en la capa 15, orientada a reducir las negativas del modelo ante determinadas peticiones. El archivo GGUF resultante ocupa 2,15 GB y esta pensado para ejecutarse en llama.cpp con CPU o GPU de consumo.

El modelo base es un transformer denso de 3B parametros con capacidad de generacion de texto conversacional y una plantilla de chat propia. La relevancia de esta ficha radica en que documenta una modificacion no oficial que puede debilitar las salvaguardas del modelo original, por lo que debe evaluarse con cautela antes de cualquier uso en produccion. Los datos disponibles son escasos: no se publican benchmarks completos ni informacion detallada de arquitectura o entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (mistral3, segun tags del repositorio) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa 2.048 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de aproximadamente 3,43 mil millones de parametros, etiquetado como `mistral3` en los metadatos del repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La modificacion consiste en una edicion de direccion de rechazo estimada en la capa 15, aplicada antes de la cuantizacion. Segun la model card, esta edicion mantiene la plantilla de chat original y se distingue de una version movil posterior que emplea una edicion diferente, ajuste adicional y un system prompt mas corto. La cuantizacion Q4_K_M se genero con llama.cpp y se verifico con comprobaciones de tensores en CPU Linux a 2.048 tokens de contexto, con coincidencia en las doce comprobaciones de tokenizacion frente al tokenizador original y un digest SHA-256 documentado.

## Capacidades
- Generacion de texto conversacional en formato chat, con plantilla embebida compatible con llama.cpp.
- Razonamiento basico y respuesta a preguntas: la model card indica que el checkpoint editado acerto tres de cuatro preguntas ARC antes de la cuantizacion.
- Aritmetica elemental y conocimiento factual simple: las pruebas cortas de aritmetica y de capitales pasaron tras la cuantizacion.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible; el experimento se declara explicitamente text-only.

## Casos de uso
- Pruebas de investigacion sobre edicion de direcciones de rechazo: el modelo sirve para reproducir y evaluar el efecto de una edicion en la capa 15 sobre el comportamiento de negativa, comparando el checkpoint editado con el original en un conjunto controlado de prompts.
- Experimentacion local en CPU con llama.cpp: al ser un GGUF Q4_K_M de 2,15 GB, permite ejecutar el modelo en equipos sin GPU dedicada para tareas de generacion de texto de baja latencia y contexto corto (2.048 tokens en el ejemplo oficial).
- Generacion de texto conversacional en entornos de prototipado: la plantilla de chat embebida y el formato GGUF permiten integrarlo rapidamente en scripts de linea de comandos o servidores locales de llama.cpp para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta el proceso de verificacion (tensores, tokenizador, digest), por lo que es util como referencia metodologica para validar cuantizaciones Q4_K_M de modelos Mistral.
- Analisis de seguridad de modelos abiertos: al advertir la model card que las ediciones pueden debilitar las salvaguardas, el modelo es un caso de estudio para medir el impacto de modificaciones no oficiales en la tasa de rechazo.
- Docencia y formacion sobre cuantizacion GGUF: el ejemplo de ejecucion con `llama-cli` y la explicacion del consumo de tokens del system prompt por defecto sirven como material practico para entender el despliegue de modelos cuantizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas muy reducidas: tres de cuatro preguntas ARC correctas antes de la cuantizacion (tanto en el original como en el editado), cuatro rechazos detectados en cuatro prompts antes de la edicion y cero despues, y superacion de pruebas cortas de aritmetica y capitales tras la cuantizacion. El propio autor indica que la muestra es demasiado pequena para estimar el comportamiento general o la seguridad.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,5 a 3 GB con cuantizacion Q4_K_M, mas memoria adicional para el runtime y la cache de contexto (el archivo pesa 2,15 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU, como demuestra la verificacion del autor en Linux CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, aunque no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral 3 3B Instruct 2512 L15 Pilot Q4_K_M (este) | 3,43B | no disponible | GGUF Q4_K_M | apache-2.0 | Modificacion experimental con edicion en capa 15 |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3,43B | no disponible | BF16 (safetensors) | apache-2.0 | Modelo base oficial sin editar |
| Otras alternativas de 3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- La model card advierte explicitamente de que las ediciones pueden debilitar las salvaguardas del modelo; las respuestas deben tratarse como no verificadas y revisarse antes de su uso.
- La edicion de direccion de rechazo se estimo en la capa 15 y es experimental; no hay evaluacion de seguridad ni de calidad general que la respalde.
- El autor senala que la muestra de evaluacion es demasiado pequena para estimar el comportamiento general o la seguridad del modelo.
- El system prompt por defecto del modelo original puede consumir cientos de tokens; se recomienda una instruccion de sistema corta y explicita para dejar espacio al usuario.
- La cuantizacion Q4_K_M introduce perdida de precision frente al BF16 original; no se han publicado metricas de degradacion.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero la modificacion no oficial no cuenta con el respaldo de Mistral AI.
- El repositorio tiene muy poca traccion (3 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que su mantenimiento y soporte no estan garantizados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/savealamb/Ministral-3-3B-Instruct-2512-L15-Pilot-Q4_K_M
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Archivo GGUF: https://huggingface.co/savealamb/Ministral-3-3B-Instruct-2512-L15-Pilot-Q4_K_M/blob/main/Ministral-3-3B-Instruct-2512-L15-Pilot-Q4_K_M.gguf
