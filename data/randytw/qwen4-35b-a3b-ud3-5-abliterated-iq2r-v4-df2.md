# RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ2R-V4-DF2

## Resumen

Qwen4-35B-A3B-UD3.5-Abliterated-IQ2R-V4-DF2 es un contenedor de inferencia experimental publicado por el usuario RandyTW sobre el modelo base Qwen4-35B-A3B de Qwen (arquitectura MoE con 35B de parámetros totales y 3B activos). No es un modelo entrenado desde cero: es un ensamblado que combina el modelo oficial Qwen4-35B-A3B en BF16 con una ablación mediante un adaptador LoRA de rango 2 (SC117 P3), una cuantización personalizada de los expertos ruteados con códigos trellis GPTQ (IQR V4), la torre de visión original en BF16 y un drafter DFlash2 de RadixArk para decodificación especulativa.

El problema que aborda es el despliegue de un MoE multimodal de 35B en una GPU de consumo, en concreto una Radeon RX 7900 XTX de 24 GB (RDNA3). El autor estima que el caché para los 10.240 expertos ocupa 8,15625 GiB, a lo que hay que añadir pesos no expertos, KV cache y workspace, con opción de descargar parte de los expertos a RAM. El contenedor pesa 32,70 GiB en un único archivo `.rad` y el autor reporta pruebas de contexto configurado de hasta 512K con unas 7.500 tok/s de prefill y 180-190 tok/s de generación en dicha GPU.

La relevancia es limitada: se trata de una build no oficial, con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y con pruebas realizadas en un único sistema. Resulta útil como referencia técnica de cuantización MoE y decodificación especulativa en RDNA3, pero no como opción de producción sin validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de Qwen4-35B-A3B, con torre de visión y drafter DFlash2 en el mismo contenedor |
| Parámetros totales | 35B (según denominación del modelo base); no desglosado por componentes |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | Hasta 512K configurado en las pruebas del autor (sin llenar la ventana) |
| Tipos de cuantización | Expertos ruteados en 2-bit/3-bit (trellis GPTQ IQR V4, códigos MAD); ssm_out y output en i8; PLE en FP8 E4M3 (escala BF16 0.00872802734375); token_embd, PLE key/value y torre de visión en BF16; DFlash2 en i8 con cabeza draft en 2-bit |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD2 (contenedor Radiance); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE multimodal de la familia Qwen con 35B de parámetros totales y 3B activos. El autor no entrenó desde cero: aplicó una fusión del adaptador SC117 P3 (78 pares LoRA de rango 2 en las capas 8–33; 26 pares sobre proyecciones down de expertos y 52 ya presentes en el tronco y en los pesos de expertos compartidos) sobre los pesos oficiales BF16. No se aportan datos sobre el corpus de pretraining, número de tokens, cálculo de la ablación ni si hubo RLHF o DPO.

La innovación se concentra en la compresión y la decodificación. Los expertos ruteados se reconstruyeron en una RX 7900 XTX usando HIP, con códigos trellis MAD de Radiance: se aplicó FWHT128, una escala FP32 por fila, orden descendente de la diagonal de Gram y un damping de 0,01. La calibración empleó 64 × 256 tokens de `no_robots` con seed 3540. Las anchuras son: gate_up capas 0–23 en 2-bit (L=15, 128 filas), gate_up capas 24–39 en 2-bit (L=15, 128 filas), down capas 0–23 en 2-bit (L=15, 256 filas) y down capas 24–39 en 3-bit (L=16, 256 filas). El ensamblaje final suma 20.480 matrices de expertos reconstruidas más 1.205 pesos reutilizados, 21.685 en total, verificados con lectura de vuelta. Para generar se emplea el drafter DFlash2 de RadixArk, de modo que la decodificación especulativa es parte estructural del contenedor. El autor declara que las métricas de aceptación del drafter figuran en su tabla de pruebas.

## Capacidades

- Generación de texto en inglés y chino, con razonamiento paso a paso y soporte de `reasoning_effort` (valores observados: `none`).
- Razonamiento aritmético y de conocimiento factual: el autor muestra respuestas correctas a un problema de multiplicación/resta y a una pregunta sobre altura de una montaña.
- Entrada imagen-texto a texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Decodificación especulativa integrada mediante DFlash2, con ratios de aceptación reportados (por ejemplo, 31/55 y 29/85 tokens aceptados/propuestos).
- Contexto configurable hasta 512K según las pruebas del autor.
- Variante "abliterated" (SC117 P3) orientada a reducir rechazos; el autor la etiqueta como `uncensored`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en una única GPU de consumo: un contenedor con visión BF16, expertos comprimidos a 2-3 bits y KV cache en INT8 que cabe en una RX 7900 XTX de 24 GB con límites de contexto de 256K o 512K. Adecuado para prototipos de análisis de imagen y texto en un solo equipo.
- Procesamiento de documentos largos con ventana grande: el autor reporta prefill de 2.506 tokens en 329-332 ms y TTFT de ~330 ms con contexto configurado de 256K-512K, lo que permite resumir o extraer información de documentos extensos sin trocear en exceso.
- Generación interactiva de baja latencia: con DFlash2 y decode de 182,8-188,8 tok/s (hasta 296,2 tok/s en una prueba corta), es viable para asistentes conversacionales de un solo usuario.
- Investigación sobre cuantización MoE en RDNA3: la ficha documenta de forma reproducible el plan de bits por capa, la calibración (FWHT128, Gram, damping) y el código de trellis MAD, y sirve como referencia metodológica para accidentes similares.
- Evaluación de decodificación especulativa: las métricas de tokens aceptados/propuestos de DFlash2 permiten comparar estrategias de drafting frente a MTP.
- Banco de pruebas de modelos "abliterated": útil para medir el impacto de un LoRA de ablación de rango 2 sobre calidad y latencia, siempre que se validen con evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sólo publica mediciones de rendimiento de inferencia en Windows con RX 7900 XTX 24 GB, Radiance 2.13.0, un slot, KV INT8 y DF2:

