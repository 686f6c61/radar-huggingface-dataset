# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantización de los pesos de texto de nvidia/Cosmos3-Nano preparada por Xylolabs para su ejecución sobre NPUs Tenstorrent Tensix (familia Blackhole). El paquete conserva únicamente la torre de texto: se eliminan el encoder de visión, el VAE de vídeo y el tokenizador de audio del modelo original, de modo que el artefacto resultante es un modelo de generación de texto puro, empaquetado en formato de tiles Tensix con cuantización en bloque de coma flotante (BFP4 y BFP8) sobre atención y MLP.

La relevancia del artefacto es de infraestructura más que de modelado: demuestra que un modelo de la familia Cosmos 3 puede servirse en hardware Tenstorrent con pérdida de calidad medida (KL media de 0,03028 frente a BF16 en la variante BFP4 y 0,00078 en BFP8, sobre 16.272 posiciones de texto en inglés y coreano) y con rendimiento medido en un chip Blackhole de una placa p300c (4.734 tok/s de prefill pp512 y 30,9 tok/s de decodificación tg128 en BFP4).

El repositorio ocupa 13,8 GB e incluye dos carpetas empaquetadas: `text-bfp4-packed/` (6,409 GB) y `text-bfp8-packed/` (9,881 GB). Los pesos no se cargan con transformers directamente, sino con la herramienta tensix-runner o, previo desempaquetado a bf16, con el módulo `tensix_bfp.packed` de tensix-bfp-gptq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto de Cosmos3-Nano; inicialización declarada por NVIDIA a partir de Qwen3-VL-8B) |
| Parametros totales | no disponible (el recuento del repo no está verificado; no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención y MLP, resto bf16; BFP8 (bfloat8_b) en atención y MLP, resto bf16; block floating point con tiles Tensix |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | openmdw-1.1 (con la licencia Apache 2.0 heredada de Qwen3-VL-8B aplicándose en paralelo) |
| Formato de pesos | safetensors en el repo; carpetas empaquetadas en bytes de tiles TT-NN (`tensix_pack.json`, `quant4.json`); desempaquetable a bf16 para transformers |

## Arquitectura y entrenamiento

El modelo subyacente, nvidia/Cosmos3-Nano, es un modelo multimodal de la familia Cosmos 3; NVIDIA identifica Qwen3-VL-8B como fuente de inicialización en la tabla 2 del informe técnico de Cosmos 3. Esta ficha describe exclusivamente la torre de texto cuantizada: la generación, el encoder de visión, el VAE de vídeo y el tokenizador de audio quedan fuera del paquete. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

La innovación técnica del artefacto es el esquema de cuantización en coma flotante por bloques adaptado a Tensix: atención y MLP se almacenan como bfloat4_b o bfloat8_b, el resto de pesos permanece en bf16 y todo se serializa como tiles nativos de TT-NN, lo que evita conversiones en tiempo de carga. Las carpetas empaquetadas contienen valores idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). La verificación en dispositivo compara 32 tokens greedy con transformers sobre los mismos pesos y comprueba las capas 0, 18 y 35 con PCC de al menos 0,99998.

## Capacidades

- Generación de texto autoregresiva en el formato del modelo base, con plantilla de chat soportada (la evaluación KL incluye texto plano y texto envuelto en la plantilla de chat).
- Razonamiento y respuesta conversacional heredados de la torre de texto de Cosmos3-Nano; no se documentan modos de pensamiento explícitos ni etiquetas think en esta variante.
- Capacidades multilingües: la model card solo evidencia inglés y coreano en la evaluación de calidad; el resto de idiomas no está verificado.
- Sin capacidades de visión, vídeo ni audio en este paquete, al haberse eliminado el encoder de visión, el VAE y el tokenizador de sonido.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Decodificación trazada (traced decode) en tensix-runner; no se menciona decodificación especulativa ni MTP (la decodificación medida es explícitamente "plain decode, no MTP").

## Casos de uso

