# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una versión cuantizada de meta-llama/Llama-3.1-8B publicada por Xylolabs, orientada específicamente a las NPU Tensix de Tenstorrent (Wormhole y Blackhole). Los pesos se almacenan como tiles Tensix empaquetados, con una precisión por carpeta: en la variante BFP4, atención y gate/up del MLP usan `bfloat4_b`, la proyección down del MLP usa `bfloat8_b` y el resto permanece en `bf16`.

El modelo resuelve el problema de ejecutar un LLM de 8B en hardware Tensix con memoria y ancho de banda limitados, reduciendo el tamaño empaquetado a 6,985 GB (frente a 9,535 GB de la variante BFP8) con una divergencia media de KL de 0,03860 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano. Es relevante porque demuestra que la cuantización en bloque de formato `bfloat4_b`/`bfloat8_b` puede combinarse con kernels nativos de Tenstorrent (tt-metal, ttNN, tt-forge) manteniendo coherencia numérica frente a transformers en decodificación greedy.

La arquitectura subyacente es la de Llama 3.1 8B (transformer decoder-only denso), con 8.000 millones de parámetros y una ventana de contexto de 128.000 tokens según la model card del modelo base; la ficha no aporta métricas adicionales de entrenamiento propias más allá de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1 8B) con pesos empaquetados en tiles Tensix |
| Parametros totales | 8.000 millones (modelo base Llama-3.1-8B); recuento de parámetros del repo sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (según Llama 3.1 8B; no se indica variación en la model card de la cuantización) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención y MLP gate/up), `bfloat8_b` (MLP down), `bf16` (resto); carpeta alternativa BFP8 con `bfloat8_b` en atención y MLP |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español, tailandés (según metadatos de la model card) |
| Licencia | Llama 3.1 Community License y Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B, un transformer decoder-only denso con 8.000 millones de parámetros. Xylolabs no reentrena el modelo: aplica cuantización en bloque (block floating point) y reorganiza los pesos en tiles Tensix para su ejecución en tt-metal/ttNN/tt-forge. En la carpeta `bfp4-packed/`, las proyecciones de atención y las proyecciones gate y up del MLP se almacenan en `bfloat4_b`, la proyección down del MLP en `bfloat8_b` y el resto en `bf16`. La carpeta `bfp8-packed/` usa `bfloat8_b` para atención y MLP completo, con el resto en `bf16`.

La model card reporta una divergencia media de KL de 0,03860 para BFP4 y 0,00095 para BFP8, medida sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano. En Blackhole, la decodificación greedy de 32 tokens con 1 chip, 2 chips y BFP4 con 4 chips coincide con transformers (32/32) con un PCC mínimo por capa de 0,999978. No se detallan en la información disponible el número de tokens de entrenamiento original, la composición del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva en inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (idiomas declarados en la model card).
- Razonamiento y conocimiento general heredados de Llama 3.1 8B (no se aportan benchmarks propios de la cuantización).
- Generación de código y matemáticas como capacidades del modelo base.
- Soporte de tool calling y function calling según las capacidades de Llama 3.1 8B (no verificado específicamente para esta versión empaquetada).
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante `tensix-runner`, con trazado de ejecución (`--trace`).
- Desempaquetado a BF16 para inspección o ejecución fuera de Tenstorrent con `tensix-bfp-gptq`.
- Integración con oTensix bajo el nombre corto `llama3.1-base:8b`.
- Decodificación explicativa especulativa (MTP) desactivada en las mediciones publicadas; no se reporta soporte activo en esta versión.

## Casos de uso

- Inferencia de bajo consumo en NPU Tensix: desplegar un LLM de 8B en Blackhole o Wormhole con 1 a 4 chips y un consumo medido entre 79,8 W y 236,7 W según configuración, adecuado para entornos con restricciones de potencia (1,101 J/token en BFP4 a 1 chip).
- Servicio de chat en inglés con contexto medio: aprovechar los 128.000 tokens de contexto del modelo base para conversaciones multi-turno, siempre que el hardware Tensix soporte la ventana completa.
- Prototipado de pipelines de cuantización BFP: usar `bfp4-packed/` frente a `bfp8-packed/` para comparar calidad (KL 0,03860 vs 0,00095) y rendimiento (hasta 124,96 tok/s en 4 chips) antes de fijar una precisión de producción.
- Investigación en hardware: ejecutar kernels `tensix-kernels` con `tensix-runner` para validar trazado de ejecución y reproducibilidad frente a transformers (32/32 tokens coincidentes).
- Aplicaciones multilingües en idiomasdeclarados (español, francés, alemán, italiano, portugués, hindi, tailandés) para traducción o asistencia, dentro de las limitaciones del modelo base.
- Despliegue en entornos integrados con oTensix: usar el alias `llama3.1-base:8b` para pruebas de integración y benchmarking de la pila Tenstorrent.
- Validación de compatibilidad y rendimiento en Wormhole y Blackhole: medir pp512, tg128 y d4096 con los valores publicados (por ejemplo, 2.767,92 tok/s de pp512 y 57,48 tok/s de tg128 en un Blackhole p300c con BFP4).

