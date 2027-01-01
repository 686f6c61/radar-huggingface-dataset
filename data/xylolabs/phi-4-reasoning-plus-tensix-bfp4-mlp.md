# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen
Phi-4-reasoning-plus-Tensix-BFP4-MLP es una version cuantizada del modelo de razonamiento microsoft/Phi-4-reasoning-plus, preparada por Xylolabs para aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo no es un checkpoint generico de transformers, sino un paquete de pesos empaquetados en tiles Tensix con cuantizacion en coma flotante por bloques, pensado para ejecutarse con `tensix-runner` y kernels de `tt-metal`/`ttnn`.

La cuantizacion aplica `bfloat8_b` a las capas de atencion, `bfloat4_b` a las capas MLP y deja el resto de pesos en `bf16`. El paquete `bfp4-packed/` ocupa 11,04 GB, con una divergencia KL media de 0,02118 respecto a BF16 sobre 14.528 posiciones de texto de referencia en ingles y coreano.

Es relevante porque permite ejecutar un modelo de razonamiento de la familia Phi-4 en hardware NPU de Tenstorrent sin necesidad de GPUs NVIDIA, con metricas publicadas de prefill y decodificacion en Blackhole, y con licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base microsoft/Phi-4-reasoning-plus; detalles de arquitectura no disponibles en la model card) |
| Parametros totales | No disponible (el modelo base aparece referenciado como "14b" en el entorno oTensix, sin verificar; no se infiere tamaño a partir del recuento) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`; formato BFP empaquetado en tiles Tensix (`bfp4-packed/`) |
| Idiomas soportados | Ingles (declarado `language: [en]`; las evaluaciones KL usan tambien coreano) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`bfp4-packed/`), extraibles a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del checkpoint microsoft/Phi-4-reasoning-plus, orientada a la pila Tensix de Tenstorrent. La cuantizacion se realiza en coma flotante por bloques (BFP, block floating point), con `bfloat8_b` en las proyecciones de atencion, `bfloat4_b` en las capas MLP y pesos restantes en `bf16`. Los pesos se reorganizan en tiles Tensix empaquetados, lo que permite cargarlos directamente en Wormhole y Blackhole mediante `tensix-runner` y los kernels del repositorio `tensix-kernels`.

No se proporcionan en la model card datos sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones de arquitectura especificas del modelo original. La fidelidad numerica de la cuantizacion se mide por divergencia KL media de 0,02118 respecto a BF16 sobre 14.528 posiciones de texto de referencia en ingles y coreano; en decodificacion greedy (32 tokens) la salida coincide 32/32 con `transformers` y la PCC por capa es >= 0,999993.

## Capacidades
- Generacion de texto autorregresiva en ingles en el pipeline `text-generation`.
- Razonamiento: el modelo base pertencece a la familia Phi-4-reasoning-plus, orientada a tareas de razonamiento de multiples pasos.
- Ejecucion nativa en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) con el runtime `tensix-runner`.
- Despliegue opcional en otros entornos mediante extraccion a BF16 con `tensix-bfp-gptq`.
- Compatibilidad con `oTensix` bajo el nombre corto `phi4-reasoning-plus:14b`.
- Soporte de multiples chips en paralelo (TP2 y TP4) en Blackhole.
- No se declara soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Inferencia de razonamiento en NPUs Tenstorrent: servir el modelo en un TT-QuietBox 2 (Blackhole) mediante `tensix-runner` para generar respuestas de razonamiento en entornos sin GPUs NVIDIA, aprovechando los 43,8 tok/s sostenidos en un solo chip.
- Despliegue en el borde energetico: con 85,5 W y 1,951 J/token en configuracion de 1 chip, es adecuado para cargas de decodificacion continua con restricciones de potencia donde la eficiencia energetica importa mas que la latencia absoluta.
- Integracion en pipelines de agentes existentes: el prompt de quickstart para agentes de codigo permite automatizar la descarga, compilacion de kernels y primera ejecucion sin intervencion manual.
- Evaluacion de cuantizacion BFP4 en MLP: investigadores que estudien la perdida de calidad de `bfloat4_b` frente a `bf16` pueden usar la KL media publicada y las pruebas greedy como referencia reproducible.
- Prototipado en oTensix: proyectos que ya usen el runtime `oTensix` pueden invocar el modelo como `phi4-reasoning-plus:14b` para pruebas de razonamiento en ingles.
- Despliegue hibrido: extraer los pesos a BF16 y ejecutar en hardware convencional (GPU o CPU) cuando se requiera compatibilidad con `transformers` o `vLLM`, sacrificando el formato BFP pero manteniendo el modelo base.

## Benchmarks y rendimiento
El autor publica metricas de inferencia en Blackhole p300c (limite de placa de 180 W), batch 1, decodificacion trazada simple (MTP desactivado):

| Configuracion | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,02118 |
| Posiciones evaluadas (KL) | 14.528 (ingles y coreano) |
| Coincidencia greedy-32 con `transformers` | 32/32 |
| PCC por capa minima | >= 0,999993 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- El paquete `bfp4-packed/` ocupa 11,04 GB en disco y esta destinado a NPUs Tenstorrent Wormhole y Blackhole.
- Blackhole: probado en Blackhole p300c (limite de placa de 180 W) en configuraciones de 1, 2 y 4 chips; TT-QuietBox 2 es la plataforma de referencia en las metricas.
- Wormhole: la model card indica soporte para Wormhole, pero no publica metricas de rendimiento.
- No esta orientado a GPUs de consumo: no se documenta ejecucion en RTX 4090, A100, H100 ni similares. Para GPUs o CPU seria necesario extraer los pesos a BF16 y usar `transformers` u otro runtime compatible.
- Software requerido: `tensix-runner` (fuente de 2026-12-15 para 1 chip y 2026-12-16 para 2 y 4 chips), `tensix-kernels` (fuente de 2026-12-14, rama v0.4.0), TT-NN 0.83.0.
- La primera ejecucion compila kernels y tiene mayor latencia de arranque.
- Opciones de extraccion: `tensix-bfp-gptq` para convertir el paquete empaquetado a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Phi-4-reasoning-plus Tensix BFP4 | No disponible | No disponible | BFP4/BFP8 empaquetado en tiles Tensix | 41,10 tok/s tg128 en 1 chip Blackhole; KL 0,02118 vs BF16 | MIT | Hugging Face |
| microsoft/Phi-4-reasoning-plus (base) | No disponible en esta ficha | No disponible en esta ficha | BF16, safetensors estandar | No disponible en esta ficha | MIT (segun el modelo cuantizado) | Hugging Face |
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix | No disponible | No disponible | Paquete Tensix equivalente (referenciado en la model card) | Referenciado como misma familia | MIT | Hugging Face |
| phi4-reasoning-plus:14b en oTensix | No disponible | No disponible | Gestionado por oTensix | No disponible | MIT | GitHub |

No se han encontrado en la informacion disponible alternativas comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias
- Solo se declara soporte de ingles (`language: [en]`); no hay garantia de calidad en otros idiomas, aunque las evaluaciones KL incluyan coreano.
- La cuantizacion a `bfloat4_b` en MLP introduce perdida de precision medida (KL media 0,02118), no despreciable para tareas muy sensibles numericamente.
- La ejecucion requiere hardware Tenstorrent y la pila `tensix-runner`/`tensix-kernels`; no es un checkpoint portable directo a `transformers`, `vLLM` o `llama.cpp` sin extraer a BF16.
- Los kernels deben compilarse en la primera ejecucion, lo que anade tiempo de arranque; las versiones de `tensix-runner`, `tensix-kernels` y TT-NN importan para reproducir las metricas.
- Las metricas publicadas se obtuvieron con decodificacion trazada simple y MTP desactivado, batch 1; no representan carga concurrente ni batching grande.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT del modelo cuantizado coincide con la del modelo base, pero deben revisarse las modificaciones registradas en `NOTICE` antes de redistribuir.
- No se indican parametros totales verificados ni longitud de contexto en la model card; cualquier cifra sobre estos extremos debe confirmarse en la documentacion del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Modelo hermano referenciado: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels (rama v0.4.0)
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks del autor: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md (referencia mencionada en la model card)
