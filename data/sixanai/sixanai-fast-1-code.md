# SixanAI/SixanAI-Fast-1-CODE

## Resumen

SixanAI-Fast-1-CODE es un ajuste fino (fine-tuning) del modelo base google/gemma-4-E2B-it, desarrollado por SixanAI y orientado a generacion de codigo y tareas de ingenieria de software con baja latencia. El modelo se ha entrenado mediante DoRA (variante de LoRA) en precision nativa BFloat16 usando las librerias TRL y PEFT de Hugging Face, y se distribuye en formato Transformers (safetensors), GGUF cuantizado y un Modelfile para Ollama.

El modelo esta disenado para generacion de codigo, depuracion, consultas SQL, diseno de algoritmos y explicaciones tecnicas multilingues, cubriendo lenguajes como Python, Rust, C++, JavaScript/TypeScript, Go, Java, SQL y Shell. Su relevancia actual es limitada porque el propio autor lo ha marcado como deprecado: ha sido reemplazado por SixanAI-Fast-1.1-CODE, que mejora IFEval (+11.09% en prompt strict) y GSM8K (+7.50% en modo flexible) mediante linear merging con alpha = 0.675 y corrige la compatibilidad del tokenizer con vLLM.

El repositorio se mantiene publico por razones de archivo y compatibilidad hacia atras, con 1.763 descargas y 1 like en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E2B (base: google/gemma-4-E2B-it) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el archivo safetensors completo pesa 10.2 GB en BFloat16) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFloat16 (pesos completos), Q4_K_M (GGUF propio), y Q2_K a Q8_0 / F16 via cuantizaciones de la comunidad |
| Idiomas soportados | Multilingue (sin listado explicito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp / Ollama), Modelfile para Ollama |

## Arquitectura y entrenamiento

SixanAI-Fast-1-CODE se construye sobre el backbone Gemma 4 E2B (google/gemma-4-E2B-it), un modelo de la familia Gemma 4 de Google. El ajuste fino se realizo en BFloat16 nativo con DoRA (Weight-Decomposed Low-Rank Adaptation, una variante de LoRA) usando TRL y PEFT de Hugging Face. Los pesos resultantes se fusionaron en un unico archivo safetensors de 10.2 GB.

Los datos de entrenamiento consisten en instrucciones curadas, datos de depuracion y repositorios de codigo abierto que cubren Python, Rust, C++, JavaScript/TypeScript, Go, Java, SQL y Shell, acompanados de datos de instrucciones multilingues de alta calidad para explicaciones tecnicas. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo hereda las etiquetas think del modelo base Gemma 4 E2B-it, aunque la model card no detalla su uso.

## Capacidades

- Generacion de codigo en multiples lenguajes: Python, Rust, C++, JavaScript/TypeScript, Go, Java, SQL y Shell.
- Depuracion de codigo y analisis de errores.
- Generacion y optimizacion de consultas SQL.
- Diseno de algoritmos y explicaciones tecnicas (por ejemplo, analisis de complejidad).
- Explicaciones tecnicas gramaticalmente correctas y multilingues.
- Conversacion multi-turno con plantilla de chat (apply_chat_template).
- Modo de pensamiento (etiquetas think heredadas de Gemma 4 E2B-it, sin documentar en la model card).
- Formato compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Procesamiento image-text-to-text declarado en las etiquetas del repo (capacidad multimodal heredada del base, no descrita en la model card).

## Casos de uso

