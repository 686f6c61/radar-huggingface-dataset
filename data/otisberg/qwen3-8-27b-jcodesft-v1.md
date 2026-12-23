# otisberg/qwen3.8-27B-jcodeSFT-v1

## Resumen

`otisberg/qwen3.8-27B-jcodeSFT-v1` es un ajuste fino (SFT) del modelo Qwen3.8-27B de 27.781.427.952 parametros, especializado en el lenguaje de programacion J (JSoftware). Lo desarrolla el usuario otisberg y se distribuye en precision BF16 (16 bits) con licencia Apache 2.0. El modelo parte de un checkpoint intermedio de preentrenamiento continuado (`otisberg/qwen3.8-27B-jcodeCPT-v2`) y se ha entrenado con 1.747 pares de pregunta-respuesta sobre J, verificados contra J 9.8.

Su relevancia radica en que el lenguaje J es un nicho muy pequeno dentro de los datos de entrenamiento de los LLM generalistas: es un lenguaje array-based, tacit, con una notacion muy compacta y semantica de rango/forma poco intuitiva. Este modelo cubre esa carencia combinando documentacion de la wiki de JSoftware, repositorios fuente de J y soluciones de Rosetta Code y Exercism. Ademas, la model card recomienda conectar un interprete `jconsole` en vivo mediante tool calling o MCP para verificar resultados de rango y forma.

La arquitectura es hibrida: incluye 48 capas GatedDeltaNet, 16 capas de atencion completa y 64 capas FFN, segun la configuracion de entrenamiento descrita. El contexto de entrenamiento fue de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 48 capas GatedDeltaNet, 16 capas de atencion completa, 64 capas FFN (familia Qwen3.8) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en entrenamiento (max_seq_length); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF UD-Q4_K_XL, Q8_0 y Q4_K_M en el repo GGUF del autor |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de la familia Qwen3.8 con mezcla de capas GatedDeltaNet (atencion lineal con estado recurrente) y capas de atencion completa, mas 64 capas FFN. El entrenamiento se hizo en dos etapas. La etapa 1 fue preentrenamiento continuado (CPT) sobre `otisberg/j_cpt_noarchive`, con 11.570 filas que cubren la documentacion de la wiki de JSoftware y repositorios fuente de J; se ejecutaron 706 pasos durante 2 epocas, con perdida de entrenamiento de 1,1184 y perdida de validacion de 1,2914. El resultado fue el checkpoint BF16 fusionado `otisberg/qwen3.8-27B-jcodeCPT-v2`.

La etapa 2 fue SFT con LoRA en BF16 (`load_in_4bit=False`, r=16, alpha=16, max_seq_length=4096, batch size 2, grad accum 4, LR coseno 2e-4, 3 % de warmup, 5 % de split de validacion) mediante Unsloth y TRL sobre una A100 de 80 GB. Se adaptaron las 48 capas GatedDeltaNet, las 16 capas de atencion completa y las 64 capas FFN. El dataset `otisberg/j_sft_merged` contiene 1.747 pares unicos de Q&A sobre J: 993 de JPhrases, 623 de JforC y 131 de soluciones de Rosetta Code y Exercism, verificados contra J 9.8 (`jconsole`). El checkpoint final se fusiono desde `checkpoint-400`, que obtuvo la menor perdida de validacion (0,8430; perdida de entrenamiento 0,6097) antes de que la validacion empeorara en el paso 450 (0,8815).

## Capacidades

- Generacion de texto y conversacion en ingles.
- Generacion, explicacion y depuracion de codigo en el lenguaje J, incluidas expresiones tacit.
- Razonamiento sobre semantica de rango y forma de J, apoyado en datos verificados con `jconsole`.
- Soporte de tool calling / function calling: la model card recomienda conectar un interprete `jconsole` en vivo mediante herramienta o servidor MCP para ejecutar y verificar resultados.
- Capacidad multimodal declarada en el pipeline del Hub (`image-text-to-text`), aunque la model card no describe tareas de vision ni el entrenamiento cubre vision.
- Compatible con text-generation-inference y transformers.
- No se documentan modo de razonamiento explicito, soporte de audio ni capacidades de agentes multi-paso mas alla del uso de herramientas.

