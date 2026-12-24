# Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix

## Resumen

MiniCPM5-15B-A2.5B-Tenstorrent-Tensix es una exportación cuantizada en BFP8 del modelo MoE openbmb/MiniCPM5-15B-A2.5B, empaquetada en tiles nativos de 32x32 para los aceleradores Tenstorrent Blackhole y Wormhole. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0.

El modelo base es un transformer de mezcla de expertos (MoE) con 15 mil millones de parámetros totales y 2,5 mil millones de parámetros activos por token, orientado a generación de texto en inglés y chino. Esta variante reduce el peso total a 16,2 GB con 8,64 bits por peso (incluyendo el embedding en BF16) para poder ejecutarse directamente sobre silicio Tensix mediante el runner tensix-runner.

Su relevancia radica en dos aspectos: permite desplegar un MoE de 15B en una sola chip Blackhole p300c con ~54 W de consumo y ~0,6 J/token, y ofrece una alternativa a las GPU de NVIDIA para inferencia soberana en hardware europeo. La cuantización BFP8 mantiene una fidelidad muy alta frente a BF16 (KL media de 0,0074 y 95,8 % de concordancia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), exportado a tiles 32x32 para Tensix |
| Parametros totales | 15B (según nomenclatura del modelo base) |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b), 8,64 bits por peso; embeddings, routers y normalizaciones en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles Tenstorrent tensix, carpeta `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer de mezcla de expertos con 15B parámetros totales y 2,5B activos por token, lo que permite que la huella de cómputo por token sea equivalente a un modelo denso mucho menor. La model card de esta exportación no detalla el número de tokens de entrenamiento ni la composición del dataset; para ello remite a la model card de openbmb/MiniCPM5-15B-A2.5B.

La innovación de esta variante es la cuantización BFP8 (bfloat8_b) realizada por Xylolabs con su proyecto tensix-bfp-gptq: los pesos se empaquetan en tiles nativos de 32x32 optimizados para el procesador Tensix de Blackhole y Wormhole, mientras que las capas más sensibles (embeddings, routers que dirigen el tráfico MoE y capas de normalización) permanecen en BF16 para preservar la precisión. El runner soporta decodificación trazada (`--trace`) y kernels personalizados (`--kernels`) con coincidencia exacta 32/32 frente a ejecución eager en modo greedy.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a preguntas gracias a la naturaleza MoE con 2,5B activos por token.
- Enrutado MoE interno con routers mantenidos en BF16.
- Inferencia autónoma sobre aceleradores Tenstorrent Blackhole y Wormhole (tiles nativos).
- Ejecución en modo trazado y con kernels personalizados mediante tensix-runner.
- Ajuste de cuantización casi sin pérdida: 38/40 respuestas correctas frente a 38/40 del modelo BF16 de referencia.

No se mencionan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- **Inferencia soberana en hardware europeo:** desplegar un MoE de 15B en una chip Tenstorrent Blackhole p300c con un consumo de 54 W, adecuado para organizaciones que buscan alternativas a NVIDIA por cumplimiento o cadena de suministro.
- **Servidores de bajo consumo energético:** con 0,615 J/token estimados, útil en despliegues donde el coste energético es limitado (por ejemplo, infraestructura de borde con alimentación PoE+).
- **Generación de texto bilingüe en y zh:** Chat y redacción en ambos idiomas sobre una única tarjeta Tenstorrent, evitando depender de GPU CUDA.
- **Investigación en cuantización de MoE:** usar los scripts tensix-bfp-gptq para reproducir y evaluar la cuantización BFP8 de routers y expertos en modelos abiertos.
- **Validación de pipelines tensix-runner:** integrar `tensix-runner run --trace` en CI para verificar que los pesos cuantizados mantienen coincidencia exacta con un modelo de referencia en greedy.
- **Prototipos de despliegue en Wormhole:** los tiles son compatibles con Wormhole además de Blackhole, aunque las mediciones publicadas son sobre Blackhole p300c; sirve para pilotos en placas Wormhole con presupuesto térmico reducido.
- **Bancos de pruebas de modelos europeos de IA abiertos:** comparar rendimiento (pp512, tg128, tg512) y fidelidad de cuantización frente a alternativas GPU en investigación reproducible.

## Benchmarks y rendimiento

Calidad de cuantización frente a BF16 (según BENCHMARKS.md del repo):

| Metrica (BFP8 vs BF16) | Valor |
|---|---:|
| Mean KL to BF16 | 0,007404 |
| Top-1 agreement | 95,8 % |
| Respuestas correctas (40 items) | 38/40 (BF16: 38/40) |
| Bits por peso | 8,64 |
| Tamaño | 16,201 GB |

Rendimiento en 1 chip Blackhole p300c (batch 1, `ttnn 0.83.0`, tensix-runner del 21-12-2026, mediana de 3 ejecuciones):

| Metrica | Valor |
|---|---:|
| pp512 (tok/s) | 419,68 |
| tg128 d0 (tok/s) | 87,11 |
| tg128 d4096 (tok/s) | 81,79 |
| tg512 (tok/s) | 87,94 |
| Potencia de placa | 54,1 W |
| Energía | 0,615 J/tok |
| Coincidencia greedy eager vs traced | 32/32 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Acelerador objetivo:** Tenstorrent Blackhole p300c (mediciones publicadas) o Wormhole (tamaño de tile compatible). No se incluyen requisitos de GPU.
- **Memoria:** el repositorio pesa 16,2 GB, por lo que se requiere un dispositivo Tenstorrent con al menos esa capacidad de memoria libre en el paquete `bfp8/`.
- **Consumo en marcha:** 54,1 W de placa y 0,615 J/token en decodificación.
- **Software:** tensix-runner (build desde el 21-12-2026 o posterior) y kernels Tensix parametrizables con `--kernels`; `ttnn 0.83.0`.
- **Descarga:** `hf download Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix --include "bfp8/*" --local-dir ...`.
- **No cabe en consumer GPU:** este paquete está pensado exclusivamente para aceleradores Tenstorrent; para GPUs convencionales debe usarse el modelo base openbmb/MiniCPM5-15B-A2.5B en otro formato (vLLM, llama.cpp, Ollama, TGI).
- **Throughput:** ~420 tok/s en prefill (pp512) y ~81-88 tok/s en decodificación (tg128/tg512) con una sola chip y batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MiniCPM5-15B-A2.5B-Tenstorrent-Tensix (esta ficha) | 15B tot / 2,5B act; BFP8 8,64 bpw | no disponible | 87 tok/s decodificación en 1 chip Blackhole p300c; KL 0,0074 vs BF16 | Apache 2.0 | Hugging Face + tensix-runner |
| openbmb/MiniCPM5-15B-A2.5B (BF16, referencia) | 15B tot / 2,5B act | no disponible | referencia de calidad (38/40 en 40 items de evaluación) | Apache 2.0 | Hugging Face |
| Otros MoE cuantizados para GPU (alternativas no especificadas en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base upstream; no se citan otros modelos cuantizados comparables.

## Limitaciones y advertencias

- **Idiomas:** solo inglés y chino según la model card; no se garantiza calidad en español u otros idiomas.
- **Restricción de contexto:** la longitud máxima de contexto no está publicada en la información disponible.
- **Dependencia de hardware:** no es ejecutable en GPU NVIDIA/AMD; requiere Tenstorrent Blackhole o Wormhole y el runner tensix-runner.
- **Tamaño del repo:** la descarga completa ocupa 16,2 GB por el paquete BFP8; ya está cuantizado y no admite cuantizaciones alternativas (no hay GGUF, AWQ ni GPTQ estándar publicados).
- **Riesgo de alucinación:** como todo modelo generativo de 2,5B parámetros activos, el riesgo existe y no se han publicado evaluaciones de alucinación en la información disponible.
- **Datos de rendimiento acotados:** las mediciones son sobre batch 1, un único chip p300c, y tan solo 40 ítems de evaluación; no constituyen una evaluación representativa de cargas de producción.
- **Marca y afiliación:** es un proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. Xylolabs no está afiliado ni respaldado por Tenstorrent.
- **Licencia:** Apache 2.0 heredada del modelo base; se debe revisar también el aviso NOTICE del repositorio, que puede contener condiciones adicionales de redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix
- Modelo base upstream: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runner Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de model zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-tenstorrent-tensix/
