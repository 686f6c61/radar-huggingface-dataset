# richmondsin/Qwen3-VL-8B-Thinking-SFT-Action-Only

## Resumen

Qwen3-VL-8B-Thinking-SFT-Action-Only es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3-VL-8B-Thinking, publicado por el usuario richmondsin en Hugging Face. Se distribuye como un modelo completo con el adaptador LoRA ya fusionado en los pesos base, de modo que puede cargarse directamente con transformers sin necesidad de aplicar el adaptador por separado. El pipeline declarado es image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto.

El modelo hereda la arquitectura Qwen3-VL del modelo base: un transformer multimodal de aproximadamente 8.770 millones de parametros (8,77 B) que procesa imagenes y texto y que incorpora un modo de razonamiento extendido, con etiquetas think. El ajuste SFT se realizo con un adaptador LoRA de rango 16, alpha 32 y 252 modulos, fusionado en fp32 y almacenado en bf16. El nombre "Action-Only" sugiere un entrenamiento orientado a la generacion de acciones o comandos, aunque la model card no detalla la composicion del dataset de SFT.

Su relevancia es acotada pero concreta: ofrece un punto de partida ya fusionado para tareas de vision-lenguaje con salida orientada a acciones, sin la sobrecarga de gestionar adaptadores LoRA en produccion. No obstante, la documentacion publicada es minima (no hay licencia, idiomas ni benchmarks declarados), por lo que cualquier uso en produccion exige una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text) |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; compatibles con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Thinking, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje y que soporta razonamiento explicito mediante etiquetas think. Sobre esa base se aplico un ajuste fino supervisado con LoRA: rango 16, lora_alpha 32 y 252 modulos adaptadores. La fusion se realizo con la regla W <- W + (lora_alpha / r) * B @ A, es decir, con escala 2, calculada en fp32 y almacenada en bf16. El SHA-256 del adaptador original es 8f772a29ffc6fdb02cd2c8088215b5b920fc63b8e9826d22b412fa5187ae7968.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de SFT, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla de la fusion del adaptador; las capacidades de razonamiento y vision proceden integramente del modelo base.

## Capacidades

- Generacion de texto e image-text-to-text: acepta imagenes y texto como entrada y produce texto.
- Razonamiento multimodal con modo thinking heredado del modelo base (etiquetas think).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos.
- Salida orientada a acciones: el sufijo "Action-Only" indica un ajuste hacia la generacion de acciones o comandos, aunque el autor no especifica el formato exacto.
- Soporte multilingue: no confirmado en la informacion disponible (depende del modelo base).
- Tool calling / function calling: no documentado en esta ficha; probablemente heredado del base, pero sin confirmacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.

## Casos de uso

- Automatizacion de interfaces graficas: dado que el ajuste se orienta a "acciones", puede emplearse para traducir capturas de pantalla en comandos o pasos de interaccion (clic, escritura, navegacion) en pipelines de agentes de UI.
- Extraccion estructurada de documentos escaneados: el modelo recibe la imagen de una factura o formulario y devuelve campos en texto, aprovechando su naturaleza image-text-to-text.
- Asistentes de soporte con capturas de pantalla: el usuario adjunta una imagen de un error y el modelo genera una respuesta o una secuencia de acciones de resolucion.
- Generacion de comandos a partir de imagenes de paneles o dashboards: interpretar el estado visual de un panel y emitir la accion correspondiente (reiniciar, escalar, alertar).
- Prototipado de agentes multimodales: al estar ya fusionado, se puede desplegar directamente con transformers para experimentar con bucles percepcion-accion sin gestionar adaptadores.
- Clasificacion y enrutamiento visual: usar la salida del modelo para decidir la siguiente accion en un flujo de trabajo automatizado a partir de una imagen de entrada.
- Evaluacion comparativa de SFT sobre Qwen3-VL: util como referencia para investigadores que estudian el efecto de LoRA fusionado en tareas de accion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 17,5 GB solo para pesos (8,77 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para inferencia comoda.
- Cuantizacion a 8 bits: en torno a 9-10 GB de pesos; a 4 bits, en torno a 5-6 GB, mas overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin compromisos; RTX 4090 (24 GB) para bf16 ajustado o cuantizacion 8 bits.
- GPU de consumo: posible en RTX 4090 con cuantizacion; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizacion agresiva a 4 bits y contexto reducido.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para serving; llama.cpp/Ollama solo si se generan pesos GGUF, no incluidos en el repo.
- Latencia y throughput: no disponibles; el repo ocupa 35,1 GB, lo que incluye pesos y posiblemente otros artefactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Thinking-SFT-Action-Only | 8,77 B | no disponible | imagen + texto | no disponible | Hugging Face (132 descargas, 2 likes) |
| Qwen/Qwen3-VL-8B-Thinking (base) | 8 B aprox. | no disponible en esta ficha | imagen + texto | la del modelo base (consultar) | Hugging Face oficial |
| Otros ajustes SFT de Qwen3-VL-8B | variable | variable | imagen + texto | variable | Hugging Face (comunidad) |

La comparacion cuantitativa con alternativas no esta disponible al no publicarse benchmarks ni ficha tecnica detallada del ajuste.

## Limitaciones y advertencias

- Documentacion minima: no se declaran licencia, idiomas ni dataset de entrenamiento, lo que impide evaluar su idoneidad comercial o linguistica sin pruebas propias.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base Qwen3-VL-8B-Thinking y la del autor del ajuste.
- Riesgo de alucinacion: inherente a los modelos generativos multimodales; especialmente en lectura de imagenes de baja calidad o documentos densos.
- Especializacion "Action-Only": el ajuste puede degradar el rendimiento en tareas generales de conversacion o descripcion frente al modelo base.
- Sesgos: no documentados; se heredan los del dataset del modelo base, no auditados en esta ficha.
- Contexto e idiomas: sin datos confirmados; no se debe asumir un contexto largo ni cobertura multilingue sin verificar.
- Produccion: al ser un ajuste comunitario con solo 132 descargas y 2 likes, carece de validacion externa; requiere evaluacion y pruebas de regresion antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-8B-Thinking-SFT-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
