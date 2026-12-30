# Xylolabs/PaddleOCR-VL-1.8-DEEPX

## Resumen

PaddleOCR-VL-1.8-DEEPX es una conversión cuantizada a 8 bits del modelo visión-lenguaje PaddleOCR-VL-1.8 (PaddlePaddle) empaquetada como grafos DXNN para la NPU DEEPX DX-M1, distribuida por Xylolabs a través de la librería `dxrt` y ejecutable con `dx-open-runtime`. Resuelve el parseo de documentos y el reconocimiento óptico de caracteres en modo texto-imagen-a-texto: recibe una imagen (por ejemplo, un recibo) y emite texto estructurado.

El interés práctico está en que habilita inferencia OCR de un VLM directamente en hardware de borde, sin GPU: el decodificador completo (32 grafos) ocupa 0,34 GiB de DRAM de la NPU y el codificador visual (110 grafos, 448x448) otros 0,41 GiB, con 0,75 GiB en total. El repositorio pesa 1,1 GB y la licencia Apache 2.0 se hereda del modelo base.

Se publican métricas medidas en una DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X: 78,95 tokens/s de decodificación de texto con KV en FP32 (12,67 ms por token), TTFT de 1,17 s para 128 tokens de prompt y una prueba de OCR de recibos a 75,29 tokens/s con 85/85 tokens codiciosos exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language Transformer (modelo base PaddleOCR-VL-1.8), cuantizado a 8 bits y compilado a grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | No disponible en la informacion proporcionada (repo de 1,1 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como especificacion del modelo; la configuracion de ejemplo usa `--ctx 512` con `--max-new 128` |
| Tipos de cuantizacion | 8 bits (decodificador de texto y codificador visual); KV cache en FP32 en los benchmarks |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 (heredada de PaddlePaddle/PaddleOCR-VL-1.8) |
| Formato de pesos | Grafos DXNN (`graphs/`, `vision/graphs/`) mas pack con `tokenizer.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una conversión de inferencia, no un modelo entrenado desde cero: se parte de `PaddlePaddle/PaddleOCR-VL-1.8` (referencia de commit `7ce6ff8e4aac449e61f6086641912161b09216ae`) y se produce una compilación de 8 bits para la NPU DX-M1. El decodificador de texto se divide en 32 grafos DXNN (0,34 GiB de DRAM en la NPU) y el codificador visual en 110 grafos para resolución 448x448 (0,41 GiB), lo que suma 0,75 GiB residentes. La ejecución se realiza con `dx-open-runtime` (`dx_open_llm`), con opciones de KV en FP32, `--fast`, `--spin-us` y `--async-reap` (bit-exact respecto a la ruta sin esa opción).

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base; sí indica en una nota interna que el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, dato no confirmado en la propia ficha. La entrada se construye con las etiquetas `<|begin_of_sentence|>`, `<|IMAGE_START|>`, `<|IMAGE_PLACEHOLDER|>` (repetida 256 veces en el ejemplo) y `<|IMAGE_END|>`.

## Capacidades

- Reconocimiento óptico de caracteres y parseo de documentos a partir de imagen (pipeline `image-text-to-text`).
- Generación de texto condicionada a imagen con decodificación codiciosa; no se documenta muestreo.
- Procesamiento de imágenes a 448x448 mediante el codificador visual en 110 grafos DXNN.
- Soporte multilingüe limitado a ingles, chino y cobertura multilingüe genérica según las etiquetas.
- Ejecución en NPU de borde DEEPX DX-M1 con bajo consumo de DRAM (0,75 GiB en total).
- No se documentan tool calling, function calling, modo agente, razonamiento multi-paso, ni capacidades de audio o vídeo.
- La cuantización a 8 bits conserva calidad medida: KL de 0,0086 y top-1 del 96,1% en 128 filas de WikiText-2 sobre la tarjeta (KL 0,0116 y top-1 93,9% en 512 filas con el simulador `dxcc-sim`).

## Casos de uso

- Digitalización de recibos y tickets en punto de venta: el modelo procesa la imagen de un recibo y devuelve texto estructurado; en la prueba publicada con `receipt.png` obtiene 85/85 tokens codiciosos exactos a 75,29 tokens/s, adecuado para dispositivos sin GPU.
- Escaneo de documentos en kioscos y terminales industriales: con 0,75 GiB de DRAM en la NPU DX-M1, cabe en equipos embebidos con restricciones de memoria y ausencia de ventilación forzada.
- Extracción de campos en facturas y formularios en la periferia: el pipeline imagen-texto permite alimentar un sistema de archivo documental sin enviar imágenes a la nube.
- OCR de cartelería y etiquetas multilingües (ingles y chino): útil en comercio internacional y logística donde los documentos mezclan ambos idiomas.
- Validación documental en flujos con requisitos de soberanía de datos: al ejecutarse localmente con `dx-open-runtime`, la imagen no abandona el dispositivo.
- Prototipado con agentes de código: la model card incluye un prompt listo para que un agente de programación instale y ejecute el modelo en `dx-open-runtime`, lo que acelera la evaluación en un entorno Ubuntu 26.04 x86-64.
- Automatización de archivo en servidores con CPU AVX2/FMA: la instalación precompilada (v0.7.4) permite desplegar OCR en hosts x86 que delegan la inferencia en una tarjeta M.2 DX-M1.

## Benchmarks y rendimiento

Entorno de medida declarado: tarjeta DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), host Ryzen 5 9600X con `dxm1-open 3.2.2` y `dx_open_llm` (build de desarrollo de `dx-open-runtime` v0.1.2), KV en FP32, `--fast --spin-us 2000`, batch 1, prompt de 128 tokens de WikiText-2 y 128 tokens codiciosos, mediana de 3 ejecuciones con temperatura <= 70 °C.

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (FP32 KV) | 78,95 tokens/s (12,67 ms por token) |
| Decodificacion de texto (`--async-reap`, bit-exact) | 78,97 tokens/s (12,66 ms por token) |
| TTFT de texto (128 tokens de prompt) | 1,17 s |
| DRAM residente en NPU | 0,34 GiB decodificador (32 grafos) + 0,41 GiB vision (110 grafos) |
| WikiText-2 KL / top-1 (128 filas, en tarjeta) | 0,0086 / 96,1% |
| WikiText-2 KL / top-1 (512 filas, simulador `dxcc-sim`) | 0,0116 / 93,9% |
| Codificador visual 448x448 (simulador) | 0,41 GiB, coseno 0,99093 |
| OCR de recibo (decodificador en DX-M1, vision en `dxcc-sim`) | 75,29 tokens/s, 85/85 tokens codiciosos exactos |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u OCR estándar como OmniDocBench) en la informacion disponible.

## Requisitos de hardware

- Acelerador necesario: NPU DEEPX DX-M1 (los grafos DXNN no son ejecutables en GPU ni CPU sin el runtime de DEEPX).
- Memoria de dispositivo: 0,34 GiB de DRAM en la NPU para el decodificador (32 grafos) y 0,41 GiB para el codificador visual (110 grafos); 0,75 GiB combinados.
- Host: Ubuntu 26.04 x86-64 con `dxm1-open`, AVX2/FMA, `curl`, `uv` 0.14.0 y `tokenizers<1`; la ejecución de ejemplo se validó en un Ryzen 5 9600X.
- Interfaz: tarjeta DX-M1 M.2 sobre PCIe 3.0 x4, firmware 2.7.6.
- No cabe en GPU de consumo (RTX 4090, etc.): el formato de pesos es específico de DXNN y requiere la NPU; no hay pesos safetensors, GGUF ni opciones vLLM, llama.cpp, Ollama o TGI documentadas.
- Despliegue: `dx-open-runtime` v0.7.4 con el binario `dx_open_llm` (`--pack`, `--graphs`, `--splice`, `--ctx`, `--max-new`, `--fast`, `--spin-us`).
- Latencia y throughput medidos: 12,67 ms por token (78,95 tokens/s), TTFT de 1,17 s para 128 tokens y 75,29 tokens/s en OCR de recibo con el codificador visual en simulador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-DEEPX | no disponible (artefacto de 1,1 GB) | no disponible (ejemplo con `--ctx 512`) | NPU DEEPX DX-M1 | Apache 2.0 | Disponible en Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible | no disponible | GPU/CPU según el ecosistema PaddlePaddle | Apache 2.0 | Modelo de referencia del que deriva esta conversión |
| PaddleOCR-VL-1.6 / 1.5 / 1.0 (mencionados en la model card) | no disponible | no disponible | GPU/CPU | Apache 2.0 | Versiones anteriores de la familia; la ficha indica que el entrenamiento de 1.8 parte de 1.6 (no confirmado) |

No se dispone de datos de rendimiento del modelo base ni de otras versiones de la familia para comparar directamente la fidelidad de la cuantización más allá de las métricas internas (KL 0,0086 frente a WikiText-2).

## Limitaciones y advertencias

- El artefacto solo funciona con el runtime de DEEPX (`dxrt` / `dx-open-runtime`) y la NPU DX-M1; no es portable a GPU, CPU o Apple Silicon.
- No hay especificación pública del número de parámetros, de la longitud de contexto nativa ni del dataset de entrenamiento; la configuración de ejemplo usa 512 tokens de contexto y 128 de salida, lo que no debe leerse como límite del modelo.
- Los resultados de calidad del codificador visual (coseno 0,99093) y las métricas de WikiText-2 con 512 filas se obtuvieron con el simulador `dxcc-sim`, no sobre hardware real; solo las métricas de decodificación y la prueba de OCR se midieron en la tarjeta.
- La prueba de OCR de recibo combina el decodificador en la NPU y los grafos de visión en el simulador; no se acredita una ejecución 100% en hardware.
- La model card contiene notas internas sin resolver (`TODO`) sobre la cadena de licencia exacta y sobre el modelo base real, y reconoce que el paper indica que 1.8 se inicia desde 1.6.
- El proyecto es una iniciativa comunitaria independiente, no afiliada, avalada ni patrocinada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Riesgo de alucinación no evaluado en la documentación disponible; la ejecución de referencia es decodificación codiciosa, sin estrategias de muestreo ni control de temperatura documentadas.
- Cobertura lingüística declarada limitada a ingles, chino y multilingüe genérica; no hay evaluación publicada fuera de esos idiomas.
- Ficha con 0 descargas y 0 likes y fecha de actualización de 2026-12-29: el artefacto es muy reciente y no tiene validación externa publicada.
- El aviso de la model card incluye comentarios en el README que no forman parte de la idoneidad del modelo; conviene revisar `BENCHMARKS.md` y `NOTICE` antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-DEEPX
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-deepx/
- Modelo base PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8 (commit 7ce6ff8e4aac449e61f6086641912161b09216ae)
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Instalador de `dx-open-runtime` v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Instalador de `uv` 0.14.0: https://astral.sh/uv/0.14.0/install.sh
- Artefactos de marca Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Referencia arXiv citada en las etiquetas: arxiv:2612.04209
