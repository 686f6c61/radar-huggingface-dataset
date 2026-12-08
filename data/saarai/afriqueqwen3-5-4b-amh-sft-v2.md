# SaarAI/AfriqueQwen3.5-4B-amh-sft-v2

## Resumen

AfriqueQwen3.5-4B-amh-sft-v2 es un ajuste fino supervisado (SFT) del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por SaarAI. El objetivo es especializar un modelo multilingue de base en amharico (am), uno de los idiomas africanos con menor representacion en los grandes modelos de proposito general. El modelo conserva el soporte de ingles (en) heredado de su base.

Con 4.539.265.536 parametros (aproximadamente 4,5 mil millones), se situa en la gama media de modelos densos, lo que permite despliegues en hardware relativamente modesto. La arquitectura declarada es qwen3_5, derivada de la familia Qwen3.5, y el pipeline es text-generation, aunque la etiqueta image-text-to-text sugiere que la base conserva capacidad multimodal de entrada.

El modelo es relevante por su enfoque en un idioma de bajos recursos y por publicarse bajo licencia CC-BY-4.0, lo que facilita su reutilizacion. Su acceso esta restringido en Hugging Face y requiere aceptar condiciones. El entrenamiento se realizo con llama-factory mediante full-finetune, lo que implica actualizacion de todos los pesos y no una adaptacion ligera tipo LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer denso, familia Qwen3.5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | am (amharico), en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, un modelo instructivo multilingue de la familia Qwen3.5 con cobertura declarada de 50 idiomas. Sobre esa base, SaarAI aplico un ajuste fino supervisado completo (full-finetune) mediante llama-factory, segun las etiquetas del repositorio. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset de amharico ni si hubo fases de RLHF o DPO posteriores al SFT.

La arquitectura es un transformer denso de aproximadamente 4,5 mil millones de parametros. La etiqueta image-text-to-text indica que el modelo base admite entrada de imagen y texto, capacidad que el ajuste SFT podria conservar o no; no hay informacion que lo confirme. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en amharico e ingles.
- Razonamiento y respuesta a instrucciones heredados del modelo base instructivo.
- Generacion de codigo y matematicas (capacidad de la base Qwen3.5, no verificada en este ajuste).
- Posible soporte de entrada multimodal (image-text-to-text), segun la etiqueta del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a am y en segun los metadatos.
- Modo thinking: no disponible.

## Casos de uso

- Atencion al cliente en amharico: el modelo puede gestionar conversaciones multi-turno en amharico para empresas que operan en Etiopia, aprovechando el ajuste SFT especifico sobre la base multilingue.
- Traduccion amharico-ingles: util como componente en pipelines de traduccion asistida, dado que el modelo cubre ambos idiomas de forma nativa.
- Generacion de contenido local: redaccion de textos, resumenes y respuestas en amharico para medios, ONG o administraciones publicas.
- Asistentes educativos: tutoria y explicacion de conceptos en amharico para estudiantes, con capacidad de alternar a ingles en terminos tecnicos.
- Procesamiento de documentos bilingues: extraccion y resumen de informacion en entornos donde conviven amharico e ingles.
- Prototipado de aplicaciones de bajo coste: al ser un modelo de 4,5 B, puede desplegarse en una sola GPU consumer para pruebas y demos.
- Investigacion en NLP de bajos recursos: como punto de partida para experimentos de ajuste fino adicional en amharico u otras lenguas etiopes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 3-4 GB.
- GPU recomendadas para produccion: A100 (40/80 GB), H100, L40S; para desarrollo, RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y tarjetas con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| SaarAI/AfriqueQwen3.5-4B-amh-sft-v2 | 4,54 B | no disponible | am, en | CC-BY-4.0 | Restringido (gated) |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | ~4 B | no disponible | 50 idiomas | no disponible | no disponible |
| Qwen3.5-4B (base de la familia) | ~4 B | no disponible | multilingue | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Cobertura limitada a amharico e ingles; no se garantiza calidad en otros idiomas pese a la base de 50 lenguas.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano, especialmente en dominios especializados.
- Sesgos potenciales derivados de los datos de entrenamiento de la base y del corpus SFT, no documentados.
- No hay informacion sobre el dataset de ajuste, por lo que no puede auditarse la calidad ni la representatividad del entrenamiento en amharico.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero debe verificarse la licencia del modelo base, no indicada.
- No se documentan limitaciones de contexto ni de tool calling; la ausencia de datos impide garantizar su comportamiento en produccion.
- El modelo tiene muy pocas descargas (43) y ningun like, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-amh-sft-v2
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- llama-factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
