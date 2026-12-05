# nightmedia/Qwen3.5-9B-SnowWhite-WeMM-Ecom-OneJev1.6-oQ6e-mtp

## Resumen

Qwen3.5-9B-SnowWhite-WeMM-Ecom-OneJev1.6-oQ6e-mtp es un modelo multimodal de tipo image-text-to-text publicado por nightmedia, un laboratorio independiente con sede en Montana (EE. UU.) que opera con hardware muy limitado (un MacBook Pro de 128 GB y tarjetas de memoria). El modelo es el resultado de una fusión (merge) de cinco modelos base: nightmedia/Qwen3.5-9B-Brainwaves, apple/LensVLM-9B, nightmedia/Qwen3.5-9B-SnowWhite, tencent/WeMM-Ecom-9B y OmniJev/OneJev1.6-9B. La nomenclatura del repositorio indica que se trata de una variante cuantizada en 6 bits (oQ6e) con multi-token prediction (mtp) y decodificación especulativa.

El modelo parte de la familia Qwen3.5 (arquitectura transformer densa, 9.653.104.368 parámetros totales según los safetensors) y le incorpora capacidades de visión mediante la fusión con LensVLM y WeMM-Ecom, además de un adaptador de destilación de estilo Claude (etiquetas claude-distillation, claude4.6) y rasgos de escritura creativa y roleplay. La model card menciona ventanas de contexto de 256k y 1M de tokens, aunque no se aportan detalles técnicos que permitan verificarlas.

