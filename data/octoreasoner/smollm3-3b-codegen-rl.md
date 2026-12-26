# OctoReasoner/SmolLM3-3B-CodeGen-RL

## Resumen

OctoReasoner/SmolLM3-3B-CodeGen-RL es un ajuste fino por aprendizaje por refuerzo (RL) de SmolLM3-3B (HuggingFaceTB) orientado a generacion y razonamiento de codigo. Lo publica el usuario OctoReasoner sobre un modelo base de 3.075.098.624 parametros, con 128.000 tokens de contexto nativos, arquitectura transformer densa y licencia Apache 2.0.

El modelo emplea metodos de RL especificos para generacion de codigo: la card etiqueta explicitamente CISPO y Verl, junto con un dataset de mezcla propio (`OctoReasoner/FinalMix3`) y un pipeline de tipo conversacional. La relevancia practica esta en que propone una variante de 3B parametros en safetensors que puede ejecutarse en hardware de consumo, con optimizacion específica para tareas de codigo y razonamiento de codigo.

La informacion publica disponible es muy limitada: el repo tiene 0 descargas y 0 likes en el momento de la consulta, no se listan idiomas soportados y el acceso esta restringido (gated), por lo que hay que aceptar condiciones en Hugging Face para descargar los pesos. Los apartados siguientes distinguen explicitamente entre datos verificables y datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de SmolLM3-3B; no verificado en la card del ajuste) |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF/quantizados; el repo ofrece safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer denso de 3.075.098.624 parametros con atencion por grupo (GQA) y 128.000 tokens de contexto. Sobre esa base se aplica un ajuste fino por aprendizaje por refuerzo (RL) especializado en codigo. Las etiquetas de la card indican el uso de CISPO (variante de optimizacion por politica con importancia muestreo acotado) dentro del entorno de entrenamiento Verl, una libreria de RLHF/RL para modelos de lenguaje.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (`OctoReasoner/FinalMix3` aparece como referencia pero sin estadisticas), ni si hubo fases previas de SFT o DPO. Tambien se desconoce si el ajuste mantiene los modos de razonamiento extendido y las etiquetas think heredadas de SmolLM3. No hay datos de tasa de aprendizaje, numero de pasos, tamano de batch o recompensas utilizadas.

## Capacidades

- Generacion de texto y generacion de codigo (tags `text-generation`, `code`, `code-generation`).
- Razonamiento de codigo (tag `code-reasoning`) entrenado mediante RL.
- Formato conversacional (tag `conversational`), con soporte de plantilla de chat de SmolLM3.
- Compatible con la API de inferencia de Hugging Face (`endpoints_compatible`).
- Capacidad de razonamiento en codigo con posible modo de etiquetas think heredado de SmolLM3 (no verificado en la card del ajuste).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas esta vacio en el Hub).
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- **Generacion de codigo en pipelines de CI**: el modelo puede proponer parches o funciones a partir de una descripcion y un contexto de repositorio, aprovechando el ajuste por RL para codigo y el formato conversacional de SmolLM3.
- **Asistente de razonamiento de codigo en entornos locales**: por su tamano de 3B y su formato safetensors, puede servirse en una estacion de trabajo con una unica GPU de consumo para explicar fragmentos, detectar errores logicos y proponer refactorizaciones.
- **Autocompletado y generacion en IDE**: el contexto de 128.000 tokens permite pasar cabeceras de archivo y varios archivos de referencia para tareas de completado a nivel de funcion.
- **Generacion de tests unitarios**: dado un modulo, el modelo puede generar casos de prueba; la condicion de entrenamiento con RL para codigo y razonamiento ayuda a proponer aserciones validas.
- **Revision de codigo asistida**: clasificar y justificar problemas de seguridad, estilo o rendimiento en diffs, con respuestas conversacionales multi-turno.
- **Generacion de consultas SQL y scripts de automatizacion**: transformar requisitos en lenguaje natural en consultas y scripts, con contexto largo para incluir esquemas y catalogos de tablas.
- **Fine-tuning continuado sobre dominios de codigo propietarios**: al estar bajo Apache 2.0 y en safetensors, sirve como base para un segundo ajuste sobre datos internos de la organizacion.
- **Entorno de investigacion en RL para codigo**: el uso de Verl y CISPO documenta un flujo reproducible para experimentos de RL con modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 6-7 GB solo para pesos, mas la cache KV; para 128.000 tokens de contexto la memoria de cache KV puede superar ampliamente la de los propios pesos.
- VRAM estimada en cuantizacion 8 bits (no publicada oficialmente): aproximadamente 3,5 GB de pesos; la cuantizacion a 4 bits (no publicada) rondaria 2 GB.
- GPU recomendadas para BF16 con contexto largo: A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX A6000 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB) en BF16 con contextos moderados; en cuantizacion 4/8 bits cabe en GPUs de 8-12 GB para contextos cortos.
- Opciones de despliegue: `transformers` es la libreria declarada; no se publican pesos GGUF, por lo que llama.cpp, Ollama y LM Studio no tienen artefactos oficiales del autor. vLLM y TGI pueden servir el modelo en safetensors si se respeta la plantilla de chat.
- Latencia y throughput: no disponible (no se publican mediciones).
- El acceso esta restringido: hay que aceptar las condiciones del repositorio en Hugging Face antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OctoReasoner/SmolLM3-3B-CodeGen-RL | 3.075.098.624 | 128.000 tokens (heredado) | RL para codigo (CISPO/Verl) | Apache 2.0 | Gated, 0 descargas |
| HuggingFaceTB/SmolLM3-3B | ~3.075 M | 128.000 tokens | LM generalista | Apache 2.0 | Abierto |
| Qwen2.5-Coder-3B | ~3.100 M | 32.768 tokens | Codigo | Apache 2.0 | Abierto |
| Qwen2.5-Coder-1.5B | ~1.500 M | 32.768 tokens | Codigo | Apache 2.0 | Abierto |

La comparativa de rendimiento no puede realizarse porque no hay benchmarks publicados para este ajuste; el contexto y licencia de las alternativas se basan en sus fichas publicas y no en mediciones de este repositorio.

## Limitaciones y advertencias

- No se publican idiomas soportados; la cobertura multilingue queda sin garantizar y el ajuste se centra en codigo.
- Riesgo de alucinacion en APIs, dependencias y firmas de funciones, agravado por el entrenamiento por RL sobre un dataset no documentado (`FinalMix3`).
- No se conoce la composicion del dataset de RL, por lo que no se puede evaluar el sesgo ni la contaminacion con benchmarks.
- El repo tiene 0 descargas y 0 likes y fue creado el 2026-12-25: es un modelo sin validacion comunitaria publica.
- El acceso es gated: el uso en produccion requiere aceptar condiciones en Hugging Face y puede anadirse a un flujo de aprobacion.
- No se publican pesos cuantizados ni GGUF, lo que limita el despliegue en entornos sin GPU preparados para bfloat16/float16.
- Licencia Apache 2.0: permite uso comercial, pero no exime de cumplir las condiciones del modelo base SmolLM3-3B ni de las condiciones del repositorio gated.
- La longitud de contexto de 128.000 tokens es la del modelo base y no esta verificada en la card del ajuste; el ajuste por RL puede degradar el comportamiento en contextos muy largos.
- No se documentan tasas de rechazo, filtros de seguridad ni evaluaciones de robustez frente a prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/SmolLM3-3B-CodeGen-RL
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset referenciado: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Libreria de RL Verl: https://github.com/volcengine/verl
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
