# occ-ai/OCC-4B-MLX-8bit

## Resumen

OCC-4B-MLX-8bit es la variante cuantizada a 8 bits en formato MLX del modelo OCC-4B, un ajuste fino (fine-tune) del Qwen3.5-4B orientado a tareas de asistente multiturno y uso de herramientas (tool use). Lo desarrolla occ-ai y esta pensado especificamente para ejecutarse sobre hardware Apple Silicon mediante la libreria MLX, lo que lo convierte en una opcion practica para inferencia local en Mac con capacidades multimodales (texto e imagen de entrada, texto de salida).

El modelo tiene 4.539.265.536 parametros totales (aproximadamente 4,5 mil millones) y se distribuye como un repositorio completo y autocontenido: pesos en `model*.safetensors`, tokenizer, plantilla de chat y configuracion del procesador. La cuantizacion afecta unicamente al modelo de lenguaje (cuantizacion afin con tamano de grupo 64); el codificador de vision se mantiene en BF16 en todas las variantes. Esta variante de 8 bits ocupa unos 5,14 GB en disco.

Es relevante porque combina tres elementos poco frecuentes en un modelo de este tamano: licencia Apache 2.0 (permisiva para uso comercial), soporte de vision y un modo de razonamiento opcional activable por peticion. Esta ultima variante esta pensada para desarrolladores que trabajan en entornos macOS y necesitan un asistente multimodal desplegable localmente con una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B; codificador de vision + modelo de lenguaje) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (variante de este repositorio); tambien existen BF16, 6 bits y 4 bits en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer multimodal que acepta texto e imagenes y genera texto. La variante aqui descrita aplica cuantizacion afin de 8 bits con tamano de grupo 64 sobre el modelo de lenguaje, mientras que el codificador de vision permanece en BF16, un compromiso habitual para preservar la calidad de la representacion visual sin disparar el peso del repositorio.

La model card indica que OCC-4B es un fine-tune de Qwen3.5-4B para tareas de asistente multiturno y uso de herramientas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se especifican innovaciones tecnicas adicionales mas alla de la cuantizacion MLX y del modo de razonamiento activable. Para estos detalles remitimos al informe tecnico enlazado en el repositorio.

## Capacidades

- Generacion de texto conversacional multiturno.
- Entrada multimodal: acepta imagenes junto con texto (pipeline image-text-to-text).
- Uso de herramientas (tool use / function calling), segun la descripcion del modelo base.
- Razonamiento opcional: el modo thinking se activa por peticion mediante `chat_template_kwargs` con `enable_thinking: true`, y la salida de razonamiento se devuelve en el campo `reasoning_content`.
- Plantilla de chat en modo instruct por defecto.
- Servicio con API compatible con OpenAI a traves de `mlx_vlm.server`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac para desarrolladores: desplegando `mlx_vlm.server` en un Apple Silicon se obtiene un endpoint compatible con OpenAI que permite integrar el modelo en editores o scripts sin depender de la nube, con un peso de solo 5,14 GB en disco.
- Descripcion y analisis de imagenes en flujos de trabajo locales: el modelo acepta imagenes codificadas en base64 y responde a preguntas sobre su contenido, util para catalogar capturas, revisar disenos o extraer informacion de documentos escaneados.
- Automatizacion de tareas con herramientas: gracias al soporte de tool use heredado del modelo base, puede encadenarse en agentes que invoquen APIs o funciones externas en entornos de escritorio.
- Prototipado de asistentes conversacionales multiturno: la plantilla de chat en modo instruct y el soporte de historial de mensajes permiten construir dialogos con contexto mantenido para pruebas internas.
- Razonamiento explicito bajo demanda: activando el modo thinking se obtiene la traza de razonamiento separada del texto final, util para depurar respuestas o para tareas que requieren pasos intermedios verificables.
- Inferencia por linea de comandos para pruebas rapidas: `mlx_vlm.generate` permite lanzar una pregunta sobre una imagen desde la terminal, adecuado para validacion de calidad antes de integrar el modelo en una aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de inferencia: la variante de 8 bits ocupa 5,14 GB de pesos; el consumo real de memoria sera superior por el contexto, las activaciones y el codificador de vision en BF16.
- Hardware objetivo: Apple Silicon (chips M-series), ya que el formato es MLX. No esta pensado para GPU NVIDIA de forma nativa.
- Cabe en equipos consumer con memoria unificada de 16 GB o superior; para margen comodo se recomienda 24 GB o mas, especialmente con contextos largos o imagenes de alta resolucion.
- Variantes mas ligeras para equipos con menos memoria: 6 bits (4,09 GB) y 4 bits (3,03 GB).
- Despliegue: `mlx-vlm` 0.8.3 o superior; servidor con `mlx_vlm.server` (API compatible con OpenAI en el puerto 8080) o generacion puntual con `mlx_vlm.generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-4B-MLX-8bit | 4.539.265.536 | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | Texto + imagen | no disponible en la informacion | Hugging Face |
| OCC-4B-MLX-bf16 | 4.539.265.536 | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX, 9,08 GB) |
| OCC-4B-MLX-4bit | 4.539.265.536 | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX, 3,03 GB) |

Los datos de rendimiento comparado con alternativas de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, evaluaciones de seguridad ni tasas de alucinacion en la informacion disponible; conviene validar el comportamiento en el dominio de uso antes de produccion.
- El modelo esta empaquetado en formato MLX, por lo que no es directamente utilizable en GPU NVIDIA ni en entornos CUDA sin conversion.
- La cuantizacion a 8 bits puede introducir una ligera perdida de calidad respecto a la variante BF16; el codificador de vision se mantiene en BF16, pero el modelo de lenguaje si esta cuantizado.
- La longitud de contexto no esta documentada; no debe asumirse una ventana concreta sin verificarla con el modelo base.
- Los idiomas soportados no estan declarados; el rendimiento en castellano u otros idiomas distintos del ingles no esta garantizado por la model card.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones del modelo base Qwen3.5-4B del que deriva.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/occ-ai/OCC-4B-MLX-8bit
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Variante BF16: https://huggingface.co/occ-ai/OCC-4B-MLX-bf16
- Variante 6 bits: https://huggingface.co/occ-ai/OCC-4B-MLX-6bit
- Variante 4 bits: https://huggingface.co/occ-ai/OCC-4B-MLX-4bit
- Informe tecnico: https://github.com/optimal-cognitive-core/OCC/blob/main/OCC_Technical_Report.pdf
- Repositorio GitHub: https://github.com/optimal-cognitive-core/OCC
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