Su relevancia es doble: por un lado, ejemplifica el fenómeno de los merges comunitarios que combinan modelos especializados para obtener capacidades híbridas (visión + razonamiento + escritura); por otro, documenta con detalle el impacto de distintas cuantizaciones (bf16, q8-hi, mxfp8, q6-hi, oQ6e, oQ4e) sobre perplejidad, memoria pico y throughput, lo que resulta útil para planificar despliegues en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), multimodal image-text-to-text; merge de 5 modelos |
| Parametros totales | 9.653.104.368 (9,65 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256k y 1M tokens segun los tags de la model card; no verificado tecnicamente |
| Tipos de cuantizacion | bf16, q8-hi, mxfp8, qx86-hi, q6-hi, oQ8e-mtp, oQ6e-mtp, oQ4e-mtp |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 8,7 GB |

## Arquitectura y entrenamiento

El modelo es un merge realizado con mergekit (segun los tags) que combina cinco checkpoints: dos variantes de Qwen3.5-9B de nightmedia (Brainwaves y SnowWhite), el modelo de vision apple/LensVLM-9B, el modelo de comercio electronico tencent/WeMM-Ecom-9B y el adaptador OmniJev/OneJev1.6-9B. La fusion busca agregar capacidades de visión (LensVLM, WeMM-Ecom) y de razonamiento/escritura (SnowWhite, OneJev) sobre la base Qwen3.5. Los tags indican que se aplicaron tecnicas de SFT y LoRA, ademas de destilacion de estilo Claude (claude-distillation, claude4.6). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica mas documentada es la incorporacion de multi-token prediction (mtp) y decodificacion especulativa, reflejada en el sufijo del nombre y en las metricas de throughput de la model card. Tambien se menciona compatibilidad con MLX (Apple Silicon) y con endpoints compatibles, lo que encaja con el hardware del laboratorio. No hay informacion sobre atencion lineal, SSM ni otras variantes arquitectonicas; se asume transformer estandar de Qwen3.5.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles, chino, japones y espanol.
- Razonamiento con cadena de pensamiento (chain-of-thought, long-cot) segun los tags reasoning y long-cot.
- Capacidades de vision: pipeline image-text-to-text, con entrada de imagenes y texto (heredadas de LensVLM y WeMM-Ecom).
- Generacion de codigo y tareas de STEM y matematicas (tags coding, math, stem).
- Escritura creativa: ficcion, generacion de tramas y subtramas, continuacion de escenas, roleplay y escritura vivida (tags creative writing, fiction, roleplaying).
- Multi-token prediction y decodificacion especulativa para acelerar la inferencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el tag long-cot sugiere razonamiento extendido, pero no se documenta un modo agente.
- Modo thinking: la model card no describe un modo thinking explicito ni etiquetas think.

## Casos de uso

- Descripcion y analisis de imagenes de producto: gracias a la fusion con WeMM-Ecom, el modelo puede recibir una imagen de un articulo y generar descripciones, atributos y textos de ficha para catalogos de comercio electronico.
- Generacion de ficcion y narrativa: los tags de escritura creativa y roleplay lo orientan a la creacion de relatos, tramas y continuaciones de escena; adecuado para herramientas de escritura asistida donde se requiere estilo vivido y coherencia multi-turno.
- Asistencia conversacional multilingue: con soporte de en, zh, ja y es, puede emplearse en atenal cliente o chat de soporte en esos cuatro idiomas, aunque la calidad relativa por idioma no esta documentada.
- Razonamiento matematico y STEM en entornos de investigacion: el tag long-cot sugiere uso en tareas que requieren cadenas de razonamiento largas; util para prototipos de tutoria o resolucion de problemas paso a paso.
- Generacion de codigo en prototipos: el tag coding indica capacidad de sintesis de codigo; puede integrarse en asistentes de desarrollo o scripts de automatizacion, aunque sin garantias de tool calling verificado.
- Despliegue local en Apple Silicon: la compatibilidad con MLX y las metricas de memoria (14,29 GB en oQ6e-mtp) permiten ejecutarlo en un MacBook Pro de gama alta, util para laboratorios sin GPU dedicada.
- Experimentacion en investigacion sobre cuantizacion: la model card publica tablas comparativas de perplejidad y throughput por cuantizacion, lo que lo convierte en un banco de pruebas para estudiar el impacto de oQ6e, mxfp8 o q4 en modelos de ~9B.

## Benchmarks y rendimiento

La model card incluye una tabla propia denominada "brainwaves" con metricas de exactitud en tareas tipo ARC, ARC-e, BoolQ, HellaSwag, OpenBookQA, PIQA y Winogrande, ademas de perplejidad, memoria pico y tokens por segundo por cuantizacion. No se aportan resultados de MMLU, HumanEval ni GSM8K.

| Cuantizacion | ARC | ARC-e | BoolQ | HellaSwag | OBKQA | PIQA | Wino | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|---|---|---|---|---|---|---|
| bf16 | 0,699 | 0,874 | 0,904 | 0,771 | 0,514 | 0,805 | 0,717 | 4,023 ± 0,025 | 24,69 GB | 821 |
| q8-hi | 0,697 | 0,875 | 0,903 | 0,771 | 0,514 | 0,807 | 0,717 | 4,029 ± 0,026 | 16,86 GB | 728 |
| oQ8e-mtp | 0,697 | 0,875 | 0,903 | 0,771 | 0,516 | 0,805 | 0,721 | 4,022 ± 0,025 | 16,30 GB | 728 |
| mxfp8 | 0,696 | 0,873 | 0,904 | 0,772 | 0,518 | 0,803 | 0,717 | 4,026 ± 0,025 | 16,02 GB | 644 |
| qx86-hi | 0,697 | 0,875 | 0,903 | 0,771 | 0,514 | 0,807 | 0,717 | 4,028 ± 0,026 | 15,72 GB | 686 |
| q6-hi | 0,698 | 0,875 | 0,904 | 0,769 | 0,512 | 0,801 | 0,712 | 4,029 ± 0,026 | 14,62 GB | 699 |
| oQ6e-mtp | 0,698 | 0,875 | 0,904 | 0,770 | 0,512 | 0,805 | 0,723 | 4,024 ± 0,025 | 14,29 GB | 686 |
| oQ4e-mtp | 0,694 | 0,876 | 0,905 | 0,766 | 0,514 | 0,798 | 0,717 | 4,052 ± 0,026 | 12,21 GB | 696 |

Para contexto, la model card incluye tambien las metricas del componente Qwen3.5-9B-SnowWhite-WeMM-Ecom (ARC 0,675 en bf16; perplejidad 4,053 en mxfp8) y del componente WeMM-Ecom-9B aislado (ARC 0,552; ARC-e 0,718; BoolQ 0,896), lo que sugiere que el merge mejora sustancialmente el rendimiento del componente de comercio electronico en tareas de razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,69 GB en bf16; 16,86 GB en q8-hi; 16,30 GB en oQ8e-mtp; 16,02 GB en mxfp8; 14,62 GB en q6-hi; 14,29 GB en oQ6e-mtp; 12,21 GB en oQ4e-mtp (datos de la model card).
- GPU recomendadas: A100 40 GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) solo para cuantizaciones de 8 bits o inferiores; para 6 bits y 4 bits caben en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) y en Apple Silicon de 24 GB o mas.
- Cabe en consumer GPU: si, en cuantizacion q6-hi u oQ6e-mtp en tarjetas de 16 GB o superiores; en oQ4e-mtp en tarjetas de 12 GB.
- Opciones de despliegue: transformers (libreria declarada); MLX para Apple Silicon (tag mlx); endpoints compatibles con la API de Hugging Face. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 821 tokens/s en bf16, 728 en q8-hi y oQ8e-mtp, 686 en oQ6e-mtp, 696 en oQ4e-mtp (medidos en el hardware del autor, no especificado). La decodificacion especulativa (mtp) reduce la memoria pico sin penalizar el throughput de forma significativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-SnowWhite-WeMM-Ecom-OneJev1.6-oQ6e-mtp | 9,65B | 256k / 1M (segun tags) | Apache 2.0 | Merge multimodal con vision y escritura creativa; cuantizado en 6 bits |
| Qwen3.5-9B-SnowWhite | ~9B | no disponible | Apache 2.0 (presumible) | Componente base del merge; sin vision |
| Tencent WeMM-Ecom-9B | ~9B | no disponible | no disponible | Componente especializado en comercio electronico; ARC 0,552 |
| apple/LensVLM-9B | ~9B | no disponible | no disponible | Componente de vision del merge |

