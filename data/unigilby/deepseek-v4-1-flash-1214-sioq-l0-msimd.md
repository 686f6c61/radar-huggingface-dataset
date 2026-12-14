# unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd

## Resumen

DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd es un repackaging del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) en el formato de contenedor propietario SiOQ0001 v0.9.3, creado por el usuario unigilby. No se trata de un modelo nuevo, sino de una redistribucion sin perdida (lossless, 0 bits modificados respecto al original FP8 UE8M0 + MXFP4) optimizada para ejecutarse en Apple Silicon, en concreto en un Apple M3 Ultra con 512 GB de memoria unificada y Metal 3.2 SIMD.

El modelo subyacente es un transformer MoE multimodal (texto e imagen) con torre de vision, 40 capas de expertos enrutados y compartidos, y un drafter MTP (multi-token prediction) integrado de 3 capas denominado DSpark. El contenedor ocupa 286,81 GiB distribuidos en 20 shards alineados a paginas de 16 KiB, sin ficheros .safetensors, y se sirve mediante la herramienta `tensorfold-dsv41` del proyecto TensorFold.

Su relevancia es acotada: no aporta mejoras de calidad respecto al modelo base, pero permite ejecutar un modelo de gran escala (con contexto de hasta 1.048.576 tokens segun la configuracion de servicio mostrada) en hardware Apple con decodificacion especulativa y paridad exacta bit a bit frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con torre de vision y drafter MTP DSpark de 3 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (segun `--context 1048576` en el ejemplo de servicio) |
| Tipos de cuantizacion | FP8 UE8M0 y MXFP4 (expertos), sin perdida respecto al modelo base; formato SiOQ0001 v0.9.3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SIOQ0001 v0.9.3 (20 shards `.sioq`, 0 ficheros `.safetensors`, layout_abi=msimd, paginas de 16 KiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas de expertos enrutados y compartidos, complementado con una torre de vision para tareas image-text-to-text y un drafter MTP de 3 capas (DSpark, 2.401 tensores) que permite decodificacion especulativa. Incluye ademas 8 tensores de proyeccion Engram, que se apoyan en tablas NVMe externas (repositorio companion `DeepSeek-V4.1-Flash-1214-engram`, 188,834 GiB) para no consumir VRAM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repackaging SiOQ (Silicon-Optimized Quantization) es un formato de pesos con mmap zero-copy y empaquetado de precision mixta orientado a maximizar el ancho de banda de memoria por generacion de ISA; en este caso concreto no altera los pesos (KL divergence 0,00000 y 100 % Top-1 frente al upstream). El contenedor incluye el tronco de texto completo, los expertos, la torre de vision, el drafter DSpark, los tensores Engram y el `chat_template.jinja` oficial de la revision 1214.

## Capacidades

- Generacion de texto conversacional con plantilla de chat oficial (revision 1214).
- Razonamiento multimodal image-text-to-text mediante torre de vision integrada.
- Soporte de tool calling en paralelo (verificado 2/2 llamadas paralelas parseadas en las pruebas del autor).
- Decodificacion especulativa mediante el drafter MTP DSpark integrado, con paridad exacta frente a decodificacion plana.
- Contexto largo: prueba NIAH superada con 114.062 tokens y configuracion de servicio de hasta 1.048.576 tokens.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple M3 Ultra: el contenedor esta disenado para cargarse en 17,8 s por mmap zero-copy sobre 287,1 GiB de memoria unificada, lo que permite servir el modelo en una estacion de trabajo Apple sin GPU dedicada.
- Asistentes conversacionales de contexto largo: con hasta 1.048.576 tokens de ventana y prueba NIAH superada a 114K, es adecuado para resumen y recuperacion sobre documentos extensos en local.
- Analisis de documentos con imagenes: la torre de vision integrada permite tareas image-text-to-text (por ejemplo, extraccion de datos de capturas o PDF renderizados) con TTFT de vision medido en 1,51 s.
- Agentes con tool calling paralelo: el modelo parsea correctamente llamadas a herramientas en paralelo, lo que facilita flujos de agente que consultan varias APIs en una misma iteracion.
- Generacion de codigo asistida de baja latencia: con decodificacion especulativa DSpark se miden 73,8 tok/s en tareas de codigo a c=1, adecuado para autocompletado interactivo en local.
- Servicio multiusuario moderado: con `--parallel 4` se alcanzan 147,5 tok/s agregados con paridad exacta c=1 frente a c=4, suficiente para un pequeno equipo interno.
- Evaluacion e investigacion de formatos de cuantizacion: al ser un repack lossless con KL divergence 0,00000, sirve como referencia para validar pipelines SiOQ/TensorFold sin perder fidelidad numerica.
- Despliegue con tablas Engram en NVMe: el uso de tablas externas de 188,834 GiB permite ampliar capacidad efectiva sin consumir memoria unificada.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M3 Ultra 512 GB con `tensorfold-dsv41`, `--parallel 4 --context 1048576 --vision`, DSpark MTP y tablas Engram companion:

| Metrica | Resultado | Notas |
|---|---:|---|
| Carga en frio del modelo | 17,8 s | mmap zero-copy de 287,1 GiB |
| Decodificacion plana c=1 | 26,2 tok/s | quicksort greedy de 192 tokens |
| Decodificacion DSpark MTP c=1 (codigo / matematicas / chat / quicksort) | 73,8 / 59,4 / 46,7 / 89,8 tok/s | 3,43x de aceleracion especulativa con paridad exacta |
| Agregado concurrente c=4 | 147,5 tok/s | 4/4 con paridad exacta c=1 frente a c=4 |
| Prefill (pp282 / pp2163 / pp8661) | 287,1 / 642,2 / 881,4 tok/s | medicion de TTFT en streaming |
| NIAH con 131K de contexto (114.062 tokens) | PASS | 766,4 tok/s, 148,8 s, recall exacto de passkey de 8 digitos |
| Vision + tool calling paralelo | PASS | TTFT de vision 1,51 s; 2/2 llamadas paralelas parseadas |
| Divergencia KL frente al upstream | 0,00000 | 100,0 % Top-1, repack L0 sin perdida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el contenedor ocupa 286,81 GiB, por lo que requiere un equipo con al menos 512 GB de memoria unificada (Apple M3 Ultra 512 GB es el objetivo declarado). No cabe en GPUs de consumo.
- Tablas Engram companion: 188,834 GiB adicionales en NVMe, con 0 B de VRAM consumida.
- GPU recomendadas: Apple M3 Ultra 512 GB (variante msimd); existen variantes para Apple M5 Ultra en 512 GB (nax) y en 256 GB (DynaMoE 2,1 bpw y estatica 2,9 bpw).
- Despliegue: servidor `tensorfold-dsv41` del proyecto TensorFold (rama `sioq`), con opciones `--parallel 4 --context 1048576 --prompt-cache-gib 8 --vision --vision-max-images 16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks (26,2 tok/s en plano c=1; hasta 89,8 tok/s con MTP en quicksort; 147,5 tok/s agregados a c=4; TTFT de vision 1,51 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd (este) | no disponible | hasta 1.048.576 tokens | 26,2-89,8 tok/s c=1 en M3 Ultra; 147,5 tok/s c=4 | MIT | Hugging Face (unigilby) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia upstream (KL 0,00000 frente a este repack) | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax | no disponible | no disponible | variante para Apple M5 Ultra 512 GB | MIT | Hugging Face (unigilby) |
| DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax | no disponible | no disponible | variante estatica 2,9 bpw para M5 Ultra 256 GB | MIT | Hugging Face (unigilby) |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta atado a hardware Apple Silicon (M3 Ultra 512 GB, Metal 3.2 SIMD); no es portable a GPUs NVIDIA/AMD sin reconversion.
- Requiere el servidor `tensorfold-dsv41` del proyecto TensorFold; no es compatible con stacks estandar como vLLM, llama.cpp u Ollama segun la informacion disponible.
- Depende de tablas Engram externas en NVMe (188,834 GiB adicionales) para el funcionamiento completo segun la configuracion de ejemplo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los benchmarks reportados por el autor.
- No se informan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La licencia MIT aplica al repackaging; conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El contexto maximo de 1.048.576 tokens esta sujeto a la configuracion de servicio y a la memoria disponible; el autor activa `tf_topk512_bounds` por encima de 16K de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tablas Engram companion: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram
- Variante M5 Ultra 512 GB (nax): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax
- Variante M5 Ultra 256 GB DynaMoE: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax
- Variante M5 Ultra 256 GB estatica: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax
- Proyecto TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
