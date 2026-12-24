# WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090

## Resumen

Ternary Bonsai 2.5 27B NInfer 3090 es un artefacto de inferencia empaquetado en formato nativo `.ninfer` por el usuario WarlaxZ a partir de Ternary Bonsai 2.5 27B de Prism ML, que a su vez es una cuantización ternaria de Qwen3.8-27B. El modelo emplea pesos ternarios (-1, 0, +1) con una escala FP16 cada 128 pesos, lo que corresponde a 2,125 bits por peso, y se distribuye como un único fichero de 8,87 GiB pensado para ejecutarse en tarjetas de 24 GB como la RTX 3090 y en Tesla V100.

El artefacto está orientado a despliegues con la bifurcación `ashalliants/ninfer-3090` del motor NInfer, e incluye torre de texto, torre de visión de Qwen3.8-27B, cabeza MTP y adaptador DFlash2 para decodificación especulativa, además de una cabeza de propuesta opcional para los 131.072 tokens más frecuentes. La relevancia práctica radica en que permite servir un modelo multimodal de 27.000 millones de parámetros con codificación ternaria y contexto declarado de 262.144 tokens en hardware consumer o de centro de datos antiguo, con tasas de decodificación medidas entre 67,6 y 112,8 tok/s en una V100-PCIE-32GB.

El repositorio se actualizó el 24 de diciembre de 2026 y acumula 553 descargas y 2 likes. No es un checkpoint de Transformers, ni safetensors, ni GGUF utilizable por llama.cpp: las compilaciones antiguas de NInfer lo rechazan al arrancar porque no reconocen el formato de pesos `t2_g128_fp16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformador híbrido con bloques GDN/SSM según la receta de conversión) |
| Parametros totales | 27B (modelo base Qwen3.8-27B; pesos efectivos codificados en ternario a 2,125 bits por peso) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según la medición de `ninfer-serve` reportada en la model card) |
| Tipos de cuantizacion | Ternaria (-1, 0, +1) con escala FP16 por cada 128 pesos (`t2_g128_fp16`); adaptador DFlash2 en Q4; KV cache en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` nativo (contenedor versión 3, 1.193 objetos: 1.187 tensores y 6 recursos); fichero `bonsai2_5_27b.ninfer` de 9.520.051.456 bytes (8,87 GiB) |

## Arquitectura y entrenamiento

El artefacto deriva de Prism ML Ternary Bonsai 2.5 27B, una construcción ternaria del modelo Qwen3.8-27B. Las proyecciones del bloque de texto, salvo los controles A/B del bloque GDN, la cabeza de salida y la tabla de tokens, se almacenan como `t2_g128_fp16`: códigos ternarios con escala FP16 cada 128 pesos. Los pesos están rotados con transformada de Hadamard dentro del checkpoint, de modo que el runtime rota las activaciones correspondientes de forma fusionada en las operaciones que las producen. La receta de conversión deshace además las convenciones del exportador de llama.cpp (orden de las cabezas de valor GDN, normas `1 + w`, `ssm_a`).