No se dispone de datos publicados que permitan comparar directamente con modelos de la misma categoria (por ejemplo, Qwen2.5-VL o Llama 3.2 Vision) en benchmarks estandar; la comparativa se limita a los componentes del propio merge.

## Limitaciones y advertencias

- Modelo experimental: la model card lo etiqueta como experimental y esta publicado por un laboratorio independiente con recursos limitados; no hay validacion externa de sus capacidades.
- Riesgo de alucinacion: al ser un merge de modelos con destilacion de estilo Claude y datos de comercio electronico, puede generar contenido plausible pero incorrecto, especialmente en tareas de vision y en dominios especializados.
- Contexto declarado no verificado: los tags mencionan 256k y 1M tokens, pero no se aporta evidencia tecnica ni resultados de evaluacion en contextos largos.
- Idiomas: solo se declaran en, zh, ja y es; la calidad en espanol y japones no esta documentada y podria ser inferior a la del ingles.
- Contenido de la model card: incluye texto de roleplay, referencias politicas y contenido no tecnico que no debe interpretarse como especificacion del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base fusionados pueden tener condiciones adicionales; conviene revisar las licencias de LensVLM-9B y WeMM-Ecom-9B antes de un despliegue comercial.
- Soporte de tool calling y agentes no confirmado: no se documenta en la informacion disponible, por lo que no deberia asumirse en produccion.
- Riesgo de sesgos: no se documentan evaluaciones de sesgo; al combinar datos de comercio electronico y escritura creativa, puede reproducir estereotipos de esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-SnowWhite-WeMM-Ecom-OneJev1.6-oQ6e-mtp
- Modelo base nightmedia/Qwen3.5-9B-Brainwaves: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves
- Modelo base nightmedia/Qwen3.5-9B-SnowWhite: https://huggingface.co/nightmedia/Qwen3.5-9B-SnowWhite
- Modelo base apple/LensVLM-9B: https://huggingface.co/apple/LensVLM-9B
- Modelo base tencent/WeMM-Ecom-9B: https://huggingface.co/tencent/WeMM-Ecom-9B
- Modelo base OmniJev/OneJev1.6-9B: https://huggingface.co/OmniJev/OneJev1.6-9B
- Apoyo al laboratorio: https://buymeacoffee.com/nightmedia
