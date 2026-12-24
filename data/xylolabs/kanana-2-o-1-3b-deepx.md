# Xylolabs/kanana-2-o-1.3b-DEEPX

## Resumen

kanana-2-o-1.3b-DEEPX es un paquete de inferencia en INT8 (formato DXNN v9) del modelo base `kakaocorp/kanana-2-o-1.3b`, publicado por Xylolabs para su ejecución en la NPU de borde DEEPX DX-M1 mediante el runtime `dx-open-runtime`. El paquete cubre las tres modalidades del modelo original: decodificador de texto, torre de visión y torre de audio, distribuidas en 431 grafos NPU.

El modelo base es un modelo multimodal/omnimodal de 1,3b parámetros orientado al idioma coreano, desarrollado por Kakao Corp. La contribución de esta ficha no es el modelo en sí, sino su portabilidad a aceleradores NPU de bajo consumo: el paquete permite ejecutar inferencia de texto, visión y audio con requisitos de memoria del orden de 1,2 GiB para el decodificador de texto.

Es relevante para equipos que despliegan modelos multimodales en hardware de borde con NPU en lugar de GPU, especialmente en escenarios en coreano y con presupuestos de latencia y memoria estrictos. La licencia del modelo base es la Kanana Open License Agreement.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (el paquete usa 431 grafos NPU DXNN v9; decodificador de texto, torre de visión y torre de audio) |
| Parámetros totales | 1,3b (según el identificador del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso configura `--ctx 512`) |
| Tipos de cuantización | INT8 |
| Idiomas soportados | coreano (etiqueta `korean`); evaluado con prompts EN/KO |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | DXNN v9 (NPU grafo), con paquete `pack` + `graphs`; biblioteca `dxrt` |
| Tamaño del repo | 3,0 GB |
| Librería | dxrt |
| Modelo base | kakaocorp/kanana-2-o-1.3b (relación: quantized) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, composición del dataset, número de tokens de entrenamiento ni si se aplicó RLHF o DPO). Sí se indica que el modelo es multimodal/omnimodal e incluye torres de visión y audio, además de un decodificador de texto.

Lo que esta ficha sí documenta es el proceso de empaquetado: la conversión a INT8 en formato DXNN v9 para la NPU DEEPX DX-M1, con 431 grafos NPU que cubren las tres modalidades. Se menciona una cuantización de referencia (BFP-GPTQ) en la documentación del proyecto. Las comprobaciones de calidad frente al modelo en FP32 se basan en divergencia KL sobre WikiText-2 y datos de chat, además de una comparación directa de respuestas codiciosas en inglés y coreano.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Exactitud numérica análoga al modelo FP32 en las pruebas de chat y texto (KL de 0,005708 en WikiText-2 y 0,004941 en chat).
- Comprensión de imágenes: la torre de visión se ejecuta en la NPU con una similitud coseno de 0,989223 frente a FP32 sobre 4 imágenes COCO.
- Reconocimiento y comprensión de audio: la torre de audio produce una similitud coseno de 0,999251 y una tasa de error de palabra del 0,00% en transcripción de audio a texto frente a FP32.
- Razonamiento y código: los datos de chat incluyen un subconjunto clasificado como "code+math" con KL asociada de 0,004862.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.
- Ejecución en NPU de borde mediante `dx-open-runtime` y el driver `dxm1-open`.

## Casos de uso

- Transcripción y comprensión de audio en dispositivos de borde: el paquete incluye una torre de audio que iguala al modelo FP32 en la prueba end-to-end (WER 0,00%). Adecuado para asistentes de voz en coreano sin GPU dedicada.
- Asistente conversacional en coreano para aplicaciones locales: la evaluación de chat muestra un 93,95% de acierto top-1 frente a FP32 en 281 filas; útil para integraciones en dispositivos con NPU DX-M1.
- Descripción y QA sobre imágenes en cámaras inteligentes o dispositivos industriales: la torre de visión ocupa 0,100 GiB en la NPU y mantiene una similitud coseno de 0,989223 frente a FP32.
- Automatización de soporte en inglés y coreano: las respuestas codiciosas coinciden con BF16 (28/33), lo que permite desplegar en hardware barato sin degradar la calidad de respuesta.
- Razonamiento y generación de código en entornos con memoria limitada: el subconjunto "code+math" mantiene una KL de 0,004862 frente a FP32, y el decodificador de texto consume 1,212 GiB.
- Puntos de acceso con presupuesto de memoria muy reducido: la inferencia de texto con prefill requiere 2,269 GiB en la NPU, encajando en equipos de borde sin GPU.
- Despliegue en borde industrial con latencia conocida: TTFT de 840,68 ms y velocidad de decodificación de 19,12 tok/s en DX-M1 M.2.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor, evaluados en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), AMD Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS con `dxm1-open 3.2.2`.

