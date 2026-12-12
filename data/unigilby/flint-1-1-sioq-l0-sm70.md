# unigilby/Flint-1.1-SiOQ-L0-sm70

## Resumen

Flint-1.1-SiOQ-L0-sm70 es un contenedor de pesos cuantizados publicado por el usuario unigilby, derivado del modelo RecursiveSI/flint-v1.1 (a su vez repack del checkpoint oficial flint-v1.1-nvfp4). No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado en el formato propietario SiOQ0001 (Silicon-Optimized Quantization) pensado especificamente para inferencia sobre GPU NVIDIA Tesla V100-PCIE-32GB con arquitectura Volta (sm_70), una plataforma sin soporte nativo para NVFP4 ni BF16 acelerado.

El objetivo es doble: por un lado, ofrecer una ruta de despliegue funcional del modelo Flint-1.1 (un modelo MoE con capacidades de razonamiento y modo think siempre activo) en hardware Volta, que de otro modo queda fuera del soporte de los kernels modernos; por otro, preservar la fidelidad numerica del checkpoint NVFP4 original, sin perdida de bits respecto al upstream. El contenedor ocupa 21,289 GiB en dos shards alineados a 4 KiB y contiene 632 tensores, sin ficheros .safetensors.

La relevancia actual es acotada pero concreta: permite reutilizar parques de V100-32GB (una GPU de 2017 que sigue siendo abundante en entornos academicos y de laboratorio) para servir un modelo MoE de razonamiento con contexto de 262K tokens y decodificacion especulativa, mediante el motor TensorFold (rama sioq) y un drafter companion empaquetado en el mismo formato. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base RecursiveSI/flint-v1.1); empaquetado SiOQ con kernels sm_70 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base se describe como MoE) |
| Longitud de contexto | 262.144 tokens (262K), con KV Q8_g32 FlashDecode |
| Tipos de cuantizacion | Mezcla NATIVE_BF16 (16,00 bpw) y NATIVE_NVFP4 (4,50 bpw); perfil L0_LOSSLESS; drafter companion a 5,2 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor SIOQ0001 (2 shards alineados a 4 KiB, 21,289 GiB, 632 tensores, 0 ficheros .safetensors) |

## Arquitectura y entrenamiento

El modelo base Flint-1.1 es un transformer con mezcla de expertos (MoE) orientado a razonamiento, con modo think siempre activo segun la model card. No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni las etapas de alineamiento (RLHF/DPO) en la informacion proporcionada.

Lo especifico de este repositorio es la capa de empaquetado: el contenedor SiOQ0001 en perfil L0_LOSSLESS conserva 294 tensores en BF16 nativo (convertidos a FP16 al cargar en sm_70) y 338 tensores en NVFP4 nativo, sin bits perdidos respecto al checkpoint NVFP4 upstream. El motor de inferencia es TensorFold (rama sioq, modulo engines/flint_sioq), con kernels CUDA compilados con nvcc -O3 -arch=sm_70, un all-reduce TP2 sobre memoria host mapeada con formato FP16 escalado a potencias de dos (sin necesidad de P2P), atencion FlashDecode con KV cuantizada Q8_g32, y decodificacion especulativa mediante el drafter Flint-DFlash2-SiOQ-5.2bpw-sm70, emparejado criptograficamente con el target mediante drafter_target_sha256.

## Capacidades

- Generacion de texto conversacional y modo razonamiento con etiquetas think siempre activo.
- Razonamiento multi-paso (multi-step reasoning) segun la model card del modelo base.
- Generacion de codigo, incluyendo el protocolo de evaluacion "DFlash2 Code" empleado en las mediciones de rendimiento.
- Servicio compatible con API OpenAI mediante flint_openai_server.py (endpoint HTTP en el puerto configurable).
- Decodificacion especulativa con drafter companion para acelerar la generacion.
- Contexto largo verificado hasta 250K tokens en pruebas needle (3/3 a 65K, 1/1 a 250K en TP2).
- Soporte de concurrencia: hasta 4 asientos simultaneos con contexto de 32K en TP2.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Servicio de razonamiento sobre parque V100 existente: instituciones con Tesla V100-32GB pueden desplegar un modelo MoE con modo think usando TensorFold y el drafter companion, evitando migrar a GPU Ampere o superior. El rendimiento medido de 176 tok/s en decode c=1 (TP1) lo hace viable para uso interactivo.
- Analisis de documentos largos: con 262K tokens de contexto y resultados needle 3/3 a 65K, el modelo puede resumir o extraer informacion de contratos, informes o codebases completos en una sola pasada, manteniendo una unica instancia en 27,1 GiB de VRAM en TP1.
- Asistente de codigo en laboratorio: el modelo base esta orientado a codigo y el protocolo de evaluacion incluye tareas "Code"; se puede servir via API OpenAI y conectar a editores o pipelines internos, con decodificacion especulativa para reducir latencia.
- Evaluacion comparativa de cuantizacion: investigadores que estudien el impacto de formatos NVFP4/BF16 mixtos pueden usar este contenedor como referencia lossless (0 bits perdidos) frente al checkpoint original, con paridad de logits medida (KL_fp64 = 3,11e-8 en prefill).
- Despliegue multi-asiento en 2x V100: con TP2 y 4 asientos concurrentes a 32K de contexto (378,7 tok/s agregados), es adecuado para entornos de evaluacion donde varios usuarios comparten dos GPU sin P2P.
- Reproduccion de benchmarks en hardware legacy: el contenedor incluye una suite de calidad (quality_suite.py, digest cb6d38c977a7) con 228 items que permite reproducir la puntuacion de 150/228 y comparar con aceleradores modernos como Blackwell GB10.
- Prototipado de decodificacion especulativa: el emparejamiento criptografico target-drafter y los kernels sm_70 permiten estudiar el impacto del drafter en throughput sin reentrenar nada.

