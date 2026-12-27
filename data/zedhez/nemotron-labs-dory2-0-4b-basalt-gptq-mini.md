# ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini

## Resumen

Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini es un empaquetado no oficial, creado por el usuario ZedHez, del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B en un formato de cuantización propietario denominado Basalt (`.basalt`). El modelo subyacente es un modelo de razonamiento de 4.000 millones de parámetros desarrollado por NVIDIA Labs, con arquitectura híbrida de producto delta con compuertas (GDP, *Gated Delta Product*) y atención **NoPE** (sin codificación posicional) a lo largo de 52 capas físicas organizadas como 14 capas de entrada, 24 recurrentes repetidas K veces y 14 capas de salida, con una ventana de contexto nativa de 262.144 tokens.

El pack Basalt-GPTQ-Mini reduce el tamaño de los pesos a 2,615 GiB, un 20,4 % menos que el pack NVFP4 oficial (3,285 GiB), mediante embeddings de tokens cuantizados en IQ4_NL y cuantización GPTQ NVFP4 calibrada por activaciones aplicada a las 8 matrices MLP MXFP8 de mayor tamaño, mientras conserva intactos el resto de tensores NVFP4 y MXFP8. Incluye además un motor precompilado (`engine/bin/basalt`) con kernels fusionados que soporta decodificación especulativa y ejecución en tarjetas de arquitectura sm_120 (RTX 5090).

