# unigilby/Inkling-2-Mini-SiOQ-L0-sm70

## Resumen

Inkling-2-Mini-SiOQ-L0-sm70 es un reempaquetado del modelo base thinkingmachines/Inkling-2-Mini (26,4B parametros totales, aproximadamente 3,4B activos, arquitectura MoE con bucle de 48 visitas) en el formato de contenedor SiOQ (Silicon-Optimized Quantization) del autor unigilby. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de pesos en un formato de cuantizacion mixta orientado a un ISA concreto: NVIDIA Volta (sm_70). El objetivo es ejecutar el modelo en GPUs Tesla V100-PCIE-32GB, hardware que no dispone de soporte nativo para los formatos NVFP4 o MXFP8 de las generaciones posteriores.

La relevancia de esta ficha radica en que demuestra una via practica para servir un modelo MoE de 26,4B en hardware de datacenter de generacion anterior (Volta, 2017) con 32 GB de HBM2, manteniendo contextos de hasta 128K tokens en una sola GPU. El contenedor ocupa 18,78 GiB (18,19 GiB de pesos principales mas 0,59 GiB de un cabezal mtp.sioq) y no incluye ningun archivo .safetensors, por lo que depende por completo del runtime gilby/TensorFold (rama sioq) compilado con Zig y CUDA 12.8.

El modelo base es un transformer con bucle iterativo de 48 visitas y mezcla de expertos, orientado a generacion de texto y conversacion. La licencia Apache 2.0 del modelo base se mantiene en este reempaquetado, lo que facilita su uso comercial. La libreria de carga es tensorfold, no transformers, lo que condiciona todo el flujo de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 48 visitas (looped MoE) |
| Parametros totales | 26,4B |
| Parametros activos | ~3,4B |
| Longitud de contexto | Hasta 131.072 tokens (128K) en TP1; 65K por GPU en 2x DP |
| Tipos de cuantizacion | SiOQ L0 (lossless) con perfil NV_SM70; decodificacion E4M3, emulacion mma.m8n8k4; drafter companero a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor SIOQ0001 v0.8.0 (shards alineados a 4 KiB); 0 archivos .safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con un bucle de 48 visitas, es decir, el mismo bloque se reutiliza iterativamente 48 veces por token, lo que explica la relacion entre 26,4B parametros totales y aproximadamente 3,4B activos. Esta estructura reduce el coste computacional por token a costa de un mayor numero de pasos secuenciales, lo que penaliza la latencia en hardware sin suficiente ancho de banda de memoria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de este reempaquetado reside en el stack SiOQ: un formato de pesos mmap de copia cero y un conjunto de kernels de cuantizacion mixta especificos para Volta. El runtime implementa emulacion convergente de Tensor Cores mma.m8n8k4 en sm_70 con reescalado de exponente sin ramificaciones y decodificacion E4M3 en tres operaciones mul.rn.f32 (archivo zig/kernels/cuda/inkling2/modelopt_decode.cuh). Ademas, se incluye un drafter especulativo companero (Inkling-2-Mini-DFlash2-SiOQ-L0-sm70, 0,92 GiB, 4 bits) que acelera la decodificacion mediante decodificacion especulativa. El perfil L0 es lossless, es decir, no degrada la precision respecto al modelo base en teoria, aunque la verificacion practica se limita al quality_suite descrito en la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 128K tokens en una sola V100-32GB).
- Razonamiento extendido: el modelo emite razonamiento extendido en items dificiles incluso con enable_thinking=false, segun la model card.
- Codigo: el conjunto de pruebas quality_suite incluye evaluacion especifica de generacion de codigo (protocolo DFlash2 Code).
- Matematicas: gsm8k 86/100 en el quality_suite de 228 items.
- Conocimiento general: mmlu 74/100 en el mismo conjunto.
- Instrucciones: 20/20 en la categoria instructions del quality_suite.
- Contexto largo: 8/8 en la categoria long_context; pruebas de agujas (needles) a 29K y 55,7K tokens con 3/3 PASS.
- Decodificacion especulativa mediante drafter companero de 4 bits.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Servicio de chat con contexto largo en hardware Volta: el modelo cabe en una unica V100-32GB con 128K tokens de contexto (26.660 MiB de VRAM), lo que permite desplegar asistentes conversacionales con historiales extensos en infraestructura de datacenter de generacion anterior sin migrar a Ampere o Hopper.
- Procesamiento de documentos largos: con 65K tokens por GPU en configuracion 2x DP (cuatro asientos concurrentes de 65K), es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no caben en ventanas de 8K o 32K.
- Generacion de codigo en pipelines internos: el modelo muestra 63,64 tok/s en decodificacion con drafter en modo Code a c=1, lo que lo hace viable para autocompletado o generacion de fragmentos en herramientas de desarrollo, siempre que se acepte la dependencia del runtime TensorFold.
- Razonamiento matematico asistido: con gsm8k 86/100 en el quality_suite, puede emplearse para resolver problemas aritmeticos de varios pasos en entornos educativos o de validacion interna, aceptando que en items dificiles emitira razonamiento extendido aunque se solicite lo contrario.
- Despliegue de alta concurrencia en 2x V100-32GB: la configuracion 2x DP escala la concurrencia 1,98x (94,36 tok/s agregados a c=4) sin sincronizaciones PCIe por token, adecuada para servir a varios usuarios simultaneos con presupuesto de hardware limitado.
- Evaluacion y benchmarking de formatos de cuantizacion: el contenedor SIOQ0001 con perfil L0 y verificacion SHA256SUMS sirve como referencia reproducible para comparar fidelidad numerica y throughput frente a otros stacks (llama.cpp, vLLM) en sm_70.
- Reproduccion de investigacion en hardware legacy: investigadores con acceso a V100 pueden ejecutar un MoE de 26,4B con contexto de 128K sin adquirir GPUs mas recientes, gracias a la emulacion de Tensor Cores y a la decodificacion E4M3 implementada en el runtime.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se midieron en V100-PCIE-32GB a 200 W con el runtime TensorFold (rama sioq).