## Benchmarks y rendimiento

Rendimiento en Blackhole p300c (límite de placa de 180 W, batch 1, decodificación trazada simple, MTP desactivada, TT-NN 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| bfp8-packed | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| bfp4-packed | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| bfp8-packed | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| bfp4-packed | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| bfp8-packed | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Calidad de cuantización:

| Variante | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| bfp4-packed | 6,985 | 0,03860 |
| bfp8-packed | 9,535 | 0,00095 |

La KL cubre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano (texto plano). No se publican resultados propios de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), ejecución mediante `tensix-runner` y kernels `tensix-kernels` (etiqueta v0.4.0).
- Tamaño de pesos empaquetados: 6,985 GB para `bfp4-packed/` y 9,535 GB para `bfp8-packed/`; el repositorio completo ocupa 14,4 GB.
- Configuraciones medidas: Blackhole p300c con 1, 2 y 4 chips y límite de placa de 180 W.
- Consumo: 79,8 W (1 chip, BFP4), 139,3 W (2 chips, BFP4) y 236,7 W (4 chips, BFP4); BFP8 entre 84,4 W y 224,1 W.
- Eficiencia: 1,101 J/token a 1 chip en BFP4; 1,564 J/token a 1 chip en BFP8; hasta 2,147 J/token a 4 chips en BFP8.
- Throughput: tg128 de 57,48 tok/s (1 chip BFP4) hasta 118,14 tok/s (4 chips BFP4); pp512 de 2.767,92 tok/s (1 chip BFP4) hasta 8.649,45 tok/s (4 chips BFP4).
- No hay datos publicados sobre ejecución en GPU consumer (RTX 4090 ni similares); el formato empaquetado está pensado para Tensix y requiere desempaquetado a BF16 con `tensix-bfp-gptq` para otros backends.
- Opciones de despliegue: `tensix-runner`, `tensix-kernels`, oTensix (alias `llama3.1-base:8b`) y `transformers` tras desempaquetado. No se reportan vLLM, llama.cpp, Ollama ni TGI para el formato empaquetado.
- Primera ejecución: compila los kernels y tarda más que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8 | 8B (cuantizado BFP4/BFP8) | 128.000 tokens (base) | Tensix (Wormhole, Blackhole) | Llama 3.1 Community License | Hugging Face (11 descargas) |
| Xylolabs/Llama-3.1-8B-Tensix-BFP8 (carpeta `bfp8-packed/`) | 8B (BFP8) | 128.000 tokens (base) | Tensix | Llama 3.1 Community License | Incluida en este repositorio |
| meta-llama/Llama-3.1-8B | 8B BF16 | 128.000 tokens | GPU/NPU genéricos | Llama 3.1 Community License | Hugging Face |
| Alternativas cuantizadas de 8B en formato GGUF (no listadas en la información) | No disponible | No disponible | GPU/CPU | Variable | No disponible |

No se han publicado comparativas frente a otros modelos de 8B en la información disponible; las únicas referencias directas son el modelo base y la variante BFP8 del mismo repositorio.

## Limitaciones y advertencias

- La cuantización BFP4 introduce divergencia numérica (KL media 0,03860 frente a 0,00095 de BFP8); puede degradar tareas sensibles a precisión como matemáticas o generación de código.
- El formato de pesos es específico de Tensix; fuera de Tenstorrent es necesario desempaquetar a BF16, lo que aumenta el tamaño a niveles de un modelo de 8B en BF16.
- Las mediciones de rendimiento son de batch 1 y decodificación trazada simple con MTP desactivada; el throughput en batch mayor o con MTP podría diferir.
- La primera ejecución compila kernels y aumenta la latencia de arranque.
- El modelo hereda sesgos y riesgos de alucinación de Llama 3.1 8B; no se han publicado evaluaciones de seguridad específicas de esta versión cuantizada.
- La ventana de contexto de 128.000 tokens corresponde al modelo base; no se detalla en la model card si la ejecución en Tensix soporta la ventana completa ni su coste de memoria.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: el uso comercial está permitido bajo sus condiciones, que incluyen restricciones para empresas con más de 700 millones de usuarios mensuales activos.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- Uso limitado a los idiomas declarados (en, de, fr, it, pt, hi, es, th); el rendimiento en otros idiomas puede ser insuficiente.
- Número de descargas muy bajo (11) y ausencia de validación independiente a fecha de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (etiqueta v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Prompt de inicio rápido (agentes): https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- BENCHMARKS.md: ./BENCHMARKS.md (dentro del repositorio)
- Licencia Llama 3.1: LICENSE (dentro del repositorio)
- Acceptable Use Policy: USE_POLICY.md (dentro del repositorio)
- NOTICE (modificaciones): NOTICE (dentro del repositorio)