Es relevante porque demuestra una vía práctica para servir un modelo de 4B con contexto de 262K en una GPU de consumo: el pack ocupa 2,615 GiB, la inferencia completa a 262K requiere 19,43 GiB de VRAM en una RTX 5090 y la velocidad alcanza 268 tok/s en generación de razonamiento en un solo flujo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención NoPE y Gated Delta Product (GDP) recurrente; 52 capas físicas (14 entrada + 24 recurrentes × K loops + 14 salida); 3 reflexiones de Householder por token |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No disponible (no es MoE; la arquitectura recurrente por bucles no se documenta como sparse) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (216 tensores, 1,471 GiB), MXFP8 (184 tensores, 0,830 GiB), IQ4_NL (embedding de tokens, 0,211 GiB), BF16 (67 tensores, 0,073 GiB), F32 (522 tensores, 0,006 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (etiqueta `other` en HF con enlace a openmdw.ai/license/1-1/) |
| Formato de pesos | `.basalt` nativo (Basalt), 2,615 GiB; derivado de GGUF (BF16) y NVFP4 oficiales de NVIDIA |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de NVIDIA Labs con dos mecanismos específicos. La atención está configurada como NoPE (sin positional encoding explícito), lo que permite que el modelo extrapole a contextos largos sin reentrenamiento posicional. La capa recurrente es un Gated Delta Product: en lugar de una recurrencia de estado simple (SSM) o una atención lineal escalar, utiliza tres reflexiones de Householder por token para actualizar el estado matricial, lo que dota a la recurrencia de mayor capacidad representacional. Las 24 capas recurrentes se recorren K veces (en los benchmarks con K=4) entre las 14 capas de entrada y las 14 de salida, por lo que el modelo ejecuta un número de operaciones equivalente a muchas más capas que las 52 físicas en función de K.

El pack Basalt-GPTQ-Mini no es un modelo nuevo: es una recuantización del checkpoint oficial NVFP4 de NVIDIA. La recuantización GPTQ NVFP4 se aplicó a las 8 matrices MLP MXFP8 más grandes con calibración por Hessiana orientada a activaciones, mientras que los embeddings de tokens se cuantizaron en IQ4_NL (18 bytes por 32 valores). No hay información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos pertenecen a la model card oficial de NVIDIA, no a esta ficha del pack.

## Capacidades

- Generación de texto en inglés con razonamiento de cadena larga, habilitable mediante modo *thinking* (`thinking mode`) y especulativo.
- Razonamiento matemático (GSM8K) y generación de código (HumanEval), con soporte de modo thinking y no-thinking.
- Tool calling / function calling con salida JSON validada: 16/16 llamadas con argumentos JSON válidos y 0 fugas de XML en las pruebas del autor.
- Razonamiento de múltiples pasos y uso como agente, gracias a la ventana de 262.144 tokens y al modo thinking.
- Atención a contexto muy largo sin degradación posicional apreciable, al no usar codificaciones posicionales.
- Decodificación especulativa integrada en el motor Basalt (opción `--loop-draft 7`) para acelerar la generación.
- Multilingüe: únicamente inglés declarado (`language: en`).

## Casos de uso

- Razonamiento sobre repositorios completos: con 262K tokens de contexto, el modelo puede ingerir documentos técnicos, código y ficheros de configuración enteros y razonar sobre ellos en una sola pasada sin truncado.
- Generación de código asistida y revisión de código: HumanEval pass@1 del 86,0 % en modo no-thinking en este pack lo hace apto para completado y generación de funciones en pipelines de desarrollo.
- Agentes de automatización con tool calling: la tasa 16/16 de llamadas válidas con JSON permisos lo hace viable como planificador de acciones en flujos de trabajo multi-paso.
- Resolución de problemas matemáticos de varios pasos: el modo thinking con 81,0 % en GSM8K permite usarlo como componente de razonamiento en cadenas de cálculo verificables.
- Servicio de inferencia en tarjetas de consumo: a 2,615 GiB y 268 tok/s en una RTX 5090, es apto para desplegar un asistente local con contexto largo sin infraestructura de centro de datos.
- Extracción de información estructurada sobre documentos largos: el modo no-thinking con salida JSON permite extraer campos en procesos batch sobre documentos extensos con baja latencia.
- Investigación en arquitecturas recurrentes: las opciones de número de bucles K, `--loop-draft` y `BASALT_DORY2_LAST_LOOP` hacen de este pack una herramienta para estudiar el compromiso precisión-velocidad-memoria en decodificación.

## Benchmarks y rendimiento

Los datos de la tabla provienen del propio autor del pack en bases de 4.800 tokens OOD y 17.652 tokens de evaluación. El pack `Official NVFP4` es la referencia de NVIDIA (no re-publicado); `GPTQ NanoHead` es el otro pack publicado por el mismo autor.

| Metrica | GPTQ Mini (este pack) | GPTQ NanoHead | Official NVFP4 |
|---|---|---|---|
| Top-1 vs BF16 | 96,30 % | 95,85 % | 96,50 % |
| KLD vs BF16 (nats) | 0,01479 | 0,01796 | 0,01319 |
| PPL ratio vs BF16 | 1,0170 | no disponible | no disponible |
| GSM8K thinking (finished / all prompts) | 91,5 % / 81,0 % | 84,5 % (no desglosado) | no disponible |
| GSM8K non-thinking | 83,0 % | no disponible | no disponible |
| HumanEval non-thinking pass@1 | 86,0 % | 86,6 % | no disponible |
| Tool calls (JSON válido) | 16/16 | no disponible | no disponible |
| K4 draft7 throughput conv/struct/prose (tok/s) | 237 / 336 / 229 | 244 / 355 / 247 | no disponible |
| Thinking single-stream (tok/s) | 268 | 286 | no disponible |

Además, en la prueba out-of-distribution con 4.800 tokens de documentación Basalt, C++ y Python (disjuntos de los prompts de calibración de la Hessiana), el pack obtuvo Top-1 del 93,47 % y KLD de 0,02550 nats.

## Requisitos de hardware

- VRAM total a contexto completo de 262K: 19,43 GiB en una RTX 5090 (medido con `nvidia-smi`, incluyendo ≈0,95 GiB de escritorio). Con la variable `BASALT_DORY2_LAST_LOOP=1` en el pack oficial, la caché KV baja unas 2,5 veces hasta ≈10,6 GiB totales (con compromiso de precisión documentado).
- GPU recomendada: NVIDIA RTX 5090 (sm_120) es la referencia medida por el autor; el pack incluye binario precompilado para sm_120 y un parche de código fuente para otras GPU.
- Compatibilidad con GPU de consumo: sí, cabe en una RTX 5090; la memoria de pesos es de 2,615 GiB, por lo que el peso en sí cabe en tarjetas de 4 GiB o menos, pero el contexto completo exige más VRAM por la caché KV.
- Opciones de despliegue: motor Basalt precompilado incluido (`engine/bin/basalt`); el pack no es compatible con el PR #4612 de llama.cpp estándar sin el parche que añade soporte de `token_embd` en IQ4_NL (se incluye el parche en `engine/`). No hay datos sobre vLLM, Ollama, TGI u otras plataformas.
- Rendimiento medido en RTX 5090 (K=4, `--loop-draft 7`): 237 / 336 / 229 tok/s en los fixtures conv / struct / prose; 268 tok/s en generación thinking de un solo flujo; prefill 3784 tok/s a 16K y 3458 tok/s a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de publicacion |
|---|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini (este pack) | 4B | 262.144 | OpenMDW-1.1 | Pack comunitario, 2,615 GiB |
| Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead | 4B | 262.144 | OpenMDW-1.1 | Pack comunitario del mismo autor, 2,306 GiB |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 4B | 262.144 | OpenMDW-1.1 | Checkpoint oficial de NVIDIA, 3,285 GiB |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4B | 262.144 | OpenMDW-1.1 | Checkpoint oficial de NVIDIA, referencia BF16 |

No se dispone de datos de modelos comparables de otros fabricantes con arquitectura GDP/NoPE similares en la información proporcionada.

## Limitaciones y advertencias

- Es un pack no oficial de la comunidad, creado por el usuario ZedHez y no por NVIDIA; el autor lo etiqueta explícitamente como "unofficial community release".
- El pack requiere el motor Basalt precompilado (sm_120) o aplicar el parche de código fuente para otras GPU; no funciona directamente con llama.cpp estándar sin el parche de soporte de IQ4_NL para `token_embd`.
- El modo de ahorro de memoria `BASALT_DORY2_LAST_LOOP=1` reduce la caché KV pero conlleva un compromiso de precisión que el autor señala pero no cuantifica en detalle.
- Modelo solo en inglés: los idiomas declarados se limitan a `en`.
- Riesgo de alucinación inherente a modelos de 4B; no hay datos específicos de tasas de alucinación en la información disponible.
- Licencia OpenMDW-1.1 (etiqueta `other` en Hugging Face): debe revisarse el texto completo en enlace antes de uso comercial; no se dispone de un resumen de restricciones concretas.
- Los datos de benchmarks proceden del propio autor del pack y no de una evaluación independiente.
- El pack tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de tracción ni de validación por terceros.
- El KLD es ligeramente superior al del checkpoint NVFP4 oficial (0,01479 frente a 0,01319 nats) y el Top-1 es 0,20 puntos porcentuales inferior (96,30 % frente a 96,50 %): el pack es ligeramente menos fiel que el oficial.

## Enlaces

- [Hugging Face: ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini](https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini)
- [Hugging Face: NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (referencia BF16)](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)
- [Hugging Face: NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 (checkpoint oficial)](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4)
- [Hugging Face: ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead (pack hermano)](https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead)
- [Hugging Face: ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt (otro pack del autor)](https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt)
- [Hugging Face: perfil del autor ZedHez](https://huggingface.co/ZedHez)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
