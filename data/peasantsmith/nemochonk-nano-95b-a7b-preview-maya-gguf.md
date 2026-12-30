# peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF es una coleccion de cuantizaciones GGUF del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario peasantsmith para su uso con Project Maya. El modelo base lo desarrolla Mistral AI y combina una arquitectura Mixture of Experts (MoE) de 95,2 mil millones de parametros totales con 6,7 mil millones activos, una ventana de contexto de 1 millon de tokens y capacidad multimodal de texto e imagen.

El repositorio ofrece cuatro variantes (Maya-L, Maya-M, Maya-S y Maya-XS) que cubren desde los 63,3 GB de descarga completa hasta los 31,8 GB, permitiendo ejecutar un modelo de casi 100.000 millones de parametros en equipos con 8 GB de VRAM y 32 GB de RAM en el caso de Maya-XS. La relevancia de esta publicacion radica en que incluye un sistema de cabecera de vision compartida de 3,34 GB, decodificacion especulativa mediante MTP (Multi-Token Prediction) integrada en el modelo base y un fichero opcional de direccion de rechazo que reduce las negativas del 100 % al 4 % en los prompts de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con torre de vision y MTP integrado |
| Parametros totales | 98.533.535.455 (~95,2 B segun la model card) |
| Parametros activos | ~6,7 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (Maya-L), IQ3_S (Maya-M), IQ2_M (Maya-S), IQ2_XXS (Maya-XS); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | GGUF (multipart en Maya-L y Maya-M) |

Detalle de las variantes publicadas:

| Variante | Cuantizacion | Memoria total necesaria | Descarga completa |
|---|---|---|---|
| Maya-L | MXFP4 (pesos originales bit a bit) | ~72-80 GB | 63,3 GB |
| Maya-M | IQ3_S | ~56-64 GB | 49,3 GB |
| Maya-S | IQ2_M | ~48-56 GB | 42,0 GB |
| Maya-XS | IQ2_XXS | ~32-40 GB (8 GB GPU + 32 GB RAM) | 31,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts: de los ~95,2 mil millones de parametros, solo ~6,7 mil millones se activan por token, lo que reduce el coste computacional de inferencia pese al tamano total. Incluye una torre de vision que procesa imagenes junto con el texto (pipeline image-text-to-text) y una cabecera MTP (Multi-Token Prediction) que actua como borrador nativo para decodificacion especulativa sin modelo auxiliar externo.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La unica informacion de fidelidad disponible corresponde a la verificacion de las cuantizaciones por KL divergence y coincidencia de top token frente al modelo original (medidos sobre 80 textos retenidos, 121.000 tokens):

| Variante | KL divergence | Coincidencia de top token |
|---|---:|---:|
| Maya-L | 0 | 100 % |
| Maya-M | 0,0197 | 95,0 % |
| Maya-S | 0,0444 | 92,7 % |
| Maya-XS | 0,1172 | 87,6 % |

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Entrada multimodal texto e imagen (pipeline image-text-to-text).
- Razonamiento y seguimiento de instrucciones complejas mediante una arquitectura MoE de gran elan.
- Decodificacion especulativa nativa con MTP integrado, acelerando la generacion sin un modelo borrador aparte.
- Servidor compatible con las APIs de OpenAI y Anthropic cuando se ejecuta a traves de Project Maya.
- Mecanismo opcional de "ablacion" de direccion de rechazo que, segun el autor, baja los rechazos del 100 % al 4 % en prompts de prueba, activable con `"ablate": true` en la peticion o desde la pagina de modelos.
- Capacidades de agente y tool calling: no confirmadas en la informacion disponible.
- Cobertura de idiomas: no disponible.

## Casos de uso

