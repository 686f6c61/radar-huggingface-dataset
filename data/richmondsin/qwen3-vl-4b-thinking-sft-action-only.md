# richmondsin/Qwen3-VL-4B-Thinking-SFT-Action-Only

## Resumen

Qwen3-VL-4B-Thinking-SFT-Action-Only es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-4B-Thinking de Alibaba Qwen, publicado por el usuario richmondsin en Hugging Face. Se trata de un modelo image-text-to-text de aproximadamente 4.440 millones de parametros que conserva la arquitectura y el tokenizador del modelo base, pero incorpora un adaptador LoRA ya fusionado en los pesos completos. El sufijo "Action-Only" sugiere que el ajuste se ha orientado a la generacion de acciones o llamadas estructuradas, aunque la model card no detalla la composicion del dataset de entrenamiento.

El modelo resuelve el problema de adaptar un VLM generalista de 4B a un dominio concreto de salida accionable sin necesidad de reentrenar desde cero: el autor parte del checkpoint oficial, entrena un adaptador de bajo rango (r 16, alpha 32, 252 modulos LoRA) y lo fusiona con la regla W <- W + (lora_alpha / r) * B @ A, con escala 2, calculada en fp32 y almacenada en bf16. El resultado es un checkpoint unico listo para cargar con transformers, sin dependencias de PEFT en tiempo de inferencia.

Su relevancia es practica: ofrece un VLM de 4B con capacidad de razonamiento (variante Thinking) y salida orientada a acciones, en un tamano que cabe en GPU de consumo. No obstante, la documentacion publicada es minima (sin licencia, idiomas ni benchmarks declarados) y el numero de descargas es bajo, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3-VL; variante Thinking del modelo base |
| Parametros totales | 4.437.815.808 (4,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-4B-Thinking; no declarada en esta ficha) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors bf16, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), libreria transformers |
| Tamano del repo | 8,9 GB |
| Tipo de ajuste | SFT con LoRA fusionado (merged-lora) |
| Configuracion LoRA | r 16, lora_alpha 32, 252 modulos, escala 2 |
| SHA256 del adaptador | f3463ee286c4d6b043333edeaadd3852f75ebb42c959fcf47532a49cc1264198 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-VL-4B-Thinking: un transformer multimodal que procesa imagenes y texto y genera respuestas en texto, con un modo de razonamiento asociado a etiquetas think. Sobre esa base, el autor aplica un ajuste fino supervisado con LoRA de rango 16 y alpha 32 sobre 252 modulos, y posteriormente fusiona el adaptador en los pesos del modelo completo. La fusion se realiza en fp32 con la regla W <- W + (lora_alpha / r) * B @ A (escala 2) y el resultado se almacena en bf16, de modo que el checkpoint final es autocontenido y no requiere cargar el adaptador por separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las tecnicas de optimizacion empleadas mas alla de los hiperparametros del LoRA. El nombre "Action-Only" indica que el SFT se ha centrado en la generacion de acciones, presumiblemente salidas estructuradas o llamadas a herramientas, pero esta hipotesis no esta confirmada en la model card.

## Capacidades

- Generacion de texto e imagen-a-texto: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento: al derivar de la variante Thinking del modelo base, conserva el modo de razonamiento con etiquetas think, aunque el SFT "Action-Only" puede haber reducido o especializado ese comportamiento.
- Salida orientada a acciones: el ajuste esta disenado para producir acciones o respuestas estructuradas, segun el nombre del checkpoint.
- Soporte de tool calling / function calling: no confirmado en la model card; plausible por el enfoque "Action-Only", pero no verificado.
- Agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (vision, audio, thinking mode): vision y thinking mode heredados del modelo base; audio no disponible.

## Casos de uso

- Automatizacion de agentes visuales: el modelo puede recibir capturas de pantalla o imagenes de interfaz y emitir acciones estructuradas, lo que encaja con el enfoque "Action-Only" del ajuste; adecuado para prototipos de agentes que operan sobre UI.
- Extraccion de datos de documentos e imagenes: al ser un VLM image-text-to-text de 4B, puede transcribir y estructurar informacion de facturas, formularios o tickets en un formato consumible por un pipeline.
- Clasificacion y enrutado con contexto visual: util para decidir la siguiente accion en un flujo de soporte tecnico a partir de una imagen adjunta del usuario.
- Pruebas de concepto de robótica o automatizacion: la salida accionable permite mapear la respuesta del modelo a comandos concretos en entornos simulados, con la ventaja de que el modelo cabe en una GPU de consumo.
- Investigacion sobre SFT y fusion de LoRA: el checkpoint sirve como referencia reproducible para estudiar el efecto de fusionar un adaptador de rango 16 en un VLM de 4B, dado que el autor publica la regla de fusion y el SHA256 del adaptador.
- Procesamiento por lotes en local: con 4,44B parametros en bf16 (8,9 GB), es viable ejecutarlo en una unica GPU de 24 GB para tareas de inferencia por lotes sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 12 y 16 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: en torno a 5-6 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: en torno a 3-4 GB de pesos, aunque la cuantizacion no viene incluida en el repo y requiere conversion externa.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en bf16; RTX 4080 (16 GB) para bf16 con contextos ajustados o cuantizacion.
- GPU de consumo: si cabe en tarjetas de 16-24 GB en bf16 y en 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para servir el checkpoint, llama.cpp/Ollama solo tras conversion a GGUF, ya que el repo solo contiene safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Thinking-SFT-Action-Only | 4,44B | no disponible | no disponible | safetensors (bf16) | SFT con LoRA fusionado, enfoque "Action-Only" |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4B | no disponible en esta ficha | la del modelo base Qwen | safetensors | Modelo oficial sin ajuste; referencia directa |
| Otros VLM de ~4B (p. ej. variantes de la familia Qwen-VL o PaliGemma) | ~3-5B | variable | variable | safetensors/GGUF | Alternativas de la misma categoria; datos concretos no disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparado para establecer una tabla cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base en esta ficha, por lo que el uso comercial queda sin garantia juridica hasta verificar los terminos de Qwen/Qwen3-VL-4B-Thinking.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica; el comportamiento fuera del ingles es incierto.
- Riesgo de alucinacion: como todo VLM, puede inventar contenido en la descripcion de imagenes o en la generacion de acciones; el ajuste SFT no elimina este riesgo.
- Especializacion estrecha: el sufijo "Action-Only" sugiere que el modelo puede haber perdido calidad en generacion de texto libre o razonamiento abierto respecto al modelo base.
- Sin benchmarks: no hay evaluaciones publicadas que permitan comparar su rendimiento con el modelo base ni con alternativas.
- Documentacion minima: la model card no detalla dataset, hiperparametros de entrenamiento completos ni limitaciones conocidas.
- Adopcion baja: 78 descargas y 2 likes en el momento de la consulta, lo que reduce la validacion comunitaria.
- Contexto no declarado: la longitud de contexto debe confirmarse en la configuracion del modelo base antes de disenar flujos de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-4B-Thinking-SFT-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
