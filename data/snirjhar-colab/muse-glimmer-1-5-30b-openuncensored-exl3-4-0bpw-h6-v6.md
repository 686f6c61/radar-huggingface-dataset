# snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-4.0bpw-H6-V6

## Resumen

Muse Glimmer 1.5 30B OpenUncensored EXL3 4.0bpw H6 V6 es una cuantizacion en formato EXL3 (ExLlamaV3) del checkpoint BF16 `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, que a su vez deriva del modelo multimodal Muse Glimmer 1.5 30B publicado por Meta. El modelo original es un image-text-to-text con capacidad de vision, y la variante Uncensored de OpenUncensored aplica una edicion direccional de eliminacion de rechazos (refusal removal) sobre los pesos. Esta ficha describe unicamente la cuantizacion aportada por snirjhar-colab: no se ha realizado abliteration ni fine-tuning adicional durante la conversion.

La relevancia practica de este repositorio es que permite ejecutar un modelo multimodal de 30B (nombre comercial) en GPUs con menos VRAM que el checkpoint BF16 completo, gracias a una cuantizacion de 4.0 bits por peso en el modulo de lenguaje, 6 bits en la cabeza de salida y en la torre de vision, y 16 bits en los embeddings de tokens. El repo ocupa 17.8 GB, un tamano manejable para una sola GPU de gama alta de consumo o profesional de 24-48 GB.

Conviene senalar que los metadatos del Hub declaran 8.873.597.312 parametros de pesos completos, muy por debajo de los 30B que sugiere el nombre del checkpoint base; esta discrepancia no se aclara en la informacion disponible y debe verificarse antes de planificar despliegues. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal image-text-to-text; el nombre de familia sugiere arquitectura tipo Muse Glimmer, sin confirmacion de detalles internos) |
| Parametros totales | 8.873.597.312 segun metadatos del Hub; el nombre del checkpoint base indica 30B, discrepancia no aclarada |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3): 4.0 bits por peso en el modulo de lenguaje, 6 bits en cabeza de salida, 6 bits en torre de vision, 16 bits en embeddings de tokens; codebook trellis `mul1` |
| Idiomas soportados | No disponibles (la calibracion incluye filas multilingues, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados para ExLlamaV3 (libreria `exllamav3`) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base Muse Glimmer 1.5 30B en la informacion proporcionada. Se sabe que es un modelo multimodal de tipo image-text-to-text, con una torre de vision y un modulo de lenguaje, y que el checkpoint original fue creado por Meta. La variante Uncensored de OpenUncensored aplica una edicion direccional de eliminacion de rechazos sobre el BF16; el metodo y la evaluacion de esa edicion corresponden a su model card, no a esta.

La cuantizacion se realizo con ExLlamaV3 v1.7.5 (commit `030a1bd4e710207af7d1020d59dfc69eece2b337`) a partir de la revision `c3dfca9ffb812d77a89ea5976565de8da79242dc` del checkpoint BF16. Ajustes clave: objetivo de 4.0 bpw para el lenguaje, cabeza de salida a 6 bits, torre de vision a 6 bits, embeddings a 16 bits, codebook `mul1`, calibracion con un corpus mixto de 250 secuencias de 2048 tokens (512.000 posiciones en total: 37 filas C4, 37 de codigo, 18 multilingues, 18 tecnicas, 92 de wiki, 9 de relatos cortos y 39 de tokens aleatorios, con semilla 0), escalas `auto`, Hessian escalado activado con regularizacion 0.025 y limite de shard de 4096 MB. No se realizo calibracion de imagenes para la torre de vision ni autocaiibracion. Cada bitrate se convierte de forma independiente desde el mismo BF16, no por recuantizacion de otro checkpoint de baja precision.

## Capacidades

- Generacion de texto conversacional en formato chat nativo de Muse Glimmer, con control del parametro `reasoning_effort`.
- Procesamiento de imagen y texto (image-text-to-text): lectura de graficos, identificacion de fotos, OCR y reconocimiento de formas y colores, segun las pruebas de humo del autor.
- Salida estructurada tipo JSON y generacion de codigo (se valido una funcion corta de Python en las pruebas de humo).
- Aritmetica basica validada en pruebas de humo; no hay datos de rendimiento en matematicas complejas.
- Soporte de tool calling mediante cabeceras de destinatario (`to=self`, `to=user` y cabeceras de herramienta) y cierre de turnos con `|eot|`; `|eom|` puede cerrar mensajes intermedios de razonamiento o herramienta.
- Modo de razonamiento configurable mediante `reasoning_effort` y etiquetas think nativas del template.
- Decodificacion especulativa posible con un asistente Muse Glimmer 1.5 DFlash-2 separado (no incluido en estos pesos).
- Capacidades multilingues: no confirmadas explicitamente; la calibracion incluye datos multilingues pero no se declara soporte por idioma.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos del usuario junto con texto y responder en conversaciones multi-turno usando el template de chat nativo y el cierre de turnos con `|eot|`. La ventana de contexto no esta documentada, por lo que debe validarse antes de usarlo en hilos largos.
- Extraccion de datos de documentos e imagenes: OCR y lectura de graficos validados en pruebas de humo permiten construir pipelines de extraccion de campos con salida JSON, utiles para digitalizacion de formularios o informes.
- Generacion de codigo asistida en entornos locales: la cuantizacion de 4.0 bpw y 17.8 GB de repo permiten ejecutar el modelo en una estacion de trabajo con GPU de 24 GB o mas, generando funciones cortas y salidas estructuradas sin depender de la nube.
- Agentes con uso de herramientas: las cabeceras `to=self`, `to=user` y de herramienta, junto con `|eom|` para mensajes intermedios, permiten implementar bucles de razonamiento multi-paso y llamadas a funciones en un runtime propio.
- Analisis de imagenes en flujos de moderacion o catalogacion: identificacion de fotos y formas puede emplearse para etiquetado automatico de inventario o revision de contenido, teniendo en cuenta que la torre de vision se cuantizo a 6 bits sin calibracion de imagenes y su calidad no esta medida.
- Despliegue de bajo rechazo en dominios creativos o de investigacion: la variante Uncensored elimina rechazos direccionales, lo que resulta adecuado para escritura creativa, red teaming o investigacion sobre comportamiento de modelos, siempre con supervision humana y cumplimiento legal.
- Aceleracion con decodificacion especulativa: en servidores con ExLlamaV3 se puede emparejar con el asistente DFlash-2 de Muse Glimmer 1.5 para reducir latencia en generacion autoregresiva, aunque el asistente debe descargarse por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las cifras de benchmarks o de tasas de rechazo del BF16/NVFP4 upstream no deben presentarse como mediciones de este checkpoint EXL3. Las unicas validaciones son pruebas de humo en GH200 (aritmetica, JSON, funcion corta de Python, OCR, formas coloreadas, lectura de graficos e identificacion de fotos), que no constituyen un benchmark amplio de calidad ni miden recuperacion en contexto largo, ejecucion real de herramientas ni velocidad en escritorio local. Los errores proxy del cuantizador son diagnosticos de conversion, no metricas de perplexidad o calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 17.8 GB en disco; con overhead de runtime de ExLlamaV3 se puede estimar un uso en torno a 18-22 GB, aunque no hay medicion publicada en la informacion disponible.
- GPU recomendadas: el autor valido en GH200 (96 GB HBM3e); por tamano de pesos, cabria en A100 40 GB, H100 80 GB, L40S 48 GB y RTX 6000 Ada 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen ajustado; en GPUs de 16 GB no cabria a 4.0 bpw sin reducir contexto o usar offload.
- Opciones de despliegue: ExLlamaV3 1.7.5 es el runtime probado (Torch 2.10.0+cu128, FlashAttention 2.8.3, Tokenizers 0.22.2, Transformers 4.57.6). No se mencionan conversiones a GGUF, vLLM, TGI ni Ollama; al ser un formato EXL3, la ruta natural es ExLlamaV3.
- Latencia y throughput: no disponibles. El autor aclara que las pruebas de humo no miden velocidad en escritorio local.
- Nota de tokenizer: la configuracion del tokenizer usa la clase `TokenizersBackend`; en el arnes de Transformers 4.x se cargo el JSON explicitamente con `PreTrainedTokenizerFast.from_pretrained(model_dir, extra_special_tokens={})`. Para vision se uso Pillow 12.4.0 en un venv aislado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B OpenUncensored EXL3 4.0bpw (este) | 8.873.597.312 segun Hub (nombre indica 30B) | No disponible | EXL3 (ExLlamaV3) | Apache 2.0 | Cuantizacion de 4.0 bpw con vision a 6 bits y embeddings a 16 bits |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (BF16) | No disponible | No disponible | safetensors BF16 | Apache 2.0 | Checkpoint fuente directo; mayor precision y mayor huella de VRAM |
| Muse Glimmer 1.5 30B (Meta, original) | No disponible | No disponible | No disponible | No disponible | Modelo original sin edicion de rechazos; referencia de linaje |
| Muse Glimmer 1.5 DFlash-2 assistant | No disponible | No disponible | No disponible | No disponible | Asistente separado para decodificacion especulativa, no incluido |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria; no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub declaran 8.873.597.312 parametros mientras el nombre del checkpoint base indica 30B; verificar antes de dimensionar infraestructura.
- La variante Uncensored elimina rechazos direccionales, lo que incrementa el riesgo de generar contenido inapropiado o danino; requiere politicas de uso y supervision en produccion.
- Riesgo de alucinacion no evaluado; no hay benchmarks de fidelidad ni de QA.
- La torre de vision se cuantizo a 6 bits sin calibracion de imagenes; la calidad visual no esta medida y la calibracion del lenguaje no garantiza el rendimiento en vision.
- No hay datos de longitud de contexto ni de recuperacion en contexto largo; las pruebas de humo no cubren esa dimension.
- El objetivo de 4.0 bpw es del cuantizador de lenguaje, no la precision media de todos los componentes; cabeza, vision, embeddings, normas y metadatos tienen costes propios. La tasa alcanzada real esta en `quantization_config.json`.
- Los errores proxy del cuantizador son diagnosticos de conversion, no metricas de calidad; una ejecucion repetida en otra pila de software no garantiza pesos identicos bit a bit.
- La decodificacion especulativa requiere un asistente DFlash-2 externo; este checkpoint no incluye componente MTP nativo ni asistente.
- El campo `mtp_bits` de los argumentos efectivos es un valor por defecto no usado.
- Compatibilidad de tokenizer: la clase `TokenizersBackend` puede requerir carga explicita del JSON en versiones de Transformers 4.x.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante Uncensored debe revisarse con criterios legales y de politica de contenido propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-4.0bpw-H6-V6
- Checkpoint fuente BF16: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3 (cuantizador y motor de inferencia): https://github.com/turboderp-org/exllamav3