- Asistente conversacional de largo alcance: la ventana de 1 M tokens permite mantener en memoria documentos completos o historiales extensos sin tecnicas de troceado, adecuado para analisis de expedientes, contratos o bases de codigo enteras en una sola conversacion.
- Procesamiento documental no estructurado (facturas, formularios, capturas): la combinacion de torre de vision BF16 y MoE activa hace viable la extraccion estructurada de texto e informacion visual con un coste por token bajo.
- Despliegue en estaciones de trabajo de gama alta: la variante Maya-XS (28,4 GB) cabe en 8 GB de VRAM mas 32 GB de RAM, permitiendo ejecutar un modelo de clase 95B en portatiles o PC con GPU de gama media.
- Servidores locales sin dependencia de API externa: el servidor compatible con OpenAI/Anthropic de Project Maya facilita migrar aplicaciones existentes cambiando solo la URL y la clave, con 215.590 descargas acumuladas como indicio de uso en produccion local.
- Generacion de codigo y revision tecnica asistida: el contexto de 1 M tokens permite exponer un repositorio entero al modelo para revisiones o explicaciones, aunque no hay benchmarks publicados que confirmen su rendimiento en HumanEval o similares.
- Aplicaciones con requisitos de control de contenido: el fichero de direccion de rechazo opcional permitiria ajustar el nivel de negativas sin reentrenar, util en entornos en los que se necesita un comportamiento conversacional mas permisivo o mas restrictivo.
- Prototipado de agentes multimodales: la decodificacion MTP integrada acorta la latencia en hilos conversacionales largos, escenario tipico de agentes que realizan multiples pasos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las metricas de fidelidad de cuantizacion frente al modelo original (KL divergence y coincidencia de top token, ver seccion de arquitectura).

## Requisitos de hardware

- VRAM/memoria total (VRAM y RAM sumadas) segun variante: 60,0 GB (Maya-L), 45,9 GB (Maya-M), 38,6 GB (Maya-S) y 28,4 GB (Maya-XS); la torre de vision suma 3,34 GB adicionales en BF16.
- Memoria recomenda segun el autor: 72-80 GB para Maya-L, 56-64 GB para Maya-M, 48-56 GB para Maya-S y 32-40 GB para Maya-XS.
- GPU recomendadas: A100 80 GB o H100 para Maya-L/Maya-M; dos GPU consumer de 24-48 GB combinadas o GPU de 48-64 GB para Maya-M/S; Maya-XS cabe en GPU de 8 GB (por ejemplo, RTX 4060 Ti o RTX 3070) con 32 GB de RAM del sistema.
- No cabe en una GPU consumer unica de 16 GB para ninguna variante; Maya-XS requiere descarga parcial en RAM.
- Opciones de despliegue: Project Maya (gestor propio, servidor compatible OpenAI/Anthropic con interfaz de chat); formato GGUF, por lo que tambien es compatible con ejecutores GGUF estandar como llama.cpp o derivados, aunque el autor solo documenta Project Maya.
- Latencia y throughput: no disponibles. La decodificacion MTP integrada debe reducir la latencia en generacion autoregresiva, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Maya GGUF) | ~95,2 B / ~6,7 B | 1 M tokens | Mistral 5 Ecosystem Open-Weight | GGUF en este repositorio |
| Mistral Large (version previa de Mistral) | ~123 B denso (segun publicaciones) | no disponible | Mistral Research / comerciales | pesos limitados |
| Qwen2.5-VL-72B | ~72 B denso | 128 K tokens | Apache 2.0 | HF publico |
| Llama 4 Scout (MoE alternativo) | ~109 B totales / 17 B activos | 10 M tokens | Llama Community | HF publico |

La comparativa con modelos abiertos de tamano similar se limita a los datos publicos de otros fabricantes; no hay benchmarks directos en la informacion disponible para contrastar rendimiento.

## Limitaciones y advertencias

- La cuantizacion agresiva (IQ2_M e IQ2_XXS) introduce divergencia respecto al modelo original: KL de 0,0444 y 0,1172, con coincidencia de top token del 92,7 % y 87,6 % respectivamente, lo que degrada la calidad en tareas sensibles.
- La model card no documenta sesgos, cobertura de idiomas ni comportamiento en idiomas distintos del ingles.
- No se han publicado evaluaciones de alucinacion ni benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), lo que dificulta comparar con alternativas en produccion.
- La licencia (Mistral 5 Ecosystem Open-Weight License) exige licencia comercial separada si el operador supera 1.000 millones de dolares de ingresos en cualquier periodo de 12 meses o presta un servicio de modelo como servicio (MaaS).
- El repositorio pesa 176,3 GB en total: el despliegue requiere almacenamiento suficiente para todas las variantes si se conservan copias.
- La licencia obliga a mantener el fichero LICENSE.md con cualquier copia de los pesos.
- El fichero de direccion de rechazo es opcional y esta desactivado por defecto; activarlo cambia el comportamiento del modelo y debe evaluarse segun el contexto regulatorio de la aplicacion.
- El modelo base figura como "Preview" en el nombre oficial; no hay garantia de estabilidad de pesos ni de mantenimiento futuro de esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Project Maya (repo de ejecucion): https://github.com/mw00/project-maya
- Licencia completa: https://huggingface.co/peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF/blob/main/LICENSE.md
