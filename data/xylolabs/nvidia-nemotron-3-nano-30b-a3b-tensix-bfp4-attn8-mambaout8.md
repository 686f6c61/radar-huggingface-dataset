# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs y optimizada para su despliegue en aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original, desarrollado por NVIDIA, es un mixto de expertos (MoE) hibrido Mamba-Transformer de 30 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, disenado especificamente para razonamiento agentico eficiente. Esta version cuantizada reduce el peso empaquetado a 18,985 GB mediante formatos de coma flotante en bloque (bfloat4_b y bfloat8_b) propios del ecosistema tt-metal/ttnn.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE hibrido de 30B en hardware no-GPU (NPUs Tensix) manteniendo una divergencia controlada respecto al modelo BF16 original: la KL media reportada es de 0,0543 sobre 8.188 posiciones de texto en ingles y coreano, con un limite de referencia de 1,5 veces la KL del Q4_K_M estandar. El modelo soporta seis idiomas (ingles, espanol, frances, aleman, japones e italiano) y esta pensado para generacion de texto y flujos de razonamiento multi-paso.

Es importante senalar que esta publicacion es una derivacion de pesos, no un modelo nuevo: la arquitectura, el entrenamiento y las capacidades cognitivas provienen integramente de NVIDIA, mientras que Xylolabs aporta el pipeline de cuantizacion y el empaquetado para Tensix. La licencia es la NVIDIA Nemotron Open Model License, lo que condiciona el uso comercial de esta y cualquier derivacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Mamba-Transformer (Mamba-2 + atencion) |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en Mamba-2 in y expertos enrutados/compartidos up/down; BFP8 (bfloat8_b) en atencion y Mamba-2 out; resto bf16/float32 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (empaquetado Tensix, carpeta bfp4/) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que combina capas Mamba-2 con capas de atencion, una eleccion de diseno orientada a reducir el coste computacional en secuencias largas manteniendo la capacidad de recuperacion de contexto propia de la atencion. Con 30B parametros totales y unos 3B activos por token, el coste de inferencia por token se aproxima al de un modelo denso de 3B, lo que lo hace atractivo para despliegues con restricciones de latencia. NVIDIA lo presenta en su informe tecnico (arXiv:2512.20848) como un modelo para razonamiento agentico.

Sobre el entrenamiento, esta ficha no dispone de datos especificos del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion): no disponible. La innovacion tecnica destacable de esta publicacion concreta es el esquema de cuantizacion selectiva: se aplica BFP4 a las proyecciones de mayor volumen (entrada de Mamba-2 y proyecciones up/down de expertos) y BFP8 a las partes mas sensibles (atencion y salida de Mamba-2), dejando el resto en bf16/float32. Este reparto asimetrico busca preservar la fidelidad numerica donde mas impacta, a costa de un tamano mayor que una cuantizacion uniforme a 4 bits. El checkpoint incluye codigo de modelo de NVIDIA y requiere `trust_remote_code=True`, ademas de CUDA, Transformers 4.57.6 (no la rama 5) y mamba-ssm 2.3.2.post1 para el arranque rapido.

## Capacidades

