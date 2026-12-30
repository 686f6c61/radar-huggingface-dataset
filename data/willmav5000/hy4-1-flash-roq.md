# willmav5000/Hy4.1-flash-ROQ

## Resumen

Hy4.1-flash-ROQ es una cuantizacion nativa para AMD ROCm/HIP del modelo multimodal MoE tencent/Hy4.1-flash, publicada por el usuario willmav5000. El checkpoint comprime los 220.000 millones de parametros totales del modelo original (11,3B activos en texto mas 0,43B del codificador visual) de 440,54 GB en BF16 a 77,52 GB (72,19 GiB), una reduccion del 82,4 % (5,68 veces mas pequeno), con una precision efectiva global de 2,83 bits por peso.

El objetivo es ejecutar el backbone completo de 42 capas y el codificador visual SigLIP2 de 27 capas integramente en VRAM en dos GPU AMD Radeon AI PRO R9700 de 32 GB (45,30 GB de VRAM total, sin desbordamiento a GTT), mientras las cuatro tablas Engram de n-gramas (33,66 GB en ROQ-MXFP4) se mapean desde NVMe sin ocupar VRAM. El modelo conserva el contexto dinamico de hasta 1.048.576 tokens, el modo de razonamiento y el soporte de tool calling del modelo base.

Su relevancia es acotada pero clara: es un ejemplo poco comun de cuantizacion disenada especificamente para hardware RDNA 4 (gfx1201) con el formato propietario .roq y el motor ROQ, no compatible con GGUF, EXL2/EXL3 ni CUDA. Resulta util para quienes despliegan modelos MoE multimodales de gran escala en aceleradores AMD con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (HYV4FlashForConditionalGeneration): 42 capas de lenguaje (12 Sparse DSA + 30 SWA-512), 512 expertos con top-16 LatentMoE, 4 flujos iHC, 4 capas Engram; codificador visual SigLIP2 de 27 capas |
| Parametros totales | 220B (base tencent/Hy4.1-flash) |
| Parametros activos | 11,3B en texto + 0,43B ViT |
| Longitud de contexto | 1.048.576 tokens (dinamico, 16K a 1M; cache KV latente MLA en FP8 por defecto) |
| Tipos de cuantizacion | ROQ-FT20 (2,02 bpw), ROQ-FT25 (2,52 bpw), ROQ-FT40 (4,01 bpw), ROQ-FT60 (6,01 bpw), ROQ-MXFP4 (4,25 bpw), ROQ-FP8M (8,26 bpw), BF16 y FP32; 2,83 bpw globales |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Tencent Hy License v1.0 (licencia "other", heredada del modelo base) |
| Formato de pesos | Contenedor nativo .roq (archivo hy4.1-flash-v4-turbo.roq, 77.515.804.672 bytes); no compatible con GGUF, EXL2/EXL3 ni CUDA |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE multimodal con 220B de parametros totales y 11,3B activos en la parte de texto, mas un codificador visual SigLIP2 de 27 capas y 0,43B. El backbone de lenguaje tiene 42 capas que combinan 12 capas Sparse DSA (atención dispersa) y 30 capas SWA-512 (atención de ventana deslizante de 512 tokens). Cada capa MoE usa 512 expertos en configuracion LatentMoE con top-16, y el modelo incorpora 4 flujos iHC y 4 capas Engram con tablas de n-gramas. El contexto maximo es de 1.048.576 tokens con cache KV latente MLA y un indexador comprimido Lightning de ratio 4 (topk = 2048).

