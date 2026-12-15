# sakurasui/Qwen3-ASR-1.7B-sherpa-onnx-int8

## Resumen

Qwen3-ASR-1.7B-sherpa-onnx-int8 es una cuantizacion optimizada para CPU del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, publicado por el usuario sakurasui sobre el modelo base de Qwen (Alibaba). El repositorio no contiene pesos en formato original sino un grafo ONNX listo para su uso con la libreria sherpa-onnx, pensado como sustituto directo de la exportacion int8 de referencia.

La aportacion principal son dos cambios en el grafo: escalado row-wise de activaciones en los cuantizadores del feed-forward del decoder (56 cuantizadores) y recuantizacion del lm_head a 4 bits (MatMulNBits simetrico, bloque 128). Segun la model card, esto mejora la tasa de error de caracteres (CER) en japones y reduce ligeramente la latencia y el uso de memoria frente a la exportacion int8 original.

Es relevante para desarrolladores que necesitan ASR multilingue (japones, chino, ingles y coreano) en entornos sin GPU, con despliegue via ONNX Runtime y un consumo de RAM en torno a 3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B; grafo ONNX con conv_frontend, encoder y decoder) |
| Parametros totales | 1.7B (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder, decoder y embeddings) y 4 bits (lm_head, MatMulNBits simetrico, bloque 128) |
| Idiomas soportados | multilingue; ja, zh, en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx + .data) |

## Arquitectura y entrenamiento

El repositorio es una exportacion ONNX cuantizada del modelo Qwen3-ASR-1.7B, no un entrenamiento nuevo. El grafo se compone de un frontend convolucional (conv_frontend.onnx), un encoder int8 y un decoder int8 con su fichero de datos asociado, mas un directorio de tokenizer. El modelo base es un sistema ASR de Qwen con soporte para japones, chino, ingles y coreano.

Las modificaciones respecto a la exportacion int8 de referencia (thieunv/sherpa-onnx-qwen3-asr-1.7B-int8) son dos: primero, escalado row-wise de activaciones en los cuantizadores del feed-forward del decoder, dividiendo cada fila por su maximo absoluto antes de cuantizar y multiplicando de vuelta la salida de la GEMM (exacto en float, aplicado a 56 cuantizadores); segundo, recuantizacion del lm_head de bf16 a 4 bits con MatMulNBits simetrico, bloque 128 y accuracy_level 4, dejando intacta la tabla de embeddings int8 compartida. Los ficheros conv_frontend.onnx, encoder.int8.onnx y tokenizer/ son identicos byte a byte a los del repositorio fuente. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO del modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue: japones, chino, ingles y coreano.
- Procesamiento offline de audio a 16 kHz mono float32 mediante sherpa-onnx.
- Ejecucion en CPU con ONNX Runtime, sin necesidad de GPU.
- Segmentacion de audio por VAD en el flujo de uso documentado (ventanas de 6 s y 15 s en las pruebas).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en japones, chino, ingles o coreano: el modelo procesa audio offline en CPU con un consumo de RAM de unos 3 GB, adecuado para servidores sin GPU o estaciones de trabajo.
- Subtitulado de contenido audiovisual: la exportacion ONNX permite integrar la transcripcion en pipelines de postproduccion con sherpa-onnx como backend.
- Atencion al cliente con transcripcion de llamadas: el soporte multilingue (ja, zh, en, ko) cubre mercados asiaticos y angloparlantes en un unico modelo.
- Sistemas de notas de voz en aplicaciones de escritorio: la latencia de 605 ms por segmento de 6 s en un Ryzen 9 9950X con 4 hilos lo hace viable para transcripcion casi en tiempo real en local.
- Archivado y busqueda de grabaciones: transcripcion masiva en CPU de archivos historicos sin coste de GPU.
- Investigacion en ASR: el repositorio incluye el script de reproduccion (build_rw_lm4.py) para replicar la cuantizacion y comparar variantes de exportacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de prueba de streams en japones (10 ventanas, segmentos VAD de 6 s y 15 s, CER sobre texto NFKC sin puntuacion; CPU AMD Ryzen 9 9950X, 4 hilos, sherpa-onnx 2.0.4; latencia mediana por segmento de 6 s; ruido = clips de 24 clips sin habla que produjeron texto):

| Build | CER 6 s / 15 s | Speech CER 6 s / 15 s | Latencia | RAM pico | Ruido | Ficheros |
|---|---|---|---|---|---|---|
| Exportacion int8 original | 19.45 / 19.56 | 17.73 / 17.95 | 637 ms | 3.43 GB | 6/24 | 2.40 GB |
| Este repositorio | 18.53 / 16.82 | 16.83 / 15.15 | 605 ms (-4%) | 3.03 GB | 1/24 | 2.25 GB |

El autor advierte que el conjunto de prueba es pequeno (10 ventanas) y que la velocidad se midio en una sola CPU.

## Requisitos de hardware

- VRAM: no requiere GPU; el grafo ONNX se ejecuta en CPU con ONNX Runtime.
- RAM: pico de 3.03 GB segun la model card (3.43 GB en la exportacion int8 original).
- CPU: probado en AMD Ryzen 9 9950X con 4 hilos; latencia mediana de 605 ms por segmento de 6 s.
- GPU recomendadas: no aplica; el repositorio esta orientado a inferencia en CPU.
- Despliegue: sherpa-onnx >= 1.13.4 (probado con 2.0.4); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Tamano del repositorio: 2.3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER japones, 6 s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (int8 + lm_head 4-bit) | 1.7B | no disponible | 18.53 | Apache-2.0 | Hugging Face, ONNX |
| thieunv/sherpa-onnx-qwen3-asr-1.7B-int8 | 1.7B | no disponible | 19.45 | Apache-2.0 | Hugging Face, ONNX |
| Qwen/Qwen3-ASR-1.7B (base) | 1.7B | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los resultados de CER proceden de un conjunto de prueba pequeno (10 ventanas en japones) y una sola CPU; la generalizacion a otros idiomas o dominios no esta verificada.
- La cuantizacion int8 y 4 bits puede degradar la precision frente al modelo base bf16 en condiciones de audio dificiles; no se publican comparativas contra el base.
- El ruido residual es de 1 de 24 clips sin habla que produjeron texto, no cero.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-ASR-1.7B; el repositorio incluye NOTICE con atribucion y cambios, que debe conservarse.
- Requiere sherpa-onnx >= 1.13.4; versiones anteriores no son compatibles.
- El decoder necesita el fichero decoder.int8.onnx.data junto al .onnx; no es un unico fichero autocontenido.

## Enlaces

- Repositorio: https://huggingface.co/sakurasui/Qwen3-ASR-1.7B-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio fuente de la exportacion int8: https://huggingface.co/thieunv/sherpa-onnx-qwen3-asr-1.7B-int8