| Contexto | Tokens PP | Tokens TG | PP tok/s | TG tok/s | TTFT ms |
|---|---:|---:|---:|---:|---:|
| 256K | 2506 | 191 | 7566,7 | 182,8 | 332 |
| 512K | 2506 | 191 | 7641,2 | 188,8 | 329 |

| Solicitud | reasoning_effort | Latencia | Decode tok/s | DF2 aceptados/propuestos |
|---|---|---:|---:|---:|
| 3 cajas × 12 lápices − 9 vendidos | none | 0,197 s | 296,2 | 31/55 |
| Montaña más alta de Taiwán y altura | none | 0,262 s | 205,2 | 29/85 |

## Requisitos de hardware

- VRAM: el autor estima 8,15625 GiB sólo para los slots de los 10.240 expertos; hay que añadir pesos no expertos, KV cache, workspace y slots de reserva. El archivo de pesos completo ocupa 32,70 GiB (35.114.713.088 B).
- GPU probada: Radeon RX 7900 XTX de 24 GB (RDNA3) con HIP. El autor indica que la compatibilidad con otras GPU no ha sido probada.
- Offload: se puede descargar parte de los expertos a RAM con colocación por niveles.
- Cabe en GPU de consumo: sí, en la RX 7900 XTX de 24 GB probada; no hay datos de otras tarjetas de consumo.
- Opciones de despliegue: el formato RAD2 exige Radiance (aquí 2.13.0); no hay conversión documentada a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: prefill de 7.566-7.641 tok/s y generación de 182,8-188,8 tok/s con contexto de 256K-512K; hasta 296,2 tok/s en solicitudes cortas. Mediana de tres solicitudes por límite de contexto tras warm-up.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ2R-V4-DF2 | 35B totales / 3B activos | Hasta 512K configurado | Trellis GPTQ IQR V4 2-3 bit (expertos) | Apache 2.0 | RAD2 (Radiance), 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ2_XS) | 35B totales / 3B activos | No indicado en la información disponible | GGUF (IQ2_S/IQ2_XS gate_up, IQ2_S/IQ3_XXS down, IQ4_NL PLE y embeddings) | Apache 2.0 | GGUF, ecosistema amplio |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No indicado en la información disponible | BF16 sin cuantizar | Apache 2.0 | Safetensors |

Diferencias frente a Unsloth UD v3.5 (según la propia tabla del autor): el contenedor de RandyTW usa PLE en FP8 E4M3 en lugar de IQ4_NL, token_embd en BF16 en lugar de IQ4_NL, ablación SC117 P3 en lugar de ninguna, drafting DFlash2 en lugar de MTP y formato RAD2 en lugar de GGUF. No hay datos comparativos de calidad.

## Limitaciones y advertencias

- Build no oficial: el propio autor lo declara. Los enlaces de modelo base apuntan a Unsloth UD-IQ2_XS sólo para la asignación de bits, no para los pesos.
- Sin benchmarks publicados: no hay MMLU, HumanEval, GSM8K ni evaluaciones multilingües; no se puede certificar que la cuantización 2-3 bit ni la ablación mantengan la calidad del BF16.
- La ablación puede degradar el alineamiento y la precisión; la etiqueta `uncensored` implica menor filtrado de contenido sensible y mayor riesgo de respuestas inapropiadas en producción.
- Riesgo de alucinación: propio de modelos cuantizados a baja precisión y de contextualizar con ventanas grandes no llenas.
- Idiomas: sólo inglés y chino declarados; no se garantiza el castellano.
- Medidas de rendimiento con un solo slot, una sola GPU y dos dominios de contexto; la prueba no llenó la ventana, por lo que las cifras a 512K reales están sin verificar.
- Cabeza de KV y workspace: la estimación de VRAM de 8,15625 GiB excluye pesos no expertos, KV cache y buffers, de modo que en 24 GB el margen efectivo es desconocido.
- Compatibilidad: sólo probada en RX 7900 XTX con Windows y Radiance 2.13.0; no hay soporte documentado para CUDA ni para otras herramientas de inferencia.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre el modelo ni sobre los componentes de terceros (LoRA SC117, drafter DFlash2).
- El contenedor expone pipeline `image-text-to-text`, pero no se documentan pruebas de calidad de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ2R-V4-DF2
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Versión UD-IQ2_XS: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-IQ2_XS
- Qwen4-35B-A3B BF16 (commit citado): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- LoRA SC117 P3: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Radiance (runtime): https://codeberg.org/StillDeadcode/radiance
- Receta de cuantización: `./quantization.recipe` dentro del repositorio del modelo
