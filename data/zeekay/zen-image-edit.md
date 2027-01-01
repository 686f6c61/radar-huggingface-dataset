# zeekay/zen-image-edit

## Resumen

Zen Image Edit (`zenlm/zen-image-edit`) es un modelo de difusion de pesos abiertos para edicion de imagenes guiada por instrucciones, publicado bajo el paraguas de Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Esta ficha concreta corresponde a `zeekay/zen-image-edit`, una edicion de investigacion personal (denominada "zeekay-edition") de Zach Kelling (zeekay) derivada mediante ajuste fino del checkpoint canonico `zenlm/zen-image-edit`.

El modelo resuelve la tarea de image-to-image con edicion guiada por lenguaje natural: recibe una imagen de entrada y una instruccion textual y devuelve una imagen modificada. Se distribuye en formato `safetensors` con la libreria `diffusers` y se ejecuta mediante el pipeline `QwenImageEditPlusPipeline`, lo que indica una arquitectura de difusion asociada a la familia Qwen Image Edit Plus.

Es relevante porque ofrece un pipeline de edicion de imagenes de codigo abierto con licencia Apache-2.0 y ~20.430 millones de parametros, utilizable en infraestructura propia sin dependencia de APIs externas. El repositorio ocupa 57,7 GB y las estadisticas del Hub muestran 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion, pipeline `QwenImageEditPlusPipeline` (familia Qwen Image Edit Plus) |
| Parametros totales | 20.430.401.088 (aprox. 20,43 mil millones) |
| Parametros activos | no disponible (el modelo no se declara como MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos `safetensors`; no se listan variantes cuantizadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`diffusers`) |

Datos adicionales del repositorio: tamano del repo 57,7 GB, pipeline `image-to-image`, modelo base `zenlm/zen-image-edit` con relacion de finetune, fecha de creacion 2027-01-01 y ultima actualizacion 2027-01-01.

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un modelo de difusion con etiqueta `diffusion` y pipeline de `diffusers` denominado `QwenImageEditPlusPipeline`, que corresponde a la familia de edicion de imagenes Qwen Image Edit Plus. La modalidad declarada es `image-to-image`, es decir, edicion de una imagen existente condicionada por una instruccion textual. Los metadatos del Hub indican ~20,43 mil millones de parametros en los pesos completos.

El entrenamiento declarado consiste en un ajuste fino (relacion `finetune`) sobre el modelo base `zenlm/zen-image-edit`, en una variante personal de investigacion del autor zeekay. No se proporcionan en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF, DPO o difusion directa de preferencias. Tampoco se detallan innovaciones tecnicas especificas (por ejemplo decodificacion especulativa o tecnicas de atencion) mas alla de la arquitectura de difusion y del pipeline empleado.

## Capacidades

- Edicion de imagenes guiada por instrucciones (image-to-image) en ingles.
- Acepta una imagen de entrada y una instruccion textual para producir una imagen modificada.
- Compatible con la libreria `diffusers` mediante `QwenImageEditPlusPipeline`.
- Distribucion en `safetensors`, lo que permite carga segura sin ejecucion de codigo arbitrario en la deserializacion.
- Soporte multilingue: limitado al ingles (`language: en`); no se declaran otros idiomas.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision comprensiva (VQA), tool calling, function calling, uso como agente ni modos de razonamiento.

## Casos de uso

