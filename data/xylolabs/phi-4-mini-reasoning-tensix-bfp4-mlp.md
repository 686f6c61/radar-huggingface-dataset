# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una exportacion cuantizada de microsoft/Phi-4-mini-reasoning realizada por Xylolabs para aceleradores Tenstorrent Tensix (Blackhole y Wormhole), empaquetada en tiles con formato de bloque en coma flotante (block-floating-point, BFP). No es un modelo nuevo sino una version adaptada del modelo de razonamiento de 3,8 mil millones de parametros de Microsoft, pensada para ejecutarse con el runtime tensix-runner sobre NPUs de Tenstorrent en lugar de GPUs convencionales.

El repositorio ofrece dos variantes: `bfp8-packed/` (MLP y atencion en `bfloat8_b`, resto en `bf16`, 5,897 GB) y `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`, 4,689 GB). El autor recomienda explicitamente la variante BFP8 porque el modelo es muy sensible al redondeo: con BFP4, 5 de 33 respuestas no terminaron dentro de 8.192 tokens, frente a 2 con el BF16 original.

Su relevancia reside en que demuestra un flujo de cuantizacion especifico para hardware Tensix, con benchmarks medidos en Blackhole p300c y una ruta reproducible (tensix-runner v0.4.0 o superior, tensix-kernels y las herramientas de tensix-bfp-gptq), lo que permite desplegar un modelo de razonamiento en NPUs de bajo consumo con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning), exportado en tiles para Tenstorrent Tensix |
| Parametros totales | 3,8 mil millones (segun la nomenclatura del autor; no verificado en el recuento de parametros) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en MLP y atencion, `bf16` en el resto) y BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, `bf16` en el resto); block-floating-point empaquetado en tiles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles (`bfp8-packed/` y `bfp4-packed/`); se pueden desempaquetar a `bf16` para Transformers con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Phi-4-mini-reasoning, un transformer denso de 3,8 mil millones de parametros especializado en razonamiento de cadena larga. Esta publicacion no entrena el modelo: aplica cuantizacion de bloque en coma flotante (BFP) orientada a los bloques de MLP de los Tensix, reempaquetando los pesos en tiles para que tt-metal y TTNN puedan consumirlos directamente. La cuantizacion BFP4 se aplica solo a las capas MLP, mientras que la atencion se mantiene en `bfloat8_b` y el resto de tensores en `bf16`, una mezcla elegida para limitar la degradacion del modelo.

La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo base; esa informacion debe consultarse en la card de microsoft/Phi-4-mini-reasoning. El unico dato de calidad comparativa aportado es la divergencia frente a BF16: en BFP8, KL media de 0,0566 y 90,7 % de coincidencia top-1; en BFP4, KL media de 1,1222 y 64,2 % de top-1, lo que cuantifica la perdida de fidelidad de la variante mas agresiva.

## Capacidades

- Generacion de texto en ingles, con el sesgo hacia razonamiento de cadena de tokens y respuestas extensas propio del modelo base.
- Razonamiento multi-paso y resolucion de problemas con decodificacion autoregresiva (la card menciona 8.192 tokens como limite de practica observado en sus pruebas de parada).
- Inferencia en NPUs Tenstorrent mediante tensix-runner, kernels de tensix-kernels y ejecucion trazada (`--trace`).
- Ejecucion en configuraciones de 1, 2 y 4 chips, con medidas de paridad greedy (32/32 en 1 chip) y PCC minima entre capas de 0,999986 en 2 y 4 chips para BFP4.
- Compatibilidad de conversiones: los pesos se pueden desempaquetar a `bf16` para usarse en Transformers con las herramientas de tensix-bfp-gptq.
- Integracion con agentes de codigo: la card incluye un prompt listo para lanzar el modelo en tensix-runner.
- Alias corto `phi4-mini-reasoning:3.8b` en el proyecto oTensix.
- No se documentan capacidades de tool calling, function calling, vision, audio ni soporte multilingue en la informacion disponible.

## Casos de uso

- Pruebas de razonamiento en NPUs de bajo consumo: ejecutar el modelo en un TT-QuietBox 2 con Blackhole p300c para validar cadena de razonamiento a 70,4 W (BFP8) o 77,2 W (BFP4), lo que interesa en entornos donde la energia por token importa (0,719 y 0,653 J/tok respectivamente).
- Evaluacion de cuantizacion BFP frente a BF16: usar las dos carpetas (`bfp8-packed/` y `bfp4-packed/`) para medir KL media, top-1 y tasas de finalizacion en un mismo conjunto de prompts, replicando el protocolo del autor (33 preguntas, limite de 8.192 tokens).
- Desarrollo y depuracion de kernels para Tensix: la ejecucion con `--trace` sobre la variante BFP8 permite inspeccionar el grafo de ejecucion con un modelo realista de 3,8B en lugar de usar juguetes sinteticos.
- Prototipado de servidores de inferencia mixtos CPU/NPU: integrar el modelo en tensix-runner junto a APIs compatibles con pipelines de texto generativo, desacoplando el servicio de las GPUs.
- Conversion y portabilidad de modelos: usar el repositorio como ejemplo reproducible para empaquetar en tiles un modelo de Hugging Face y desempaquetarlo a `bf16` para volver a Transformers cuando haga falta.
- Demostraciones de escalado multi-chip: emplear las configuraciones de 2 y 4 chips (123,62 y 135,20 tok/s en tg128 d0) para ilustrar el rendimiento y la escalabilidad energetica de un cluster Tensix pequeno.
- Validacion de calidad con `--kernels` en CI: la paridad greedy 32/32 en un chip y la igualdad eager/traced 32/32 permiten usos como test de regresion de kernels ante cambios de tt-metal.