| Metrica | TP1 (1x V100-32GB) | 2x DP (2x V100-32GB) | Notas |
|---|---:|---:|---|
| Decodificacion T=1.0 c=1 con DFlash2 (Code / Chat) | 63,64 / 54,37 tok/s | 63,64 / 54,37 por GPU | 3 semillas, top_p=1.0, top_k=20, thinking=off |
| Decodificacion simple c=1 (Code / Chat) | 48,44 / 48,36 tok/s | 48,44 / 48,36 por GPU | T=0: 48,50 / 48,77 tok/s, 21.292 MiB VRAM |
| Agregado concurrente c=4 a 200 W | 47,35 tok/s (--parallel 2) | 94,36 tok/s (1,99x) | 4 asientos de 65K entre 2 GPUs |
| Agujas en contexto largo (29K, 3 profundidades) | 3/3 PASS (1.123-1.181 tok/s, 25 s) | 3/3 PASS (identico bit a bit) | Profundidades 10/50/90%; 55,7K tambien 3/3 |
| Contexto maximo y VRAM | 65K x 2 (28.054 MiB) / 128K x 1 (26.660 MiB) | 65K x 4 / 128K x 2 | Carga en frio 36,3 s (TP1) / 38,7 s (2x DP) |
| quality_suite de 228 items (digest cb6d38c977a7) | 188/228 (82,5%) | 188/228 (82,5%) | gsm8k 86/100, mmlu 74/100, instructions 20/20, long_context 8/8 |

