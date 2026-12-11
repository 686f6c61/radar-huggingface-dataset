# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada especificamente para las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos en formato block floating point (BFP) optimizados para el stack tt-metal/ttnn/tt-forge. El modelo resuelve el problema de desplegar un LLM de 7.600 millones de parametros en hardware Tensix con un coste de memoria reducido y una perdida de calidad medida y acotada.

La variante BFP4-MLP aplica cuantizacion bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto en bf16. El resultado ocupa 6,262 GB empaquetado, frente a los 9,114 GB de la variante BFP8, con una divergencia media de KL respecto a BF16 de 0,0470 en el conjunto de evaluacion (16.104 posiciones de texto en ingles y coreano). Es relevante ahora porque permite ejecutar un modelo instructivo de 7B con contexto largo en aceleradores Tensix, un hardware alternativo a las GPU convencionales.

El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7.615.616.512 parametros con ventana de contexto de 32.768 tokens, entrenado para instrucciones, codigo y matematicas. Esta version hereda sus capacidades conversacionales y de generacion, pero cambia el formato de pesos y el backend de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); variantes bfp4, bfp4-packed, bfp8, bfp8-packed |
| Idiomas soportados | en (segun model card); el base soporta multiples idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; tiles Tensix empaquetados en las variantes -packed |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado por Alibaba Qwen sobre un corpus multilingue amplio con fases de instruccion y preferencia. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion del dataset del modelo base.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion. Xylolabs aplica block floating point (BFP), un esquema en el que bloques de valores comparten un exponente comun y cada elemento guarda una mantisa reducida. En la variante BFP4-MLP, las matrices de las capas MLP se almacenan como bfloat4_b y las de atencion como bfloat8_b, mientras que el resto de tensores permanece en bf16. Las carpetas `-packed` guardan los mismos valores como bytes de tiles Tensix y se cargan con tensix-runner (commit 1cd8d64 o posterior); segun la model card, los valores son identicos a los de las carpetas no empaquetadas salvo el signo del cero. La evaluacion de calidad se hace con divergencia KL frente a BF16 sobre WikiText-2 test y Wikipedia en coreano.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo propias del modelo base.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles user/assistant.
- Ejecucion en NPU Tensix mediante ttnn, tt-metal y tt-forge, ademas de inferencia estandar en transformers con `device_map="auto"`.
- Capacidades multilingues del modelo base (la model card solo declara ingles como idioma del artefacto).
- No se documentan en la informacion proporcionada capacidades de vision, audio, tool calling especifico ni modo thinking.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta pensado para ejecutarse en NPU Tensix con tt-metal v0.81.1 y `--use_hf_rope`, lo que permite montar inferencia de un LLM de 7B en hardware no-GPU con 6,26 GB de pesos en BFP4.
- Asistentes conversacionales en produccion: la variante BFP4 reduce el footprint de memoria a 6,262 GB manteniendo una KL de 0,0470 frente a BF16, adecuada para chatbots de atencion al cliente donde el coste por token importa.
- Generacion de codigo asistida: al conservar las capacidades del base Qwen2.5-7B-Instruct, puede integrarse en editores o pipelines de revision de codigo ejecutandose en Tensix para liberar GPU.
- Procesamiento de documentos largos: el modelo base admite contexto de 32.768 tokens, util para resumen y extraccion sobre articulos o informes extensos.
- Prototipado e investigacion en cuantizacion: las cuatro carpetas (bfp4, bfp4-packed, bfp8, bfp8-packed) permiten comparar el compromiso tamano-calidad (6,262 GB y KL 0,0470 frente a 9,114 GB y KL 0,00158) en un mismo repositorio.
- Evaluacion de stacks alternativos: sirve para validar tt-forge y torch.compile con backend `tt` en cargas de trabajo de lenguaje reales antes de migrar modelos mayores.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no resultados en benchmarks estandar (MMLU, HumanEval, GSM8K).

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (MLP bfloat4_b, atencion bfloat8_b) | 6,262 | 0,0470 |
| BFP4 packed | 6,269 | 0,0470 |
| BFP8 (atencion y MLP bfloat8_b) | 9,114 | 0,00158 |
| BFP8 packed | 9,121 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 6,262 GB para BFP4 y 9,114 GB para BFP8 en pesos empaquetados; a ello hay que sumar cache KV y overhead del runtime.
- Hardware objetivo: NPU Tenstorrent Tensix con tt-metal v0.81.1 y el plugin pjrt-plugin-tt 1.4.0.
- Inferencia estandar: funciona en GPU convencionales mediante transformers con `dtype="bfloat16"` y `device_map="auto"`; por tamano cabe en GPU de consumo con 16 GB o mas (por ejemplo RTX 4080/4090) en las variantes cuantizadas.
- Despliegue: transformers, tt-forge con `torch.compile(backend="tt")`, ttnn para carga directa de tiles y tensix-runner para las carpetas empaquetadas. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-7B-Instruct BFP4-MLP) | 7,62 B | no disponible (base 32.768) | bfloat4_b/bfloat8_b | apache-2.0 | Tensix NPU |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 | bf16 | apache-2.0 | GPU/CPU |
| Variante BFP8 del mismo repo | 7,62 B | no disponible | bfloat8_b | apache-2.0 | Tensix NPU |

No se dispone de datos de rendimiento en tareas para comparar con alternativas cuantizadas de otros formatos (GPTQ, AWQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,0470 frente a BF16, notablemente superior a la de BFP8 (0,00158); puede degradar tareas sensibles a precision como matematicas o codigo.
- La model card declara unicamente ingles como idioma, aunque el base es multilingue; el soporte real de otros idiomas no esta verificado para estos pesos.
- La evaluacion de calidad se limita a KL sobre texto en ingles y coreano; no hay benchmarks de tareas que confirmen el rendimiento downstream.
- El modelo esta atado al ecosistema Tenstorrent (tt-metal v0.81.1, ttnn, tt-forge); las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B-Instruct, no mitigados por la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de Tenstorrent.
- Solo 194 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia (arxiv:2407.10671): https://arxiv.org/abs/2407.10671
