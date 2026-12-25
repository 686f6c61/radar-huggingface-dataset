# WaveCut/Ternary-Bonsai-2-27B-NInfer-v3

## Resumen

Ternary Bonsai 2 27B NInfer v3 es un artefacto de inferencia en formato `.ninfer` que empaqueta una variante ternaria del modelo PrismML Ternary Bonsai 2 27B, orientado a ejecución local en GPUs NVIDIA de consumo y profesionales. Lo publica el usuario WaveCut y deriva de una fusión de pesos ternarios originales (PrismML), más cabezas auxiliares de decodificación especulativa (MTP y adaptador DFlash2 de ProCreations). El resultado es un único archivo de 9.520.051.456 bytes (8,87 GiB) que contiene pesos ternarios de 2 bits, torre de visión, cabeza MTP, adaptador DFlash2 y un tokenizador/chat template fijado para plantillas de Qwen3.8.

El modelo resuelve el problema de desplegar un LLM multimodal de 27B parámetros nominales en hardware limitado: al almacenar las proyecciones con representación ternaria de 2 bits por fila y escalas FP16 cada 128 columnas (`t2_g128_fp16`), el peso efectivo cae por debajo de los 10 GB, algo imposible con cuantizaciones estándar de 4 bits para el mismo tamaño. Esto lo hace relevante para GPUs de 16-24 GB como la RTX 4090 o la RTX 3090, e incluso para RTX Pro 6000 en flujos de larga densidad de contexto.

La ventana de contexto declarada alcanza 262.144 tokens. La arquitectura subyacente es Qwen3.8-27B, que combina atención con GDN y una torre de visión; el empaquetado incluye una cabeza de predicción multi-token (MTP) y el adaptador DFlash2 de z-lab para decodificación especulativa. Se distribuye bajo licencia Apache 2.0 y requiere específicamente el fork NInfer-all, no las builds estándar de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.8-27B con componentes GDN (atención/convolución), torre de visión vanilla Qwen3.8-27B y cabezas especulativas MTP y DFlash2 |
| Parametros totales | ~27B (nominales del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ventana completa) |
| Tipos de cuantizacion | Ternaria 2 bits (`t2_g128_fp16`, escalas FP16 cada 128 columnas); BF16/FP32 para controles GDN A/B, normas y convoluciones; Q8 para cabeza MTP y proyección fusionada QKV de DFlash2; Q4 para adaptador DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (archivo único NInfer v3, 8,87 GiB); modelo base en GGUF y safetensors |
| Libreria de inferencia | NInfer-all (fork de NInfer, rama `master` de `iamwavecut/ninfer-all`) |
| Tamano del repositorio | 9,5 GB |
| Descargas | 11.792 |
| Fecha de publicacion | 2026-09-22 (actualizado 2026-12-24) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: es una conversión y fusión de pesos a partir de tres fuentes. Las proyecciones de texto (64 capas), la cabeza de salida y el embedding de tokens provienen de `prism-ml/Ternary-Bonsai-2-27B-gguf`, con representación ternaria dividida en códigos de 2 bits y una escala FP16 por cada 128 columnas. Todos los tensores ternarios están rotados con matrices de Hadamard y cada proyección almacena el vector de signos de su anchura de entrada, de modo que el motor reconstruye cada fila de token con los signos de la dimensión oculta. Los controles GDN (`A_log`, `dt_bias`), normas, convoluciones y otros tensores BF16/FP32 se restauran a partir de las convenciones del exportador de llama.cpp, con nombres equivalentes a los de llama.cpp (por ejemplo, `A_log` derivado de `-exp(...)`, cabezas de valor agrupadas, `w` en lugar de `1+w`).

Sobre esa base se fusionan dos piezas de decodificación especulativa: la cabeza MTP de `ProCreations/Ternary-Bonsai-2-27B-MTP` (cabeza de Qwen3.8-27B afinada sobre características congeladas de Bonsai 2, en Q8) y el adaptador DFlash2 de `ProCreations/Ternary-Bonsai-2-27B-DFlash2` (adaptador de z-lab entrenado frente a Bonsai 2, en Q4 con su proyección QKV fusionada en Q8). La cabeza de propuesta se construye copiando literalmente las filas `t2_g128_fp16` de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la misma rotación. La torre de visión es la de Qwen3.8-27B vanilla. Según la model card, MTP decodifica un 4% más rápido usando la cabeza de propuesta y acepta una proporción equivalente de borradores, mientras que DFlash2 no muestra ganancia medible con ese atajo; existe también `--full-draft-head` para usar la cabeza completa.

Los datos de entrenamiento, número de tokens y técnicas de alineación (RLHF/DPO) del modelo base no aparecen en la información proporcionada.

## Capacidades