El autor indica que los items que alcanzan el limite de 512 tokens de quality_suite se puntuan como fallos, y que el modelo emite razonamiento extendido en items dificiles incluso con enable_thinking=false. No se han publicado resultados de MMLU, HumanEval o GSM8K completos fuera de este conjunto propio, por lo que no es posible comparar directamente con cifras oficiales de otros modelos.

## Requisitos de hardware

- VRAM estimada: 26.660 MiB para 128K de contexto en TP1; 28.054 MiB para dos asientos de 65K; 21.292 MiB en decodificacion simple a T=0.
- GPU objetivo: NVIDIA Tesla V100-PCIE-32GB (sm_70, 900 GB/s HBM2, limite de 200 W). El layout_abi NV_SM70 esta disenado especificamente para Volta.
- Configuraciones validadas: 1x V100-32GB (TP1) y 2x V100-32GB (2x DP). No se documenta soporte para otras GPUs en la informacion disponible.
- GPU consumer: no disponible; el contenedor esta compilado para sm_70 y no se indica compatibilidad con RTX 4090 (sm_89) ni con GPUs Ampere o Hopper.
- Opciones de despliegue: exclusivamente el runtime gilby/TensorFold (rama sioq), compilado con zig build -Dgpu=sm_70 -Doptimize=ReleaseFast -Dnvcc=/usr/local/cuda-12.8/bin/nvcc. No hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado.
- Drafter especulativo: unigilby/Inkling-2-Mini-DFlash2-SiOQ-L0-sm70 (0,92 GiB, --drafter-bits 4), necesario para alcanzar los 63,64 tok/s en Code.
- Latencia y throughput: 48-64 tok/s por GPU en decodificacion c=1; 94,36 tok/s agregados en 2x DP a c=4; carga en frio de 36-39 s.
- Almacenamiento: 18,78 GiB para los pesos principales mas 0,92 GiB del drafter; verificar integridad con sha256sum -c SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-SiOQ-L0-sm70 (este) | 26,4B totales / ~3,4B activos | 128K | Apache 2.0 | SIOQ0001, TensorFold (sm_70) | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / ~3,4B activos | no disponible | Apache 2.0 | safetensors, transformers | Hugging Face |
| unigilby/Inkling-2-Mini-DFlash2-SiOQ-L0-sm70 | Drafter companero (0,92 GiB) | no aplica | Apache 2.0 | SIOQ0001, TensorFold | Hugging Face |

No se dispone de datos de benchmarks comparables con otras alternativas de la misma categoria en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a la tabla de la seccion anterior.

## Limitaciones y advertencias

- Dependencia total del runtime TensorFold (rama sioq): no hay archivos .safetensors, por lo que transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar el modelo directamente.
- Hardware restringido: el layout_abi NV_SM70 esta pensado para Volta (V100). No se documenta funcionamiento en Ampere, Hopper, Ada ni en GPUs consumer.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion; el unico dato es mmlu 74/100 en un conjunto propio de 228 items.
- Razonamiento no suprimible: segun el autor, el modelo emite razonamiento extendido en items dificiles incluso con enable_thinking=false, lo que puede inflar el consumo de tokens y romper limites de longitud en produccion (items que superan 512 tokens se puntuan como fallos en quality_suite).
- Idiomas soportados no especificados: no hay informacion sobre cobertura multilingue ni sobre calidad fuera del ingles.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Tool calling, agentes y vision: no documentados; no deben asumirse en produccion.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini y del runtime TensorFold por separado.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; el proyecto es experimental y el propio autor lo presenta como un reempaquetado reproducible, no como un modelo listo para produccion a gran escala.
- Integridad: verificar siempre sha256sum -c SHA256SUMS antes de servir; un contenedor corrupto puede fallar silenciosamente en la carga mmap.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Inkling-2-Mini-SiOQ-L0-sm70
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter companero: https://huggingface.co/unigilby/Inkling-2-Mini-DFlash2-SiOQ-L0-sm70
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Repositorio TensorFold: https://github.com/gilby/TensorFold
