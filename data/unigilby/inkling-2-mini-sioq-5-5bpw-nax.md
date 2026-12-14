# unigilby/Inkling-2-Mini-SiOQ-5.5bpw-nax

## Resumen

Inkling-2-Mini-SiOQ-5.5bpw-nax es una cuantizacion optimizada para Apple Silicon del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario unigilby. No se trata de un modelo entrenado desde cero, sino de un reempaquetado en el formato propietario SiOQ (Silicon-Optimized Quantization) disenado especificamente para Apple M5 Pro con 64 GB de memoria unificada y Metal 4.1 NAX. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de vision (pipeline image-text-to-text) y un total de 26.389B parametros segun la model card.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de gran tamano en hardware de consumo Apple con un peso efectivo de 5.52 bits por parametro, ocupando 16.97 GiB en disco y cargandose en 10.4 segundos mediante mmap alineado a 16 KiB. El autor reporta decodificacion de 60.65 tok/s en codigo y 47.58 tok/s en chat (a T=1.0, c=1) sobre M5 Pro, ademas de soporte para contexto de 262.144 tokens con 4 sesiones concurrentes en 41.56 GiB de RAM cableada.

La ficha se centra en los datos verificables publicados por el autor. Cualquier especificacion no incluida en la informacion disponible se marca explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con encoder de vision; formato de pesos SiOQ |
| Parametros totales | 26.389B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), hasta 4 sesiones concurrentes |
| Tipos de cuantizacion | SiOQ 5.52 bpw efectivos; tronco denso Q6_g64; expertos MoE en NVFP4/MXFP8 (ModelOpt upstream); KV cache Q8_g32 Global-8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .sioq (SIOQ0001, 3 shards page-aligned a 16 KiB); sin archivos .safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con modulo de vision, segun los tags del repositorio (moe, vision, image-text-to-text). Esta publicacion no entrena el modelo: reempaqueta los pesos del checkpoint upstream (revision ed40e7da625f594fc9c4990f5f66be24873c22d7) en el contenedor SiOQ0001. La receta de precision combina un tronco denso Q6_g64 para los 145 tensores de model-00000.sioq con los expertos MoE enrutados, el MTP y el encoder de vision conservados sin perdida en su cuantizacion original ModelOpt NVFP4/MXFP8, reempaquetados en model-00001.sioq y model-00002.sioq.

La innovacion tecnica principal es el formato SiOQ: mmap de copia cero alineado a 16 KiB, cache de prefijo KV en disco (.sioq-kv) con recarga en 12,90 ms para 4K, y decodificacion especulativa mediante el drafter upstream incoai/Inkling-2-Mini-DFlash2 cuantizado en tiempo de ejecucion a 4 bits. El autor reporta paridad greedy de 0 bytes frente al modelo sin especulacion y divergencia KL de 0,002431 con 97,89% de acuerdo top-1 frente al modelo oficial en 95 posiciones. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: 85/100 en GSM8K segun la suite de calidad del autor.
- Conocimiento general: 70/100 en MMLU en la misma suite.
- Vision: pipeline image-text-to-text con encoder multimodal; el autor reporta "Vision PASS" en sus gates de validacion.
- Contexto largo: 256K tokens verificados con 3/3 needles en pruebas de recuperacion.
- Decodificacion especulativa con drafter DFlash2 (paridad greedy reportada).
- Cache de prefijo KV en disco para reanudacion de sesiones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la model card menciona que el modelo base emite razonamiento extendido incluso con thinking desactivado en items dificiles.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato SiOQ y el servidor TensorFold permiten servir el modelo en un M5 Pro de 64 GB con carga en 10,4 s, sin GPU dedicada ni CUDA, lo que lo hace adecuado para desarrolladores que trabajan exclusivamente en macOS.
- Analisis de documentos largos con vision: con 262.144 tokens de contexto y encoder visual, se puede introducir documentacion extensa con imagenes y hacer preguntas sobre ella en una sola sesion.
- Asistentes conversacionales multi-sesion: el soporte de 4 sesiones concurrentes en 41,56 GiB y la cache de prefijo KV en disco permiten mantener varios hilos de conversacion con reanudacion rapida (12,90 ms para 4K).
- Prototipado de pipelines multimodales: al ser un checkpoint Apache-2.0 con vision y contexto largo, sirve para validar flujos image-text-to-text antes de desplegar en infraestructura mayor.
- Evaluacion de cuantizacion: la publicacion incluye metricas de KL y acuerdo top-1 frente al modelo oficial, lo que la convierte en referencia para estudiar el impacto de cuantizaciones de 5,5 bpw en modelos MoE multimodales.
- Generacion de codigo asistida en local: el autor reporta 60,65 tok/s en decodificacion de codigo, suficiente para autocompletado y generacion interactiva en el editor sin salir del portatil.
- Investigacion en eficiencia de memoria: el formato mmap de copia cero y la gestion de KV cuantizada son utiles para estudiar tecnicas de reduccion de huella de memoria en inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Apple M5 Pro (64 GB, Metal 4.1 NAX) con `--parallel 4 --context 262144 --vision` y drafter DFlash2 a 4 bits:

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion T=1.0, c=1 (codigo / chat) | 60,65 / 47,58 tok/s | 3 semillas, thinking off |
| Decodificacion greedy T=0 con especulacion (codigo / chat) | 60,94 / 49,66 tok/s | Paridad greedy 0 bytes |
| Prefill en frio (pp2K) | 1.038,4 tok/s | +8,5% via matmul2d NAX |
| Carga en frio del modelo | 10,4 s | mmap alineado a 16 KiB |
| Recarga de prefijo KV en disco (4K) | 12,90 ms | Snapshot Q8 de 274,3 MiB |
| Suite de calidad (228 items, T=0) | 181/228 (79,4%) | 34 items truncados a 512 tokens |
| GSM8K | 85/100 (98,8% de completados) | |
| MMLU | 70/100 (87,5% de completados) | |
| Instrucciones | 18/20 (90,0%) | |
| Contexto largo | 8/8 (100,0%) | |
| Divergencia KL vs modelo oficial | 0,002431 | 97,89% acuerdo top-1 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en benchmarks estandar (MMLU, HumanEval, GSM8K) en formato de tabla comparativa; las cifras anteriores son las reportadas por el autor en su propia suite.