- Servicio de generación de texto en NPUs Tenstorrent: despliegue de la variante BFP4 en una placa Blackhole p300c para inferencia por lotes de 1 con 30,9 tok/s de decodificación y 4.734 tok/s de prefill, adecuado para cargas interactivas de un solo usuario por chip.
- Evaluación de hardware alternativo a GPU: uso del paquete como banco de pruebas reproducible para comparar latencia, potencia (61,7 W en decodificación BFP4) y calidad frente a implementaciones en CUDA.
- Prototipado de asistentes conversacionales en inglés y coreano: la pérdida de calidad medida en esos dos idiomas es baja (KL 0,00078 en BFP8), lo que permite validar respuestas antes de invertir en un despliegue mayor.
- Investigación sobre cuantización en coma flotante por bloques: las dos variantes (BFP4 y BFP8) con la misma arquitectura permiten estudiar la curva calidad-coste (6,4 GB frente a 9,9 GB) con una métrica KL publicada y reproducible.
- Destilación y generación de datos sintéticos en entornos con restricciones de memoria: el paquete BFP4 de 6,4 GB cabe en un chip Blackhole y puede generar corpus de texto a bajo consumo energético.
- Integración en pipelines de transformers previo desempaquetado: el comando `tensix_bfp.packed unpack` produce un checkpoint bf16 que se puede cargar con la librería estándar para tareas de ajuste fino o evaluación con herramientas convencionales.
- Despliegue en clústeres TT-QuietBox 2: al estar pensado para una placa p300c con un chip Blackhole, encaja en nodos de inferencia de bajo consumo donde el presupuesto energético es el factor limitante.

## Benchmarks y rendimiento

Calidad de cuantización (KL media frente a BF16 sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, texto plano y con plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| text-bfp4-packed | Atención y MLP bfloat4_b; resto bf16 | 6,409 | 0,03028 |
| text-bfp8-packed | Atención y MLP bfloat8_b; resto bf16 | 9,881 | 0,00078 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, lote 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones, TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token con prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| text-bfp4-packed | 4.734 | 108,2 | 30,9 | 29,0 | 61,7 |
| text-bfp8-packed | 4.542 | 112,7 | 28,0 | 26,4 | 68,2 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, en concreto un chip Blackhole de una placa p300c; el paquete no está pensado para GPU.
- VRAM: no aplica; el modelo se ejecuta sobre memoria del dispositivo Tensix. El tamaño empaquetado es de 6,409 GB (BFP4) y 9,881 GB (BFP8).
- GPU recomendadas: no disponible; no se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para esta variante; el desempaquetado a bf16 produce un checkpoint mayor que el paquete y no se especifica su tamaño exacto.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior) para ejecución nativa en Tensix; tensix-bfp-gptq (`python -m tensix_bfp.packed unpack`) para convertir a bf16 y cargar con transformers.
- Latencia y throughput: primer token en 108,2 ms (BFP4) y 112,7 ms (BFP8) con prompt de 512 tokens; decodificación de 30,9 y 28,0 tok/s respectivamente; consumo de 61,7 W y 68,2 W en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | no disponible | no disponible | KL 0,03028 vs BF16 | openmdw-1.1 + Apache 2.0 heredada | Hugging Face, 134 descargas |
| Cosmos3-Nano-Text-Tensix-BFP8 (misma familia) | no disponible | no disponible | KL 0,00078 vs BF16 | openmdw-1.1 + Apache 2.0 heredada | Hugging Face |
| nvidia/Cosmos3-Nano (base, BF16) | no disponible | no disponible | referencia | openmdw-1.1 | Hugging Face |
| Qwen3-VL-8B-Instruct (origen de inicialización) | 8B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El paquete solo contiene la torre de texto: no puede procesar imágenes, vídeo ni audio, a diferencia del modelo base.
- La cuantización BFP4 introduce una pérdida de calidad medible (KL media de 0,03028 frente a BF16); para aplicaciones sensibles a la fidelidad conviene usar la variante BFP8 o el modelo base.
- La evaluación de calidad solo cubre inglés y coreano; el comportamiento en castellano y otros idiomas no está verificado.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de memoria.
- La licencia openmdw-1.1 se combina con la licencia Apache 2.0 heredada de Qwen3-VL-8B; es necesario revisar ambas antes de un uso comercial.
- Los pesos están en formato de tiles Tensix y requieren tensix-runner e4361257 o posterior; no se cargan directamente con transformers sin desempaquetar.
- No se documentan sesgos específicos, tasas de alucinación ni comportamiento de tool calling; deben evaluarse empíricamente antes de producción.
- El rendimiento publicado corresponde a un único chip Blackhole con lote 1 y relojes de fábrica; no debe extrapolarse a configuraciones multi-chip sin medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico de Cosmos 3: https://arxiv.org/html/2606.02800v2
- Model card de Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Apache 2.0 heredada: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4/blob/main/BENCHMARKS.md
