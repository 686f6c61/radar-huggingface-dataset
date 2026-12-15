# slm4all/SLM4ALL-v1

## Resumen
SLM4ALL-v1 es un modelo de lenguaje compacto de aproximadamente 135 millones de parametros, publicado por el usuario slm4all en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo HuggingFaceTB/SmolLM2-135M-Instruct, orientado a inferencia local rapida, despliegue en dispositivos edge y tareas ligeras de chat e instrucciones.

El modelo emplea la arquitectura LlamaForCausalLM con 30 capas, atencion con GQA (9 cabezas de consulta y 3 de clave/valor) y una ventana de contexto de 8192 tokens. Su tamano de pesos ronda los 257 MB en safetensors con precision bfloat16, lo que lo hace viable en hardware muy modesto.

Su relevancia actual radica en la popularidad de los pequenos modelos de lenguaje (SLM) para entornos con recursos limitados, donde modelos como SmolLM2 demuestran que es posible obtener capacidades conversacionales basicas con una fraccion minima de los parametros de los grandes LLM. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 134.515.008 (~135M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (rope_theta = 100000) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento
SLM4ALL-v1 hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only tipo Llama con 30 capas, hidden size de 576, intermediate size de 1536, 9 cabezas de atencion con 3 cabezas KV (Grouped Query Attention) y vocabulario de 49152 tokens. El contexto de 8192 tokens se gestiona mediante RoPE con theta de 100000.

El modelo es un fine-tune sobre los pesos de SmolLM2-135M-Instruct (relacion `base_model_relation: finetune`). No se han publicado en la informacion disponible detalles sobre el dataset de ajuste, el numero de tokens adicionales utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO durante el ajuste. Toda la atribucion de arquitectura, tokenizer y preentrenamiento corresponde al equipo de HuggingFaceTB.

## Capacidades
- Generacion de texto en ingles con formato conversacional (chat template).
- Seguimiento de instrucciones basicas gracias a su origen en SmolLM2-135M-Instruct.
- Razonamiento muy limitado, adecuado solo para tareas sencillas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Clasificacion y etiquetado de texto en local: con 135M de parametros y 8192 tokens de contexto, puede procesar documentos cortos y asignar categorias en pipelines de bajo coste ejecutados en CPU o GPU integrada.
- Prototipado rapido de asistentes conversacionales: su formato de chat template permite montar demos de chatbot en portatiles o entornos sin GPU dedicada para validar flujos de producto antes de escalar a modelos mayores.
- Generacion de respuestas en aplicaciones edge: al ocupar ~257 MB en bfloat16, cabe en dispositivos con memoria muy limitada (Raspberry Pi, moviles, navegadores) para tareas de autocompletado o sugerencias.
- Filtrado y moderacion basica de contenido: puede clasificar mensajes cortos en tiempo real en entornos con restricciones de latencia y memoria.
- Generacion de texto auxiliar en herramientas de escritura: sugerencias de continuacion, reformulacion o resumen de fragmentos cortos en ingles.
- Educacion e investigacion sobre SLM: sirve como modelo de referencia para estudiar tecnicas de fine-tuning, cuantizacion y despliegue de modelos pequenos con licencia permisiva.
- Extraccion de informacion estructurada simple: con prompts adecuados puede rellenar plantillas o responder preguntas factuales sobre textos breves.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,5-1 GB en bfloat16/float16 (pesos de ~257 MB mas overhead de activaciones y KV cache); menos de 0,5 GB con cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso GPU integrada; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de memoria, y en CPU con rendimiento aceptable.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama y vLLM no estan declarados explicitamente en la informacion disponible, aunque al ser arquitectura Llama podrian ser compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| SLM4ALL-v1 | ~135M | 8192 | Apache 2.0 | en | Hugging Face (transformers, safetensors) |
| HuggingFaceTB/SmolLM2-135M-Instruct | ~135M | 8192 | Apache 2.0 | en | Hugging Face (modelo base) |
| Qwen2.5-0.5B-Instruct | ~500M | 32768 | Apache 2.0 | multilingue | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.2B | 131072 | Llama 3.2 Community License | multilingue | Hugging Face |

SLM4ALL-v1 comparte arquitectura y tamano con SmolLM2-135M-Instruct, del que deriva por fine-tuning. Frente a Qwen2.5-0.5B-Instruct y Llama-3.2-1B-Instruct, ofrece un tamano mucho menor (mas adecuado para edge) a costa de menor capacidad de razonamiento y soporte exclusivo de ingles. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de SmolLM2, hereda los sesgos del preentrenamiento en datos web en ingles.
- Riesgo de alucinacion: alto en relacion con modelos mayores; con 135M de parametros la fiabilidad factual es limitada y no debe usarse para tareas que requieran precision critica sin verificacion.
- Limitaciones de contexto o idioma: solo ingles declarado; el contexto de 8192 tokens es reducido frente a modelos actuales de mayor tamano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; mantener el aviso de licencia y la atribucion a HuggingFaceTB por el modelo base.
- Caveats para produccion: no se han publicado detalles del dataset de fine-tuning ni evaluaciones; conviene validar el comportamiento en la tarea concreta antes de desplegarlo. El modelo es adecuado para tareas ligeras, no para razonamiento complejo, generacion de codigo avanzada ni aplicaciones multilingues.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/slm4all/SLM4ALL-v1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Perfil del autor: https://huggingface.co/slm4all
