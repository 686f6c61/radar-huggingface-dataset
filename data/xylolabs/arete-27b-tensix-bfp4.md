# Xylolabs/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantizacion de NousResearch/Arete-27B (a su vez un fine-tuning supervisado de Qwen/Qwen3.8-27B) preparada por Xylolabs para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El paquete no se distribuye como safetensors estandar, sino como tiles Tensix empaquetados con una precision por carpeta, en formatos block-floating-point propietarios del stack tt-metal/ttnn.

El objetivo concreto es doble: reducir el peso del modelo hasta que quepa en una sola tarjeta Blackhole de 32 GB (la variante BFP4 ocupa 18,572 GB empaquetados y 20,7 GB con la cache de un contexto de 32K) y habilitar inferencia de baja potencia sobre hardware no GPU. La variante BFP4 usa `bfloat4_b` en atencion, DeltaNet y MLP, `bfloat8_b` en la LM head y `bf16` en el resto; la variante BFP8 usa `bfloat8_b` en atencion, DeltaNet y MLP.

Es relevante como ejemplo de cuantizacion nativa de acelerador: no es GGUF ni AWQ, sino block-float pensado para los bloques de computo Tensix, con metricas de degradacion (KL frente a BF16) y de rendimiento medidas sobre TT-QuietBox 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida, segun el model card); base Qwen/Qwen3.8-27B |
| Parametros totales | no disponible (el tamano del nombre "27B" procede del modelo base, no de un recuento verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (se menciona 2,1 GB de cache para un contexto de 32K) |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), resto en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); no safetensors convencional, aunque el tag declara safetensors. Desempaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NousResearch/Arete-27B, fine-tuning supervisado de Qwen/Qwen3.8-27B. La model card menciona explicitamente capas de atencion, capas DeltaNet y MLP como los modulos que se cuantizan, lo que apunta a una arquitectura hibrida entre atencion clasica y capas tipo DeltaNet. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica esta en la cuantizacion, no en el entrenamiento: las matrices se empaquetan en tiles Tensix con precision block-float por carpeta. La degradacion se cuantifica como divergencia KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, con plantilla plana y plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8. La fidelidad numerica se valida con coincidencia greedy de 32/32 tokens frente a transformers y una PCC por capa >= 0,999975 en todas las filas.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo: capacidades heredadas de Qwen/Qwen3.8-27B y del SFT de NousResearch; no se detallan benchmarks que las cuantifiquen tras la cuantizacion.
- Soporte de plantilla de chat: el propio calculo de KL distingue evaluacion con plantilla plana y con plantilla de chat.
- Contexto de hasta 32K tokens (cache atendida en las cifras de memoria publicadas).
- Inferencia en NPU Tensix mediante `tensix-runner` y kernels de `tensix-kernels` (la model card cita una version determinada, v0.4.0, sobre TT-NN 0.83.0).
- No se documentan tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Inferencia local en una unica Blackhole: el paquete `bfp4-packed/` ocupa 20,7 GB con cache de 32K y cabe en un chip de 32 GB, por lo que es apto para despliegues de un solo acelerador sin GPU.
- Despliegue en TT-QuietBox 2 con 1, 2 o 4 chips: con 4 chips BFP4 alcanza 2.176,26 tok/s de prefill pp512 y 52,75 tok/s de decode sostenido (tg) con 262,2 W, lo que permite servir chat interactivo a baja potencia.
- Servicios con restriccion termica o energetica: las mediciones publicadas indican 3,877 J/tok en BFP4 con 1 chip y 4,267 J/tok con 2 chips, un dato util para dimensionar coste energetico frente a GPU.
- Evaluacion de cuantizacion como referencia tecnica: la metrica de KL frente a BF16 (0,02909 en BFP4) permite a investigadores decidir que carpeta usar segun tolerancia a la perdida de calidad en tareas perplexity-sensibles.
- Procesado por lotes en contexto largo: la ventana de 32K con cache de 2,1 GB habilita resumen y analisis de documentos largos dentro de una sola tarjeta cuando se usa BFP4.
- Comparativa de rendimiento de precisiones en hardware Tenstorrent: servir la misma carga con `bfp8-packed/` y `bfp4-packed/` para medir el compromiso entre calidad (KL 0,00071 frente a 0,02909) y velocidad (con 2 chips, 22,67 tok/s en BFP8 frente a 31,90 tok/s en BFP4 en tg128).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (limite de placa de 180 W), batch 1, decode trazado sin MTP, `tensix-runner` de 2026-12-15 a 2026-12-17, `tensix-kernels` sobre TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Calidad de la cuantizacion (KL media frente a BF16, 16.240 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | Mean KL a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, DeltaNet y MLP en `bfloat4_b`; LM head en `bfloat8_b`; resto `bf16` | 18,572 | 0,02909 |
| `bfp8-packed/` | Atencion, DeltaNet y MLP en `bfloat8_b`; resto `bf16` | 31,927 | 0,00071 |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM en NPU: 20,7 GB para `bfp4-packed/` con cache de 32K (18,572 GB de pesos empaquetados); 34,1 GB para `bfp8-packed/` con la misma cache (31,927 GB empaquetados).
- Un chip Blackhole tiene 32 GB: `bfp4-packed/` cabe en 1 chip; `bfp8-packed/` necesita al menos 2.
- Hipervisor臺灣/hardware utilizado en las mediciones: Blackhole p300c con limite de placa de 180 W y TT-QuietBox 2 de 1, 2 y 4 chips.
- No se documenta despliegue en GPU consumer (RTX 4090 y similares); las herramientas citadas son `tensix-runner`, el runner `otensix` ("otensix run arete:27b") y los kernels de `tensix-kernels`.
- El primer arranque compila kernels y tarda mas de lo normal.
- Throughput y latencia: segun la tabla de benchmarks anterior; el repo ocupa 47,0 GB en total y las descargas registradas son 12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tensix-BFP4 | no disponible (base 27B) | 32K | Tiles Tensix BFP4/BFP8 empaquetados | Apache 2.0 | Optimizado para NPU Tenstorrent; KL 0,02909 frente a BF16 |
| NousResearch/Arete-27B | no disponible (base 27B) | no disponible | BF16 (modelo base) | no disponible | Modelo original del que parte la cuantizacion; SFT de Qwen/Qwen3.8-27B |
| Qwen/Qwen3.8-27B | no disponible (base 27B) | no disponible | no disponible | no disponible | Modelo ascendente de Qwen; no existe en esta ficha mas informacion que la citada en el model card |

No se dispone de alternativas cuantizadas comparables (mismo tamano y mismo hardware destino) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkout estandar de transformers: los pesos son tiles Tensix empaquetados y requieren `tensix-runner`, `tensix-kernels` y TT-NN; para uso fuera de Tenstorrent hay que desempaquetar a BF16 con `tensix_bfp`.
- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL 0,02909 frente a 0,00071 en BFP8); para tareas sensibles a precision conviene validar con la variante BFP8 y 2 chips.
- El model card cita la version de `tensix-runner` (2026-12-15 a 2026-12-17) y de TT-NN (0.83.0) usadas en las mediciones; otros entornos pueden mostrar cifras distintas.
- El primer run compila kernels, con latencia inicial elevada.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para esta cuantizacion; se hereda el comportamiento del modelo base, no documentado en la fuente.
- Idiomas soportados no disponibles; la evaluacion de KL incluye Wikipedia en coreano, pero no se detalla cobertura multilingue.
- Licencia Apache 2.0, igual que el modelo base, con modificaciones anotadas en `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- No hay pista de que el modelo soporte tool calling o agentes; no asumirlo en produccion.
- El recuento de parametros del ID no esta verificado; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo ascendente citado: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Utilidad de desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia a benchmarks del repo: `BENCHMARKS.md` (en el repositorio de Hugging Face)
- Quickstart alternativo mencionado: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
