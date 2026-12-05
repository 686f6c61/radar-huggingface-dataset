# QuantFunc/Krea-2-QuantFunc-4bit

## Resumen

Krea-2-QuantFunc-4bit es una cuantizacion INT4 del modelo de generacion de imagenes Krea-2-Turbo, desarrollada por QuantFunc. El modelo base, Krea-2-Turbo, es un modelo de difusion text-to-image destilado (tipo turbo) publicado por Krea, que a su vez deriva del checkpoint preentrenado Krea-2-Raw. Esta version cuantizada reduce el peso del modelo a aproximadamente una cuarta parte de su tamano en 16 bits, manteniendo, segun el autor, una calidad visual cercana al original en composicion, detalle, color y estilo.

La relevancia de esta ficha radica en el ahorro de VRAM y el aumento de velocidad que permite la cuantizacion INT4. Segun las mediciones del autor en una RTX 4090, la fase de denoising pasa de 5,0 s (FP8) a 1,6 s (INT4), y el pipeline completo de 6,5 s a 2,5 s. En configuraciones con poca VRAM (8 GB / 12 GB), el autor reporta aceleraciones de hasta aproximadamente 11x.

El modelo se distribuye en dos variantes de pesos (r128, orientada a calidad, y r32, orientada a tamano/VRAM) en formato safetensors propietario de QuantFunc, y requiere el plugin ComfyUI-QuantFunc o el motor de inferencia de QuantFunc para cargarse. No es un checkpoint compatible de forma directa con el paquete `diffusers`, pese a que el repositorio declara esa libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (base Krea-2-Turbo, destilado tipo turbo); detalles de arquitectura interna no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no disponible la longitud de prompt maxima) |
| Tipos de cuantizacion | INT4 (4-bit); variantes r128 y r32 |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (Krea 2 Community License) |
| Formato de pesos | safetensors en formato propio de QuantFunc (no compatible como checkpoint directo de diffusers) |

Datos adicionales: tamano del repositorio 17,2 GB; fichero r128 de aproximadamente 8,3 GB; fichero r32 de aproximadamente 7,8 GB; pipeline declarado text-to-image; modelo base krea/Krea-2-Turbo; relacion con el modelo base: quantized.

## Arquitectura y entrenamiento

El modelo es una cuantizacion de pesos de Krea-2-Turbo, un modelo de difusion para generacion de imagenes a partir de texto. Krea-2-Turbo es un modelo destilado de tipo turbo, lo que implica que esta disenado para generar imagenes con pocos pasos de muestreo y sin classifier-free guidance (CFG desactivado, guidance 1.0). El checkpoint preentrenado del que deriva es Krea-2-Raw.

La innovacion tecnica de esta version es el esquema de cuantizacion INT4 de QuantFunc, que comprime los pesos a 4 bits con dos granularidades (r128 y r32). El autor afirma que la calidad resultante se mantiene proxima a la linea base de 16 bits y aproximadamente a la par de FP8 e INT8 ConvRot en comparaciones visuales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, ya que se trata de pesos derivados y no de un modelo entrenado desde cero en este repositorio. La aceleracion proviene de la reduccion del ancho de banda de pesos; el autor indica que el text encoder y el VAE no forman parte de la ruta de aceleracion del plugin.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Estilos variados: el autor muestra ejemplos de fotografia de retrato, escena de ciencia ficcion, arte impasto y acuarela.
- Generacion rapida con pocos pasos de muestreo, propia de un modelo turbo destilado.
- Compatibilidad con flujos de trabajo de ComfyUI mediante el loader de QuantFunc, manteniendo el resto de nodos y parametros.
- Aceleracion en GPUs NVIDIA SM75/SM86/SM89/SM120 (RTX 20/30/40/50, T4, A10/A40, L4/L40, RTX 6000 Ada y PRO 6000 Blackwell).
- Soporte de configuraciones de baja VRAM (8 GB / 12 GB) mediante menor demanda de ancho de banda de pesos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada; es un modelo puramente generativo de imagen.

## Casos de uso

- Generacion rapida de imagenes en produccion: el modelo permite pipelines text-to-image con tiempos de extremo a extremo de aproximadamente 2,5 s en RTX 4090, adecuado para prototipado visual y generacion por lotes.
- Despliegue en GPUs de consumo con poca VRAM: en equipos de 8 GB o 12 GB, la cuantizacion INT4 reduce la demanda de memoria y ancho de banda, permitiendo ejecutar el modelo donde una version de 16 bits no cabria.
- Integracion en ComfyUI: al sustituir solo el loader por el de QuantFunc, se conservan los flujos existentes, lo que facilita migrar proyectos ya construidos en ComfyUI.
- Generacion de arte e ilustracion: los ejemplos del autor cubren retrato, ciencia ficcion, impasto y acuarela, utiles para equipos creativos que necesitan variedad estilistica.
- Iteracion rapida de conceptos: los pocos pasos de muestreo y la baja latencia de denoising permiten explorar muchas variaciones en poco tiempo.
- Servicios de generacion de imagenes en la nube con GPUs de gama media (T4, L4, A10): el soporte de estas arquitecturas permite ofrecer inferencia a coste contenido.
- Investigacion sobre cuantizacion de modelos de difusion: sirve como referencia practica para evaluar la perdida de calidad INT4 frente a FP8 e INT8 en tareas visuales.

