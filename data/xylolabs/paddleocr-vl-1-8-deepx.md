# Xylolabs/PaddleOCR-VL-1.8-DEEPX

## Resumen

PaddleOCR-VL-1.8-DEEPX es una distribución cuantizada a 8 bits del modelo vision-language PaddleOCR-VL-1.8 de PaddlePaddle, adaptada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el formato de grafos DXNN y el runtime `dx-open-runtime`. El modelo resuelve tareas de OCR y parseo de documentos (extracción de texto, tablas y estructura a partir de imágenes de página) con un decodificador de texto y un codificador de visión que caben íntegramente en la memoria DRAM de la NPU: 0,34 GiB para el decodificador (32 grafos) y 0,41 GiB para el codificador de visión (110 grafos, entrada de 448x448), es decir, 0,75 GiB combinados.

Su relevancia radica en que demuestra que un modelo de documento-vision-language puede ejecutarse en hardware de borde con NPU dedicada (tarjeta DX-M1 M.2 de 4 GB por PCIe 3.0 x4) a velocidades de decodificación cercanas a los 79 tokens por segundo, con una latencia de primer token de 1,17 s para un prompt de 128 tokens. El repo ocupa 1,0 GB y se publica bajo licencia Apache 2.0, manteniendo el pipeline `image-text-to-text` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (decodificador de texto + codificador de visión) compilada a grafos DXNN para NPU DX-M1 |
| Parametros totales | no disponible (repo de 1,0 GB en 8 bits) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible en la ficha; los benchmarks usan prompts de 128 tokens y `--ctx 512` en el ejemplo de uso |
| Tipos de cuantizacion | 8 bits (decodificador de texto y codificador de visión) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`, `vision/graphs/`) y paquete `pack/` para `dx_open_llm` |

## Arquitectura y entrenamiento

El artefacto es una cuantización a 8 bits de PaddleOCR-VL-1.8 (commit `7ce6ff8e4aac` del modelo base PaddlePaddle/PaddleOCR-VL-1.8), compilada a grafos DXNN para la NPU DX-M1. Se compone de un decodificador de texto con 32 grafos (0,34 GiB de DRAM residente) y un codificador de visión de 110 grafos para resoluciones de 448x448 (0,41 GiB). La inferencia se realiza con `dx_open_llm` del proyecto `dx-open-runtime` (v0.5.0), con KV en FP32 y opciones `--fast --spin-us 2000` y `--async-reap`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica que el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, aunque lo marca como nota pendiente de confirmar. La innovación destacable del artefacto es la compilación completa a grafos DXNN para ejecución en NPU de borde, con verificación de fidelidad mediante KL y top-1 sobre WikiText-2 (KL 0,0086 / top-1 96,1 % con 128 filas en la tarjeta; KL 0,0116 / top-1 93,9 % con 512 filas en el simulador `dxcc-sim`).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de página y documentos.
- Parseo de documentos: extracción de texto y estructura a partir de imágenes (pipeline `image-text-to-text`).
- Codificación visual a 448x448 mediante el codificador de visión incluido.
- Generación de texto condicionada por imagen con decodificación codiciosa (greedy) reproducible; en la prueba de recibos se obtuvieron 85/85 tokens exactos.
- Soporte multilingüe declarado: inglés, chino y multilingüe.
- Ejecución en NPU de borde DEEPX DX-M1 con runtime propio (`dx-open-runtime`).
- No consta en la información disponible soporte de tool calling, function calling, modo agente ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Digitalización de facturas y recibos en dispositivos de borde: el modelo puede extraer texto de imágenes de recibos con el decodificador en la NPU DX-M1; en la prueba de la model card se alcanzaron 75,29 tokens/s con 85/85 tokens codiciosos exactos, adecuado para terminales de captura sin conexión a la nube.
- Procesamiento de documentos en kioscos o escáneres industriales: al ocupar 0,75 GiB combinados en DRAM de NPU, cabe en tarjetas DX-M1 de 4 GB y permite OCR local con baja huella de memoria.
- Parseo de documentos administrativos multilingües (inglés y chino): el soporte declarado de en, zh y multilingüe permite procesar formularios y páginas mixtas en entornos con requisitos de soberanía de datos.
- Automatización de archivo documental en borde: con 78,95 tokens/s de decodificación y 1,17 s de TTFT para 128 tokens, es viable procesar lotes de páginas escaneadas en un host con Ryzen 5 y tarjeta M.2.
- Integración en pipelines de extracción de datos estructurados: el pipeline `image-text-to-text` permite alimentar imágenes de página al modelo y obtener texto para su posterior postprocesado.
- Prototipado de OCR en hardware DEEPX: útil para equipos que evalúan la NPU DX-M1 y necesitan un modelo de referencia con métricas publicadas (KL, top-1, tokens/s) y procedimiento de compilación reproducible.

## Benchmarks y rendimiento

Medidos en tarjeta DX-M1 M.2 (4 GB, PCIe 3.0 x4, 8 GT/s, firmware 2.7.6) sobre host AMD Ryzen 5 9600X / B850 (64 GB DDR5-5200, 2 TB NVMe, Ubuntu 26.04.1 LTS) con `dxm1-open 3.2.2` y `dx_open_llm` (`dx-open-runtime@1fe929c`, KV FP32, `--fast --spin-us 2000`, batch 1), prompt WikiText-2 de 128 tokens y 128 tokens greedy (mediana de 3 ejecuciones, <= 70 °C):

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (KV FP32, mediana 3 ejecuciones) | 78,95 tokens/s (12,67 ms/token) |
| Decodificacion de texto (`--async-reap`, bit-exact) | 78,97 tokens/s (12,66 ms/token) |
| TTFT de texto (128 tokens de prompt) | 1,17 s |
| DRAM residente en NPU | 0,34 GiB decodificador (32 grafos) + 0,41 GiB vision (110 grafos) |
| WikiText-2 KL / top-1 (128 filas, en tarjeta) | 0,0086 / 96,1 % |
| WikiText-2 KL / top-1 (512 filas, simulador `dxcc-sim`) | 0,0116 / 93,9 % |
| Codificador de vision (`448x448`, `vision/graphs/`) | 0,41 GiB (cosine `dxcc-sim` 0,99093) |
| OCR de recibos (decodificador en DX-M1, grafos de vision en `dxcc-sim`) | 75,29 tokens/s, 85/85 tokens greedy exactos |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, tarjeta M.2 de 4 GB, PCIe 3.0 x4 (8 GT/s), firmware 2.7.6 o superior; DRAM residente de 0,34 GiB (decodificador) + 0,41 GiB (visión).
- Host de referencia: AMD Ryzen 5 9600X, placa B850, 64 GB DDR5-5200, 2 TB NVMe, Ubuntu 26.04.1 LTS.
- GPU: el artefacto está pensado para NPU DX-M1, no para GPU; no se indica compatibilidad con A100, H100 o RTX 4090.
- Cabe en hardware de borde con NPU dedicada; no aplica el concepto de VRAM de GPU para este artefacto.
- Despliegue: `dx_open_llm` de `dx-open-runtime` v0.5.0 con `dx-open-driver`; se compila con `cargo build --release --locked`.
- Latencia y throughput: 78,95 tokens/s en decodificación (12,67 ms/token), TTFT de 1,17 s para 128 tokens de prompt y 75,29 tokens/s en la prueba de recibos.
- El repo ocupa 1,0 GB, por lo que se necesita espacio en disco para el paquete `pack/` y los grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-DEEPX | no disponible (8 bits, repo 1,0 GB) | no disponible (ejemplo con ctx 512) | 78,95 tok/s en DX-M1; KL 0,0086 / top-1 96,1 % en WikiText-2 | Apache 2.0 | Hugging Face, librería dxrt |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base) |
| PaddleOCR-VL-1.6 | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo previo citado) |
| PaddleOCR-VL-1.0 / 1.5 | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (citados en la model card) |

La comparativa se limita a los modelos de la familia PaddleOCR-VL mencionados en la información disponible; no se dispone de cifras de benchmarks de los modelos base para comparar rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado en la información disponible; el uso en OCR debe validarse con muestras propias.
- La cuantización a 8 bits introduce desviaciones frente al modelo base: KL 0,0086 y top-1 96,1 % en WikiText-2 con 128 filas, y KL 0,0116 / top-1 93,9 % con 512 filas en simulador.
- El codificador de visión se verificó parcialmente en simulador (`dxcc-sim`, cosine 0,99093); la prueba de recibos ejecutó el decodificador en la tarjeta y los grafos de visión en simulador, por lo que el rendimiento de extremo a extremo con visión en hardware no está confirmado.
- La longitud de contexto no está declarada; el ejemplo de uso emplea `--ctx 512`, lo que limita documentos largos.
- Idiomas soportados: inglés, chino y multilingüe; no se detalla la cobertura completa ni la calidad por idioma.
- Licencia Apache 2.0 heredada del modelo base; requiere cumplir los términos de Apache 2.0 y conservar el NOTICE.
- Proyecto comunitario independiente: no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Dependencia de hardware y software específicos: NPU DX-M1, firmware 2.7.6, `dxm1-open 3.2.2`, `dx-open-runtime` v0.5.0 y `dx-open-driver`; no es ejecutable en GPU estándar sin adaptación.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La model card incluye notas TODO del autor sobre confirmar la cadena de licencia y el `base_model`; conviene verificarlo antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-DEEPX
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado en tags: arxiv:2612.04209 (no se dispone de URL verificada en la información proporcionada)
- Archivos de referencia citados en la model card: BENCHMARKS.md, LICENSE, NOTICE (en el propio repositorio de Hugging Face)
