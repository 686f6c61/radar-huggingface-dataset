# stdstu123/qwen3.8-27B-Director-W4A4-W8A8

## Resumen

qwen3.8-27B-Director-W4A4-W8A8 es un checkpoint vision-lenguaje cuantizado publicado por el usuario stdstu123 en Hugging Face. Se trata de una adaptacion del modelo Qwen3.8-27B-Coder390 (desarrollado por nerkyor), orientada especificamente a actuar como componente de direccion visual dentro del agente LynnReal Omni 2: prepara cadenas de descripcion para generacion y edicion H3, planifica planos y revisa entradas visuales. La arquitectura subyacente es `Qwen3_5ForConditionalGeneration` (model_type `qwen3_5`), con 27.000 millones de parametros nominales y capacidad multimodal de imagen-texto-a-texto.

El checkpoint incorpora una adaptacion SFT v609 fusionada en los pesos: un LoRA de rango 32 que entreno 418 proyecciones de lenguaje y vision, con 608 actualizaciones SFT en esa ejecucion y 17.584 actualizaciones SFT mas 388 de RLOO a lo largo del linaje del adaptador. El resultado se empaqueta con ModelOpt en precision mixta: 192 proyecciones de lenguaje en NVFP4 W4A4 (bloques de peso de 16 elementos), 208 proyecciones de lenguaje en FP8 W8A8, y la torre de vision, el modulo MTP y las capas no cuantizadas en BF16.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de cuantizacion mixta NVFP4/FP8 con ModelOpt sobre un modelo de 27B; por otro, ilustra el ecosistema de checkpoints derivados y fusionados que proliferan en Hugging Face, donde el linaje (Coder390, EfficientThink, SimPO, DFlash2, etc.) es tan relevante como el modelo original. La licencia es Apache 2.0 y el checkpoint se sirve directamente con vLLM y el backend `modelopt_mixed`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, model_type `qwen3_5`) |
| Parametros totales | 27B (nominal, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 4096` |
| Tipos de cuantizacion | NVFP4 W4A4 (192 proyecciones de lenguaje, bloques de 16), FP8 W8A8 (208 proyecciones de lenguaje), BF16 (torre de vision, MTP y capas no cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado con ModelOpt) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration`, con una torre de vision acoplada a un decodificador de lenguaje. Incluye un modulo MTP (multi-token prediction), que en la familia Qwen se asocia a decodificacion especulativa, y que aqui se mantiene en BF16 junto con la torre de vision. El checkpoint base inmediato es la build BF16 de Qwen3.8-27B-Coder390 en la revision `7eced947d7132dffbc2c0ea4db332081360afbf8`, que a su vez deriva de Merkyor EfficientThink.

El entrenamiento de la adaptacion consistio en un LoRA de rango 32 sobre 418 proyecciones de lenguaje y vision, con 608 actualizaciones SFT en la ejecucion v609 y, en el linaje completo del adaptador, 17.584 actualizaciones SFT y 388 de RLOO. Los deltas del LoRA se acumulan en FP32 para la fusion en BF16. Posteriormente se calibra y empaqueta con ModelOpt usando las asignaciones de precision mixta por capa de Coder390, con 36 ejemplos de texto y multimodales del partition de entrenamiento SFT como conjunto de calibracion. El bundle incluye pesos completos, tokenizer, chat template y procesadores multimodales.

## Capacidades

- Generacion de texto y razonamiento sobre entradas de imagen y texto (pipeline `image-text-to-text`).
- Preparacion de cadenas de descripcion (captions) para generacion y edicion H3, con campos de plano, keyframes y etiquetas de referencia.
- Planificacion de planos (shot planning) a partir de la tarea, duracion, escena y referencias proporcionadas por el usuario.
- Revision de entradas visuales como parte del bucle del agente Omni 2.
- Generacion de codigo y capacidades de coder heredadas del linaje Coder390.
- Modo de razonamiento eficiente heredado de EfficientThink (etiquetas think, segun el linaje del modelo base).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: el modelo esta disenado como componente de un agente (Omni 2), pero no se detalla el protocolo de herramientas.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Direccion de video generativo: el modelo recibe la tarea, duracion, escena y referencias, y devuelve un caption por plano que se guarda en `caption.txt` y se pasa al sampler de video (`run.sh --task t2v --prompt-file caption.txt`). Es su caso de uso principal y esta documentado en la model card.
- Edicion de video asistida: genera captions de edicion H3 que describen keyframes y etiquetas de referencia, permitiendo modificar planos existentes sin reescribir el prompt desde cero.
- Planificacion de storyboards: a partir de una descripcion de escena, produce la secuencia de planos con duracion y contenido, util para preproduccion automatizada.
- Revision visual en pipelines de agente: el modelo inspecciona imagenes o fotogramas de entrada y emite juicios estructurados que el agente Omni 2 usa para decidir el siguiente paso.
- Generacion de codigo en pipelines de postproduccion: hereda capacidades de coder del linaje Coder390, util para generar scripts de render, automatizacion de ffmpeg o utilidades de gestion de assets.
- Prototipado de agentes multimodales: al servirse con vLLM y `modelopt_mixed`, sirve como endpoint OpenAI-compatible para experimentar con razonamiento sobre imagen y texto en un solo modelo de 27B cuantizado.
- Despliegue en H100 con requisitos de VRAM reducidos: la combinacion NVFP4/FP8 reduce la huella frente a BF16, lo que facilita servir el modelo en una sola GPU Hopper para tareas de direccion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica validacion con el runtime vLLM 0.29.0 Hopper del agente Omni 2 sobre H100, sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, un modelo de 27B en BF16 requiere aproximadamente 54 GB solo para pesos; la mezcla NVFP4/FP8 reduce esta cifra de forma sustancial, aunque el dato exacto no se publica.
- GPU validadas: H100 (runtime Hopper con vLLM 0.29.0). No se mencionan otras GPU en la model card.
- GPU consumer: no confirmado. La cuantizacion mixta NVFP4 esta pensada para hardware con soporte de FP4 (arquitecturas Blackwell en adelante), por lo que su viabilidad en RTX 4090 (Ada) es dudosa y no esta documentada.
- Opciones de despliegue: vLLM con `--quantization modelopt_mixed --dtype bfloat16`. No se mencionan llama.cpp, Ollama ni TGI; el formato ModelOpt empaquetado no es directamente compatible con esos runtimes sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27B-Director-W4A4-W8A8 | 27B | no disponible (ejemplo a 4096) | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Coder390 (base inmediato) | 27B | no disponible | BF16 | no disponible en la informacion | Hugging Face (nerkyor) |
| Merkyor EfficientThink (linaje) | 27B | no disponible | no disponible | no disponible | ModelScope |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo altamente especializado: esta disenado como componente de direccion visual del agente LynnReal Omni 2; su uso fuera de ese contexto puede degradar la calidad de las respuestas.
- Dependencia de un system prompt concreto (`h3_system_prompt.txt`) y de hiperparametros especificos (temperatura 0.25, top-p 0.9, repetition penalty 1.14, frequency penalty 0.30); no se garantiza el comportamiento con otras configuraciones.
- Linaje de entrenamiento complejo y poco documentado: el nombre del modelo base acumula multiples etapas (Coder390, EfficientThink, Opus5.5, GPT6Astra, Grok4.7, DSV4Pro, K3, SFT, RLOO, MTP, DFlash2) sin documentacion publica de cada una, lo que dificulta auditar sesgos y procedencia de datos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de captioning visual el modelo puede inventar elementos no presentes en la imagen.
- Idiomas soportados no declarados; no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Calibracion con solo 36 ejemplos: la precision mixta puede degradar capas concretas de forma no uniforme; conviene validar la calidad tras el empaquetado en el dominio de uso.
- Compatibilidad de runtime limitada: requiere vLLM con backend ModelOpt y, probablemente, hardware Hopper o superior para aprovechar NVFP4.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de las etapas intermedias del linaje, no documentadas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/stdstu123/qwen3.8-27B-Director-W4A4-W8A8
- Modelo base (Coder390): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Revision BF16 del modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2/tree/7eced947d7132dffbc2c0ea4db332081360afbf8/BF16
- Linaje EfficientThink (ModelScope): https://modelscope.cn/models/Merkyor/Qwen3.8-27B-EfficientThink-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2
- System prompt H3: h3_system_prompt.txt (referenciado en la model card, sin URL absoluta)
- Guia de prompts H3: ../skills/lynnreal-omni-2/references/prompts.md (ruta relativa en la model card)
