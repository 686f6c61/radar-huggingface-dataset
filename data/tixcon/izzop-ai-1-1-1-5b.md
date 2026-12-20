# tixcon/izzop-ai-1.1-1.5b

## Resumen
izzop-ai-1.1-1.5b es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el equipo tixcon en colaboracion con lowyk. Se trata de un modelo de generacion de texto conversacional de 1.543 millones de parametros orientado a los idiomas ruso e ingles, distribuido bajo licencia Apache 2.0.

El modelo mantiene la arquitectura Qwen 2.5 de 1.5B, lo que lo hace ligero y apto para despliegue en hardware modesto, incluyendo CPU. El repositorio ofrece pesos completos en FP16 (safetensors) y tres cuantizaciones GGUF (Q8_0, Q6_K y Q4_K_M) para su uso directo en Ollama, lo que facilita el despliegue local sin infraestructura especializada.

Es relevante como ejemplo de adaptacion de un modelo base pequeno y abierto para tareas conversacionales en ruso, un idioma con menos recursos que el ingles, manteniendo compatibilidad con el ecosistema transformers, vLLM y Ollama.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 2.5) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16, GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), GGUF |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Qwen 2.5 de 1.5B parametros, un transformer denso de la familia Qwen 2.5. El modelo base declarado es Qwen/Qwen2.5-1.5B-Instruct, por lo que hereda su estructura de atencion y tokenizacion.

No se dispone de informacion detallada sobre el proceso de entrenamiento del ajuste fino: no se especifican el numero de tokens utilizados, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. La model card unicamente indica que se trata de un modelo "дообученная" (ajustado) sobre Qwen 2.5 por los equipos tixcon y lowyk.

## Capacidades
- Generacion de texto conversacional en ruso e ingles.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente para este ajuste).
- Soporte multilingue limitado a ruso e ingles segun los metadatos.
- Compatibilidad con el ecosistema transformers y text-generation-inference (endpoints_compatible).
- Ejecucion via Ollama con cuantizaciones GGUF listas para usar.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Asistente conversacional en ruso para aplicaciones locales: el modelo puede gestionar dialogos multi-turno en ruso y ingles, adecuado para chatbots de bajo coste desplegados en hardware consumer gracias a sus cuantizaciones GGUF.
- Prototipado rapido en Ollama: con una unica linea de comando (`ollama run hf.co/tixcon/izzop-ai-1.1-1.5b:Q4_K_M`) se puede integrar el modelo en flujos de prueba sin infraestructura GPU.
- Generacion de texto en entornos con recursos limitados: la version Q4_K_M (~1.0 GB) permite ejecucion en CPU o GPU de gama baja, util para demos y aplicaciones de escritorio.
- Fine-tuning adicional: los pesos FP16 en safetensors permiten reentrenar o adaptar el modelo a dominios especificos con transformers.
- Educacion e investigacion en NLP en ruso: sirve como base para experimentos de adaptacion linguistica en un idioma con menos recursos que el ingles.
- Despliegue en pipelines de text-generation-inference: la etiqueta endpoints_compatible indica que puede servirse mediante TGI en entornos de inferencia estandar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia FP16: aproximadamente 3-4 GB (pesos de 1.5B en 16 bits mas overhead).
- VRAM estimada con cuantizacion Q8_0 (~1.6 GB): aproximadamente 2-3 GB.
- VRAM estimada con Q6_K (~1.3 GB): aproximadamente 2 GB.
- VRAM estimada con Q4_K_M (~1.0 GB): aproximadamente 1-2 GB, apto para CPU.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (p. ej. RTX 3050, RTX 4060) para FP16; las cuantizaciones GGUF permiten ejecucion en CPU o GPUs integradas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas, y en CPU con las versiones GGUF.
- Opciones de despliegue: transformers, vLLM, Ollama (soporte nativo via `hf.co`), text-generation-inference, llama.cpp (via GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| izzop-ai-1.1-1.5b | ~1.5B | no disponible | Apache 2.0 | HF, GGUF, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | ~1.5B | no disponible en la info | Apache 2.0 | HF, GGUF, Ollama |
| Modelos de 1-2B de la familia Qwen 2.5 | ~1.5B | no disponible | Apache 2.0 | HF |

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, por lo que sus capacidades base son equivalentes a las del modelo original, con posible especializacion en conversacion en ruso. No se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: como todo modelo de 1.5B, presenta riesgo de generar informacion incorrecta, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto: la longitud de contexto no esta especificada en la informacion disponible; conviene verificarla antes de usos con contexto largo.
- Limitaciones de idioma: solo se declaran ruso e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el Hub y fue creado recientemente, por lo que no hay validacion comunitaria ni evaluaciones independientes; se recomienda evaluar antes de desplegar en produccion.
- El ajuste fino no documenta datos de entrenamiento ni metodologia, lo que dificulta auditar su comportamiento.

## Enlaces
- Hugging Face: https://huggingface.co/tixcon/izzop-ai-1.1-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ollama: https://ollama.com