## Requisitos de hardware

- VRAM/RAM: 16,97 GiB de pesos en disco; el autor usa INKLING2_LOAD_LIMIT_GB=54 y reporta 41,56 GiB de RAM cableada para 4 sesiones de 262.144 tokens con KV Q8.
- GPU objetivo: Apple M5 Pro con 64 GB de memoria unificada y Metal 4.1 NAX. El formato esta disenado para esa ISA; no se garantiza funcionamiento en otras generaciones de Apple Silicon.
- GPU de consumo: si, en Apple Silicon de gama alta con memoria unificada suficiente; no aplica a GPUs NVIDIA/AMD (no hay pesos .safetensors ni GGUF en este repositorio).
- Despliegue: servidor tensorfold-native del repositorio gilby/TensorFold (rama sioq), compilado con Zig 0.17.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este formato.
- Latencia y throughput: 60,65 tok/s en codigo y 47,58 tok/s en chat a T=1.0; 1.038,4 tok/s de prefill; 10,4 s de carga en frio.
- Drafter opcional: incoai/Inkling-2-Mini-DFlash2 (0,922 GiB BF16) cuantizado a 4 bits en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Inkling-2-Mini-SiOQ-5.5bpw-nax | 26,389B (MoE) | 262.144 | .sioq | Apache-2.0 | Apple M5 Pro 64 GB |
| thinkingmachines/Inkling-2-Mini (base) | 26,389B (MoE) | no disponible | safetensors | Apache-2.0 | GPU generica |
| incoai/Inkling-2-Mini-DFlash2 | no disponible (drafter) | no disponible | BF16 | Apache-2.0 | Complemento de decodificacion especulativa |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores (por ejemplo, alternativas MoE multimodales de tamano similar). Los datos de la tabla se limitan a las variantes del propio modelo base.

## Limitaciones y advertencias

- El formato .sioq es propietario y solo se sirve con TensorFold; no es compatible con ecosistemas estandar como transformers, vLLM o llama.cpp.
- La optimizacion esta atada a Apple M5 Pro y Metal 4.1 NAX; el rendimiento en otros chips Apple no esta verificado.
- La suite de calidad reporta 79,4% bruto porque 34 items dificiles agotaron el limite de 512 tokens emitiendo razonamiento extendido pese a solicitar thinking off; la cifra de completados es 93,3%, pero el comportamiento de razonamiento no suprimible es un caveat para produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor solo reporta divergencia KL frente al modelo oficial, no tasas de factualidad.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo base subyacente.
- El repositorio tiene 34 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es practicamente nula.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del artefacto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Inkling-2-Mini-SiOQ-5.5bpw-nax
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Servidor TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