## Benchmarks y rendimiento

El autor no publica metricas de calidad objetivas (FID, CLIP score, etc.), sino comparaciones visuales cualitativas y mediciones de velocidad. Se recogen aqui los datos de velocidad proporcionados.

| Escenario | Metrica | QuantFunc INT4 | FP8 | Aceleracion |
|---|---|---:|---:|---:|
| RTX 4090, alta VRAM | Denoising | 1,6 s | 5,0 s | 3,13x |
| RTX 4090, alta VRAM | Extremo a extremo (text encoder + denoising + VAE) | 2,5 s | 6,5 s | 2,6x |
| 8 GB / 12 GB, baja VRAM | Aceleracion global | hasta ~11x | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de generacion de imagen. El autor senala que la aceleracion real varia con resolucion, pasos, driver, version de software y hardware.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 8,3 GB (r128) y 7,8 GB (r32); a ello hay que sumar text encoder y VAE, por lo que en la practica se necesita algo mas de VRAM que el tamano del fichero. El autor menciona escenarios funcionales en 8 GB y 12 GB.
- GPUs recomendadas: RTX 4090 para el mejor rendimiento medido; tambien soportadas T4, A10/A40, L4/L40, RTX 6000 Ada y PRO 6000 Blackwell, asi como RTX 20/30/40/50.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o 12 GB con el plugin de QuantFunc, y con mayor holgura en 16 GB o mas.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-QuantFunc o el motor de inferencia de QuantFunc. No es cargable como checkpoint directo del paquete `diffusers`.
- Latencia y throughput: en RTX 4090, denoising de 1,6 s y extremo a extremo de 2,5 s con los ajustes del autor; en baja VRAM, hasta aproximadamente 11x de aceleracion frente a la referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-QuantFunc-4bit | no disponible | text-to-image, INT4 | 2,5 s extremo a extremo en RTX 4090 (autor) | Krea 2 Community License | Hugging Face (QuantFunc) |
| Krea-2-Turbo (16 bits) | no disponible | text-to-image, turbo | linea base de calidad; 6,5 s extremo a extremo en FP8 segun el autor | Krea 2 Community License | Hugging Face (krea) |
| Krea-2-Raw | no disponible | text-to-image, preentrenado | no disponible | Krea 2 Community License | Hugging Face (krea) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita a las variantes del propio linaje Krea-2.

## Limitaciones y advertencias

- Licencia: se rige por la Krea 2 Community License; es imprescindible leer los terminos del modelo original antes de cualquier uso, incluido el comercial.
- Compatibilidad: los pesos no se cargan con el paquete `diffusers` pese a la etiqueta `library_name: diffusers`; requieren ComfyUI-QuantFunc o el motor de QuantFunc.
- Calidad: la cuantizacion INT4 puede introducir diferencias frente a 16 bits; el autor solo aporta comparaciones visuales cualitativas, sin metricas objetivas.
- Rendimiento variable: las aceleraciones reportadas dependen de resolucion, pasos, driver, version de software, VRAM y comportamiento de offload.
- El text encoder y el VAE no se aceleran con el plugin, por lo que el ahorro en el pipeline completo es menor que en la fase de denoising.
- Modelo turbo: requiere pocos pasos y CFG desactivado (guidance 1.0); usarlo con ajustes de un modelo no destilado puede degradar el resultado.
- Sesgos y alucinacion visual: no se documentan analisis de sesgos; como todo modelo generativo, puede producir contenido inexacto o estereotipado.
- Idiomas: no se especifican idiomas soportados para los prompts.
- Sin datos publicos de benchmarks de calidad ni de parametros totales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuantFunc/Krea-2-QuantFunc-4bit
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Modelo preentrenado Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Repositorio ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Web de QuantFunc: https://www.quantfunc.com/
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- Perfil de QuantFunc en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil de QuantFunc en Civitai: https://civitai.com/user/quantfunc
- Discord de QuantFunc: https://discord.gg/jCp9TpFWcn
- Documentacion de HF sobre estadisticas de descargas: https://huggingface.co/docs/hub/models-download-stats
