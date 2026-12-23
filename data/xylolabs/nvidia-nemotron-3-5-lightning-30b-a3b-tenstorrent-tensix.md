# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix es una version cuantizada del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo emplea una arquitectura hibrida que combina atencion con capas Mamba-2 y un diseno Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano.

La relevancia de esta publicacion radica en que traslada un modelo de lenguaje de nueva generacion a hardware acelerador no-GPU, con pesos empaquetados en tiles Tensix y cuantizacion en bloque de punto flotante (block floating point, BFP4/BFP8). El repositorio ocupa 19,6 GB y se distribuye bajo licencia OpenMDW-1.1, la misma del modelo base. Segun la model card, la cuantizacion BFP4 mantiene una divergencia KL media de 0,0377 frente a la referencia BF16, medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba-2 y Mixture-of-Experts (MoE) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` en expertos enrutados, `bfloat8_b` en atencion, Mamba-2 y experto compartido; resto en `bf16`/`fp32` |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano y japones |
| Licencia | OpenMDW-1.1 (modelo); scripts auxiliares bajo Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que intercala capas de atencion con capas Mamba-2 (modelo de espacio de estados), combinado con una arquitectura MoE de 30B totales y 3B activos. Esta configuracion busca mantener la calidad de un modelo grande reduciendo el numero de parametros que se activan en cada paso, algo especialmente relevante en hardware NPU con presupuesto energetico limitado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, por lo que esos datos se consideran no disponibles.

La innovacion principal de esta publicacion es la cuantizacion en bloque de punto flotante (BFP) aplicada por Xylolabs: los expertos enrutados se almacenan en `bfloat4_b` y las capas de atencion, Mamba-2 y el experto compartido en `bfloat8_b`, mientras el resto de tensores permanece en `bf16` o `fp32`. Los pesos se empaquetan como tiles Tensix para su ejecucion directa sobre TT-NN 0.83.0 con el runtime `tensix-runner`. La divergencia KL media de 0,0377 se calculo frente a una referencia BF16; la model card advierte que la cifra anterior (0,0328) se midio con un paso temporal minimo de Mamba de 0,001 que el modelo oficial no utiliza.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas (en, es, fr, de, it, ja).
- Razonamiento y respuesta a preguntas gracias a la combinacion de atencion y Mamba-2.
- Ejecucion de decodificacion codiciosa (greedy) verificada: la model card reporta coincidencia de 31+1/32 tokens con `transformers` en 1 chip y 30+2/32 en TP2 y TP4, con un PCC minimo por capa de 0,999979.
- Soporte de decodificacion multi-token (MTP) en el modelo base, aunque las mediciones publicadas usan decodificacion trazada simple con MTP desactivado.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en servidores con NPU Tenstorrent: el modelo se ejecuta sobre Wormhole y Blackhole mediante `tensix-runner`, lo que permite desplegar un LLM de 30B en hardware no-GPU con un consumo medido de 67,4 W en un solo chip Blackhole p300c.
- Despliegue en entornos con restricciones energeticas: la eficiencia reportada de 0,690 J/token en un chip y 1,388 J/token en cuatro chips lo hace adecuado para centros de datos con presupuesto termico ajustado.
- Escalado horizontal por tensor parallelism: con 4 chips Blackhole (TT-QuietBox 2) se alcanzan 130,11 tokens/s en generacion y 1.071,31 tokens/s en prefill (pp512), lo que permite servir cargas concurrentes moderadas.
- Generacion de texto multilingue en produccion: los seis idiomas soportados cubren los principales mercados europeos y japon, util para sistemas de atencion al cliente o generacion de contenido localizado.
- Evaluacion de cuantizacion BFP en investigacion: la publicacion incluye metricas KL y scripts (`tensix-bfp-gptq`) para desempaquetar a BF16, lo que permite reproducir y comparar el impacto de la cuantizacion frente al modelo base.
- Integracion en pipelines de generacion de codigo o resumen de documentos: el modelo base Nemotron 3.5 Lightning esta orientado a tareas generales de generacion de texto, aunque no se documentan benchmarks especificos de codigo en esta ficha.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada simple con MTP desactivado):

| Configuracion | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Metricas de calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL media (BFP4 vs BF16) | 0,0377 |
| Posiciones evaluadas | 8.188 (WikiText-2 test + Wikipedia en coreano) |
| PCC minimo por capa | 0,999979 |
| Coincidencia greedy-32 (1 chip) | 31+1/32 |
| Coincidencia greedy-32 (TP2 y TP4) | 30+2/32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: el repositorio pesa 19,6 GB en formato empaquetado `bfp4-packed/`; el modelo base BF16 completo requiere aproximadamente 60 GB.
- GPU recomendadas: no aplica directamente, ya que el modelo esta empaquetado para NPU Tensix (Wormhole, Blackhole). No se documenta soporte para GPU NVIDIA o AMD en esta publicacion.
- Hardware objetivo: Tenstorrent Blackhole p300c (180 W TDP) y TT-QuietBox 2 con configuraciones de 1, 2 y 4 chips; tambien se menciona Wormhole.
- Cabe en consumer GPU: no disponible; el formato de pesos es especifico de Tensix y no se distribuye en GGUF ni en safetensors estandar listos para GPU.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs) con `tensix-kernels` sobre TT-NN 0.83.0. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; en 4 chips se alcanzan 130,11 tokens/s en generacion y 1.071,31 tokens/s en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | NPU Tensix (Wormhole, Blackhole) | Hugging Face, 36 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | GPU (BF16) | Hugging Face (modelo base) |
| Otros modelos MoE de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible es con el modelo base BF16 del que deriva esta cuantizacion; no se dispone de datos de rendimiento de alternativas en el mismo hardware ni de modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0377 frente a BF16, lo que implica una perdida de calidad medible aunque pequena en las tareas evaluadas.
- La model card advierte de una discrepancia en la medicion de KL: la cifra publicada antes del 22 de diciembre de 2026 (0,0328) se midio con un paso temporal minimo de Mamba de 0,001 que el modelo oficial no usa, por lo que no es directamente comparable.
- El modelo esta empaquetado exclusivamente para NPU Tensix; no es ejecutable en GPU convencional sin desempaquetar a BF16 mediante `tensix-bfp-gptq`, lo que requiere aproximadamente 60 GB.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan datos sobre sesgos, riesgo de alucinacion, contexto maximo ni comportamiento en tareas de codigo o matematicas.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; los scripts auxiliares estan bajo Apache 2.0, pero el modelo hereda la licencia del base.
- El numero de descargas (36) y de likes (0) sugiere una adopcion muy limitada, con poca validacion comunitaria.
- Las mediciones de rendimiento usan decodificacion trazada simple con MTP desactivado; el rendimiento con MTP activado no se reporta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