## Benchmarks y rendimiento

Datos medidos por el autor sobre V100-PCIE-32GB a 200 W con el drafter companion:

| Metrica | TP1 (1x V100-32GB) | TP2 (2x V100-32GB, no P2P) |
|---|---:|---:|
| Decode T=1.0 c=1 (Code / Chat) | 176,2 / 142,7 tok/s | 170,0 / 150,1 tok/s |
| Decode greedy T=0 c=1 (Plain / DFlash2 Code) | 168,95 / 172,98 tok/s | 172,68 / 190,75 tok/s |
| Decode concurrente c=4 (suma) | 365,5 tok/s | 378,7 tok/s |
| Prefill frio pp2K / pp8K | 4.718,2 / 4.012,4 tok/s | 5.161,0 / 4.686,9 tok/s |
| Needle 65K / 250K | 3/3 (1.444 tok/s) / 3/3 (447 tok/s) | 3/3 (2.115 tok/s) / 1/1 (702 tok/s) |
| Carga fria del modelo (32K/c=4) | 7,39 s (25.794 MiB VRAM) | 8,06 s (13.916 / 13.180 MiB VRAM) |
| quality_suite.py (228 items) | 150/228 (65,8%) | 150/228 (65,8%) |
| Paridad de logits TP1 vs TP2 | — | KL_fp64 = 3,11e-8 (prefill) / 1,49e-5 (step) |

Nota del autor: la suite impone un limite fijo de 512 tokens por item y el modelo tiene think siempre activo, por lo que los items que agotan el presupuesto dentro de las etiquetas think se puntuan como fallo; el autor senala que TP2 (148/228) iguala o supera a Blackwell GB10 (147/228). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25.794 MiB en TP1 para contexto 32K con c=4; 27,1 GiB para un asiento con 262K de contexto; 13.916 / 13.180 MiB por GPU en TP2.
- GPU objetivo: NVIDIA Tesla V100-PCIE-32GB (sm_70, HBM2 a 900 GB/s, limite de 200 W). Configuraciones TP1 (una GPU) y TP2 (dos GPU, PCIe Gen3 sin P2P).
- No cabe en GPU consumer: el contenedor requiere 21,289 GiB solo de pesos y kernels sm_70 especificos; no hay soporte para RTX 4090, A100 ni H100 en este empaquetado.
- Despliegue: exclusivamente mediante TensorFold (rama sioq, engines/flint_sioq), compilando libflint_sioq_sm70.so con nvcc -O3 -arch=sm_70 y sirviendo con flint_openai_server.py. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 142,7 a 190,75 tok/s segun configuracion; prefill de 4.012 a 5.161 tok/s; carga fria de 7,39 a 8,06 s gracias al mmap zero-copy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-1.1-SiOQ-L0-sm70 | no disponible (MoE) | 262K | SIOQ0001 / V100 sm_70 | Apache 2.0 | Hugging Face |
| RecursiveSI/flint-v1.1 (base) | no disponible (MoE) | no disponible | BF16 / NVFP4, GPU modernas | no disponible en la informacion | Hugging Face |
| Flint-DFlash2-SiOQ-5.2bpw-sm70 (drafter) | no disponible | no disponible | SIOQ0001 / V100 sm_70 | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar ni de especificaciones del modelo base que permitan una comparacion cuantitativa con alternativas de la misma categoria; la unica referencia de rendimiento publicada es la comparacion cualitativa con Blackwell GB10 en la suite de calidad (147/228).

## Limitaciones y advertencias

- Ambito de hardware muy restringido: solo funciona en V100-32GB (sm_70) con el motor TensorFold; no es portable a otras GPU sin reempaquetado.
- Requiere compilar manualmente la libreria CUDA y clonar dos repositorios (TensorFold rama sioq y sioq); no hay instalacion via pip ni integracion con frameworks estandar.
- El modo think esta siempre activo, lo que incrementa el consumo de tokens y puede agotar limites de generacion en tareas simples.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de robustez publicadas en la informacion disponible.
- Idiomas soportados no especificados; el comportamiento multilingue no esta verificado.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 cubre el empaquetado, pero el modelo base declara su propia licencia que no se detalla en la informacion proporcionada; conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- El drafter companion es imprescindible para alcanzar los rendimientos publicados y debe descargarse por separado.
- La puntuacion de calidad (150/228) esta medida con un limite artificial de 512 tokens por item, lo que infravalora el modelo en tareas que requieren razonamiento largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm70
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Checkpoint NVFP4 oficial: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Drafter companion: https://huggingface.co/unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm70
- Motor TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Repositorio sioq: https://github.com/gilby/sioq
