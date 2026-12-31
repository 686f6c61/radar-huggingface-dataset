# Xylolabs/MiniCPM5-1B-DEEPX

## Resumen

MiniCPM5-1B-DEEPX es una exportación de grafos DXNN del modelo base openbmb/MiniCPM5-1B, preparada por Xylolabs para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante la librería dxrt y el runtime dx-open-runtime. No se trata de un modelo entrenado desde cero, sino de una cuantización y compilación del modelo original a grafos ejecutables en hardware NPU, con pesos cuantizados en formatos w6 y w8 (tag `w6`, `w8` en el repositorio).

El paquete principal incluye grafos de prompt de 64 filas junto a los grafos de decodificación en el directorio `graphs/`, y un pack con el tokenizador y los artefactos de inferencia. El repositorio ocupa 2,1 GB, de los cuales 0,8 GB son ficheros de host. La ventana de contexto efectiva está limitada por RoPE a 8 192 posiciones, aunque el ejemplo de quickstart usa `--ctx 1024`.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de 1B parámetros en una NPU de bajo consumo con latencias de decodificación de ~24 ms/token y ~220 ms hasta el primer token, lo que lo sitúa en el rango de despliegue en el borde para asistentes locales y aplicaciones embebidas. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B), exportado a grafos DXNN para NPU DEEPX DX-M1 |
| Parámetros totales | ~1B (según el nombre del modelo base; no se detalla en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 192 posiciones (RoPE); el ejemplo de quickstart usa `--ctx 1024` |
| Tipos de cuantización | w6, w8 (pesos cuantizados para NPU; no se especifica el esquema exacto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | Grafos DXNN (librería dxrt), pack con `tokenizer.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es openbmb/MiniCPM5-1B, un transformer de aproximadamente 1B parámetros. Esta variante no incluye entrenamiento nuevo: Xylolabs ha cuantizado los pesos a w6/w8 y los ha compilado en grafos DXNN para la NPU DX-M1, separando grafos de prompt (64 filas) y grafos de decodificación. El uso de RoPE limita el contexto a 8 192 posiciones.

No se dispone de datos sobre el dataset de entrenamiento del modelo base, número de tokens, composición, ni si hubo RLHF o DPO en el proceso original. La tarjeta menciona una ruta de precisión en FP32 como referencia para comparar respuestas, pero no detalla el pipeline de cuantización más allá de los tags w6/w8. El changelog registra correcciones de precisión (KL en WikiText-2 reducido de 0,0865 a 0,0090) y mejoras de latencia (primer token de 250,0 a 220,5 ms con runtime v0.7.4).

## Capacidades

- Generación de texto autoregresiva con modo de razonamiento opcional (etiquetas think en la plantilla de chat).
- Conversación multi-turno con plantilla tipo chat (`<|im_start|>user ... <|im_end|>`).
- Razonamiento básico y respuestas de conocimiento general (el ejemplo de quickstart responde correctamente a la capital de Francia).
- Inferencia en NPU de borde DX-M1 con grafos optimizados de prompt y decodificación.
- Soporte de cuantización w6 y w8 para reducir huella de memoria.
- Tool calling, agentes, visión, audio y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo puede atender consultas de conocimiento general y conversaciones cortas en una NPU DX-M1 con ~220 ms hasta el primer token, adecuado para interfaces de voz o texto en hardware embebido.
- Automatización de tareas de texto en entornos industriales: generación de resúmenes o respuestas predefinidas con contexto de hasta 8 192 tokens, sin depender de la nube.
- Prototipado de aplicaciones de IA en NPU: el pack de grafos y el runtime dx-open-runtime permiten integrar inferencia LLM en pipelines C/C++ o Python en Ubuntu x86-64 con AVX2/FMA.
- Evaluación de cuantización en hardware: útil para investigadores que comparan la precisión de w6/w8 frente a FP32 usando las métricas de KL y top-1 publicadas en la tarjeta.
- Chatbot de soporte con modo de razonamiento: la plantilla de chat y las etiquetas think permiten activar o desactivar razonamiento según la tarea, aunque el contexto práctico es limitado.
- Despliegue en kioscos o terminales con presupuesto de memoria reducido: el modelo cabe en ~1,12 GiB de memoria NPU según el benchmark, lo que facilita su integración en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Datos publicados en la tarjeta (128 tokens de prompt y 128 de salida, dx-open-runtime v0.7.4, 28 de diciembre de 2026):

| Prompt rows | Primer token (ms) | Decodificación (ms/token) | Memoria NPU |
|---|---:|---:|---:|
| 64 | 220,5 | 24,15 | 1,12 GiB |

DEEPX v0.4.3 alpha reporta 259 ms hasta el primer token en un PC con Intel Core Ultra 7 265K.

Precisión reportada (ruta de precisión anterior):

| Ruta | WikiText-2 KL / top-1 | Chat KL / top-1 |
|---|---:|---:|
| Token a token | 0,00902 / 93,71% | 0,0204 / 92,69% |
| Grafos de prompt | 0,00598 / 94,89% | 0,0146 / 91,03% |

Respuestas greedy con razonamiento desactivado: 22/33 (FP32: 20/33); con razonamiento activado: 4/7 (FP32: 4/7).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (requisito principal; no es un modelo para GPU convencional).
- Memoria NPU estimada: ~1,12 GiB para grafos de prompt de 64 filas.
- Host: Ubuntu 26.04 x86-64 con AVX2/FMA y curl; se ha probado en Intel Core Ultra 7 265K.
- No cabe en GPU de consumo en su formato actual: los pesos están en grafos DXNN, no en safetensors ni GGUF.
- Opciones de despliegue: runtime dx-open-runtime v0.7.4 (instalación vía script), herramienta `dx_open_llm` para prefill y decodificación, y descarga con `hf download`.
- Latencia y throughput: ~220,5 ms hasta el primer token y ~24,15 ms/token en decodificación (128 tokens de entrada y salida); throughput aproximado de ~41 tokens/s en decodificación.
- Tamaño de descarga: 2,1 GB, incluidos 0,8 GB de ficheros de host.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-DEEPX | ~1B | 8 192 | Grafos DXNN (dxrt) | Apache 2.0 | Hugging Face, NPU DX-M1 |
| openbmb/MiniCPM5-1B | ~1B | No disponible | Safetensors (modelo base) | Apache 2.0 | Hugging Face, GPU/CPU |
| Alternativas de 1B en NPU de borde | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros modelos de 1B para NPU de borde no está disponible en la información proporcionada. Frente al modelo base, esta variante sacrifica portabilidad (solo DX-M1) a cambio de inferencia acelerada en NPU con cuantización w6/w8.

## Limitaciones y advertencias

- Dependencia estricta de hardware DEEPX DX-M1 y del runtime dx-open-runtime; no es ejecutable en GPU o CPU convencionales en su formato actual.
- Contexto limitado a 8 192 posiciones por RoPE; el ejemplo de uso emplea 1 024, por lo que conversaciones largas requieren gestión explícita de ventana.
- Precisión degradada respecto a FP32 en algunas tareas: 22/33 frente a 20/33 en respuestas greedy sin razonamiento (mejora ligera) y 4/7 frente a 4/7 con razonamiento, con KL no nulo en WikiText-2 y chat.
- Idiomas soportados no declarados; no se garantiza un buen rendimiento multilingüe.
- Riesgo de alucinación inherente a un modelo de ~1B parámetros; no se han publicado evaluaciones de seguridad o sesgo.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y la atribución a openbmb/MiniCPM5-1B.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio se actualizó el 29 de diciembre de 2026; versiones anteriores tenían precisión y latencia peores (KL 0,0865 y 22,7 ms/token), por lo que conviene descargar en una carpeta vacía.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark DEEPX: https://community.deepx.ai/t/88
- Benchmarks detallados: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX/blob/main/NOTICE