## Casos de uso

- Asistencia en programacion J: el modelo genera expresiones tacit y explicaciones de verbos y adverbios de J, aprovechando el CPT sobre la wiki de JSoftware y el SFT sobre JPhrases y JforC.
- Verificacion de codigo J en produccion: conectando un `jconsole` via tool calling o MCP, el modelo puede ejecutar la expresion generada y comprobar rango y forma antes de devolverla, reduciendo errores semanticos tipicos de J.
- Migracion de soluciones de Rosetta Code y Exercism: el modelo conoce 131 soluciones verificadas de esos corpus y puede adaptarlas a nuevos enunciados.
- Tutoria y documentacion tecnica: explicar la notacion compacta de J a desarrolladores que vienen de lenguajes imperativos, con ejemplos extraidos de JforC.
- Generacion de tests para expresiones J: a partir de la semantica de rango/forma, proponer casos de prueba y comprobarlos con el interprete.
- Integracion en pipelines de CI para repositorios J: revision de expresiones tacit y deteccion de errores de forma antes del merge.
- Chat conversacional en ingles sobre tematica J: el modelo esta etiquetado como conversational y entrenado con pares Q&A, por lo que sirve para consultas multi-turno sobre el lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion (CPT: train 1,1184 / val 1,2914; SFT: train 0,6097 / val 0,8430 en checkpoint-400).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB de pesos, por lo que se necesita una GPU de 80 GB (A100 80 GB, H100 80 GB) o repartir entre varias GPU.
- Con cuantizacion GGUF Q4_K_M o UD-Q4_K_XL el peso baja a unos 16-18 GB, lo que permite ejecucion en una RTX 4090 (24 GB) o similar; Q8_0 ronda los 28-30 GB y no cabe en consumer de 24 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; RTX 4090, RTX 3090 o A6000 para cuantizaciones Q4.
- Opciones de despliegue: transformers, vLLM y text-generation-inference para BF16; llama.cpp u Ollama con los GGUF publicados en `otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| otisberg/qwen3.8-27B-jcodeSFT-v1 | 27,8 B | 4096 en entrenamiento | Lenguaje J (SFT) | Apache 2.0 | Hugging Face, BF16 y GGUF |
| otisberg/qwen3.8-27B-jcodeCPT-v2 | 27,8 B | no disponible | Lenguaje J (solo CPT) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base, via unsloth) | 27 B | no disponible | Generalista | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- El SFT se hizo con 1.747 pares, un volumen pequeno: el riesgo de sobreajuste al corpus de J y de alucinacion en expresiones J no verificadas es alto, por lo que se recomienda validar con `jconsole`.
- La ventana de contexto usada en entrenamiento es de 4096 tokens; el contexto nativo del modelo base no se documenta y puede degradarse fuera de ese rango.
- El pipeline del Hub indica `image-text-to-text`, pero la model card no describe entrenamiento ni evaluacion de vision; no debe asumirse capacidad multimodal fiable.
- El modelo se publica como checkpoint fusionado BF16 de 55,6 GB; el despliegue en consumer exige cuantizacion GGUF.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar las condiciones del modelo Qwen3.8 original antes de uso comercial.
- El modelo tiene 116 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni evaluaciones independientes publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/otisberg/qwen3.8-27B-jcodeSFT-v1
- Versiones GGUF: https://huggingface.co/otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF
- Modelo base de etapa 1 (CPT): https://huggingface.co/otisberg/qwen3.8-27B-jcodeCPT-v2
- Dataset SFT: https://huggingface.co/datasets/otisberg/j_sft_merged
- Dataset CPT: https://huggingface.co/datasets/otisberg/j_cpt_noarchive
- Modelo base original: https://huggingface.co/unsloth/Qwen3.8-27B
- Sitio de JSoftware: https://www.jsoftware.com/
