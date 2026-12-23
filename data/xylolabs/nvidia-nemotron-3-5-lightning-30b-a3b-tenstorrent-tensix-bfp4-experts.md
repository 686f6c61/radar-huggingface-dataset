# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts es una cuantización de los pesos del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs como proyecto comunitario independiente. El objetivo no es mejorar el modelo original, sino empaquetar sus pesos en formato de bloque flotante (block floating point) BFP4/BFP8 optimizado para las NPU Tensix de Tenstorrent (Wormhole y Blackhole), de modo que pueda ejecutarse sobre hardware no NVIDIA mediante los runtimes tt-metal, TT-NN y tt-forge.

El modelo base es un transformer híbrido de tipo MoE (30B parámetros totales, 3B activos, de ahí el sufijo A3B) con capas de atención y capas Mamba-2, según se deduce de la descripción de la cuantización (los expertos enrutados se cuantizan a `bfloat4_b`, mientras que atención, Mamba-2 y el experto compartido se mantienen en `bfloat8_b`). La cuantización reduce el repositorio a 19,6 GB empaquetados y reporta una divergencia media KL de 0,0377 frente a la referencia BF16, medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

Es relevante porque demuestra un flujo de cuantización post-entrenamiento específico para aceleradores Tensix, con métricas de fidelidad y de rendimiento publicadas, y porque permite desplegar un MoE de 30B en equipos TT-QuietBox 2 con 1, 2 o 4 chips Blackhole. El modelo está etiquetado para generación de texto en inglés, español, francés, alemán, italiano y japonés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y Mamba-2, y mezcla de expertos (MoE) |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo base; recuento no verificado) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en expertos enrutados; BFP8 (`bfloat8_b`) en atención, Mamba-2 y experto compartido; resto en `bf16`/`fp32`; empaquetado en tiles Tensix |
| Idiomas soportados | Inglés, español, francés, alemán, italiano y japonés |
| Licencia | OpenMDW-1.1 (coincide con el modelo base); scripts auxiliares bajo Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/`; safetensors en el repositorio; desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento nuevo. El modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 es un transformer híbrido que combina capas de atención con capas Mamba-2 (modelo de espacio de estados) y una arquitectura de mezcla de expertos con 30B parámetros totales y 3B activos. La model card de la cuantización confirma implícitamente esa composición al describir qué módulos se cuantizan a cada precisión: los expertos enrutados pasan a `bfloat4_b`, mientras que las capas de atención, las capas Mamba-2 y el experto compartido se mantienen en `bfloat8_b`, y el resto de tensores permanecen en `bf16` o `fp32`.

El proceso de cuantización es GPTQ sobre bloques en formato de bloque flotante (BFP), implementado en el repositorio `tensix-bfp-gptq`. El resultado se empaqueta en tiles Tensix (`bfp4-packed/`) para su ejecución directa sobre NPU Wormhole y Blackhole mediante `tensix-runner` y las bibliotecas `tensix-kernels`, TT-NN 0.83.0 y tt-forge. La fidelidad de la cuantización se mide con la divergencia KL media frente a la referencia BF16 sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, con un valor de 0,0377. La model card advierte de que el valor publicado con anterioridad (0,0328) se midió contra una referencia BF16 con un paso temporal mínimo de Mamba de 0,001, que el modelo oficial no utiliza, por lo que la comparación no es homogénea.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, italiano y japonés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Nemotron 3.5 Lightning.
- Ejecución de un MoE de 30B con solo 3B parámetros activos por token, lo que reduce el coste computacional por paso de decodificación.
- Procesamiento de secuencias largas gracias a las capas Mamba-2 del modelo base (longitud de contexto exacta no disponible).
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Desempaquetado a BF16 para su uso con runtimes estándar de transformers.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un MoE de 30B en TT-QuietBox 2 con 1, 2 o 4 chips Blackhole, usando `tensix-runner` y los kernels de `tensix-kernels`. El formato `bfp4-packed/` está pensado exactamente para este escenario y evita depender de GPUs NVIDIA.
- Evaluación de cuantización BFP4 en producción: investigadores que comparan la pérdida de calidad de BFP4 frente a BF16 pueden usar la métrica KL publicada (0,0377 sobre 8.188 posiciones) y reproducirla con `tensix-bfp-gptq` como referencia.
- Servicio de generación de texto multilingüe en seis idiomas europeos y japonés: el modelo cubre en, es, fr, de, it y ja, adecuado para asistentes o generadores de contenido en esos idiomas sobre infraestructura Tensix.
- Investigación en arquitecturas híbridas atención + Mamba-2: al ser un modelo con capas SSM y MoE, sirve para estudiar el comportamiento de la cuantización en cada tipo de capa (los expertos a 4 bits, Mamba-2 y atención a 8 bits).
- Prototipado de inferencia de bajo consumo: con 67,4 W en un chip Blackhole y 0,690 J/token en decodificación, es adecuado para entornos con restricciones energéticas donde no se requiere la máxima velocidad.
- Banco de pruebas de kernels Tensix: el repositorio `tensix-kernels` y las métricas de coincidencia greedy-32 frente a transformers (31+1/32 en 1 chip, 30+2/32 en TP2 y TP4, PCC mínimo por capa >= 0,999979) permiten validar implementaciones de kernels.
- Desempaquetado a BF16 para pipelines de transformers: mediante `tensix_bfp.packed unpack` se obtiene una versión BF16 utilizable con la librería transformers en GPUs convencionales, aunque con mayor huella de memoria.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c de 180 W TDP, batch 1, decodificación trazada simple con MTP desactivado):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media (BFP4 vs BF16) | 0,0377 |
| Posiciones evaluadas | 8.188 (WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 vs transformers | 31+1/32 en 1 chip; 30+2/32 en TP2 y TP4 |
| PCC mínimo por capa | >= 0,999979 |

No se han publicado en la información disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para esta cuantización.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole, con TT-NN 0.83.0 y los kernels de `tensix-kernels`.
- Tamaño empaquetado: 19,554 GB para la carpeta `bfp4-packed/` (repositorio completo de 19,6 GB).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2, con consumos de 67,4 W, 113,5 W y 199,9 W respectivamente.
- No cabe en GPU de consumo en su formato empaquetado Tensix; para ejecutarlo en GPU hay que desempaquetar a BF16 con `tensix-bfp-gptq`, lo que aumenta la huella de memoria muy por encima de los 19,6 GB empaquetados.
- Opciones de despliegue: `tensix-runner` (repositorio GitHub de Xylolabs) sobre TT-NN/tt-forge; para transformers, la versión desempaquetada a BF16.
- Rendimiento medido: hasta 1.071,31 tokens/s en pp512 y 130,11 tokens/s en tg128 con 4 chips; 91,09 tokens/s en tg128 con 1 chip.
- Eficiencia energética: 0,690 J/token con 1 chip, 0,977 J/token con 2 chips y 1,388 J/token con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B Tensix BFP4 (este) | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | NPU Tensix (Wormhole, Blackhole) | Hugging Face, 36 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | GPU (BF16) | Hugging Face, modelo base |
| Otras cuantizaciones del mismo modelo base (p. ej. GGUF) | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | CPU/GPU | No disponible en la información proporcionada |

La comparación con alternativas de la misma categoría (cuantizaciones BFP para aceleradores no NVIDIA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros: Xylolabs es un proyecto comunitario independiente, sin afiliación, respaldo ni patrocinio de Tenstorrent Inc. ni, presumiblemente, de NVIDIA.
- La cuantización introduce pérdida de calidad medible: divergencia KL media de 0,0377 frente a BF16, y coincidencia greedy-32 no perfecta (31+1/32 en 1 chip, 30+2/32 en TP2 y TP4).
- La métrica KL publicada con anterioridad (0,0328) no es comparable con la actual (0,0377) por un cambio en el paso temporal mínimo de Mamba de la referencia; hay que usar la cifra actual.
- El formato `bfp4-packed/` solo es ejecutable en NPU Tensix; para otros entornos hay que desempaquetar a BF16, lo que incrementa la memoria necesaria.
- El modelo base está etiquetado solo para seis idiomas; no hay datos sobre rendimiento en otros idiomas ni sobre sesgos.
- No se documentan capacidades de tool calling, agentes ni visión en la información disponible.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; los scripts auxiliares están bajo Apache 2.0, pero los pesos mantienen la licencia del modelo base.
- El recuento de parámetros (30B/3B) procede del nombre del modelo y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Las cifras de rendimiento corresponden a una configuración concreta (Blackhole p300c, batch 1, MTP desactivado, versiones específicas de `tensix-runner` y `tensix-kernels`); no son extrapolables a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