## Benchmarks y rendimiento

| Carpeta | Precision | Tamano (GB) | KL media vs BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp8-packed/` | MLP y atencion `bfloat8_b`, resto `bf16` | 5,897 | 0,0566 | 90,7 |
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 4,689 | 1,1222 | 64,2 |

Rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana, ejecucion trazada con `--kernels`, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 5.332 | 92,55 | 70,4 | 0,719 |
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la card remite a BENCHMARKS.md del repositorio para tablas completas.

## Requisitos de hardware

- Plataforma objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole); los benchmarks se midieron en Blackhole p300c dentro de un TT-QuietBox 2.
- No se proporcionan estimaciones de VRAM para GPU; el despliegue documentado no usa GPU sino tensix-runner.
- Huella en disco de los pesos empaquetados: 5,897 GB (BFP8) y 4,689 GB (BFP4); el repositorio completo ocupa 10,6 GB.
- Runtime: tensix-runner v0.4.0 o superior, con kernels de `tensix-kernels` rama v0.4.0 y `ttnn 0.83.0` en las pruebas reportadas.
- La primera ejecucion compila kernels y tarda mas, segun la model card.
- Rendimiento de referencia medido: 5.332 tok/s en pp512 y 92,55 tok/s en tg128 d0 con un chip en BFP8; hasta 135,20 tok/s en tg128 d0 con 4 chips en BFP4.
- Consumo y energia medidos: entre 70,4 W (1 chip, BFP8) y 209,9 W (4 chips, BFP4), con 0,653 a 1,242 J/tok.
- Opcion alternativa de despliegue: desempaquetar a `bf16` y ejecutar en Transformers, y en el proyecto oTensix aparece con el alias `phi4-mini-reasoning:3.8b`.
- Requisitos de GPU especificos (A100, H100, RTX 4090 u otras) y opciones como vLLM, llama.cpp, Ollama o TGI: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Phi-4-mini-reasoning-Tensix-BFP4-MLP (BFP8/BFP4) | 3,8B (no verificado) | No disponible | 90,7 % top-1 (BFP8) y 64,2 % (BFP4) frente a BF16; 92,55-135,20 tok/s en decodificacion segun chips y variante | MIT | Hugging Face (13 descargas, 0 likes a fecha de la informacion) |
| microsoft/Phi-4-mini-reasoning (modelo base, BF16) | 3,8B | No disponible | Referencia de fidelidad; KL 0 frente a si mismo | MIT | Hugging Face, ecosistema Transformers |
| Otras cuantizaciones de Phi-4-mini-reasoning (GPTQ, AWQ, GGUF) | 3,8B | No disponible | No disponible | Segun autor de cada cuantizacion | No disponible en la informacion recogida |

No hay datos de comparativas frente a modelos de otra familia en la informacion disponible; la unica comparacion cuantitativa documentada es la divergencia de las variantes BFP frente al BF16 del propio modelo base.

## Limitaciones y advertencias

- Sensibilidad alta al redondeo: el autor desaconseja BFP4 para uso general porque 5 de 33 respuestas no llegaron a terminar dentro de 8.192 tokens, frente a 2 con BF16, y la coincidencia top-1 cae al 64,2 %.
- Modelo solo en ingles; no se documenta soporte multilingue.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible; al ser un modelo de razonamiento, los riesgos de generacion erronea son los heredados del modelo base.
- Licencia MIT, igual que el modelo base, con cambios listados en NOTICE; se recomienda citar microsoft/Phi-4-mini-reasoning.
- Requiere tensix-runner v0.4.0 o superior y kernels de `tensix-kernels`; no esta pensado para ejecutarse directamente en GPU o CPU sin desempaquetar los pesos.
- La primera ejecucion compila kernels, con mayor latencia inicial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros del repositorio no esta verificado; el tamano de 3,8B procede de la nomenclatura del autor y de la cifra declarada en la card.
- Adopcion muy baja (13 descargas) y sin evaluacion externa publicada; conviene validar calidad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Herramientas de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto oTensix: https://github.com/XylolabsInc/oTensix
- Tablas de benchmarks completas: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