- Asistente de autocompletado y generacion de codigo en IDE: el modelo puede integrarse como backend local con GGUF Q4_K_M (3.42 GB) o via Transformers para sugerencias de codigo en Python, Rust, Go y otros lenguajes con baja latencia.
- Explicacion y analisis de codigo en entornos educativos: su entrenamiento en instrucciones multilingues y tecnicas permite generar explicaciones claras de complejidad algoritmica o diseno de funciones, util en plataformas de aprendizaje.
- Generacion de consultas SQL: el modelo cubre SQL y puede generar o depurar consultas a partir de descripciones en lenguaje natural, integrado en herramientas de BI o migraciones de bases de datos.
- Revision de codigo en pipelines de CI/CD: con capacidad de depuracion y generacion de explicaciones tecnicas, puede automatizar comentarios de revision basicos en pull requests.
- Despliegue local en estaciones de desarrollo: el GGUF Q4_K_M de 3.42 GB con Modelfile para Ollama permite ejecutar el modelo en portatiles o equipos sin GPU dedicada para tareas de codigo offline.
- Prototipado de asistentes tecnicos en API: gracias a la compatibilidad con endpoints de Hugging Face y text-generation-inference, puede servir como modelo de bajo coste en APIs internas de soporte a desarrolladores.
- Migracion de codigo entre lenguajes: su cobertura de Python, Rust, C++, Go, Java y JavaScript/TypeScript lo hace util para traducciones asistidas de fragmentos entre lenguajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona comparativas relativas del modelo sucesor (SixanAI-Fast-1.1-CODE): +11.09% en IFEval (prompt strict) y +7.50% en GSM8K (modo flexible) frente a este modelo, sin valores absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia en BFloat16: aproximadamente 10.2 GB de pesos, por lo que se necesitan al menos ~12-14 GB de VRAM para cargar los pesos completos con el tokenizer y buffers de activacion (estimacion basada en el tamano del safetensors).
- VRAM estimada para GGUF Q4_K_M (3.42 GB): alrededor de 4-6 GB de VRAM o RAM, apto para GPUs de gama media y ejecucion en CPU con llama.cpp u Ollama.
- Cuantizaciones de la comunidad (Q2_K a Q8_0 / F16): la Q2_K y Q3 permitiran ejecucion en GPUs consumer de 4-6 GB; Q8_0 requiere ~8-10 GB.
- GPUs recomendadas: para BFloat16, A100, H100, o GPUs consumer de gama alta (RTX 4090, RTX 3090) con al menos 12 GB de VRAM; para Q4_K_M, cualquier GPU consumer desde RTX 3060 de 6 GB, o incluso ejecucion en CPU.
- Opciones de despliegue: Transformers (auto), llama.cpp via GGUF, Ollama con el Modelfile incluido, y compatibilidad con text-generation-inference (etiqueta del repo). La model card senala que la compatibilidad del tokenizer con vLLM se corrigio en la version 1.1, por lo que vLLM puede presentar problemas en esta version.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| SixanAI-Fast-1-CODE | No disponible (10.2 GB BF16) | No disponible | Apache 2.0 | Deprecado, reemplazado por 1.1-CODE | Base Gemma 4 E2B-it; GGUF Q4_K_M 3.42 GB |
| SixanAI-Fast-1.1-CODE | No disponible | No disponible | Apache 2.0 | Activo | Mejora IFEval +11.09% y GSM8K +7.50%; corrige tokenizer vLLM |
| SixanAI-Fast-1 (general) | No disponible | No disponible | Apache 2.0 | Disponible | Version de conversacion y razonamiento general del mismo autor |
| google/gemma-4-E2B-it | No disponible en la informacion | No disponible | Apache 2.0 | Base | Modelo base sin ajuste fino de codigo |

No se dispone de datos de rendimiento cuantitativos para una comparativa numerica frente a otros modelos de codigo de tamano similar.

## Limitaciones y advertencias

- Modelo deprecado y archivado por el autor: reemplazado por SixanAI/SixanAI-Fast-1.1-CODE. Su uso en produccion nueva no esta recomendado.
- Las etiquetas del repo incluyen "deprecated", confirmando el estado obsoleto.
- No se publican datos de benchmarks absolutos ni de contexto maximo, lo que dificulta evaluar su calidad real.
- No hay informacion sobre sesgos especificos; al heredar de Gemma 4 E2B-it, puede compartir los sesgos del modelo base.
- Riesgo de alucinacion en generacion de codigo y explicaciones tecnicas: no se documentan tasas de error ni evaluaciones HumanEval.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a TERMS.md (Responsible Use Guidelines) y NOTICE para condiciones y atribucion del modelo base de Google LLC.
- Compatibilidad con vLLM no garantizada en esta version (corregida en 1.1).
- El tamano del repo (13.7 GB) incluye pesos BF16 y GGUF; los recuentos de parametros del repo no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- Modelo sucesor: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Version general: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Cuantizaciones comunitarias GGUF: https://huggingface.co/mradermacher/SixanAI-Fast-1-CODE-GGUF
- Modelo base: google/gemma-4-E2B-it (referenciado en la model card; enlace directo a Hugging Face no incluido en la informacion disponible)
