# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-flash-Tensix-BFP4 es una version cuantizada del modelo Cloudflare/clef-flash, publicada por Xylolabs y optimizada para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje generativo al uso, sino de un modelo de decision y clasificacion que evalua en una sola pasada hacia adelante todas las opciones permitidas de un conjunto de preguntas estructuradas sobre un estado dado. El pipeline declarado es text-classification y el modelo base es Cloudflare/clef-flash.

El modelo cuenta con 9.409.813.744 parametros totales (segun los safetensors reales) y un repositorio de 25,0 GB. La cuantizacion aplicada es block floating point de 4 bits (bfloat4_b) sobre las proyecciones de atencion, DeltaNet y MLP, manteniendo el resto de pesos en bf16. Segun la model card, la divergencia media en KL respecto a BF16 es de 0,0084616933 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens.

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion BFP4 para silicio no-GPU (NPU de Tenstorrent) con verificacion tensor a tensor y empaquetado en tiles Tensix, algo poco habitual en el ecosistema open source. La licencia es Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes DeltaNet (hibrida atencion/DeltaNet/MLP); modelo de decision y clasificacion |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | hasta 16.384 tokens en la evaluacion de la model card; maximo oficial no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion, DeltaNet y MLP; resto en bf16; opcion de empaquetado BFP8 mediante `--as bfp8` |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/` con tiles Tensix); requiere custom code |
| Tamano del repo | 25,0 GB (carpetas empaquetadas de 9,12 y 9,14 GB) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) via tt-metal/ttnn |
| Libreria | transformers (Transformers 5.23.0) con PyTorch y CUDA para la ruta de referencia |

## Arquitectura y entrenamiento

La arquitectura del modelo base Cloudflare/clef-flash combina capas de atencion con capas DeltaNet y bloques MLP, segun se deduce de la descripcion de los tensores cuantizados (atencion, DeltaNet y MLP). El modelo no genera texto libre: recibe un registro estructurado (un estado y un conjunto de preguntas con opciones y criterios) y devuelve logits por cada opcion permitida en una unica pasada hacia adelante. Esto lo situa en la categoria de modelos de decision y clasificacion.

Sobre el entrenamiento original no se aportan datos en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La contribucion de Xylolabs es exclusivamente de cuantizacion post-entrenamiento (GPTQ con block floating point) para Tensix. La innovacion tecnica destacable es el esquema BFP4 con empaquetado en tiles Tensix, la verificacion de identidad tensor a tensor entre las carpetas `bfp4/` y `bfp4-packed/` (salvo el signo del cero) y el uso del layout [in, out] de TT-NN para las proyecciones del backbone.

## Capacidades

- Clasificacion y decision estructurada: evalua todas las opciones permitidas de multiples preguntas en un solo forward pass.
- Soporte de preguntas de tipo eleccion (`choice`) y de tipo si/no (`noul`, del ejemplo de la model card).
- Procesamiento de registros con estado estructurado (por ejemplo, facturas con proveedor, importe, moneda y estado).
- Manejo de contextos largos: la evaluacion cubre registros de 152 a 16.384 tokens.
- Capacidades multilingues limitadas a ingles (en) y coreano (ko).
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn, con ruta de referencia en CUDA.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Clasificacion de documentos financieros: dado el estado estructurado de una factura, el modelo responde preguntas como "cual es el estado del pago" o "supera el total los 1000 USD" evaluando todas las opciones en una pasada, lo que reduce la latencia frente a la generacion autoregresiva.
- Enrutamiento y triaje de tickets: clasificar cada incidencia en categorias predefinidas con criterios textuales, aprovechando que el modelo puntua directamente las opciones permitidas.
- Extraccion de decisiones en pipelines de back office: validar condiciones de negocio (aprobado/rechazado, vencido/vigente) sobre estados serializados, con contexto de hasta 16.384 tokens para expedientes completos.
- Moderacion y etiquetado por criterios: definir opciones con descripciones y obtener distribuciones de probabilidad por opcion para umbrales configurables.
- Despliegue en hardware no-GPU: ejecutar la inferencia en aceleradores Tenstorrent Wormhole o Blackhole en entornos donde no se dispone de GPU NVIDIA, usando la carpeta `bfp4-packed/` y tensix-runner.
- Evaluacion por lotes de formularios y encuestas: procesar registros con multiples preguntas y opciones en un solo forward pass, adecuado para volcados masivos donde prima el throughput sobre la generacion.
- Prototipado en CUDA: usar la ruta de referencia con Transformers 5.23.0 y PyTorch para validar el comportamiento antes de portar la carga a Tensix.

## Benchmarks y rendimiento

La model card proporciona una metrica de fidelidad de cuantizacion, no benchmarks de tareas estandar:

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (carpeta `bfp4/`) | 0,0084616933 |
| Divergencia KL media a BF16 (carpeta `bfp4-packed/`) | 0,0084616933 (identica, salvo signo del cero) |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de contexto | 152 a 16.384 tokens |
| Tamano empaquetado `bfp4/` | 9,12 GB |
| Tamano empaquetado `bfp4-packed/` | 9,14 GB |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor remite a BENCHMARKS.md del repositorio para la comparacion completa con rivales, no incluida en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa 25,0 GB y las carpetas empaquetadas 9,12-9,14 GB, por lo que la ruta CUDA de referencia requiere capacidad para cargar los pesos bf16 no cuantizados y los tensores BFP4.
- GPU recomendadas: no disponibles; la ruta de referencia usa PyTorch con CUDA, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Hardware objetivo principal: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch/CUDA (ruta de referencia); ttnn para Tensix; tensix-runner 1cd8d64 o posterior para la carpeta `bfp4-packed/`; scripts `pack_tensix.py` y `verify_grid.py` del repo tensix-bfp-gptq v0.1.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tensix-BFP4 | 9,41 B | hasta 16.384 tokens (evaluado) | BFP4 + bf16 | Apache 2.0 | Tenstorrent Tensix, CUDA |
| Cloudflare/clef-flash (modelo base) | no disponible | no disponible | bf16 (original) | Apache 2.0 | GPU |
| Alternativas de clasificacion de 9-10 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento. La comparacion natural es con el modelo base Cloudflare/clef-flash, del que este es una cuantizacion, pero no se aportan sus especificaciones completas.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre ni codigo, solo puntua opciones permitidas; usarlo fuera de ese esquema requiere adaptaciones.
- La evaluacion de fidelidad se limita a 44 registros y 55 preguntas; es una muestra pequena y puede no representar todos los dominios.
- Idiomas soportados unicamente ingles y coreano; no hay soporte declarado de castellano.
- Requiere codigo personalizado (`joint_schema_model`) y Transformers 5.23.0; la integracion con ecosistemas estandar es limitada.
- La ruta Tensix depende de tt-metal, ttnn y tensix-runner con versiones concretas (tensix-runner 1cd8d64 o posterior), lo que puede introducir fragilidad en produccion.
- La carpeta `bfp4-packed/` presenta una diferencia de signo del cero (-0.0 cargado como +0.0) respecto a `bfp4/`; el autor afirma que los valores son identicos a efectos de precision.
- No se documentan sesgos, riesgo de alucinacion ni comportamiento fuera de distribucion; al ser un modelo de decision, el riesgo principal es una clasificacion erronea con alta confianza.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en NOTICE y respetar las condiciones del codigo auxiliar (CODE_LICENSE, misma licencia Apache 2.0).
- No se han publicado benchmarks de tareas estandar, por lo que la calidad real en dominios concretos no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Codigo de cuantizacion tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas del repo (pack_tensix.py, verify_grid.py): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/LICENSE
