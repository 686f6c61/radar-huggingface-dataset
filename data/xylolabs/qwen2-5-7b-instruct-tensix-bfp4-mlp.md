# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion en aceleradores Tenstorrent Tensix (NPUs). El trabajo lo firma Xylolabs y emplea block floating point (BFP), en concreto los formatos bfloat4_b y bfloat8_b propios del stack tt-metal/ttnn, en lugar de los formatos de cuantizacion habituales para GPU (GPTQ, AWQ, GGUF). El resultado es un conjunto de pesos que se empaqueta directamente en la memoria de la NPU sin necesidad de conversion en tiempo de ejecucion.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros totales (7,6 mil millones) y una ventana de contexto de 32.768 tokens. La variante BFP4 mantiene la atencion en bfloat8_b y el resto de tensores en bf16, mientras que solo las capas MLP se cuantizan a bfloat4_b; el repo incluye tambien una variante BFP8 completa. La divergencia respecto al modelo en BF16 se mide con KL sobre 16.104 posiciones de texto en ingles y coreano.

Su relevancia es practica: demuestra que es posible servir un modelo de 7B en hardware no-GPU (Tenstorrent) con un coste de calidad medible (KL medio de 0,0470 para BFP4 y 0,00158 para BFP8) y con un peso empaquetado de 6,26 GB y 9,11 GB respectivamente. Es un artefacto orientado a despliegue en Tensix, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Ingles declarado en la model card; el modelo base Qwen2.5 soporta multilingue (no verificado en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexados con model.safetensors.index.json y quant4.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y las innovaciones habituales de la familia Qwen2.5 (por ejemplo, QKV bias). Sobre esa base, Xylolabs aplica cuantizacion block floating point: cada bloque de valores comparte un exponente y los mantiene con una mantisa reducida, lo que encaja con el formato nativo de las unidades Tensix. En la variante BFP4 las matrices de las capas MLP (up_proj, down_proj, gate_proj) se almacenan como bfloat4_b, la atencion como bfloat8_b y el resto de tensores en bf16; en BFP8 tanto atencion como MLP van en bfloat8_b.

No hay informacion en la model card sobre el proceso de calibracion (datos, numero de muestras) ni sobre entrenamiento adicional: es una cuantizacion post-entrenamiento del modelo original, que a su vez fue entrenado por Qwen con datos propios, instruccion tuning y preferencias (RLHF/DPO), extremos no detallados aqui. La metrica de calidad publicada es la divergencia KL respecto a BF16 sobre 16.104 posiciones de WikiText-2 (test) y Wikipedia en coreano, con los valores ya citados. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en la NPU, y la integracion con tt-transformers requiere tt-metal v0.81.1 y la opcion `--use_hf_rope`.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat (`apply_chat_template`) compatible con el formato de Qwen2.5.
- Razonamiento y resolucion de problemas de complejidad media, heredados del modelo base.
- Generacion de codigo y matematicas a nivel de un modelo de 7B (sin datos de benchmark en esta ficha).
- Soporte de tool calling / function calling en el modelo base Qwen2.5-Instruct (no verificado en esta cuantizacion).
- Capacidad multilingue del modelo base; la model card solo declara ingles.
- Sin vision ni audio: es un modelo exclusivamente de texto.
- Sin modo thinking explicito (Qwen2.5-Instruct no lo incorpora).
- Ejecucion en NPU Tenstorrent Tensix mediante ttnn/tt-metal y tt-forge, ademas de inferencia estandar con transformers en CPU/GPU.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: servir Qwen2.5-7B-Instruct en una NPU Tensix usando los pesos ya empaquetados en bfloat4_b/bfloat8_b, evitando la conversion en caliente y aprovechando el formato nativo del hardware.
- Inferencia de bajo coste energetico en edge o servidores sin GPU: el peso empaquetado de 6,26 GB (BFP4) cabe en memoria de un solo dispositivo Tensix y permite atender cargas de generacion de texto con menor consumo que una GPU equivalente.
- Asistente conversacional interno: con 32.768 tokens de contexto puede gestionar conversaciones multi-turno largas o documentos extensos en ingles, usando la plantilla de chat del modelo base.
- Generacion y revision de codigo en pipelines de desarrollo: el modelo base Qwen2.5-Instruct tiene buen rendimiento en tareas de codigo; esta cuantizacion permite integrarlo en herramientas internas ejecutadas sobre hardware Tensix.
- Prototipado de investigacion en cuantizacion: la pareja BFP4/BFP8 con KL medido permite estudiar el compromiso entre tamano (6,26 GB frente a 9,11 GB) y fidelidad (KL 0,0470 frente a 0,00158) en un caso real.
- Evaluacion de stacks tt-metal/tt-forge: sirve como modelo de referencia para validar versiones de tt-metal (v0.81.1), la compilacion con torch.compile backend "tt" y el round-trip de pesos con `verify_grid.py`.
- Clasificacion y extraccion de informacion en textos en ingles: tareas de resumen, etiquetado o extraccion estructurada donde un 7B cuantizado a BFP4 es suficiente y el coste por token es la restriccion principal.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion:

| Variante | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 6,262 | 0,0470 |
| BFP8 | Atencion y MLP bfloat8_b, resto bf16 | 9,114 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el peso empaquetado ocupa 6,26 GB (BFP4) y 9,11 GB (BFP8); el repo completo son 28,3 GB. Para inferencia en GPU con transformers se necesita ademas memoria para el estado de activaciones y la cache KV, por lo que conviene reservar varios GB adicionales segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para BFP4 en bf16 (RTX 4090, A100, H100); para BFP8, 24 GB o mas. No hay datos de throughput publicados.
- Consumer GPU: si, cabe en RTX 4090 (24 GB) y en tarjetas de 16 GB para la variante BFP4 con contexto moderado.
- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal v0.81.1, ttnn, tt-forge y pjrt-plugin-tt 1.4.0.
- Opciones de despliegue: transformers (device_map="auto"), tt-transformers con torch.compile backend "tt", scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion en Tensix. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible; al ser safetensors BFP, no son formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (este) | 7,6 B | 32.768 | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix, GPU |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | BF16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones GPTQ/AWQ de Qwen2.5-7B (terceros) | 7,6 B | 32.768 | 4/8 bits enteros | Apache 2.0 (heredada) | GPU NVIDIA/AMD |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento real frente a estas alternativas; la comparacion se limita a formato, tamano y hardware. Cualquier cuantizacion GGUF de Qwen2.5-7B es una alternativa para CPU, pero no es compatible con Tensix.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470 frente a BF16); puede degradar tareas sensibles a precision como matematicas o codigo, aunque no se han publicado evaluaciones de tareas.
- La model card solo declara ingles; el multilingue del modelo base no esta garantizado en esta variante.
- Riesgo de alucinacion inherente a un modelo de 7B, mayor en contextos largos y en dominios especializados.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5, no auditados en esta ficha.
- El formato de pesos safetensors en BFP no es directamente compatible con vLLM, llama.cpp u Ollama; requiere el stack de Tenstorrent o conversion previa.
- Dependencia de versiones concretas: tt-metal v0.81.1, pjrt-plugin-tt 1.4.0 y `--use_hf_rope`; cambios de version pueden romper la ejecucion.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el fichero NOTICE y las condiciones del modelo base.
- El repo tiene 190 descargas y 0 likes en el momento de la consulta: ecosistema pequeno, poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper de referencia citado en los tags: arXiv:2407.10671
