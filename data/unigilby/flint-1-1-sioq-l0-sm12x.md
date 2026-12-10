# unigilby/Flint-1.1-SiOQ-L0-sm12x

## Resumen

Flint-1.1-SiOQ-L0-sm12x es un contenedor de pesos cuantizados publicado por el usuario unigilby que reempaqueta el modelo RecursiveSI/flint-v1.1 en el formato propietario SiOQ (Silicon-Optimized Quantization). No se trata de un modelo nuevo, sino de una redistribucion sin perdida (lossless) del modelo base en un formato de pesos de copia cero (zero-copy mmap) disenado especificamente para maximizar el ancho de banda de memoria en GPUs NVIDIA Blackwell, en particular la DGX Spark GB10 (arquitectura sm_121a).

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) orientado a razonamiento, con modo de pensamiento siempre activo (etiquetas think). El contenedor incluye 632 tensores: 294 en BF16 nativo (16.00 bits por peso) y 338 en NVFP4 nativo (4.50 bits por peso), sin perdida de bits respecto al nvfp4 upstream. El repo ocupa 22.9 GB y se sirve mediante el motor TensorFold (engines/flint_sioq).

La relevancia de esta ficha radica en que documenta un ecosistema de despliegue muy especializado: formato de pesos propietario, kernels CUDA para sm_121a, cache KV en disco con io_uring y un drafter especulativo emparejado criptograficamente. No es un modelo para uso general en cualquier hardware, sino una pieza de infraestructura para un target de silicio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con modo razonamiento; empaquetado en formato SiOQ (SIOQ0001) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publican cifras) |
| Longitud de contexto | hasta 262.144 tokens (verificado a 250K con 3/3 needles PASS) |
| Tipos de cuantizacion | Mixta: 294 tensores NATIVE_BF16 (16.00 bpw) + 338 tensores NATIVE_NVFP4 (4.50 bpw); KV cache Q8_g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 (2 shards page-aligned de 4 KiB: 15.92 GiB + 5.37 GiB = 21.30 GiB); 0 ficheros .safetensors |

## Arquitectura y entrenamiento

El modelo base flint-v1.1 es un transformer MoE con capacidad de razonamiento explicito (modo think siempre activo). El contenedor SiOQ no altera los pesos: es un reempaquetado lossless del nvfp4 oficial, con layout_abi NV_SM12X, tiles de 16x8x64 y 632 tensores. La receta de cuantizacion combina capas en BF16 nativo (preservando precision en tensores sensibles) con capas en NVFP4 nativo, manteniendo 0 bits perdidos respecto al upstream.

La innovacion tecnica principal no esta en el entrenamiento sino en el runtime: dequantizacion NVFP4 por hardware mediante la instruccion cvt.rn.f16x2.e4m3x2 de sm_121a, cache KV FlashDecode Q8_g32 con Dual-TC que alcanza 229.2 GB/s (97.4% del pico DRAM), cache de prefijo en NVMe con io_uring y O_DIRECT (.sioq-kv), CUDA graphs (VM=3..8) y un drafter especulativo DFlash2 emparejado por hash SHA-256. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo think siempre activo.
- Razonamiento matematico: 73/73 en GSM8K entre los items completados dentro del limite de 512 tokens.
- Conocimiento general y MMLU: 52/62 completados correctamente (83.9%).
- Seguimiento de instrucciones: 14/14 completados (100%).
- Contexto largo: 8/8 en long_context, con verificacion de needles a 250K tokens.
- Tool calling / function calling: 19/20 argumentos exactos y 0/20 errores de sintaxis en suite de 20 casos con gramatica estructurada.
- Decodificacion especulativa mediante drafter DFlash2 emparejado criptograficamente (paridad exacta de 0 bytes).
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en DGX Spark GB10: el contenedor esta optimizado para sm_121a con 128 GiB de memoria unificada; carga en frio de 7.26 s y decodificacion de ~110 tok/s en T=1.0 lo hacen apto para servir en esta plataforma.
- Razonamiento matematico en produccion: con 100% de aciertos en GSM8K entre respuestas completadas, es adecuado para pipelines de resolucion de problemas aritmeticos donde se pueda permitir una ventana de generacion amplia.
- Agentes con tool calling: 0/20 errores de sintaxis y 19/20 argumentos exactos permiten integrarlo en flujos de llamadas a funciones estructuradas con verificacion gramatical.
- Procesamiento de documentos largos: contexto de 262.144 tokens con needles PASS a 250K lo habilita para analisis de contratos, expedientes o codebases extensos.
- Servicio conversacional de baja latencia: con cache de prefijo en NVMe (14.84 ms de recarga frente a carga en frio, 69.5x de speedup en TTFT) es viable para chatbots con prompts de sistema repetidos.
- Inferencia concurrente multiusuario: 209 tok/s con 4 sesiones distintas y 306 tok/s con contexto compartido permiten servir varias sesiones simultaneas en una sola GB10.
- Aceleracion especulativa en pipelines de generacion: el drafter DFlash2 emparejado eleva la decodificacion greedy a 140.86 tok/s con paridad exacta, util para tareas de codificacion o JSON schema donde se exige determinismo.