La parte multimodal aporta la torre de visión y los recursos de frontend de Qwen3.8-27B, que comparten la geometría del modelo. Se incluyen una cabeza MTP y un adaptador DFlash2 entrenados originalmente por ProCreations contra Bonsai 2; dado que Bonsai 2.5 se ajustó a partir de Bonsai 2, no existe todavía un adaptador DFlash2 entrenado específicamente para 2.5. La cabeza MTP propia de Prism ML viene incluida en el GGUF de 2.5 y puede usarse mediante el conversor de la bifurcación, aunque en una Tesla V100 la cabeza de ProCreations obtiene mayor aceptación (75 % y 3,24 tokens por ronda frente a 48 % y 2,44). La cabeza de propuesta cubre las filas de los 131.072 tokens más frecuentes de la cabeza ternaria de salida, es sin pérdidas y solo se carga con `--lm-head-draft`; en la 3090 no mostró diferencias de velocidad. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo multimodal (pipeline `image-text-to-text`).
- Razonamiento y codificación gracias a su base Qwen3.8-27B, con hasta 262.144 tokens de contexto verificados en serving.
- Decodificación especulativa mediante cabeza MTP (3 borradores) y adaptador DFlash2 (7 borradores), con 78 % de aceptación y 3,32 tokens por ronda en la configuración MTP3 medida en V100.
- Atención a imágenes: torre de visión integrada y recursos de frontend de Qwen3.8-27B.
- Memoria de contexto larga verificada con pruebas de needle-recall en prosa sobre 262.144 tokens.
- Inferencia con KV cache cuantizada en INT8 y prefijado por bloques (`--prefill-chunk 2048`).
- No se documenta soporte de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Asistente multimodal de sobremesa en una RTX 3090: el artefacto cabe en 8,87 GiB de pesos, dejando margen para la torre de visión, la KV cache INT8 y el contexto largo; permite conversaciones con imágenes y texto en un único equipo de 24 GB.
- Servicio de resúmenes y preguntas sobre documentos extensos: con 262.144 tokens de contexto y needle-recall medido, se pueden cargar manuales, actas o informes completos y consultarlos con preguntas de recuperación en prosa.
- Generación de código asistida en local: con 67,6 tok/s en decodificación plana y hasta 112,8 tok/s con MTP3 en V100, es viable como autocompletado o chat de programación en entornos sin acceso a la nube.
- Transcripción descriptiva de capturas y diagramas: la torre de visión permite describir interfaces, diagramas de arquitectura o gráficos enviados en un chat conversacional.
- Despliegue en hardware de centro de datos antiguo: una Tesla V100-PCIE-32GB con 80 SM sostiene 1.095 tok/s de prefijado a 1.024 tokens y 84,4–88,3 tok/s en serving con MTP3, lo que permite reaprovechar aceleradores que no soportan cuantizaciones modernas de 4 bits.
- Evaluación de cuantización ternaria en investigación: el artefacto incluye un informe de conversión (`bonsai2_5_27b.ninfer.conversion.json`) con cada objeto, su origen, formato y método, útil para reproducir y auditar el proceso.
- Distribución de modelo único en pipelines offline: un solo fichero `.ninfer` con suma de comprobación SHA-256 conocida facilita el aprovisionamiento reproducible de nodos de inferencia.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para Ternary Bonsai 2.5 27B sobre una Tesla V100-PCIE-32GB (sm_70, límite de 200 W, Linux, CUDA 12.9), con `ninfer_bench --kv-dtype int8 -r 2 --warmup 1`, corpus bench y decodificación greedy. "Ahora" corresponde a una compilación con prefijado ternario `sm_70` sobre cuBLAS FP16 y decodificación con `dp4a` nativo; "antes" es el commit `ff334f836` de master.

| Metrica | Ahora | Antes |
|---|---:|---:|
| Prefijado, 1.024 tokens | 1.095 tok/s | 325 tok/s |
| Prefijado, 4.096 tokens | 1.068 tok/s | 321 tok/s |
| Prefijado, 16.384 tokens | 979 tok/s | 311 tok/s |
| Decodificacion, MTP 3 borradores (`-pg 2048,256`) | 112,8 tok/s (78 % aceptado, 3,32/ronde) | 85,1 tok/s (75 %, 3,24/ronde) |
| Decodificacion plana | 67,6 tok/s | 34,0 tok/s |
| Decodificacion, DFlash2 7 borradores | no ejecutado | 56,0 tok/s (22 %, 2,50/ronde) |

