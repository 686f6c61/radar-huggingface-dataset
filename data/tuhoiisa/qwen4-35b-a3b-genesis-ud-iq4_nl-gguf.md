# tuhoiisa/Qwen4-35B-A3B-Genesis-UD-IQ4_NL-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-UD-IQ4_NL-GGUF es una cuantizacion GGUF de precision mixta dinamica (perfil Unsloth Dynamic v3.1 `UD-IQ4_NL`) del fine-tune/merge Genesis de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token. El modelo base original es Qwen/Qwen4-35B-A3B (licencia Apache 2.0), sobre el que LuffyTheFox publica los pesos Genesis en BF16, y tuhoiisa genera esta conversion optimizada para llama.cpp.

El objetivo de esta ficha es ofrecer una version de ~30,83 GB en un unico fichero GGUF que pueda ejecutarse en hardware de consumo con 16 GB o mas de VRAM y 32 GB de RAM de sistema, manteniendo la calidad del modelo original con perdidas de perplejidad inferiores al 1,4 % frente a la cuantizacion oficial de Unsloth. Es relevante porque demuestra que un MoE de 35B puede desplegarse en una GPU de gama media-alta (por ejemplo, una RX 9060 XT de 16 GB) con velocidades de decodificacion cercanas a los 88 tok/s mediante decodificacion especulativa con MTP.