## Benchmarks y rendimiento

Medidos en NVIDIA DGX Spark GB10 (sm_121a, 128 GiB), ctx 262144, 4 seats, con drafter companion:

| Metrica | Resultado |
|---|---|
| Decode T=1.0 c=1 (Code / Chat) | 110.40 / 110.87 tok/s |
| Decode greedy T=0 c=1 con spec DFlash2 | 140.86 tok/s (hasta 171.0 tok/s con VM=8) |
| Decode greedy T=0 c=1 sin spec | 103.8 tok/s |
| Decode greedy T=0 c=4 (distintas / compartidas) | 209.0 / 306.0 tok/s |
| Prefill en frio pp2K / pp8K / pp32K | 3.847 / 3.493 / 2.557 tok/s |
| Contexto 250K | 3/3 needles PASS a 36.32 tok/s |
| Carga en frio del modelo | 7.26 s |
| Recarga de prefijo .sioq-kv (4K) | 14.84 ms (69.5x speedup TTFT) |
| quality_suite.py (228 items) | 147/228 (64.5%); 147/157 (93.6%) sobre completados |
| GSM8K / MMLU / IF / LC | 73/100 / 52/100 / 14/20 / 8/8 |
| Tool calling (20 casos) | 0/20 errores de sintaxis; 19/20 argumentos exactos |
| Divergencia KL / acuerdo top-1 | PP 0.004730 / M1 0.014883 / 100.0% |

Nota: 71 items alcanzaron el limite de 512 tokens dentro de un bloque think sin cerrar y se puntuaron como fallo; sobre los 157 que respondieron dentro del limite, la precision fue del 93.6%.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 21.30 GiB de pesos; el target declarado es DGX Spark GB10 con 128 GiB de memoria unificada. No se dispone de estimaciones para otras configuraciones.
- GPU objetivo: NVIDIA DGX Spark GB10 (sm_121a) y GPUs Blackwell workstation sm_12x. No hay soporte declarado para arquitecturas anteriores (Ampere, Hopper) ni para consumer RTX.
- Cabe en consumer GPU: no disponible; el formato esta atado a sm_121a/sm_12x.
- Opciones de despliegue: motor TensorFold (engines/flint_sioq) compilado desde gilby/TensorFold (rama sioq-v08-release) junto con gilby/sioq. Requiere compilar libflint_sioq.so sin --use_fast_math (provoca drift en logits BF16).
- Latencia y throughput: ver tabla de benchmarks (110 tok/s en T=1.0, 140.86 tok/s greedy con spec, 306 tok/s concurrente compartido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-1.1-SiOQ-L0-sm12x | no disponible (MoE) | 262.144 | 140.86 tok/s greedy con spec (GB10) | Apache 2.0 | Hugging Face (repo unigilby) |
| RecursiveSI/flint-v1.1 | no disponible (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| RecursiveSI/flint-v1.1-nvfp4 | no disponible (MoE) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos base comparables en la informacion proporcionada; la comparativa se limita a la relacion de derivacion (SiOQ es un reempaquetado lossless del nvfp4).

## Limitaciones y advertencias

- Altamente especifico de hardware: requiere sm_121a o sm_12x (Blackwell); no funciona en GPUs anteriores ni en consumer estandar.
- Formato propietario SIOQ0001: no es compatible con vLLM, llama.cpp, Ollama ni TGI; exige el motor TensorFold y compilacion manual de la libreria.
- Modo think siempre activo: con topes de generacion ajustados (p. ej. 512 tokens) muchos items quedan sin respuesta final (71 de 228 en la suite de calidad).
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible como dato especifico; aplica el riesgo general de modelos generativos.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base flint-v1.1 debe verificarse por separado.
- Dependencia de un drafter emparejado por hash SHA-256 para el rendimiento especulativo maximo; sin el, el throughput cae a ~103.8 tok/s.
- Ecosistema joven (repo con 0 descargas y 0 likes en el momento de la consulta) y sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm12x
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Modelo base nvfp4: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Drafter companion: https://huggingface.co/unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm12x
- Drafter alternativo: https://huggingface.co/incoai/Flint-DFlash2
- Motor TensorFold: https://github.com/gilby/TensorFold
- Libreria SiOQ: https://github.com/gilby/sioq
