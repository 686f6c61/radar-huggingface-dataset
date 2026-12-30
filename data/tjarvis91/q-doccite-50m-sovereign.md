# tjarvis91/Q-DocCite-50M-Sovereign

## Resumen

Q-DocCite-50M-Sovereign es un checkpoint de investigación de unos 50 millones de parámetros publicado por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador `tjarvis91/Q-DocCite-50M-Sovereign`. Es un ajuste fino del modelo base `tjarvis91/qovaryx-50m-scratch-base` y está entrenado para una tarea muy concreta: redactar respuestas acompañadas de referencias a la página o sección del texto de documento suministrado. Su arquitectura es un decodificador propio (familia `qovaryx_finance_decoder`), con anchura de 512, 12 capas y vocabulario de 32.000 tokens, y se distribuye exclusivamente en inglés.

El interés de este modelo es metodológico más que de producto: forma parte de la suite "Q-50M Sovereign Specialist", un conjunto de diez checkpoints estrechos de ~50M destinados a inferencia local, y su model card documenta de forma explícita la evaluación (60/60 en una muestra interna de n = 60) y el intervalo de confianza binomial exacto de Clopper-Pearson ([0,940; 1,000]). Es un ejemplo de ficha que separa claramente lo que se ha medido de lo que no.

Su relevancia práctica es limitada: el propio autor lo marca como artefacto de investigación archivado, señala que no se ejecuta dentro de ningún instalador de escritorio en producción y advierte de que el paquete de código fuente necesario (`bleeding_edge.model.decoder`) no se incluye en el repositorio. No es un modelo de tipo `AutoModel` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador propio (decoder-only), familia `qovaryx_finance_decoder`; anchura 512, 12 capas |
| Parametros totales | ~50M (según la model card; no se publica el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publica un checkpoint PyTorch `pytorch_model.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), acompañado de `config.json`, `tokenizer.json` y `release.json`; no es un lanzamiento `AutoModel` de Transformers |

## Arquitectura y entrenamiento

La arquitectura, según `config.json` y la model card, es un decodificador personalizado de tipo decoder-only con anchura de 512, 12 capas y vocabulario de 32.000 tokens. No es un transformer estándar de Hugging Face: el cargador histórico importa `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no está incluido en el repositorio. La model card indica expresamente que el runtime compilado de Q-Office-Suite no sustituye a la instalación del paquete de código fuente, y que el modelo base de inicialización aleatoria de nombre similar (`qovaryx-50m-scratch-base`) no es intercambiable en vocabulario ni en pesos.

Sobre los datos de entrenamiento, la model card no publica número de tokens, composición del dataset ni si se emplearon métodos de alineación como RLHF o DPO; esa información no está disponible. Lo único documentado es el régimen de ajuste fino respecto al modelo base y la evaluación: el `release.json` histórico registra 60/60 (media 1,000) sobre una fixture interna de retención de n = 60 filas con la métrica `citation`, con un `ci_lower` de 1,0 obtenido mediante un bootstrap degenerado de varianza cero. La propia model card corrige ese dato y establece que el intervalo de confianza binomial exacto bilateral al 95 % para 60/60 de Clopper-Pearson es [0,940; 1,000], y advierte de que no debe citarse 1,0 como cota de confianza.

## Capacidades

- Redacción de respuestas con citas a página o sección a partir de texto de documento proporcionado en el prompt.
- Extracción de pasajes anclados al documento de origen (tarea principal del checkpoint).
- Generación de texto en inglés, en el formato que se le suministre en el contexto.
- Estilo de salida estructurado y breve, orientado a tarea única.
- No hay soporte documentado de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- No hay capacidades multilingües declaradas: solo inglés.

## Casos de uso

- Anotación asistida de contratos y pólizas: el modelo redacta respuestas breves con la cláusula o página de referencia sobre el texto pegado en el prompt, útil como borrador que un revisor humano valida, dado el tamaño reducido y la naturaleza de la tarea.
- Generación de citas para bases de conocimiento internas: integrado como paso previo a un sistema RAG, produzco pares (respuesta, referencia) que después se comprueban con un verificador de anclaje o un diff contra el documento fuente.
- Prototipado de pipelines de atribución en investigación: sirve como línea base de bajo coste (~50M parámetros) frente a la que medir modelos mayores en tareas de citación exacta.
- Preparación de datos de entrenamiento: se puede usar para preanotar pares de pregunta-respuesta con referencia sobre corpus documentales en inglés, con revisión humana posterior obligatoria.
- Clasificación y extracción de citas en corpus técnicos: por su tamaño cabe en CPU y permite ejecución local sin GPU en entornos con requisitos de privacidad estrictos, siempre que el documento no salga del perímetro.
- Experimentos reproducibles de evaluación: el `release.json` y la conversión del intervalo degenerado a Clopper-Pearson convierten este checkpoint en un caso de estudio útil para diseñar protocolos de medición en modelos pequeños, incluyendo cómo reportar correctamente una muestra de n = 60.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado | Tamano de muestra | Observaciones |
|---|---|---|---|---|
| Fixture interno de retencion | `citation` (media) | 1,000 (60/60) | n = 60 | Intervalo exacto bilateral al 95 % de Clopper-Pearson: [0,940; 1,000]; el `ci_lower` de 1,0 del `release.json` proviene de un bootstrap degenerado de varianza cero y no debe citarse como cota |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 200 MB de pesos (50M parámetros), más el overhead del runtime. En fp16 rondaría los 100 MB; en int8, unos 50-60 MB. No se publican pesos cuantizados oficiales.
- Cabe en cualquier GPU de consumo, incluso en tarjetas de gama baja o en CPU; el cuello de botella realista no es la memoria sino la ausencia del paquete `bleeding_edge.model.decoder` necesario para cargar el checkpoint.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, porque el formato y el cargador son propietarios. El único camino documentado es instalar el paquete de código fuente `bleeding_edge` (no incluido en el repositorio) y usar su `FinanceDecoder`.
- Latencia y throughput: no disponibles. Con ~50M parámetros y contexto no especificado, en hardware moderno se esperaría una generación de decenas de tokens por segundo en CPU y mucho más en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ultima revision | Licencia | Notas |
|---|---|---|---|---|---|
| tjarvis91/Q-DocCite-50M-Sovereign | ~50M | No disponible | 2026-06-02 | Apache-2.0 | Especialista en citación documental, en inglés, cargador propio |
| tjarvis91/qovaryx-50m-scratch-base | ~50M | No disponible | No disponible | No disponible | Modelo base del que deriva este ajuste fino; pesos y vocabulario no intercambiables según la model card |
| Otros miembros de la suite Q-50M Sovereign (Q-RAG, Q-Triage, Q-FinCite, etc.) | ~50M | No disponible | No disponible | Apache-2.0 (según el listado de la model card) | Mismos tamaños y familia; no hay métricas comparables publicadas |

No se dispone de alternativas de terceros con datos verificables en la información proporcionada: la comparativa queda limitada a los propios modelos de JE Horizon.

## Limitaciones y advertencias

- Artefacto de investigación archivado: la model card afirma explícitamente que no se ejecuta dentro de ningún instalador de escritorio en producción y que no hay pretensión de disponibilidad productiva ni de precisión general.
- Dependencia de código ausente: el cargador importa `bleeding_edge.model.decoder`, no incluido en el repositorio; el runtime compilado de Q-Office-Suite no es sustituto. Sin ese paquete, el modelo no se puede cargar.
- No es un `AutoModel` de Transformers: las herramientas habituales (vLLM, TGI, llama.cpp) no lo soportan sin una conversión manual.
- Rendimiento muy poco sustentado: la única medida es 60/60 sobre una fixture interna de n = 60 con el intervalo real [0,940; 1,000]. No hay evidencia sobre documentos arbitrarios, esquemas distintos ni flujos desplegados.
- Riesgo de alucinación en citas: la propia model card advierte de que una cita generada no es prueba de que la respuesta sea correcta y de que cada afirmación y ancla debe verificarse contra el documento fuente.
- Licencia: Apache-2.0 según los metadatos, pero la model card aclara que esa declaración no certifica la procedencia ni la licencia de cada ejemplo histórico de entrenamiento ni de cada componente o dependencia aguas abajo.
- Ámbito financiero: el aviso "clasificación no equivale a señal de trading" aparece repetido en la ficha del autor; los China de tarea no implican valor predictivo ni recomendación de inversión. El producto Qovaryx en producción es un rebalanceador determinista de carteras ETF sin IA.
- Idioma y contexto: solo inglés y longitud de contexto no publicada, lo que impide planificar integraciones de documentos largos sin pruebas previas.
- Trazabilidad: la versión citada es la revisión archivada `accde92c8479`; otras revisiones pueden no reproducir los resultados.

## Enlaces

- Repository en Hugging Face: https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign
- Revisión archivada: https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign/tree/accde92c8479215d318469e4f63478c0c2b49497
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Colección JE Horizon en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Otros miembros de la suite: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign · https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign · https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign · https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign · https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- Web del autor: https://jehorizon.com
- Notas de investigación en GitHub: https://github.com/thron-j/qovaryx-ai-research
- Resúmenes y citas: https://github.com/jarvist0254/research
- Artículos de investigación: https://jehorizon.com/research/
- Registro de superficie y autoridad: https://jehorizon.com/status/
- Producto Qovaryx: https://jehorizon.com/qovaryx/ · Metodología: https://jehorizon.com/qovaryx/methodology/
- Información de la empresa: https://jehorizon.com/llms.txt
- Soporte y atribución: support@jehorizon.com
