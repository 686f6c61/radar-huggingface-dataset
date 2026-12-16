# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts

## Resumen

Esta ficha describe una cuantización comunitaria del modelo NVIDIA Nemotron-3.5 Lightning 30B-A3B, publicada por Xylolabs y optimizada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture-of-Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura "30B-A3B" del nombre. La cuantización emplea formatos de bloque de punto flotante propios de Tenstorrent (`bfloat4_b` para los expertos enrutados y `bfloat8_b` para atención, Mamba-2 y el experto compartido).

El interés de esta variante radica en que permite ejecutar un modelo de razonamiento de gran escala sobre hardware NPU de Tenstorrent, un ecosistema alternativo a las GPU NVIDIA. El repositorio ocupa 19,6 GB en formato empaquetado y reporta una divergencia KL media de 0,0328 respecto al modelo BF16 original, medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. El modelo base soporta seis idiomas (inglés, español, francés, alemán, italiano y japonés) y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con capas Mamba-2 y atención (híbrida, según la model card) |
| Parámetros totales | 30B (según nomenclatura del nombre; recuento no verificado) |
| Parámetros activos | 3B (según nomenclatura "A3B"; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, Mamba-2, experto compartido), resto en `bf16`/`fp32` |
| Idiomas soportados | Inglés, español, francés, alemán, italiano y japonés |
| Licencia | OpenMDW-1.1 (modelo base); scripts auxiliares bajo Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (desempaquetables a safetensors BF16 con `tensix-bfp-gptq`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron 3.5 Lightning de NVIDIA, con una arquitectura híbrida que combina capas de atención con capas Mamba-2 (state space models), según se desprende de la descripción de la cuantización ("attention, Mamba-2 & shared expert `bfloat8_b`"). Se trata de un Mixture-of-Experts con expertos enrutados y un experto compartido, lo que explica la nomenclatura 30B-A3B. La model card también menciona tensores MTP (multi-token prediction) en el modelo base, que esta cuantización excluye deliberadamente (`num_nextn_predict_layers = 0`).

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta variante es la cuantización mediante bloques de punto flotante nativos de Tensix, con precisión diferenciada por tipo de tensor: 4 bits para los expertos enrutados (el componente dominante en parámetros) y 8 bits para las partes más sensibles. La fidelidad se documenta con una KL media de 0,0328 frente al BF16, y con una coincidencia greedy-32 idéntica a transformers en la configuración de un chip (PCC por capa ≥ 0,999985) y de dos chips con tensor parallelism (PCC ≥ 0,999979).

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, italiano y japonés.
- Razonamiento y matemáticas: el modelo base Nemotron está orientado a tareas de razonamiento, aunque la model card no detalla benchmarks concretos.
- Generación de código: capacidad esperable en la familia Nemotron, no verificada en la documentación disponible.
- Soporte multilingüe limitado a los seis idiomas listados.
- Inferencia en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Soporte de tensor parallelism (TP2) para distribución en dos chips.
- Capacidad de desempaquetado a BF16 para su uso en otros entornos (transformers, vLLM, etc.) mediante `tensix-bfp-gptq`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia en clústeres Tenstorrent Blackhole (TT-QuietBox 2): el modelo está empaquetado para ejecutarse directamente en NPUs Tensix con `tensix-runner`, con 854,89 tok/s de prefill y 91,09 tok/s de decode en un chip, o 1.022,35 y 110,59 tok/s en configuración TP2. Es adecuado para entornos que buscan alternativas a GPU NVIDIA con bajo consumo (67,4 W y 0,690 J/token en un chip).
- Despliegue en infraestructura Wormhole o Blackhole con restricciones energéticas: el consumo medido de 67,4 W en un chip y 113,5 W en dos, con 0,69-0,98 J por token, lo hace atractivo para inferencia en el borde o en centros de datos con presupuesto térmico ajustado.
- Investigación en cuantización de punto flotante en bloque: el repositorio documenta la metodología BFP4/BFP8 con métricas KL y PCC por capa, lo que lo convierte en una referencia reproducible para estudiar cuantización de MoE en hardware no convencional.
- Evaluación comparativa de fidelidad de cuantización: la métrica KL de 0,0328 sobre 8.188 posiciones permite comparar esta variante frente a otras cuantizaciones del mismo modelo base en tareas de generación libre.
- Generación de texto multilingüe en producción sobre NPU: los seis idiomas soportados permiten cubrir mercados europeos y japonés con un único punto de despliegue, siempre que el entorno objetivo sea Tenstorrent.
- Desarrollo de kernels y tooling para Tensix: el proyecto incluye `tensix-runner`, `tensix-kernels` y `tensix-bfp-gptq`, útiles para ingenieros que construyen pipelines de inferencia sobre tt-metal y tt-forge.
- Prototipado de modelos MoE de 30B en entornos de investigación con acceso a TT-QuietBox: permite validar hipótesis sobre razonamiento y generación sin recurrir a GPU de gama alta.

## Benchmarks y rendimiento

Rendimiento en hardware Tenstorrent Blackhole (p300c, límite de placa 180 W, batch 1, decode trazado sin MTP):

| Configuración | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 (TP2) | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |

Fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| KL media frente a BF16 | 0,0328 |
| Posiciones evaluadas | 8.188 (WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 (1 chip) | 31+1/32; PCC por capa ≥ 0,999985 |
| Coincidencia greedy-32 (TP2, 2 chips) | 30+2/32; PCC por capa ≥ 0,999979 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica en el sentido tradicional; el modelo corre en memoria de NPU Tensix. El repositorio empaquetado ocupa 19,6 GB.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c y TT-QuietBox 2).
- Configuraciones validadas: 1 chip (un solo dispositivo) y 2 chips con tensor parallelism (TP2).
- Consumo medido: 67,4 W (1 chip) y 113,5 W (2 chips) con límite de placa de 180 W.
- Despliegue en GPU consumer: no está soportado de forma nativa; sería necesario desempaquetar a BF16 con `tensix-bfp-gptq`, lo que elevaría los requisitos de memoria muy por encima de lo que cabe en una GPU consumer típica.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; también es posible desempaquetar a BF16 para usar con transformers u otros runtimes.
- Latencia y throughput: ver tabla de benchmarks (hasta 116,21 tok/s de decode sostenido en TP2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4 (esta ficha) | 30B totales / 3B activos (según nombre) | No disponible | OpenMDW-1.1 | Tenstorrent Tensix (Wormhole, Blackhole) | Hugging Face, 115 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (modelo base) | 30B totales / 3B activos (según nombre) | No disponible | OpenMDW-1.1 | GPU NVIDIA (BF16) | Hugging Face (oficial) |
| Otras cuantizaciones del mismo modelo base | 30B / 3B | No disponible | OpenMDW-1.1 | GPU (INT4/INT8/FP8, etc.) | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (30B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La cuantización introduce pérdida de fidelidad: KL media de 0,0328 frente a BF16; en tareas sensibles a la precisión numérica (cálculo exacto, código crítico) conviene validar frente al modelo base.
- El modelo está empaquetado para Tensix; fuera de ese hardware requiere desempaquetado a BF16, con el coste de memoria y latencia asociado.
- Los tensores MTP se han excluido (`num_nextn_predict_layers = 0`), por lo que no se aprovecha la decodificación especulativa multi-token del modelo base.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto en la información disponible.
- Licencia OpenMDW-1.1: es necesario revisar sus términos antes de uso comercial; los scripts auxiliares están bajo Apache 2.0.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- El modelo base es propiedad de NVIDIA; las condiciones de uso del modelo base deben respetarse igualmente.
- No se han publicado benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar su rendimiento en razonamiento o código a partir de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md (ruta referenciada en la model card)
