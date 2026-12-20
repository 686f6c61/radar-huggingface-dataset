# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-7B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: hereda la arquitectura y los pesos de Qwen2.5-7B y los reempaqueta en "tiles" Tensix con formatos de bloque en coma flotante (block floating point, BFP), concretamente `bfloat4_b` y `bfloat8_b`, de modo que la inferencia pueda ejecutarse sobre la pila de software tt-metal/ttnn/tt-forge en lugar de GPUs.

El repositorio ofrece dos variantes empaquetadas: `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`, 6,269 GB) y `bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en `bf16`, 9,121 GB). La variante BFP4 mantiene una divergencia media de KL de 0,05152 frente a BF16, mientras que BFP8 baja a 0,00133, ambas medidas sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

Su relevancia es de nicho pero clara: permite desplegar un modelo de 7B en hardware Tenstorrent con cuantizacion especifica para la arquitectura Tensix, con metricas de rendimiento y consumo publicadas por el autor (hasta 100,76 tok/s en decodificacion sostenida con 4 chips Blackhole en BFP4). El modelo base Qwen2.5-7B es un transformer denso de 7.610 millones de parametros con 131.072 tokens de contexto nativo y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda Qwen2.5-7B); pesos empaquetados en tiles Tensix con block floating point |
| Parametros totales | 7.610 millones (modelo base Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Qwen2.5-7B) |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`; BFP8: atencion y MLP `bfloat8_b`, resto `bf16` |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen2.5-7B soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); conversion a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es una cuantizacion post-entrenamiento (GPTQ con formatos block floating point) de Qwen/Qwen2.5-7B, un transformer denso con atencion por grupos (GQA), RoPE, RMSNorm y SwiGLU. Los pesos se reorganizan en tiles nativos de Tensix y se empaquetan con una precision distinta por bloque de capas: el MLP es el modulo mas agresivamente cuantizado en la variante BFP4 (`bfloat4_b`), mientras que la atencion se mantiene en `bfloat8_b` y las capas restantes (embeddings, norm, cabeza de salida) permanecen en `bf16`.

La cuantizacion se ha calibrado con GPTQ y evaluado con divergencia KL frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano. El autor reporta que la decodificacion greedy de 32 tokens coincide con `transformers` (32/32 en 1 chip y en TP4, 31+1/32 en TP2) con una PCC minima por capa de 0,999806. El despliegue se realiza con `tensix-runner` sobre TT-NN 0,83.0 y kernels Tensix especificos, con soporte de paralelismo tensorial (TP2 y TP4 con `FABRIC_1D_RING`).

## Capacidades

- Generacion de texto en ingles, con las capacidades heredadas de Qwen2.5-7B (razonamiento, codigo, matematicas).
- Instrucciones y conversacion multi-turno (el modelo base Qwen2.5-7B esta ajustado para seguir instrucciones).
- Generacion de codigo en lenguajes habituales (Python, C++, Java, JavaScript, etc., segun el modelo base).
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos.
- Generacion estructurada (JSON) y soporte de tool calling/function calling heredado del modelo base.
- Capacidades multilingues limitadas por la model card a ingles, aunque el modelo base Qwen2.5-7B soporta mas de 29 idiomas.
- No incluye vision, audio ni modo de razonamiento explicito (etiquetas think) en esta version.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un LLM de 7B en aceleradores Wormhole o Blackhole sin GPU, usando `tensix-runner` y los kernels Tensix. Adecuado por el empaquetado nativo en tiles y las metricas de rendimiento publicadas.
- Servicio de chat en ingles con contexto largo: conversaciones multi-turno de hasta 131.072 tokens, util para asistentes sobre documentacion extensa o historiales largos.
- Generacion de codigo en pipelines internos: el modelo base soporta tool calling y generacion de codigo; se puede integrar en flujos de CI/CD o asistentes de desarrollo que corran sobre infraestructura Tenstorrent.
- Analisis de documentos largos: resumen y extraccion de informacion sobre contratos, informes o articulos que superen la ventana tipica de 8K-32K tokens.
- Prototipado de investigacion en eficiencia energetica: el autor publica consumo (70,3 W en 1 chip BFP4, 214,7 W en 4 chips) y energia por token (1,206 J/tok en 1 chip), lo que permite estudios de coste energetico por inferencia.
- Evaluacion de cuantizacion BFP: comparar BFP4 frente a BFP8 en tareas reales usando la metrica KL publicada y la coincidencia greedy con `transformers`.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 ocupa 6,269 GB empaquetada, lo que reduce el espacio frente a los ~15 GB en BF16 del modelo base.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0,83.0):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

Calidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,05152 |
| `bfp8-packed/` | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No esta pensado para GPU convencional en su formato empaquetado.
- Memoria: 6,269 GB para `bfp4-packed/` y 9,121 GB para `bfp8-packed/` en disco; el espacio en memoria del dispositivo depende de la configuracion de tiles y del numero de chips.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2) con TP1, TP2 y TP4.
- No cabe en GPU de consumo en formato nativo Tensix; para GPU habria que usar el modelo base Qwen2.5-7B en BF16 (~15 GB) o una cuantizacion GGUF/AWQ equivalente.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) con kernels Tensix; unpack a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (hasta 100,76 tok/s sostenidos con 4 chips en BFP4; 58,27 tok/s con 1 chip).
- Consumo: 70,3 W (1 chip BFP4) a 229,8 W (4 chips BFP8), con 1,206 a 2,575 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Tenstorrent-Tensix (BFP4/BFP8) | 7,61B | 131.072 | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) | Hugging Face, 64 descargas |
| Qwen/Qwen2.5-7B (base) | 7,61B | 131.072 | Apache 2.0 | GPU (CUDA), CPU | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct-GGUF (cuantizaciones comunitarias) | 7,61B | 131.072 | Apache 2.0 | CPU, GPU consumer via llama.cpp | Hugging Face |
| Llama-3.1-8B | 8,03B | 131.072 | Llama 3.1 Community License | GPU, CPU | Hugging Face |

La diferencia clave frente a las alternativas es el backend: esta version solo es directamente ejecutable sobre Tensix. En calidad, la variante BFP8 es practicamente indistinguible de BF16 (KL 0,00133), mientras que BFP4 introduce una divergencia mayor (KL 0,05152) a cambio de reducir el tamano a 6,269 GB y aumentar el throughput.

## Limitaciones y advertencias

- Modelo de nicho: requiere hardware Tenstorrent Tensix y la pila `tensix-runner`/TT-NN; no es directamente utilizable en GPU o CPU sin desempaquetar a BF16.
- La model card declara solo ingles como idioma soportado, aunque el modelo base Qwen2.5-7B es multilingue; el comportamiento en otros idiomas tras la cuantizacion no esta documentado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05152 frente a BF16, mayor que la de BFP8 (0,00133); puede degradar tareas sensibles a precision (matematicas, codigo).
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B; la cuantizacion puede amplificarlo en BFP4.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; se heredan los del modelo base.
- Licencia Apache 2.0 permisiva para uso comercial, con la obligacion de mantener avisos de licencia y NOTICE con las modificaciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las metricas de rendimiento se han medido con ajustes concretos (batch 1, decodificacion trazada sin MTP, TT-NN 0,83.0, limite de placa 180 W); otros entornos pueden dar resultados distintos.
- El repositorio tiene muy poca traccion (64 descargas, 0 likes) y se creo en noviembre de 2026; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
