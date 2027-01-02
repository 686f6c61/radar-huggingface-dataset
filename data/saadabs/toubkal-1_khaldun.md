# SaadAbs/Toubkal-1_Khaldun

## Resumen
Toubkal-1_Khaldun es una distribucion en formato GGUF de un modelo de lenguaje conversacional etiquetado como Qwen2, publicada por el usuario SaadAbs en Hugging Face. El repositorio contiene una unica cuantizacion (Q4_K_M) generada con Unsloth y preparada para su uso con llama.cpp, lo que permite ejecutar el modelo en entornos locales y en equipos con recursos limitados.

El peso completo del modelo es de 7.615.616.512 parametros, lo que lo situa en la categoria de modelos de aproximadamente 7.600 millones de parametros. El tamano total del repositorio es de 4,7 GB, coherente con una cuantizacion de 4 bits. El autor no proporciona informacion sobre el modelo base exacto, los datos de entrenamiento, la licencia ni los idiomas soportados.

Su relevancia practica reside en que ofrece un artefacto GGUF listo para desplegar con llama.cpp y compatible con librerias que consumen GGUF, lo que facilita la inferencia local sin necesidad de GPU dedicada. Sin embargo, la ausencia de documentacion tecnica, evaluacion y licencia explicita limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun tag del repositorio) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no indicado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo pertenece a la familia Qwen2, por lo que su arquitectura seria un transformer decoder-only con atencion causal. El repositorio solo documenta el proceso de conversion a GGUF mediante Unsloth; no se detalla el modelo base concreto, el numero de capas, la dimension de atencion, el mecanismo de atencion (GQA u otro) ni la ventana de contexto nativa.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF, DPO o SFT. Tampoco hay evidencia de innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.).

## Capacidades
- Generacion de texto conversacional: el repositorio esta etiquetado como "conversational", por lo que el modelo puede mantener conversaciones multi-turno.
- Formato de chat: la card muestra el uso con `llama-cli -hf ... --jinja`, lo que indica soporte de plantillas Jinja para el formato de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere uso potencial mediante API tipo OpenAI si se sirve con herramientas compatibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso
- Ejecucion local en estaciones de trabajo sin GPU: al estar en GGUF Q4_K_M, puede cargarse con llama.cpp en CPU y RAM suficiente (aprox. 4-5 GB), lo que permite prototipos conversacionales sin infraestructura cloud.
- Prototipado de chatbots con llama.cpp: el comando `llama-cli -hf SaadAbs/Toubkal-1_Khaldun --jinja` permite lanzar un chat interactivo inmediatamente para pruebas de UX y ajuste de plantillas de prompt.
- Integracion en pipelines de CI/CD para pruebas de inferencia: util como modelo ligero de sustitucion en tests que validan el formato de salida y el bucle de generacion.
- Investigacion exploratoria sobre cuantizacion Q4_K_M: util para comparar el impacto de la cuantizacion en un modelo de 7,6B parametros frente a versiones en precision completa.
- Educacion y demostraciones de LLM locales: por su tamano y formato, sirve para explicar conceptos de inferencia, cuantizacion y despliegue con llama.cpp en cursos y talleres.
- Servidores con recursos limitados (edge computing): con APIs compatibles tipo OpenAI, puede desplegarse en nodos con 8 GB de RAM para servicio conversacional de baja concurrencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: alrededor de 4,5-5,5 GB para el fichero Q4_K_M de 4,7 GB, con overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070, RTX 4090) puede cargarlo completamente en GPU. En GPUs profesionales (A10, L4, A100, H100) cabe holgadamente, aunque no se aprovechara su capacidad si no se incrementa el batch.
- Cabe en GPU consumer: si, desde modelos con 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (si se empaqueta el GGUF en un Modelfile), y servidores compatibles con la API OpenAI que acepten GGUF. vLLM y TGI no soportan GGUF de forma nativa como artefacto unico, aunque pueden usarse si se obtiene el modelo base en safetensors.
- Latencia y throughput estimados: no disponible; dependeran del hardware, la longitud de contexto y el numero de hilos. En CPU consumer, cabria esperar una generacion lenta (del orden de pocos tokens por segundo), pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato publicado | Notas |
|---|---|---|---|---|---|
| Toubkal-1_Khaldun | 7,62B (peso total) | no disponible | no disponible | GGUF Q4_K_M | Publicado por SaadAbs con Unsloth; sin benchmarks |
| Qwen2-7B (referencia) | ~7,6B | segun variante, hasta 32K/128K | Apache 2.0 (en variantes oficiales) | safetensors, GGUF en terceros | Modelo base probable; con documentacion completa |
| Llama 3.1 8B Instruct | 8,03B | hasta 128K | Llama 3.1 Community License | safetensors, GGUF | Arquitectura y entrenamiento documentados |
| Mistral 7B Instruct v0.3 | 7,24B | hasta 32K | Apache 2.0 | safetensors, GGUF | Buena referencia de modelos 7B abiertos |

La comparativa refleja las categorias habituales de modelos de ~7-8B; Toubkal-1_Khaldun no aporta datos de evaluacion que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias
- Ausencia total de model card tecnica: no se documenta el modelo base exacto, el dataset de entrenamiento, la ventana de contexto ni el proceso de alineacion, lo que impide auditar su comportamiento.
- Licencia no disponible: no se puede garantizar el uso comercial ni redistribucion. Es imprescindible contactar con el autor antes de utilizarlo en produccion.
- Idiomas no disponibles: no hay informacion sobre el soporte multilingue y no se puede asumir calidad en castellano u otros idiomas.
- Riesgo de alucinacion: al no haber evaluaciones publicadas, no existe evidencia de la fiabilidad factual, el seguimiento de instrucciones ni la resistencia a prompts adversarios.
- Unica cuantizacion publicada (Q4_K_M): no hay versiones en precision completa (BF16/FP16) ni otras cuantizaciones, lo que limita la comparacion de calidad y el ajuste fino.
- Sin garantia de mantenimiento: el repositorio no presenta actualizaciones ni respaldo institucional; el autor es un usuario individual.
- Compatibilidad de formato: la cuantizacion Q4_K_M puede introducir degradaciones en tareas sensibles a precision numerica (matematicas, codigo) respecto al modelo original, aunque no se han documentado mediciones.

## Enlaces
- Hugging Face: https://huggingface.co/SaadAbs/Toubkal-1_Khaldun
- Unsloth (herramienta de conversion a GGUF): https://github.com/unslothai/unsloth
- llama.cpp (proyecto de inferencia GGUF): https://github.com/ggml-org/llama.cpp (proyecto de referencia; el README no incluye URL explicita)
