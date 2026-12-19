# YuvrajSingh9886/mathy-smollm2-sft-k1

## Resumen
Mathy SFT es un ajuste fino completo (full fine-tuning) del modelo SmolLM2-360M-Instruct de Hugging Face, publicado por el usuario YuvrajSingh9886. El objetivo declarado en la model card es especializar el modelo base en tareas matematicas, con entrenamiento supervisado (SFT) sobre ejemplos de tipo GSM8K y con un unico ejemplo de demostracion ("1 demo", train-k=1) en los prompts de entrenamiento. El repositorio contiene unicamente el directorio `final/` del Trainer.

Se trata de un modelo pequeno (361.821.120 parametros) derivado de una arquitectura transformer tipo Llama, distribuido en formato safetensors bajo licencia Apache 2.0. Su interes es practico para quien busque un modelo compacto especializado en aritmetica basica o como referencia para reproducir experimentos de SFT con pocos ejemplos (few-shot prompting durante el entrenamiento). La informacion publicada es muy escasa: no hay idiomas declarados, ni datos de benchmarks, ni detalles de hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizable a GGUF/4-bit con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros con atencion estandar y tokenizador de la familia SmolLM2. Se ha aplicado un ajuste fino de todos los parametros (full fine-tuning), no LoRA ni adaptadores, segun indica la model card. El entrenamiento es de tipo SFT (supervised fine-tuning) con prompts que incluyen un unico ejemplo de demostracion (k=1) y con el conjunto GSM8K como referencia de tarea matematica, segun las etiquetas del repositorio.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El repositorio contiene exclusivamente el directorio `final/` generado por el Trainer, sin checkpoints intermedios ni scripts de entrenamiento visibles en la informacion proporcionada.

## Capacidades
- Generacion de texto en espanol e ingles (idiomas no declarados explicitamente; hereda las capacidades multilingues del modelo base SmolLM2).
- Razonamiento matematico basico orientado a problemas de aritmetica de tipo GSM8K.
- Resolucion de problemas verbales sencillos con pasos intermedios.
- Hereda del modelo base la capacidad de seguir instrucciones (modelo Instruct).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles en los metadatos; el modelo base SmolLM2 soporta varios idiomas, pero no se ha verificado tras el ajuste.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso
- Resolucion de problemas aritmeticos escolares: el modelo puede recibir enunciados de tipo GSM8K y generar la solucion paso a paso; su ajuste especifico en esta tarea lo hace adecuado para prototipos educativos.
- Generacion de explicaciones matematicas breves: util como asistente en aplicaciones de refuerzo escolar donde se requiere una respuesta concisa y de bajo coste computacional.
- Evaluacion de tecnicas de SFT con pocos ejemplos: sirve como caso de estudio reproducible para investigadores que quieran comparar el efecto de k=1 frente a otros valores de k en el prompt de entrenamiento.
- Despliegue en dispositivos de borde: con 361 millones de parametros cabe en GPUs de consumo y en CPU, por lo que puede ejecutarse en local para tareas de matematicas basicas.
- Filtrado o generacion de datos sinteticos matematicos: puede utilizarse como generador de borradores de soluciones que luego se validan con un verificador simbolico.
- Base para experimentos de destilacion o ajuste posterior: al ser un modelo pequeno con licencia Apache 2.0, es adecuado como punto de partida para fine-tunings adicionales en dominios especificos.
- Integracion en pipelines de evaluacion de modelos matematicos: util como linea base de comparacion frente a modelos mas grandes en benchmarks tipo GSM8K.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,7-0,8 GB de pesos, mas overhead de activaciones y cache KV (del orden de 1-2 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion 4-bit: aproximadamente 0,2-0,3 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM; tambien en CPU con llama.cpp.
- Opciones de despliegue: transformers (PyTorch), llama.cpp (tras conversion a GGUF), Ollama (mediante importacion de GGUF), vLLM y TGI (soportan arquitecturas Llama, aunque el tamano es muy pequeno para aprovechar su throughput).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una generacion muy rapida en GPU consumer (del orden de decenas a cientos de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mathy SFT (este modelo) | 361,8 M | no disponible | Apache 2.0 | Full-FT de SmolLM2-360M-Instruct sobre GSM8K con k=1 |
| SmolLM2-360M-Instruct (base) | 361,8 M | no disponible en esta ficha | Apache 2.0 | Modelo generalista de instrucciones; referencia directa |
| Qwen2.5-Math-1.5B | 1.500 M | no disponible en esta ficha | Apache 2.0 | Modelo matematico mas grande de la misma familia de tareas |
| Gemma-2-2B | 2.600 M | no disponible en esta ficha | Gemma Terms | Alternativa generalista de mayor tamano |

La comparativa se limita a modelos de tamano y proposito cercanos; no se dispone de datos de rendimiento comparativo publicados para este ajuste.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de SmolLM2-360M-Instruct hereda los sesgos del modelo base y de los datos de entrenamiento originales.
- Riesgo de alucinacion: alto en un modelo de 360 millones de parametros, especialmente en problemas matematicos con varios pasos; conviene validar las respuestas con verificadores externos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados; el ajuste se ha realizado sobre GSM8K (mayoritariamente en ingles), por lo que el rendimiento en espanol puede degradarse respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales declaradas.
- Caveats para produccion: el repositorio solo incluye el directorio `final/` del Trainer, sin scripts de entrenamiento ni configuracion reproducible; la model card es minima y no documenta hiperparametros, datos exactos ni evaluaciones. El numero de descargas (29) y likes (0) indica que es un experimento poco validado por la comunidad.
- Al ser un fine-tuning completo sobre un modelo Instruct, puede perder parte de las capacidades generales de instruccion del modelo base; no se han publicado evaluaciones que lo confirmen.

## Enlaces
- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio de SmolLM2 (Hugging Face): https://github.com/huggingface/smollm
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