- Generacion de texto en seis idiomas (en, es, fr, de, ja, it).
- Razonamiento multi-paso y orientacion agentica, segun el diseno declarado del modelo base.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: el modelo base se presenta como modelo para razonamiento agentico, pero no se detallan mecanismos concretos.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Empaquetado nativo para NPUs Tensix (Wormhole, Blackhole) mediante ttnn/tt-metal, con utilidades `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion round-trip.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso de uso principal de esta publicacion es ejecutar un MoE de 30B en NPUs Wormhole o Blackhole, aprovechando el empaquetado BFP4/BFP8 para encajar el modelo en memoria DRAM del dispositivo y evitar depender de GPUs NVIDIA.
- Razonamiento agentico en produccion: con ~3B parametros activos por token, el coste por token es bajo, lo que permite mantener agentes multi-paso con muchas llamadas encadenadas sin disparar el presupuesto computacional.
- Asistentes multilingues para Europa: al cubrir espanol, frances, aleman, italiano e ingles, puede servir como backend de atencion o asistencia en productos con audiencia europea sin necesidad de un modelo distinto por idioma.
- Procesamiento de documentos con contexto largo: la combinacion Mamba-2 + atencion esta disenada para secuencias largas; util para resumir o extraer informacion de contratos, informes o expedientes, aunque la longitud de contexto concreta no esta publicada.
- Experimentacion en investigacion de cuantizacion: el esquema asimetrico BFP4/BFP8 y la metrica de KL frente a BF16 lo convierten en una referencia util para estudiar el impacto de la cuantizacion selectiva en arquitecturas hibridas.
- Inferencia en entornos con restricciones energeticas: al ejecutarse sobre NPUs Tensix en lugar de GPUs de datacenter, encaja en escenarios donde el consumo y la disponibilidad de hardware son limitantes.
- Evaluacion comparativa de hardware: util para equipos que quieran medir el rendimiento real de tt-metal frente a CUDA con un mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,0543 |
| Posiciones evaluadas | 8.188 (WikiText-2 test + Wikipedia en coreano) |
| Limite de referencia | 1,5x la KL de Q4_K_M |
| Tamano empaquetado | 18,985 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de calidad reportada es la divergencia KL frente al modelo BF16 original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el aviso del repositorio indica que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. Como referencia orientativa, el empaquetado Tensix ocupa 18,985 GB, pero el checkpoint incluye ademas pesos en bf16/float32.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn/tt-metal.
- GPU: el arranque rapido documentado requiere CUDA, por lo que se puede ejecutar en GPUs NVIDIA, aunque no se especifican modelos concretos (A100, H100, RTX 4090): no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Transformers 4.57.6 con mamba-ssm 2.3.2.post1 y `trust_remote_code=True`; empaquetado nativo con ttnn (`pack_tensix.py`, `verify_grid.py`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Nemotron 3 Nano 30B-A3B Tensix BFP4) | 30B | ~3B | no disponible | nvidia-nemotron-open-model-license | Cuantizado para Tensix, KL 0,0543 vs BF16 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B | ~3B | no disponible | nvidia-nemotron-open-model-license | Modelo base sin cuantizar, referencia de calidad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base de NVIDIA, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad factual para esta version.
- Divergencia numerica: la KL media de 0,0543 frente a BF16 implica una degradacion medible de la distribucion de salida; en tareas de alta precision (codigo, matematicas) puede traducirse en errores adicionales.
- Cobertura de evaluacion limitada: la KL se midio solo sobre ingles y coreano, mientras que el modelo declara seis idiomas; el comportamiento en espanol, frances, aleman, japones e italiano no esta verificado en esta cuantizacion.
- Contexto maximo no publicado: no se puede garantizar el rendimiento en secuencias largas sin conocer la ventana real.
- Dependencias fragiles: requiere Transformers 4.57.6 (no la rama 5) y una version concreta de mamba-ssm; esto complica la integracion en pipelines existentes.
- `trust_remote_code=True`: el checkpoint incluye codigo de modelo que debe auditarse antes de habilitar la ejecucion remota.
- Licencia restrictiva: la NVIDIA Nemotron Open Model License condiciona el uso comercial; es necesario revisar el archivo LICENSE y el NOTICE de cambios antes de desplegar en produccion.
- Soporte de tooling limitado: no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, lo que reduce las opciones de despliegue estandar.
- Madurez: el repositorio tiene 146 descargas y 0 likes, y ha sufrido renombrados recientes (2026-11-27), lo que sugiere un ecosistema aun joven.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Informe tecnico de NVIDIA (arXiv): https://arxiv.org/abs/2512.20848
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