La informacion disponible no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La cuantizacion si esta documentada: se genero con el codificador Zero-LUT Algebraic 16x16-Tile Trellis (ROQ-FT) del motor ROQ v4 para AMD RDNA 4 Wave32, con rotaciones FWHT-128 de dos lados (Rademacher), semillas de reutilizacion de activaciones FWHT, reajuste de ganancia L2 por fila en forma cerrada, absorcion de kv_b_proj en MLA a FP8 por cada 32 y empaquetado Engram ROQ-MXFP4 en streaming con uso de RAM O(1). La distribucion por componentes es: ROQ-FT20 en 74 tensores (33,87 GB, expertos MoE ruteados profundos), ROQ-MXFP4 en 4 tensores (33,66 GB, tablas Engram de las capas 1, 11, 21 y 31), ROQ-FT25 en 8 tensores (4,57 GB, capas MoE ruteadas de mayor sensibilidad), ROQ-FT40 en 426 tensores (2,82 GB, FFN denso, expertos compartidos, proyecciones MLA e iHC), BF16 en 65 tensores (1,07 GB, embeddings de tokens y routers), ROQ-FP8M en 221 tensores (0,87 GB, kv_b_proj absorvido y SigLIP2), FP32 en 1.000 tensores (0,38 GB, RMSNorms, sesgos y escalas) y ROQ-FT60 en 1 tensor (0,28 GB, lm_head de 120.832 tokens). El autor reporta una auditoria bit a bit de los 32.243.712 neuronas MoE ruteadas sin neuronas muertas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y video (pipeline image-text-to-text) mediante el codificador SigLIP2 de 27 capas embebido en el contenedor.
- Razonamiento con modo de razonamiento configurable en la plantilla de chat (modos high y no_think) y etiquetas think.
- Tool calling / function calling con formato OpenAI.
- Capacidad de agente y razonamiento multi-paso (heredada del modelo base, segun su model card).
- Contexto de hasta 1M tokens para tareas que requieren memoria de largo alcance.
- Decodificacion especulativa opcional mediante el borrador DFly2.1 Block-8 de 5 capas (no incluido en este checkpoint; se adjunta en tiempo de ejecucion desde el directorio del modelo base).
- Soporte nativo de cuantizacion para AMD ROCm/HIP en tarjetas RDNA 4 (gfx1201).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso, aprovechando la ventana de 1M tokens para mantener contexto de cliente sin truncar.
- Analisis documental visual: extraccion de informacion de PDFs escaneados, facturas o informes combinando imagen y texto en una sola pasada, gracias al codificador SigLIP2 integrado.
- Agentes con acceso a herramientas: el soporte de tool calling en formato OpenAI permite integrar el modelo en orquestadores que llaman a APIs externas y ejecutan flujos multi-paso.
- Generacion de codigo asistida: un modelo MoE de 220B con 11,3B activos y modo de razonamiento puede emplearse en revisiones de codigo o generacion de parches, con latencia moderada gracias a la activacion dispersa.
- Despliegue en infraestructura AMD: organizaciones con tarjetas R9700 (RDNA 4) que quieran ejecutar un modelo multimodal de gran escala sin depender de CUDA pueden usar este checkpoint en dos GPU de 32 GB.
- Procesamiento de video largo: el contexto de 1M tokens y la entrada multimodal permiten analizar transcripciones y fotogramas en tareas de resumen o deteccion de eventos.
- Prototipado de inferencia especulativa: con el directorio del modelo base disponible, se puede activar el borrador DFly2.1 para acelerar la decodificacion, util en servicios interactivos con latencia ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de velocidad de decodificacion reportados por el autor en hardware AMD R9700: 65,7-70,0 tok/s en modo independiente (--no-mtp) y 75,2-215,5 tok/s con decodificacion especulativa DFly2.1 Block-8 activada.

## Requisitos de hardware

- VRAM estimada: 45,30 GB en total para backbone y vision (unos 22,65 GB por GPU en una configuracion de 2 GPU), mas 33,66 GB de tablas Engram mapeadas desde NVMe sin consumir VRAM.
- GPU objetivo: 2 x AMD Radeon AI PRO R9700 de 32 GB (RDNA 4, gfx1201). No hay soporte documentado para GPU NVIDIA/CUDA con este formato.
- Cabida en GPU de consumo: no disponible; el requisito de 45,30 GB de VRAM supera la mayoria de tarjetas consumer y requiere una arquitectura RDNA 4.
- Opciones de despliegue: exclusivamente el motor ROQ (roq-cli / roq-serve, C++20/HIP). No es compatible con llama.cpp, vLLM, TGI, Ollama ni otros motores basados en GGUF o safetensors.
- Latencia y throughput: 65,7-70,0 tok/s en modo independiente; 75,2-215,5 tok/s con decodificacion especulativa (borrador DFly2.1 de 5 capas, +0,91 GB de VRAM). Requiere el directorio del modelo base para ciertos modos de vision y especulacion.
- Condicion de ejecucion: el backbone debe caber al 100 % en VRAM (sin GTT); las tablas Engram requieren almacenamiento NVMe con mmap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-ROQ (esta ficha) | 220B totales / 11,3B activos | 1.048.576 tokens | .roq / motor ROQ (AMD ROCm/HIP) | Tencent Hy License v1.0 | Hugging Face, 0 descargas, 1 like |
| tencent/Hy4.1-flash (BF16) | 220B totales / 11,3B activos | 1.048.576 tokens | safetensors (440,54 GB) | Tencent Hy License v1.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF/EXL2 del mismo modelo | no disponible | no disponible | no disponible | heredada | no disponible |

## Limitaciones y advertencias

- El formato .roq solo funciona en GPU AMD RDNA 4 (gfx1201) con el motor ROQ; no es portable a CUDA, GGUF, EXL2 ni EXL3.
- La licencia Tencent Hy License v1.0 es "other": conviene revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones sobre el uso del modelo y de los derivados.
- Solo se declaran ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad del modelo cuantizado; una precision efectiva de 2,83 bpw en pesos ruteados puede degradar calidad en tareas sensibles.
- La decodificacion especulativa (hasta 215,5 tok/s) requiere conservar los safetensors del modelo base tencent/Hy4.1-flash en disco, lo que anade cientos de GB de almacenamiento.
- Las tablas Engram (33,66 GB) se sirven desde NVMe via mmap; un disco lento puede convertirse en cuello de botella.
- El checkpoint es una cuantizacion de un modelo de terceros: las limitaciones de sesgo y seguridad del modelo base tencent/Hy4.1-flash se trasladan sin cambios, y no estan detalladas en la informacion disponible.
- Con 0 descargas y 1 like, no hay evidencia comunitaria de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/willmav5000/Hy4.1-flash-ROQ
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Motor ROQ (ROCm/HIP): https://github.com/willmav5000/ROQ
- Arquitectura HYV4FlashForConditionalGeneration / dfly2.1 MTP: https://huggingface.co/yujiepan/dfly2.1-mtp-specdecode
- Documentacion sobre DSpark (integrable en MTP/runtime): https://github.com/deepseek-ai/DSpark
- Requisitos SAT (no obligatorio en runtime ROQ): https://huggingface.co/docs/transformers/main/model_doc/sat
