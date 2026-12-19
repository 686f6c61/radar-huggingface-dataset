# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización en punto flotante de bloque (block floating point, BFP4/BFP8) del modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs como proyecto comunitario independiente. El objetivo es empaquetar los pesos en tiles Tensix para ejecutar inferencia sobre aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante el stack tt-metal/ttnn/tt-forge, sin depender de GPUs de NVIDIA.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí la nomenclatura 30B-A3B), con capas de atención y Mamba-2 según la model card. La cuantización reduce el repositorio a 19,554 GB empaquetados: los expertos enrutados usan `bfloat4_b`, mientras que la atención, Mamba-2 y el experto compartido se mantienen en `bfloat8_b`, y el resto en `bf16`/`fp32`. La divergencia media medida (KL de 0,0328 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano) indica una degradación moderada respecto al BF16 de referencia.

Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE de 30B en hardware Tensix con un consumo de 67,4 W por chip y 0,690 J/token en configuración de un solo chip Blackhole, lo que lo sitúa en el segmento de inferencia de bajo consumo energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas de atención y Mamba-2 (según model card) |
| Parametros totales | 30B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B por token (según nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, Mamba-2, experto compartido), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`) |
| Tamano del repositorio | 19,6 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria declarada | transformers (metadatos); ejecución vía tensix-runner |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE con capas de atención y Mamba-2, con 30B parámetros totales y 3B activos. La cuantización aplicada por Xylolabs utiliza un esquema de point flotante de bloque asimétrico por capa: los expertos enrutados (la mayor parte del peso) se comprimen a 4 bits (`bfloat4_b`), mientras que las capas más sensibles (atención, Mamba-2 y el experto compartido) se mantienen en 8 bits (`bfloat8_b`), y el resto en `bf16`/`fp32`. Los tensores opcionales MTP (multi-token prediction) se excluyen (`num_nextn_predict_layers = 0`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de decodificación especulativa en esta versión; la model card indica explícitamente "plain traced decode (MTP off)". La cuantización se validó comparando la salida greedy-32 con transformers: coincidencia de 31+1/32 en un chip, 30+2/32 en TP2 y TP4, con un PCC mínimo por capa de 0,999979.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento y generación de código heredados del modelo base Nemotron, aunque no se documentan benchmarks específicos en esta ficha.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner y tensix-kernels.
- Soporte de paralelismo tensorial (TP2 y TP4) en configuraciones multi-chip (TT-QuietBox 2).
- Conversión bidireccional: desempaquetado a BF16 mediante `tensix_bfp.packed unpack`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en edge y servidores: con 67,4 W por chip Blackhole y 0,690 J/token, el modelo es adecuado para despliegues donde la eficiencia energética es crítica, como centros de datos con restricciones térmicas o presupuesto eléctrico ajustado.
- Servicio de chat multilingüe: los seis idiomas soportados permiten atender consultas en inglés, español, francés, alemán, italiano y japonés desde un único despliegue, sin necesidad de enrutar por idioma.
- Escalado horizontal con TP2/TP4: en TT-QuietBox 2 con 4 chips se alcanzan 144,01 tokens/s en régimen estable, lo que permite servir cargas concurrentes en entornos de investigación con hardware Tenstorrent ya desplegado.
- Evaluación comparativa de cuantización: el repositorio incluye BENCHMARKS.md con métricas KL y de rendimiento, útil para investigadores que estudian el impacto de BFP4/BFP8 en modelos MoE.
- Prototipado en NPU alternativas a GPU: equipos que quieran validar flujos de inferencia sin depender de CUDA pueden usar este paquete como referencia reproducible con tensix-runner.
- Investigación en eficiencia de memoria: el empaquetado en tiles Tensix y el esquema mixto BFP4/BFP8 sirven como caso de estudio para técnicas de compresión de MoE.
- Despliegue en entornos con requisitos de licencia permisiva: OpenMDW-1.1 facilita la integración en productos comerciales sujetos a los términos de dicha licencia.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificación trazada simple, MTP desactivado):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Calidad de la cuantización: divergencia KL media de 0,0328 sobre 8.188 posiciones evaluadas en WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/NPU: el repositorio empaquetado ocupa 19,6 GB; el desempaquetado a BF16 requiere aproximadamente el doble de espacio en disco.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). En Blackhole p300c se han medido 67,4 W con un chip, 113,5 W con dos y 199,9 W con cuatro.
- No cabe en GPU consumer convencional en formato Tensix; el modelo base BF16 sí podría ejecutarse en GPUs con suficiente VRAM, pero esta ficha no documenta esa ruta.
- Opciones de despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; desempaquetado a BF16 con tensix-bfp-gptq para su uso con transformers.
- Latencia y throughput: 91,09 tokens/s (tg128) con un chip, 110,59 con dos y 130,11 con cuatro; en régimen estable, 97,74, 116,21 y 144,01 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 | 30B totales / ~3B activos | No disponible | KL 0,0328; 91-144 tok/s en Blackhole | OpenMDW-1.1 | Hugging Face (82 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / ~3B activos | No disponible | Referencia BF16 | OpenMDW-1.1 | Hugging Face |
| Otros MoE de 30B en BFP4 para NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,0328, lo que puede degradar tareas sensibles a la precisión numérica.
- El modelo está empaquetado específicamente para Tensix; no es directamente ejecutable en GPU sin desempaquetar a BF16 mediante tensix-bfp-gptq.
- No se documenta la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- No se documentan capacidades de tool calling, agentes ni visión; no deben asumirse.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a dicha empresa.
- Los tensores MTP están excluidos, por lo que no se aprovecha la decodificación especulativa multi-token.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgos.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; los scripts auxiliares están bajo Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