| Métrica | Valor |
|---|---|
| Memoria DX-M1 (texto, decode) | 1,212 GiB |
| Memoria DX-M1 (texto, con prefill) | 2,269 GiB |
| Memoria DX-M1 (visión) | 0,100 GiB |
| Memoria DX-M1 (audio) | 0,107 GiB |
| TTFT texto | 840,68 ms |
| Velocidad de decodificación | 19,12 tok/s |
| KL WikiText-2 vs FP32 | 0,005708 (top-1 94,96%; PPL 35,597) |
| KL chat vs FP32 | 0,004941 (top-1 93,95%) |
| KL prefill/continuación | 0,002913 (top-1 100,0%) |
| KL code+math | 0,004862 |
| Respuestas codiciosas EN/KO | 28/33 (BF16: 28/33) |
| Coseno visión vs FP32 | 0,989223 (4 imágenes COCO) |
| Coseno audio vs FP32 | 0,999251 (139 tokens) |
| WER audio-a-texto end-to-end | 0,00% (coincidencia exacta con FP32) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1; el empaquetado está específicamente construido para ese acelerador.
- Memoria en NPU: 1,212 GiB para decode de texto, 2,269 GiB con prefill, 0,100 GiB para visión y 0,107 GiB para audio.
- No es un paquete para GPU: no se publican requisitos de VRAM en A100, H100, RTX 4090 u otras. No cabe en consumer GPU mediante este paquete, ya que requiere el runtime `dx-open-runtime`.
- Opciones de despliegue: `dx-open-runtime` (`src/dxm1_new_rt.cpp`, `kanana_vis_enc.cpp`, `kanana_aud_enc.cpp`), driver `dxm1-open 3.2.2` o superior, descarga vía `hf download`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput observados en referencia: TTFT de 840,68 ms y 19,12 tok/s en el equipo citado, con ventana de contexto de 512 tokens y 128 tokens nuevos.
- Tamaño del paquete: 3,0 GB en el repositorio de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-2-o-1.3b-DEEPX (este) | 1,3b (INT8 DXNN) | no disponible | kanana-open-license | Hugging Face; solo NPU DX-M1 |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3b (FP/BF) | no disponible | kanana-open-license | Hugging Face; modelo original multimodal |
| Otros paquetes INT8 para NPU de borde | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables adicionales documentados en la información proporcionada. La comparación directa relevante es con el modelo base `kakaocorp/kanana-2-o-1.3b`, cuyas métricas KL y coseno sirven como referencia en la sección de benchmarks.

## Limitaciones y advertencias

- Paquete específico para DEEPX DX-M1: no se puede ejecutar en GPU, CPU ni en NPUs de otros fabricantes con esta información.
- Modelo centrado en coreano: los datos de entrenamiento y evaluación no documentan cobertura multilingüe amplia; las pruebas EN/KO muestran 28/33 coincidencias, pero no hay detalle del conjunto.
- No se documentan sesgos conocidos ni método de alineación (RLHF/DPO) en la información disponible.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Kanana Open License Agreement tiene condiciones específicas: revisar `LICENSE` antes de uso comercial.
- El repositorio es un empaquetado comunitario independiente, no afiliado a DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a DEEPX Co., Ltd.
- La ventana de contexto en el ejemplo de uso es de 512 tokens con `--max-new 128`; la longitud máxima de contexto del modelo no está especificada en la información disponible.
- El paquete tiene 431 grafos NPU y requiere compilar los binarios de runtime con `dx-open-runtime`; el proceso no es un `pip install` directo.
- Descargas y likes en cero en el momento de la ficha: no hay validación comunitaria amplia del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks cruzados en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE/LICENSE: referenciados en el repositorio de Hugging Face del paquete