Otras medidas reportadas: comparación de cabezas MTP en V100 con 3 borradores, 85,1 tok/s (75 % de aceptación, 3,24 tokens por ronda) con la cabeza de ProCreations frente a 64,0 tok/s (48 %, 2,44) con la de Prism ML, ambas tomadas antes del cambio a decodificación `dp4a`. El adaptador DFlash2 en Q4 decodificó un 4,5 % más rápido que en Q8 sobre cuatro prompts, con longitud de aceptación de 3,97 frente a 4,00. En serving con `ninfer-serve`, MTP3, `--prefill-chunk 2048`, KV INT8 y contexto de 262.144 tokens sobre la misma tarjeta a 200 W, se midieron 84,4–88,3 tok/s a 2K y 73,2–75,4 tok/s a 16K; dos peticiones simultáneas de 2K alcanzaron 82,4–87,0 tok/s agregados, frente a 64,7–65,6 tok/s con `NINFER_SM70_T2_HMMA=0`. En una V100 PCIe de 80 SM a 150 W con MTP3 y KV INT8 se sirvió un tutorial de ordenación a 84,4–88,3 tok/s a 2K y 73,2–75,4 tok/s a 16K.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de velocidad de la RTX 3090 corresponden al artefacto anterior, Ternary Bonsai 2 27B, y no a 2.5.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 8,87 GiB en disco (1.193 objetos, 2,125 bits por peso); a ello hay que sumar la torre de visión, la KV cache INT8 y los búferes de activación, por lo que el conjunto encaja cómodamente en 24 GB y queda margen para contexto largo.
- GPU probadas: Tesla V100-PCIE-32GB (sm_70) y, por los tags del repositorio, RTX 3090 (sm_86). El adaptador DFlash2 y la cabeza MTP se validaron principalmente en la V100.
- Cabe en GPU consumer: sí, en RTX 3090 de 24 GB; no se han publicado mediciones de 2.5 en esa tarjeta, solo de la versión 2.
- Opciones de despliegue: motor NInfer, concretamente la bifurcación `ashalliants/ninfer-3090`, con binarios `ninfer-serve` y `ninfer_bench`. No es compatible con llama.cpp, Ollama, vLLM ni TGI, porque el formato `.ninfer` y el tipo de peso `t2_g128_fp16` son propios de esta bifurcación.
- Latencia y throughput: en V100-PCIE-32GB, 1.095 / 1.068 / 979 tok/s de prefijado a 1.024 / 4.096 / 16.384 tokens; decodificación de 67,6 tok/s en modo plano y 112,8 tok/s con MTP3; serving de 84,4–88,3 tok/s a 2K y 73,2–75,4 tok/s a 16K con MTP3 e INT8 KV. La tarjeta alcanzó su límite de potencia durante el prefijado y no se observó degradación térmica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B NInfer 3090 (este) | 27B, 2,125 bits/peso | 262.144 tokens | 67,6–112,8 tok/s en V100; sin benchmarks de calidad publicados | Apache 2.0 | `.ninfer`, solo con bifurcación NInfer |
| prism-ml/Ternary Bonsai 2.5-27B-GGUF | 27B, ternario | no disponible | no disponible | no disponible | GGUF, utilizable en llama.cpp y derivados |
| WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090 | 27B, ternario | no disponible | Gráfica de velocidad en RTX 3090: "la mitad de pesos, casi el doble de velocidad" | Apache 2.0 | `.ninfer`, revisión `983a9be2` |
| Qwen3.8-27B (modelo base) | 27B, FP16/BF16 | no disponible | no disponible | no disponible | Transformers / safetensors |

## Limitaciones y advertencias

- El artefacto solo funciona con las compilaciones de la bifurcación `ashalliants/ninfer-3090`; las versiones anteriores de NInfer lo rechazan al arrancar por no conocer el formato `t2_g128_fp16`. No es un checkpoint de Transformers, ni safetensors, ni GGUF.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, por lo que el impacto de la cuantización ternaria en razonamiento y código no está cuantificado.
- La model card advierte de que la cuantización con `NINFER_SM70_T2_HMMA` provocó que algunos operadores estrechos fuesen más lentos y que cuatro de seis salidas greedy cambiaron entre configuraciones; los resultados no son idénticos bit a bit entre ajustes.
- El adaptador DFlash2 incluido se entrenó contra Bonsai 2, no contra 2.5; en la V100 rinde peor que MTP3 (22 % de aceptación y 2,50 tokens por ronda).
- La cabeza de propuesta no aportó mejora medible de velocidad en la RTX 3090, aunque es opcional y sin pérdidas.
- El uso de la cabeza MTP de Prism ML frente a la de ProCreations altera sustancialmente el rendimiento en V100 (64,0 frente a 85,1 tok/s), por lo que la elección debe validarse por hardware.
- El repositorio se reemplazó el 30 de noviembre de 2026 con Bonsai 2.5; los scripts `download-model` antiguos apuntan a la revisión `983a9be2` con Bonsai 2. Debe verificarse la coherencia entre el script y la versión descargada.
- Se desconoce el comportamiento multilingüe y el conjunto de idiomas soportados: la información disponible no los detalla.
- La licencia declarada es Apache 2.0, pero no se especifican restricciones adicionales del modelo base Qwen3.8-27B ni del GGUF de Prism ML; conviene revisar ambas fichas antes de un uso comercial.
- Existe riesgo de alucinación propio de los modelos de lenguaje; las pruebas de needle-recall solo cubren recuperación en prosa y no garantizan fidelidad factual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090
- Revisión con Bonsai 2: https://huggingface.co/WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090/tree/983a9be22f3623f3a2799655741d2a92db86d37d
- Motor y conversor: https://github.com/ashalliants/ninfer-3090
- Documentación de pesos: https://github.com/ashalliants/ninfer-3090/blob/master/docs/weight-conversion.md
- Mediciones en Tesla V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md#ternary-verification-on-an-80-sm-v100
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Cabeza MTP de ProCreations: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2 de ProCreations: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