La ficha se centra en la version cuantizada IQ4_NL, pero incluye las especificaciones del modelo base Qwen4-35B-A3B y del fine-tune Genesis cuando la informacion esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35B nominales segun el nombre del modelo |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | UD-IQ4_NL (perfil Unsloth Dynamic v3.1): q6_k de salida, q8_0 en dense/shared/hyper-connections, q5_k/q4_k/iq4_xs en expertos MoE enrutados, iq4_nl en embeddings, f32 en normas y routers |
| Idiomas soportados | Ingles y multilingue (segun tags del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 30,83 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con atencion estandar de transformer. Los pesos completos ocupan 56.376.690.560 parametros segun los metadatos del Hub, aunque la nomenclatura del modelo (35B-A3B) indica aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion emplea el perfil Unsloth Dynamic v3.1 `UD-IQ4_NL`, que aplica precision mixta: `q6_k` en la capa de salida, `q8_0` en capas densas, compartidas y hyper-connections, `q5_k`/`q4_k`/`iq4_xs` en los expertos MoE enrutados, `iq4_nl` en los embeddings y `f32` en normas y routers. Incluye una matriz de importancia (imatrix) para preservar la calidad durante la cuantizacion.

El modelo Genesis es un fine-tune/merge separado del Qwen4 original, segun indica la propia model card. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el uso de decodificacion especulativa con MTP (multi-token prediction) mediante los parametros `--spec-type draft-mtp --spec-draft-n-max 2`, lo que sugiere que el modelo soporta prediccion multi-token para acelerar la inferencia.

## Capacidades

- Generacion de texto en ingles y multilingue.
- Razonamiento (reasoning) y resolucion de problemas multi-paso.
- Generacion y asistencia de codigo (tags `coding` y `agentic`).
- Soporte de agentes y flujos de trabajo con tool calling (inferido del tag `agentic`).
- Conversacion multi-turno (tag `conversational`).
- Decodificacion especulativa con MTP para acelerar la generacion.
- Contexto largo de hasta 131.072 tokens.
- Compatible con endpoints de inferencia (`endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: el tag `coding` y el soporte de agentes permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o refactorizacion automatizada.
- Asistentes de programacion en local: al ejecutarse en llama.cpp con 16 GB de VRAM, puede desplegarse en estaciones de trabajo de desarrollo sin depender de APIs en la nube.
- Agentes autonomos con tool calling: el perfil `agentic` y el soporte de function calling lo hacen adecuado para orquestar llamadas a herramientas en flujos multi-paso.
- Razonamiento y analisis de documentos largos: la ventana de 131.072 tokens permite procesar informes extensos, contratos o documentacion tecnica en una sola pasada.
- Chat multilingue: el soporte multilingue declarado permite atender usuarios en varios idiomas, aunque el ingles es el idioma principal.
- Despliegue en hardware de consumo: con 16 GB de VRAM y 32 GB de RAM, es viable en GPUs como la RX 9060 XT 16 GB, segun los datos de la model card.

## Benchmarks y rendimiento

Perplejidad multidominio (menor es mejor), comparando Genesis UD-IQ4_NL frente a Unsloth UD-IQ4_NL:

| Dominio | Genesis UD-IQ4_NL | Unsloth UD-IQ4_NL | Diferencia |
|---|---:|---:|---:|
| wikitext2_en | 6,7031 | 6,6456 | +0,87 % |
| english_science_tech | 12,8896 | 12,8030 | +0,68 % |
| german_wiki | 7,5795 | 7,5449 | +0,46 % |
| code_cpp_py | 2,7634 | 2,7262 | +1,36 % |
| wikitext2_en_4k | 6,4195 | 6,3760 | +0,68 % |
| german_wiki_4k | 6,5547 | 6,4815 | +1,13 % |

Evaluacion `ab_eval` con 3 semillas (30 ejecuciones, muestreo recomendado):

| Metrica | Resultado |
|---|---|
| Puntuacion total | 26/30 (86,7 %) |
| Instruction Following | 16/18 |
| Reasoning & Coding | 10/12 |
| Semilla 42 | 9/10 |
| Semilla 1337 | 8/10 |
| Semilla 2026 | 9/10 |
| Velocidad de decodificacion mediana (RX 9060 XT 16 GB) | 88,0 tok/s |
| Tasa de aceptacion de borrador MTP | 69,7 % |

La model card indica que las diferencias de perplejidad (+0,46 % a +1,36 %) reflejan diferencias en los pesos base del fine-tune Genesis frente al Qwen4 original, no perdida por cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB o mas de VRAM, segun la model card.
- RAM de sistema: 32 GB o mas, con offloading de capas MoE a NVMe SSD mediante `-ncmoe` y `--lazy-mode auto`.
- GPU recomendadas: RX 9060 XT 16 GB (medida en la model card con 88,0 tok/s medianos); no se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), con parametros recomendados `-ngl 99 -ncmoe 34 -c 131072 -fa on -ctk q8_0 -ctv q8_0 --lazy-mode auto --spec-type draft-mtp --spec-draft-n-max 2`.
- Latencia y throughput: 88,0 tok/s de decodificacion mediana en RX 9060 XT 16 GB con MTP y 69,7 % de aceptacion de borrador.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis-UD-IQ4_NL (este) | ~35B totales / ~3B activos | 131.072 | Apache 2.0 | GGUF (30,83 GB) | Cuantizacion UD-IQ4_NL de Genesis |
| LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF BF16 | Pesos base sin cuantizar |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | no disponible | Apache 2.0 | no disponible | Modelo base original |
| Unsloth UD-IQ4_NL (Qwen4) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion oficial de referencia; PPL ligeramente inferior |

No se dispone de datos de benchmarks estandar para comparar el rendimiento absoluto frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un fine-tune/merge no oficial de Qwen4, los sesgos del base pueden amplificarse o modificarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- El idioma principal es el ingles; el soporte multilingue esta declarado pero no cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un fine-tune/merge de terceros (LuffyTheFox) y una cuantizacion de otro tercero (tuhoiisa), por lo que conviene verificar la procedencia de los pesos Genesis.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion de la comunidad.
- El despliegue requiere configuracion especifica de llama.cpp (`-ncmoe`, `--lazy-mode auto`, MTP) para alcanzar el rendimiento declarado; sin ella, la velocidad puede degradarse.
- La ventana de contexto de 131.072 tokens requiere memoria KV cuantizada (`-ctk q8_0 -ctv q8_0`) para caber en 16 GB de VRAM.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion se limita a perplejidad y a un `ab_eval` propio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Genesis-UD-IQ4_NL-GGUF
- Modelo base Genesis BF16: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unsloth (perfil UD-IQ4_NL y tooling): https://github.com/unslothai/unsloth
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
