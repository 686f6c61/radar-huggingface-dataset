# vireshwali/aark-gestalt-35b-1m-lora

## Resumen

aark-gestalt-35b-1m-lora es un ajuste fino (LoRA) publicado por el usuario vireshwali en Hugging Face, derivado del modelo base unsloth/llama-3-8b-Instruct-bnb-4bit, que a su vez es una version cuantizada a 4 bits de Llama 3 8B Instruct de Meta. A pesar del nombre comercial "35b-1m", el repositorio contiene unicamente los adaptadores LoRA del ajuste (0,2 GB), no un modelo de 35 mil millones de parametros; el modelo subyacente real es Llama 3 8B, con 8.030 millones de parametros y una ventana de contexto nativa de 8.192 tokens.

El modelo esta pensado para generacion de texto en ingles y se entreno con la libreria Unsloth, que acelera el ajuste fino aproximadamente 2x y reduce el consumo de memoria frente a los pipelines estandar de Hugging Face. El repositorio incluye los tags de transformers, safetensors, text-generation-inference, trl y llama, lo que sugiere compatibilidad con el ecosistema estandar de inferencia.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino personal con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin datos de entrenamiento publicados y sin benchmarks. Resulta util como ejemplo de flujo de trabajo LoRA con Unsloth sobre Llama 3, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), ajuste fino mediante LoRA sobre base cuantizada a 4 bits |
| Parametros totales | 8.030 millones (modelo base Llama 3 8B); los adaptadores LoRA ocupan 0,2 GB |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Llama 3 8B Instruct) |
| Tipos de cuantizacion | Base en bnb-4bit (bitsandbytes 4 bits); los adaptadores se distribuyen en safetensors |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); requiere fusion o carga sobre el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Llama 3 8B Instruct. Llama 3 8B es un transformer decoder-only con 32 capas, atencion multi-cabeza con GQA (8 cabezas KV), embeddings de 128.256 tokens y contexto nativo de 8.192 tokens. El ajuste se realizo con Unsloth y TRL, segun los tags del repositorio, lo que implica un entrenamiento supervisado (SFT) sobre el modelo base ya cuantizado a 4 bits con bitsandbytes.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del ajuste. La model card se limita a indicar el autor, la licencia y el modelo base, ademas del aviso de que el entrenamiento se hizo 2x mas rapido con Unsloth. No hay innovaciones tecnicas documentadas mas alla del propio flujo de Unsloth.

## Capacidades

- Generacion de texto en ingles, heredada de Llama 3 8B Instruct.
- Razonamiento basico e instrucciones de un solo turno, sujeto a la calidad del ajuste fino (no documentada).
- Generacion de codigo y matematicas a nivel de Llama 3 8B Instruct, sin mejoras especificas documentadas.
- Soporte de tool calling y function calling: no documentado en este ajuste; el modelo base Llama 3 8B Instruct si lo soporta, pero se desconoce si el ajuste lo preserva.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque Llama 3 8B tiene cierto soporte multilingue no garantizado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de ajustes finos con LoRA: sirve como referencia de como entrenar un adaptador sobre Llama 3 8B con Unsloth y TRL, util para equipos que quieran replicar el pipeline.
- Experimentacion academica con cuantizacion 4 bits: permite estudiar el efecto de entrenar adaptadores sobre un modelo base cuantizado sin disponer de GPUs de gran memoria.
- Generacion de texto en ingles para tareas internas de baja criticidad: el modelo puede producir respuestas conversacionales, aunque sin garantias de calidad por falta de evaluacion.
- Base para posteriores ajustes: los adaptadores pueden fusionarse y reajustarse sobre dominios especificos (legal, medico, tecnico) como punto de partida.
- Demostraciones de despliegue con TGI: los tags incluyen text-generation-inference, por lo que puede servirse con ese stack una vez fusionado con el modelo base.
- Evaluacion comparativa de tecnicas de ajuste eficiente: util para medir el impacto de LoRA + Unsloth frente a ajuste completo en tareas concretas.
- No se recomienda su uso en produccion sin una evaluacion previa exhaustiva, dado que no hay benchmarks ni documentacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 5-6 GB; en 8 bits, unos 9-10 GB; en FP16, unos 16 GB. Los adaptadores LoRA anaden 0,2 GB.
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3060/4060 Ti (12-16 GB) para 4-8 bits; A100/H100 solo necesarias para entrenamiento o despliegue a gran escala.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior con cuantizacion 4 bits; en 8 GB solo con cuantizacion agresiva (GGUF Q4).
- Opciones de despliegue: transformers con bitsandbytes, llama.cpp/Ollama (requiere conversion a GGUF), vLLM y TGI (tras fusionar los adaptadores con el modelo base).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aark-gestalt-35b-1m-lora | 8,03 B (base) | 8.192 | Apache 2.0 | Hugging Face, 0 descargas | Ajuste LoRA sin evaluar |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 | Llama 3 Community License | Amplia | Modelo base original, con benchmarks publicos |
| Mistral 7B Instruct | 7,24 B | 32.768 | Apache 2.0 | Amplia | Contexto mayor, licencia permisiva |
| Qwen2 7B Instruct | 7,62 B | 131.072 | Apache 2.0 | Amplia | Contexto muy superior y multilingue |

La comparativa es desfavorable para el modelo evaluado: carece de benchmarks, de documentacion de entrenamiento y de traccion en la comunidad, mientras que las alternativas tienen evaluaciones publicas y contextos mayores.

## Limitaciones y advertencias

- El nombre "35b-1m" no se corresponde con el tamano real del modelo: se trata de un ajuste sobre Llama 3 8B, no de un modelo de 35 mil millones de parametros.
- No hay datos de entrenamiento, evaluacion ni benchmarks; se desconoce la calidad y el proposito real del ajuste.
- Riesgo alto de alucinacion y de degradacion de capacidades respecto al modelo base, al no haber validacion publicada.
- Sesgos heredados de Llama 3 8B Instruct, sin mitigaciones documentadas.
- Soporte limitado al ingles; no se garantiza calidad multilingue.
- La licencia Apache 2.0 se aplica al repositorio, pero el uso comercial debe verificar tambien los terminos de la licencia de Llama 3 (Llama 3 Community License) del modelo base.
- El modelo base esta cuantizado a 4 bits, lo que puede introducir perdida de calidad adicional frente al Llama 3 8B original.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni de validacion por terceros.
- No apto para produccion sin una evaluacion independiente y una fusion controlada de los adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vireshwali/aark-gestalt-35b-1m-lora
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Llama 3 (Meta): https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- TRL (repositorio): https://github.com/huggingface/trl