- Restauracion y retoque fotografico automatizado: el modelo puede aplicarse como pipeline de edicion para eliminar artefactos, corregir iluminacion o mejorar nitidez a partir de una instruccion en ingles, ejecutandose localmente con `diffusers` sin depender de servicios de terceros.
- Edicion en lote para catalogos de producto: al recibir imagenes de producto y una consigna de edicion uniforme (por ejemplo cambiar fondo o color), el pipeline de image-to-image permite procesar variantes de forma reproducible y con pesos propios.
- Preprocesado de datasets de vision: aplicar transformaciones guiadas por texto sobre imagenes antes de entrenar otros modelos (cambio de estilo, recoloreado, limpieza de fondo), aprovechando los ~20,43 mil millones de parametros para ediciones de mayor fidelidad.
- Herramientas creativas internas: integracion en una interfaz o flujo interno que permita a disenadores aplicar ediciones repetibles mediante instrucciones en ingles, con la ventaja de la licencia Apache-2.0 para uso comercial y de adaptacion.
- Prototipado de investigacion en edicion de imagenes: comparar el comportamiento de la variante `zeekay-edition` frente al modelo canonico `zenlm/zen-image-edit` en tareas de image-to-image y evaluar el efecto del ajuste fino.
- Despliegue en infraestructura controlada: escenarios con requisitos de privacidad o de soberania de datos donde no se permite enviar imagenes a APIs externas; el modelo puede ejecutarse en servidores con `diffusers` y `safetensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas de calidad de edicion, FID, CLIP score, ni comparativas cuantitativas en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia tecnica, con 20,43 mil millones de parametros en precision FP16 los pesos ocupan aproximadamente 40,9 GB, a lo que hay que sumar la memoria de activaciones y del codificador de texto del pipeline. En FP32 los pesos ocuparian aproximadamente 81,7 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por el volumen de pesos, se requeririan aceleradores con memoria de alto ancho de banda (por ejemplo clases A100/H100 de 80 GB) para FP16; no se confirma en la documentacion.
- ¿Cabe en GPU de consumo? No de forma directa con pesos completos en FP16. Las tarjetas de consumo (24 GB o menos) no podrian cargar 40,9 GB en FP16 sin estrategias de descarga por capas, cuantizacion o ejecucion en CPU/offload. No se proporcionan recetas de cuantizacion.
- Opciones de despliegue: `diffusers` con `QwenImageEditPlusPipeline` (metodo principal y declarado). No se declaran soportes de vLLM, llama.cpp, Ollama ni TGI para este modelo, al ser un modelo de difusion de imagenes y no de texto.
- Latencia y throughput estimados: no disponible.
- Descarga: el repositorio ocupa 57,7 GB, por lo que se necesita espacio en disco equivalente durante la descarga y la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pipeline | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeekay/zen-image-edit` | ~20,43 mil millones | image-to-image, `QwenImageEditPlusPipeline` | no disponible | apache-2.0 | Hugging Face (`zeekay/zen-image-edit`) |
| `zenlm/zen-image-edit` (modelo base) | no disponible | image-to-image (mismo pipeline declarado en el fork) | no disponible | apache-2.0 segun el fork | Hugging Face (`zenlm/zen-image-edit`), coleccion Zen Image Edit |
| Otros modelos de edicion de imagenes | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye otras alternativas con datos comparables (no hay especificaciones de modelos competidores en la fuente), por lo que la comparativa se limita al modelo canonico base del que deriva el ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al ser un modelo de difusion entrenado sobre datos no descritos, cabe esperar sesgos humanos y de representacion, pero no hay datos que los caractericen.
- Riesgo de alucinacion: no se cuantifica. En modelos de difusion, la edicion guiada puede introducir cambios no solicitados o artefactos; no hay evaluaciones que lo midan en esta ficha.
- Limitaciones de idioma: solo ingles (`language: en`); las instrucciones en otras lenguas no estan soportadas de forma declarada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y distribucion, con las obligaciones habituales (incluir aviso de copyright, copia de la licencia y, si aplica, `NOTICE`). El repositorio indica que se consulten `LICENSE` y `NOTICE`.
- Origen y trazabilidad: es una variante personal de investigacion ("zeekay-edition") creada por zeekay sobre `zenlm/zen-image-edit`. La propia model card la describe como "Personal research fork"; no debe asumirse que tenga la misma validacion que el modelo canonico.
- Madurez del checkpoint: el repositorio muestra 0 descargas y 0 likes y tanto creacion como actualizacion se registran el mismo dia (2027-01-01), lo que indica ausencia de validacion publica.
- Requisitos de recursos: 57,7 GB de repositorio y ~20,43 mil millones de parametros convierten su ejecucion en una carga no trivial para entornos de consumo.
- Advertencia general de seguridad: como en todo modelo de difusion generativo, conviene revisar las salidas antes de publicarlas o automatizarlas en produccion.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/zeekay/zen-image-edit
- Modelo base canonico: https://huggingface.co/zenlm/zen-image-edit
- Arbol de archivos del modelo base: https://huggingface.co/zenlm/zen-image-edit/tree/main
- Coleccion Zen Image Edit: https://huggingface.co/collections/zenlm/zen-image-edit-guided-editing
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio personal de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
- LinkedIn de Zach Kelling: https://www.linkedin.com/in/zeekay/
- LinkedIn de Antje Worring: https://www.linkedin.com/in/antje-worring/
