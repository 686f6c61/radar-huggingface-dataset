# precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw es una cuantizacion mixta de precision, asignada por sensibilidad, del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por precisit. El modelo base es un Mixture-of-Experts de 95,2B parametros totales con 6,7B activos, contexto de 1M tokens y un codificador visual Pixtral de 30 capas; esta version lo comprime de 58,94 GiB nativos a 39,00 GiB (3,52 bits por parametro) para que quepa en un Mac Apple Silicon de 48 GB sin ajustes de sistema.

La cuantizacion combina tensores expertos en MXFP4 nativo (los 9 mas sensibles se mantienen byte-exactos) con capas lineales en precision afin de 2 a 8 bits, mas escalado de canales AWQ absorbido (SegKGB v2.5) sin coste extra de disco, RAM ni ejecucion. El resultado es una reduccion del 33,8% en tamano y un aumento del 80,6% en velocidad de decodificacion respecto al modelo nativo, con una perdida contenida en tareas de razonamiento, matematicas y codigo.

Es relevante ahora porque demuestra que un MoE multimodal de casi 100B parametros puede ejecutarse en hardware de consumo de gama alta (Apple Silicon de 48 GB) manteniendo un rendimiento cercano al nativo, lo que baja la barrera para investigacion y desarrollo local con modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con codificador visual Pixtral de 30 capas |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (ventana nativa del modelo base) |
| Tipos de cuantizacion | Mixta: MXFP4 nativo, afin de 2/3/4/5/6/8 bits, sin cuantizar (BF16/FP32) en normas, routers, Conv1d y proyecciones residuales |
| Idiomas soportados | Ingles, frances, aleman, espanol, sueco, chino y japones |
| Licencia | other (mistral-5-ecosystem) |
| Formato de pesos | safetensors (10 shards, 2.289 tensores; libreria MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con 512 expertos por capa y 6,7B parametros activos por token, acompanada de un codificador visual Pixtral de 30 capas. El checkpoint nativo se distribuye en formato MXFP4 + MXFP8 + BF16 (58,94 GiB) y soporta una ventana de contexto de 1M tokens. Entre las innovaciones tecnicas descritas figuran indexadores dispersos DSA, parametros Gated Delta Product y proyecciones residuales anchas.

Esta version de precisit aplica una cuantizacion de tres ejes (en, code, math) con asignacion minimax O(1-layer) basada en SegKGB, usando seis sondas Rao-Blackwellizadas de KL-Fisher VJP y ponderacion por margen de decision (beta = 1,0). Los 306 modulos del LM se reparten en una mezcla hibrida: 9 tensores expertos enroutados se mantienen en MXFP4 nativo byte-exactos por ser los mas sensibles (el reparto de sensibilidad alcanza un factor de 55,6x entre expertos), 41 expertos pasan a 3 bits, 6 a 2 bits, y la espina siempre activa se protege a 5-8 bits (lm_head a 6@64). La actualizacion SegKGB v2.5 incorpora escalado de canales AWQ absorbido sin coste adicional, que reduce la KL sobre 32.768 tokens frente al profesor nativo un 5,90% (0,09534 a 0,08972). El entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con tags think para modo de razonamiento.
- Comprension de imagen (pipeline image-text-to-text, codificador Pixtral de 30 capas).
- Generacion de codigo y resolucion de problemas matematicos (rendimiento alto en HumanEval+ y MATH-500 segun los benchmarks del autor).
- Soporte de tool calling / function calling (12/12 en la prueba del autor).
- Manejo de conversaciones multipartida multilingues en 7 idiomas.
- Capacidad de recuperacion de informacion en contexto largo (needle retrieval 64K Q8-KV: PASS segun el autor).
- Cuantizacion optimizada para Apple Silicon via MLX y mlx-vlm.

## Casos de uso

- Asistente local en Mac de 48 GB: el modelo completo reside en 39,00 GiB, permitiendo ejecutar un MoE multimodal de 95B con contexto largo (256K-512K con KV Q8) en hardware de consumo sin permisos ni servidores externos.
- Atencion al cliente automatizada: conversaciones multipartida con contexto extenso, tool calling para consultar sistemas internos y soporte en 7 idiomas, con 54-56 tok/s en Apple M5 Pro (84,2 tok/s en M5 Max).
- Analisis de imagenes combinado con texto: ingesta de documentos o capturas y generacion de resumenes o respuestas, usando el codificador Pixtral a 4 bits sin degradar el LM.
- Generacion de codigo asistida: integracion en editores o pipelines locales; el autor reporta 90,2% en HumanEval+ (148/164), adecuado para autocompletado y refactorizacion.
- Tutoria matematica y tecnica: MATH-500 L4-5 al 80,8% (97/120) permite resolver problemas avanzados paso a paso en modo razonamiento.
- Agentes automatizados en local: tool calling 12/12 y contexto de hasta 1M tokens para tareas de varios pasos con memoria extensa.
- Prototipado de investigacion en multimodalidad: comparacion de cuantizaciones mixtas frente al nativo con metricas KLD, sin salir del portatil.

## Benchmarks y rendimiento

Evaluacion `precisit_eval_v3` (greedy, temperature=0.0, reasoning_effort="low", max_tokens=2048) en Apple M5 Max 128 GB, mlx 0.33.0, contra el nativo de 58,94 GiB:

| Modelo | Disco (GiB) | 16K Mean KLD | P99 KLD | Top-1 | GPQA-Diamond (198) | MATH-500 L4-5 (120) | HumanEval+ (164) | Tool-Call (12) | Decode (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Native Ref (MXFP4+FP8+BF16) | 58,94 | 0,00000 | 0,0000 | 100,0% | 77,8% (154/198) | 81,7% (98/120) | 92,1% (151/164) | 12/12 | 46,8 |
| precisit 4.42bpw v2.5 | 49,00 | 0,01470 | 0,1225 | 94,34% | 79,8% (158/198) | 82,5% (99/120) | 89,0% (146/164) | 12/12 | 83,2 |
| precisit 3.52bpw v2.5 (este) | 39,00 | 0,08785 | 0,8402 | 88,20% | 76,3% (151/198) | 80,8% (97/120) | 90,2% (148/164) | 12/12 | 84,2 |

Notas del autor: P99.9 KLD 2,5891; Vision 4/4 PASS; 64K Q8-KV needle retrieval PASS; 84,85 tok/s en M5 Max (+80,6%) y 54-56 tok/s en M5 Pro. Tras SegKGB v2.5 el autor cita KL 32K de 0,08972 y Top-1 87,59% (dato de la nota de upgrade, diferente del valor tabular 0,08785 / 88,20%).

## Requisitos de hardware

- VRAM/residencia: 39,00 GiB de pesos (41.875.931.582 bytes, 10 shards). Requiere un Mac Apple Silicon con al menos 48 GB de memoria unificada para el modelo; deja espacio para KV BF16 de 128K-256K o KV Q8 de 256K-512K.
- Trafico activo por token: aprox. 3,62 GB/token (frente a 8-10 GB/token del nativo), la causa del aumento de velocidad.
- GPU recomendadas: Apple Silicon (M5 Max, M5 Pro). No hay datos para NVIDIA; el formato es MLX y safetensors.
- Cabe en GPU de consumo: si, en Apple Silicon de 48 GB; no hay datos para RTX 4090/5090.
- Opciones de despliegue: libreria MLX y mlx-vlm (pipeline image-text-to-text). No se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84,2-84,85 tok/s en M5 Max; 54-56 tok/s en M5 Pro; +80,6% frente al nativo en M5 Max (84,9 vs 47,0 tok/s citado en el texto).
- Uso de `sysctl`: el autor indica que cabe en un Mac de 48 GB de serie sin ajustes de `sysctl`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Disco (GiB) | GPQA-Diamond | HumanEval+ | Licencia | Hardware objetivo |
|---|---|---|---:|---:|---:|---|---|
| Este (3.52bpw v2.5) | 95,2B / 6,7B activos | 1M | 39,00 | 76,3% | 90,2% | other (mistral-5-ecosystem) | Apple Silicon 48 GB |
| Base nativo (NemoChonk-Nano-95B-A7B-Preview) | 95,2B / 6,7B activos | 1M | 58,94 | 77,8% | 92,1% | other | Hardware con >=64-128 GB |
| precisit 4.42bpw v2.5 | 95,2B / 6,7B activos | 1M | 49,00 | 79,8% | 89,0% | other | Apple Silicon >=64 GB |
| Otros modelos similares | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las tres variantes de la misma familia publicadas por el autor; no se dispone de datos de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other` (mistral-5-ecosystem): revisar el `LICENSE.md` del repositorio antes de uso comercial; las condiciones no se detallan en la informacion disponible.
- Los benchmarks son del propio autor, en una unica configuracion (Apple M5 Max, greedy, reasoning_effort="low"); no hay verificacion independiente.
- La cuantizacion a 3,52 bpw degrada la KL (0,08785 de media, P99 0,8402, P99.9 2,5891) y reduce el Top-1 al 88,20%; tareas de razonamiento son mas sensibles que tareas de codigo.
- Los 6 expertos a 2 bits y 5 a 3@64 (enroutados) son puntos de mayor riesgo de degradacion en dominios poco cubiertos por las sondas (en, code, math).
- La asignacion de bits se optimizo para sensibilidad; no hay datos de rendimiento fuera de ingles/codigo/mates, asi que el comportamiento en espanol, frances, aleman, sueco, chino y japones no esta cuantificado.
- No hay datos de vLLM, llama.cpp, Ollama ni TGI: el despliegue esta restringido a MLX/Apple Silicon.
- Riesgo de alucinacion habitual en modelos de lenguaje; no se reportan evaluaciones de seguridad o sesgos en la informacion disponible.
- Contexto nativo de 1M, pero el KV disponible en 48 GB limita el contexto util en la practica (256K-512K con Q8).
- La revision `main` cambio (SegKGB v2.5); la v2.0 original solo esta en el tag `v2.0` (`b58bb4d5a4`); fijar revision en produccion.
- El recuento de parametros en la ficha de Hugging Face no esta verificado, aunque la model card declara 95,2B/6,7B.

## Enlaces

- Modelo: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 4.42bpw v2.5: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw
- Tag v2.0: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw/tree/v2.0
- Visualizacion de asignacion de bits (TensorLens): https://tensorlens.dev/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw
- Revision del modelo base citada: `734979ee6f2e51b194a223139ce58b00f7a6dde2`
