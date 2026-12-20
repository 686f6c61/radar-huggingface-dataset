# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion de Qwen/Qwen2.5-7B empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole), distribuida en formato de tiles Tensix con una precision por carpeta. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y resuelve el problema de ejecutar un modelo de 7B de parametros en hardware de aceleracion no-GPU con formatos de bloque de punto flotante (BFP) nativos del silicio Tensix.

La variante BFP4 (`bfp4-packed/`) usa MLP en `bfloat4_b`, atencion en `bfloat8_b` y el resto en `bf16`, con un tamano empaquetado de 6,269 GB y una divergencia KL media de 0,05152 frente a BF16. La variante BFP8 (`bfp8-packed/`) usa `bfloat8_b` en atencion y MLP, ocupa 9,121 GB y reduce la KL a 0,00133. El modelo base Qwen2.5-7B es un transformer denso con 7,6 mil millones de parametros y 131.072 tokens de contexto; esta ficha se centra en el paquete cuantizado para Tensix, no en la arquitectura original de Qwen.

La relevancia actual es de nicho pero clara: permite inferencia de un LLM de 7B en aceleradores Tenstorrent con hasta 9.194 tok/s de prefill y 100,76 tok/s de decodificacion sostenida en 4 chips Blackhole, con un consumo de 214,7 W, lo que interesa a quienes evaluan alternativas a GPU en despliegues de borde y servidores de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B), pesos empaquetados en tiles Tensix con formatos BFP |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B; recuento del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Qwen2.5-7B) |
| Tipos de cuantizacion | BFP4 (MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`) y BFP8 (atencion y MLP `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Ingles (etiqueta `language: [en]` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); safetensors en el repo; desembalable a BF16 con `tensix-bfp-gptq` |
| Tamano del repo | 13,2 GB |
| Hardware objetivo | Tenstorrent Tensix: Wormhole y Blackhole (TT-QuietBox 2) |
| Software requerido | TT-NN 0.83.0, `tensix-runner`, `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B, un transformer denso de 7,6 mil millones de parametros con atencion completa y ventana de contexto de 131.072 tokens, desarrollado por Alibaba Qwen. Sobre ese modelo base, Xylolabs aplica una cuantizacion post-entrenamiento con formatos de bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) disenados para los tiles Tensix, y empaqueta los pesos en el layout nativo que consumen las NPU de Tenstorrent mediante TT-NN y `tt-forge`.

La cuantizacion no emplea reentrenamiento completo: segun la model card, se trata de pesos cuantizados empaquetados con una precision por carpeta, y la fidelidad se mide con KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. La variante BFP4 degrada mas (KL 0,05152) pero reduce el peso a 6,269 GB; la BFP8 es casi lossless (KL 0,00133) con 9,121 GB. La decodificacion greedy-32 coincide con `transformers` en 32/32 tokens en 1 chip y TP4, y 31+1/32 en TP2, con un PCC minimo por capa de 0,999806, lo que indica que el empaquetado preserva la numerica del modelo original dentro de tolerancias razonables.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Qwen2.5-7B.
- Razonamiento y matematicas de nivel 7B, con el rendimiento del modelo base (no se publican benchmarks propios en la model card).
- Generacion de codigo y comprension de codigo, segun las capacidades de Qwen2.5-7B.
- Soporte de contexto largo de hasta 131.072 tokens (heredado; no se verifica en la model card del paquete cuantizado).
- Inferencia en NPU Tensix (Wormhole y Blackhole) con prefill y decodificacion trazada en TT-NN.
- Desembalado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- No se documentan tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en servidores Tenstorrent Blackhole: el paquete `bfp4-packed/` en 1 chip alcanza 4.296 tok/s de prefill y 57,82 tok/s de decodificacion con 70,3 W, adecuado para servicios de generacion de texto en infraestructura Tensix existente.
- Escalado horizontal en TT-QuietBox 2: con 4 chips Blackhole el modelo llega a 9.194 tok/s de prefill y 100,76 tok/s de decodificacion sostenida (214,7 W), util para servir cargas concurrentes de batch 1 con baja latencia por token.
- Evaluacion de alternativas a GPU en borde: permite medir consumo energetico (1,206 J/tok en 1 chip BFP4) frente a GPUs consumer o de datacenter para decidir arquitectura de despliegue.
- Prototipado de pipelines de inferencia en TT-NN: el repo incluye `tensix-runner` y kernels, lo que facilita integrar el modelo en aplicaciones de investigacion sobre NPU Tensix.
- Generacion de texto en ingles con contexto largo: la ventana de 131.072 tokens del modelo base permite resumir documentos extensos o mantener conversaciones multi-turno largas, siempre que el backend Tensix soporte esa longitud.
- Comparativa de precisiones BFP4 vs BFP8: util para decidir el compromiso entre tamano (6,269 GB vs 9,121 GB) y fidelidad (KL 0,05152 vs 0,00133) en funcion de la tolerancia del caso de uso.
- Reproduccion y auditoria de cuantizaciones: el desembalado a BF16 con `tensix-bfp-gptq` permite validar la numerica frente al modelo original antes de llevar el modelo a produccion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 6,269 | 0,05152 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta coincidencia greedy-32 con `transformers` (32/32 en 1 chip y TP4, 31+1/32 en TP2) y PCC minimo por capa de 0,999806.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Wormhole y Blackhole (TT-QuietBox 2). No hay soporte documentado para GPU NVIDIA, AMD ni CPU en la model card.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria de las NPU Tensix. El tamano empaquetado es 6,269 GB (BFP4) y 9,121 GB (BFP8), y el repo completo ocupa 13,2 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c con limite de placa de 180 W.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con kernels Tensix; descarga via `hf download`; desembalado a BF16 con `tensix-bfp-gptq`.
- Software: TT-NN 0.83.0 (commits `ce67aea`/`02d7470` para 1 chip; `61c7a31`/`2dae43e` para TP2/TP4 con `FABRIC_1D_RING`).
- Latencia y throughput: ver tabla de benchmarks; en 1 chip BFP4, 57,82 tok/s de decodificacion tg128 y 4.296,26 tok/s de prefill pp512, con 70,3 W y 1,206 J/tok.
- No cabe en GPU consumer ni en GPU de datacenter con los formatos publicados: los pesos estan empaquetados en tiles Tensix y requieren desembalado a BF16 para otros backends, lo que implicaria ~15 GB en BF16 y no esta soportado oficialmente en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP | 7,6B (denso) | 131.072 tokens (modelo base) | Tenstorrent Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face, 64 descargas, 0 likes |
| Qwen/Qwen2.5-7B (modelo base) | 7,6B (denso) | 131.072 tokens | GPU/CPU genericos | Apache 2.0 | Hugging Face, ampliamente usado |
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP8 (misma familia) | 7,6B (denso) | 131.072 tokens | Tenstorrent Tensix | Apache 2.0 | Carpeta `bfp8-packed/` del mismo repo |

No se dispone de datos de benchmarks de calidad comparables entre estas variantes en la informacion proporcionada. La comparativa se limita a tamano empaquetado (6,269 GB vs 9,121 GB), fidelidad KL (0,05152 vs 0,00133) y rendimiento en Blackhole (ver tablas anteriores).

## Limitaciones y advertencias

- Modelo de nicho: solo se ejecuta en NPU Tenstorrent Tensix con TT-NN 0.83.0 y kernels especificos; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Idiomas: la model card etiqueta unicamente ingles (`language: [en]`), aunque el modelo base Qwen2.5-7B es multilingue; el soporte multilingue del paquete cuantizado no esta verificado.
- Fidelidad numerica: la variante BFP4 presenta una KL media de 0,05152 frente a BF16, lo que puede degradar tareas sensibles a precision; para casos que requieran casi lossless conviene BFP8 (KL 0,00133).
- Riesgo de alucinacion: heredado del modelo base Qwen2.5-7B; no se han publicado evaluaciones de alucinacion especificas del paquete cuantizado.
- Recuento de parametros sin verificar: el propio repo advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia: Apache 2.0, permisiva para uso comercial, pero las modificaciones deben reflejarse en el archivo `NOTICE` segun la model card.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: 64 descargas y 0 likes en Hugging Face; el ecosistema de herramientas (`tensix-runner`, `tensix-bfp-gptq`) es joven y requiere fijar versiones de TT-NN y commits concretos.
- Longitud de contexto: los 131.072 tokens son del modelo base; no se documenta que el backend Tensix soporte esa longitud completa en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