- Generación de texto multimodal: la pipeline declarada es `image-text-to-text`, con torre de visión Qwen3.8-27B vanilla integrada.
- Razonamiento y generación de código: capacidades heredadas de Qwen3.8-27B (los benchmarks concretos no aparecen en la información).
- Decodificación especulativa nativa mediante cabeza MTP y adaptador DFlash2, con cabeza de propuesta recortada a 131.072 tokens para acelerar borradores.
- Ventana de contexto de 262.144 tokens en un único flujo.
- Chat template fijado (`qwen3_8.jinja`) para plantillas de Qwen3.8.
- Ejecución sobre GPUs NVIDIA desde Pascal hasta Blackwell mediante NInfer-all.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: el archivo `.ninfer` de 8,87 GiB cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen para caché KV y activaciones, permitiendo servir un modelo de 27B nominales sin cuantización agresiva adicional; encaja en los perfiles que la model card cita explícitamente (RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000).
- Flujos multimodales imagen-texto: al incorporar la torre de visión de Qwen3.8-27B, puede usarse para descripción de imágenes, extracción de información de capturas o documentos escaneados y asistencia visual conversacional, sin un segundo modelo de visión separado.
- Análisis de documentos de contexto muy largo: la ventana de 262.144 tokens permite pasar libros completos, expedientes o bases de código extensas en una sola sesión, útil para resúmenes estructurados o búsqueda semántica sobre corpus propios.
- Aceleración mediante decodificación especulativa: la combinación de MTP (4% más rápido con cabeza de propuesta) y DFlash2 permite reducir la latencia por token en entornos interactivos donde la latencia percibida importa, como chat y asistencia en tiempo real.
- Experimentación en cuantización ternaria e innovación en inferencia: desarrolladores que investigan representaciones de 2 bits, rotaciones de Hadamard o decodificación especulativa pueden usar este artefacto como referencia reproducible, pues la model card incluye el comando `tools.convert` completo con las recetas `bonsai2_27b_ternary`.
- Integración en pipelines de visión por computador: al ser compatible con NInfer-all dentro de su imagen Docker (`ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9` para Pascal/Volta), puede empaquetarse en contenedores para entornos con GPUs mixtas, desde estaciones de trabajo con RTX hasta nodos H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8,87 GiB en disco; en memoria, el peso ternario descargado más escalas FP16, componentes BF16/FP32 y activaciones requiere aproximadamente 10-14 GB en función de la longitud de contexto y de la precisión de la caché KV (no se especifica cuantización de KV en la información).
- GPUs recomendadas según tags y notas del autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, además de GPUs NVIDIA desde Pascal hasta Blackwell (la imagen Docker `cuda12.9` cubre Pascal y Volta).
- Cabe en GPU de consumo: sí en RTX 3090 y RTX 4090 (24 GB), así como en RTX 5090 y RTX Pro 6000.
- Opciones de despliegue: NInfer-all desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal/Volta). Las builds estándar de NInfer rechazan este archivo porque `t2_g128_fp16` y la opción `hadamard_signs` solo existen en esa línea. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para el `.ninfer`; el modelo base en GGUF sí puede cargarse con llama.cpp si se dispone de una versión compatible con cuantización ternaria.
- Latencia y throughput: no se publican valores numéricos absolutos; la model card solo indica que MTP decodifica un 4% más rápido con la cabeza de propuesta, y que DFlash2 no muestra ganancia medible con ese atajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Ternary-Bonsai-2-27B-NInfer-v3 | ~27B | 262.144 tokens | Ternaria 2 bits, archivo único 8,87 GiB | Apache 2.0 | Hugging Face + NInfer-all (fork no estándar) |
| prism-ml/Ternary-Bonsai-2-27B-gguf | ~27B | no disponible | Ternaria en GGUF | no disponible en la información | Hugging Face |
| ProCreations/Ternary-Bonsai-2-27B-MTP | ~27B (+cabeza MTP) | no disponible | Sólo cabeza MTP en Q8; pesos base aparte | no disponible en la información | Hugging Face |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | ~27B (+adaptador) | no disponible | Adaptador DFlash2 en Q4/Q8; pesos base aparte | no disponible en la información | Hugging Face |

Los tres modelos comparados son, de hecho, los componentes base de la fusión: NInfer-v3 es el único artefacto que integra pesos ternarios, torre de visión, MTP, DFlash2 y cabeza de propuesta en un único archivo `.ninfer`. No se dispone de benchmarks públicos que permitan comparar el rendimiento numérico frente a ellos.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: las builds estándar de NInfer rechazan el archivo (`t2_g128_fp16` y `hadamard_signs` son exclusivos del fork). Esto limita el despliegue a un único motor y a sus releases o imágenes Docker.
- La cuantización ternaria de 2 bits introduce pérdida de precisión potencialmente significativa frente a BF16; aunque la model card no aporta métricas de calidad, conviene evaluar el modelo en el dominio de aplicación antes de llevarlo a producción.
- Sesgos conocidos y riesgo de alucinación: no hay información específica en la documentación proporcionada; como modelo de generación de texto hereda los sesgos del modelo base Qwen3.8-27B.
- Idiomas soportados: no se declara lista explícita; las capacidades multilingües dependen del modelo base y no están verificadas en la información.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero conviene revisar el archivo `NOTICE` incluido en el repositorio, que podría recoger avisos adicionales de los componentes base.
- La torre de visión, la cabeza MTP, el adaptador DFlash2 y la cabeza de propuesta se mezclan con distintas precisiones; la precisión efectiva del flujo multimodal puede diferir de la del flujo texto.
- Modelo en revisión activa (actualizado el 2026-12-24) sobre una librería en evolución; el formato `.ninfer` v3 no es interoperable con motores estándar como llama.cpp o vLLM para el artefacto tal cual.
- El autor indica que NInfer-all depende de financiación externa (alquiler de GPUs) y pide patrocinadores; no es un proyecto corporativo, lo que puede afectar a su mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
- Modelo base ternario GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit citado en la model card: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor para patrocinio: https://selit.ski/#contact
