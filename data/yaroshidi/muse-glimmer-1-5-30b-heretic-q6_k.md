# yaroshidi/Muse-Glimmer-1.5-30B-Heretic-Q6_K

## Resumen

Muse-Glimmer-1.5-30B-Heretic-Q6_K es una cuantización GGUF en formato Q6_K de un modelo de lenguaje de 30.000 millones de parámetros (27.854.794.240 parámetros según los metadatos del Hub), publicado por el usuario yaroshidi el 21 de diciembre de 2026. Según la model card, el modelo base es Muse Glimmer 1.5 30B, atribuido a Meta como pesos abiertos, y esta versión ha sido sometida a una "ablación" de direcciones de rechazo y evasivas mediante una herramienta denominada Trainer Cockpit heretic.

El interés de esta ficha radica en que se trata de un build derivado ("abliterated") que elimina los comportamientos de rechazo del modelo base sin reentrenamiento, manteniendo, según el autor, la calidad de razonamiento. El archivo pesa 22,8 GB y está pensado para ejecutarse con llama.cpp, Ollama o LM Studio en una única GPU de 24 GB de VRAM o en un DGX Spark de 128 GB.

Conviene señalar de entrada que la información disponible es muy limitada: no hay pipeline declarado, ni licencia explícita en el Hub, ni idiomas listados, ni benchmarks publicados. El autor comercializa el modelo con precios de 49, 149 y 299 dólares, lo que añade una dimensión comercial a un artefacto presentado como pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; la model card lo denomina "30B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion con `--ctx-size 32768`) |
| Tipos de cuantizacion | Q6_K (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en el Hub; la model card indica que sigue la licencia del modelo base Muse Glimmer 1.5 y recomienda verificarla antes de uso comercial |
| Formato de pesos | GGUF (`muse.gguf`, 22,8 GB), compatible con llama.cpp |
| Tamano del repositorio | 22,9 GB |
| Fecha de creacion | 21 de diciembre de 2026 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B: la model card no detalla si emplea attention completo, attention lineal, capas hibridas o arquitectura MoE, ni el numero de capas, cabezas de atencion o dimension de embedding. Tampoco se documenta el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si hubo fases de RLHF, DPO u otro tipo de alineacion.

El unico proceso documentado es la modificacion realizada por el autor: una ablacion de direcciones de rechazo y evasivas ("heretic direction surgery"), descrita como extraccion de direcciones seguida de una fusion quirurgica de pesos, sin reentrenamiento. El autor afirma haber verificado el resultado con una sonda de 200 prompts sin rechazos. No se publica la metodologia completa, ni los hiperparametros de la ablacion, ni evaluaciones cuantitativas que respalden la afirmacion de que la calidad de razonamiento se mantiene intacta tras la cirugia de pesos.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del Hub y la naturaleza del modelo base.
- Razonamiento y generacion de codigo: la model card menciona "same reasoning quality" respecto al modelo base, aunque no aporta evaluaciones que lo demuestren.
- Eliminacion de rechazos y evasivas: el proposito declarado del build es responder sin los comportamientos de negativa del modelo base.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con la infraestructura de inference endpoints del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Despliegue local en una estacion de trabajo con GPU de 24 GB: el archivo Q6_K de 22,8 GB cabe en una RTX 4090, RTX 3090 o similar, permitiendo inferencia local con llama.cpp (`llama-server -m muse.gguf --ctx-size 32768`) sin depender de servicios en la nube.
- Ejecucion en hardware de memoria unificada: el autor indica compatibilidad con un DGX Spark de 128 GB, adecuado para equipos de investigacion que quieran servir el modelo con contexto completo de 32.768 tokens.
- Integracion en Ollama o LM Studio: al ser un GGUF estandar, puede cargarse mediante un Modelfile de Ollama o directamente en LM Studio, lo que facilita prototipado rapido en entornos de desarrollo.
- Investigacion sobre ablacion de seguridad: el modelo sirve como caso de estudio para analizar el efecto de la cirugia de direcciones de rechazo sobre el comportamiento del modelo, comparando respuestas frente al modelo base.
- Evaluacion de robustez de filtros de contenido: equipos de seguridad pueden usar este build para probar la eficacia de sus propias capas de moderacion externas, dado que el modelo no incorpora rechazos propios.
- Generacion de texto conversacional en contextos donde el rechazo del modelo base resulta indeseado: por ejemplo, redaccion tecnica sobre temas sensibles o simulaciones de personajes, siempre que se cumplan los requisitos legales y eticos aplicables.
- Benchmarking comparativo de cuantizaciones: al existir un Q6_K de referencia, puede compararse su calidad y velocidad frente a cuantizaciones menores del mismo modelo base en tareas de generacion y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una verificacion cualitativa con una sonda de 200 prompts para confirmar la ausencia de rechazos, sin metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23-24 GB para el archivo Q6_K de 22,8 GB, mas el espacio de la cache KV para el contexto configurado (32.768 tokens incrementaran el consumo por encima de los 24 GB en funcion de la arquitectura).
- GPU recomendadas: el autor indica que funciona en una GPU de 24 GB (RTX 4090, RTX 3090, A5000) o en un DGX Spark de 128 GB. No se mencionan A100 ni H100, aunque por capacidad de memoria tambien podrian alojarlo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores, con margen reducido para el contexto largo.
- Opciones de despliegue: llama.cpp (via `llama-server`), Ollama (mediante Modelfile), LM Studio. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no hay benchmarks del modelo ni informacion verificable sobre el modelo base Muse Glimmer 1.5 30B en la documentacion proporcionada. La siguiente tabla recoge unicamente los datos conocidos de este artefacto frente a lo que se puede afirmar del base.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-Q6_K | 27,85 B | 32.768 tokens | GGUF Q6_K | No disponible (hereda la del base) | Hub, con precio de 49 USD para descarga individual segun la model card |
| Muse Glimmer 1.5 30B (base) | 30 B (segun la model card) | No disponible | No disponible | No disponible | Mencionado como pesos abiertos de Meta, sin enlace directo en la informacion |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia de rechazos: la ablacion elimina los comportamientos de negativa, lo que implica que el modelo puede producir contenido que el modelo base rechazaria. Es imprescindible anadir capas de moderacion externas en cualquier despliegue en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion, ni del build ni del base.
- Licencia incierta: el Hub no declara licencia y la model card remite a la licencia del modelo base sin enlazarla. El uso comercial requiere verificacion previa; la propia model card advierte "Check before commercial use".
- Modelo comercializado: el autor vende el modelo por 49, 149 o 299 dolares, lo que puede entrar en conflicto con los terminos de la licencia del modelo base si esta no permite redistribucion comercial.
- Trazabilidad limitada: no se documenta la metodologia completa de la ablacion, los datos de evaluacion ni la procedencia exacta de los pesos base, lo que dificulta la auditoria.
- Contexto: 32.768 tokens es el valor usado en el ejemplo de ejecucion; no se confirma si es el maximo soportado por la arquitectura o solo una configuracion recomendada.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de publicacion futura respecto a la mayoria de referencias conocidas (diciembre de 2026), lo que impide contrastar el modelo base con documentacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yaroshidi/Muse-Glimmer-1.5-30B-Heretic-Q6_K
- Archivo de pesos: `muse.gguf` (22,8 GB), disponible en el repositorio anterior
- Modelo base mencionado: Muse Glimmer 1.5 30B (Meta, pesos abiertos); no se proporciona enlace directo en la informacion disponible
- Herramienta de ablacion mencionada: Trainer Cockpit heretic toolchain; no se proporciona enlace en la informacion disponible
