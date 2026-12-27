# Xylolabs/AREX-2-Tensix-BFP4

## Resumen

AREX-2-Tensix-BFP4 es una cuantización del modelo multimodal BAAI/AREX-2 (a su vez un ajuste fino para agentes de Qwen/Qwen3.8-27B) realizada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El formato emplea bloques de punto flotante (block floating point) con precisión `bfloat4_b` en atención, DeltaNet y MLP, `bfloat8_b` en la cabeza LM y `bf16` en el resto, lo que reduce el peso empaquetado a 18,572 GB frente a los 31,927 GB de la variante BFP8.

La relevancia de esta ficha radica en que combina un modelo de 27B con cuantización agresiva a 4 bits por bloque y un stack de ejecución propietario (tt-metal, TT-NN, tensix-runner) para hardware no-GPU, con métricas publicadas de latencia, potencia y divergencia KL. Es un caso poco habitual de publicación de pesos cuantizados orientados a aceleradores específicos y no a GPU de consumo.

El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de imagen y texto. No obstante, la model card no detalla la arquitectura del codificador visual ni el tamaño exacto del modelo base más allá de la referencia a Qwen3.8-27B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con DeltaNet y capas de atención y MLP (base BAAI/AREX-2, ajuste de Qwen/Qwen3.8-27B); no se detalla más |
| Parametros totales | no disponible (el recuento de parámetros del repositorio no está verificado; el modelo base se referencia como Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención, DeltaNet, MLP), `bfloat8_b` (cabeza LM), `bf16` (resto); carpetas `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | no disponible (la evaluación KL incluye WikiText-2 en inglés y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix; desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo parte de BAAI/AREX-2, descrito como un ajuste fino para agentes de Qwen/Qwen3.8-27B. La model card menciona explícitamente capas de atención, DeltaNet y MLP, lo que indica una arquitectura híbrida que combina atención con DeltaNet (un mecanismo de estado lineal o recurrentes lineal). No se proporcionan detalles sobre el número de capas, dimensiones, cabezas, datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La contribución técnica de esta versión es la cuantización a bloques de punto flotante (BFP) y el empaquetado en tiles Tensix con una precisión por carpeta. Se publica la divergencia KL media frente a BF16, calculada sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat: 0,03640 para BFP4 y 0,00082 para BFP8. También se indica que la decodificación greedy de 32 tokens coincide 32/32 con `transformers` en todas las filas medidas, con un PCC por capa mayor o igual a 0,999972, lo que sugiere que la cuantización no rompe la fidelidad de la inferencia.

## Capacidades

- Generación de texto en modo plano y con plantilla de chat.
- Procesamiento de entradas de imagen y texto (pipeline `image-text-to-text`); en Blackhole el modo con imagen requiere `tensix-runner` v0.2.0 o superior.
- Ajuste fino orientado a agentes, según la descripción del modelo base BAAI/AREX-2.
- Ejecución sobre NPU Tensix (Wormhole y Blackhole) mediante tt-metal, TT-NN y tensix-runner.
- Decodificación multi-token (MTP) contemplada en el stack, aunque las métricas publicadas son con MTP desactivado.
- Soporte multi-chip (mediciones con 1, 2 y 4 chips en Blackhole).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, matemáticas, código ni audio de forma explícita.

## Casos de uso

- Inferencia de agentes en infraestructura Tenstorrent: el modelo está pensado para ejecutarse en Wormhole o Blackhole con tensix-runner, de modo que un despliegue de agentes puede prescindir de GPU y medir consumo eléctrico por token.
- Servicio de chat multimodal en entornos de bajo consumo: con la variante BFP4 y dos chips Blackhole se obtienen 33,58 tokens/s en régimen estable con 143,4 W, un perfil adecuado para asistentes internos con requisitos de potencia estrictos.
- Evaluación de cuantización a 4 bits: la publicación de la KL media (0,03640) y de la coincidencia greedy 32/32 permite usar este checkpoint como referencia para comparar esquemas de compresión en modelos de 27B.
- Implantación en clústeres TT-QuietBox 2: la escalabilidad medida de 1 a 4 chips (de 22,08 a 52,70 tokens/s en régimen estable con BFP4) sirve para dimensionar servicios que crecen por agregación de tarjetas en lugar de por sustitución de GPU.
- Prototipado de pipelines image-text-to-text sobre aceleradores no-GPU: el soporte de `--image` en tensix-runner v0.2.0 permite validar flujos multimodales en hardware Tensix antes de llevarlos a producción.
- Investigación en formatos block floating point: las carpetas BFP4 y BFP8, junto con el desempaquetado a BF16 mediante tensix-bfp-gptq, facilitan reproducir el impacto de la precisión por bloque en la perplejidad y la divergencia de salida.
- Banco de pruebas de eficiencia energética: las métricas en J/tok (3,529 para un chip BFP4; 6,869 para cuatro chips BFP8) permiten comparar coste energético por token frente a despliegues en GPU.

## Benchmarks y rendimiento

La model card no publica benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí publica fidelidad de cuantización y rendimiento de inferencia en Blackhole (TT-QuietBox 2, límite de placa de 180 W, batch 1, decodificación trazada sin MTP).

| Carpeta | Chips | pp512 | tg128 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |
| `bfp8-packed/` | 2 | 1.348,05 | 23,17 | 22,89 | 24,03 | 148,3 | 6,171 |
| `bfp8-packed/` | 4 | 2.017,04 | 37,83 | 36,58 | 40,35 | 277,1 | 6,869 |

Métricas de fidelidad de la cuantización:

| Carpeta | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 18,572 | 0,03640 |
| BFP8 (`bfp8-packed/`) | 31,927 | 0,00082 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. Las mediciones de rendimiento corresponden a `tensix-runner` del 15 al 18 de diciembre de 2026 y `tensix-kernels` del 14 al 17 de diciembre de 2026 sobre TT-NN 0.83.0.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el modelo se ejecuta en NPU Tensix, no en GPU. El peso empaquetado ocupa 18,572 GB en BFP4 y 31,927 GB en BFP8.
- GPU recomendadas: no disponible; el stack objetivo (tt-metal, TT-NN, tensix-runner, tensix-kernels) está orientado a Tenstorrent Wormhole y Blackhole.
- ¿Cabe en GPU de consumo? No se documenta soporte para GPU; el checkpoint está empaquetado como tiles Tensix y requiere desempaquetado a BF16 para su uso fuera de ese stack.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) y `tensix-bfp-gptq` para desempaquetar a BF16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Hardware medido: Blackhole p300c con límite de placa de 180 W, configuraciones de 1, 2 y 4 chips (TT-QuietBox 2). También se cita compatibilidad con Wormhole.
- Latencia y throughput: 21,45 tokens/s (tg128) con un chip BFP4, hasta 45,73 tokens/s con cuatro chips BFP4 y 37,83 tokens/s con cuatro chips BFP8; prefill pp512 entre 1.008,12 y 2.017,04 tokens/s según configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tensix-BFP4 | no disponible (base Qwen3.8-27B) | no disponible | Apache 2.0 | Hugging Face, 29 descargas | Cuantización BFP4 para Tensix; KL media 0,03640 |
| Xylolabs/AREX-2-Tensix-BFP8 (carpeta `bfp8-packed/`) | no disponible | no disponible | Apache 2.0 | Incluida en el mismo repo | KL media 0,00082; 31,927 GB empaquetados |
| BAAI/AREX-2 | no disponible | no disponible | Apache 2.0 (según el repo derivado) | Hugging Face | Modelo base multimodal, ajuste de agentes sobre Qwen3.8-27B |
| Qwen/Qwen3.8-27B | 27B (según la denominación) | no disponible | no disponible | Hugging Face | Modelo original del que deriva AREX-2 |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia de 0,03640 de KL media frente a BF16, muy superior a la de BFP8 (0,00082); para tareas sensibles conviene evaluar BFP8 o el modelo base.
- El rendimiento con cuatro chips BFP8 (2.017,04 en pp512) supera al de cuatro chips BFP4 (1.785,25), por lo que BFP4 no es siempre la opción más rápida pese a ocupar menos memoria.
- El consumo por token empeora al escalar en chips: 3,529 J/tok con un chip BFP4 frente a 5,020 J/tok con cuatro.
- Los pesos están empaquetados como tiles Tensix; fuera de ese stack es necesario desempaquetar a BF16 mediante tensix-bfp-gptq, lo que anula el ahorro de memoria.
- Las métricas publicadas son con batch 1 y sin MTP; no hay datos de throughput con lotes mayores.
- No se documentan idiomas soportados, longitud de contexto, sesgos, tasas de alucinación ni comportamiento de tool calling; la evaluación de idiomas se limita a inglés y coreano.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; es necesario conservar los avisos correspondientes en redistribuciones.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El propio autor advierte de que el recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño o VRAM.
- La model card contiene un ejecutable de inicio rápido con instrucciones para agentes de código; debe tratarse como contenido de referencia y revisarse antes de ejecutarlo en un entorno propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4
- Modelo base BAAI/AREX-2: https://huggingface.co/BAAI/AREX-2
- Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/arex-2-tenstorrent-tensix/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4/blob/main/BENCHMARKS.md
