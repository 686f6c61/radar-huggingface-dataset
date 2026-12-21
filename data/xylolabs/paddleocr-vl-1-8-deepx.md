# Xylolabs/PaddleOCR-VL-1.8-DEEPX

## Resumen

PaddleOCR-VL-1.8-DEEPX es una compilación cuantizada a 8 bits del modelo vision-language PaddleOCR-VL-1.8 de PaddlePaddle, empaquetada en grafos DXNN para la NPU DEEPX DX-M1. La publica Xylolabs como proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd. El modelo resuelve el problema de ejecutar un pipeline completo de OCR y parseo de documentos (encoder visual más decoder de texto) sobre hardware de borde con NPU, en lugar de requerir GPU o servidores en la nube.

El paquete incluye 32 grafos para el decoder de texto (0,34 GiB de DRAM de NPU) y 110 grafos para el encoder visual a resolución 448x448 (0,41 GiB), con un total combinado de 0,75 GiB residentes en la NPU. La inferencia se realiza mediante `dx_open_llm` del runtime abierto `dx-open-runtime`, con KV cache en FP32 y decodificación greedy. Está pensado para despliegues de OCR en dispositivos con NPU DX-M1, como tarjetas M.2 de 4 GB.

La relevancia actual reside en que demuestra que un modelo vision-language de parseo documental puede ejecutarse a casi 79 tokens por segundo en una NPU de bajo consumo, con fidelidad numérica verificada frente al modelo original (KL de 0,00856 en WikiText-2 y 96,09 % de coincidencia top-1), lo que abre la puerta a extracción de documentos en entornos edge sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (encoder visual + decoder de texto) compilada a grafos DXNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens en el ejemplo de uso (no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | 8 bits (grafos DXNN cuantizados); KV cache en FP32 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`, `vision/graphs/`) y paquete `pack` para `dx_open_llm` |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un modelo vision-language orientado a parseo de documentos, con un encoder visual que procesa imágenes de página a 448x448 y un decoder de texto que genera la salida transcrita. Según la model card, el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, aunque no se detallan el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución de esta ficha es la compilación a grafos DXNN para la NPU DX-M1: 32 grafos para el decoder de texto y 110 grafos para el encoder visual. El runtime `dx_open_llm` soporta decodificación asíncrona (`--async-reap`, bit-exact) y un modo `--fast --spin-us 2000` que reduce la latencia de sincronización con la NPU. El modelo se ejecuta con batch size 1 y KV cache en FP32.

## Capacidades

- OCR y parseo de documentos: extracción de texto de imágenes de página, incluido OCR de recibos (verificado con 85/85 tokens greedy exactos en la prueba de la model card).
- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Soporte multilingüe: inglés, chino y otros idiomas (etiqueta `multilingual`).
- Ejecución en NPU de borde (DEEPX DX-M1) mediante grafos DXNN y el runtime `dx-open-runtime`.
- Decodificación greedy determinista y modo asíncrono bit-exact.
- No se documentan tool calling, function calling, modo agente ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de documentos en dispositivos de borde: el modelo procesa imágenes de página a 448x448 y genera la transcripción en la propia NPU DX-M1, sin enviar datos a la nube, lo que es adecuado para entornos con requisitos de privacidad o conectividad limitada.
- OCR de recibos y tickets en punto de venta: la model card reporta 75,29 tokens por segundo y 85/85 tokens exactos en una prueba de recibo sobre DX-M1 en vivo, lo que permite integrar la extracción en terminales de cobro.
- Procesamiento de formularios y facturas en kioscos o dispositivos industriales: con 0,75 GiB de DRAM de NPU ocupada, cabe en tarjetas M.2 de 4 GB y deja margen para otros procesos.
- Pipelines de archivado masivo con hardware de bajo consumo: el throughput de 78,95 tokens por segundo en decodificación de texto permite procesar lotes de documentos en paralelo sobre varias NPU DX-M1.
- Extracción de texto en aplicaciones móviles o embebidas con acelerador NPU: el runtime abierto `dx-open-runtime` y la licencia Apache 2.0 facilitan la integración en productos comerciales.
- Evaluación y benchmarking de cuantización: el paquete incluye métricas de fidelidad (KL, top-1, top-5) frente al modelo original, útil para validar pipelines de cuantización 8-bit en NPU.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (4 GB, PCIe 3.0 x4, firmware 2.7.6) sobre host AMD Ryzen 5 9600X / B850, con `dxm1-open 3.2.2` y `dx_open_llm` (`dx-open-runtime@1fe929c`, KV en FP32, `--fast --spin-us 2000`, batch 1), prompt de 128 tokens de WikiText-2 y 128 tokens greedy (mediana de 3 ejecuciones, <= 70 °C):

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (KV FP32, mediana de 3) | 78,95 tokens/s (12,67 ms/token) |
| Decodificacion de texto (`--async-reap`, bit-exact) | 78,97 tokens/s (12,66 ms/token) |
| TTFT de texto (128 tokens de prompt) | 1,17 s |
| DRAM de NPU residente | 0,34 GiB decoder (32 grafos) + 0,41 GiB vision (110 grafos) |
| WikiText-2 KL / top-1 / top-5 (128 posiciones, DX-M1 en vivo) | 0,00856 / 96,09 % / 100,00 % |
| Chat-8 KL / top-1 / top-5 (DX-M1 en vivo) | 0,01301 / 5/8 / 8/8 |
| Encoder visual (448x448, `vision/graphs/`) | 0,41 GiB (`dxcc-sim` coseno 0,99093) |
| OCR de recibo (DX-M1 en vivo, 110 grafos vision + 32 decoder) | 75,29 tokens/s, 85/85 tokens greedy exactos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2 de 4 GB, PCIe 3.0 x4) como hardware objetivo; DRAM de NPU necesaria: 0,75 GiB combinados (0,34 GiB decoder + 0,41 GiB vision).
- Host de referencia: AMD Ryzen 5 9600X, placa B850, 64 GB DDR5-5200, NVMe de 2 TB, Ubuntu 26.04.1 LTS.
- No hay datos de VRAM para GPU; el paquete está compilado exclusivamente para NPU DX-M1 mediante grafos DXNN.
- Despliegue mediante `dx_open_llm` de `dx-open-runtime` (commit `1fe929c` o posterior) y `dx-open-driver`; el binario se compila con Cargo (`cargo build --release --manifest-path runtime/Cargo.toml`).
- Latencia y throughput medidos: TTFT de 1,17 s con 128 tokens de prompt y 78,95 tokens/s en decodificación de texto, con batch size 1.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-DEEPX | no disponible | 512 tokens en ejemplo | 78,95 tok/s en DX-M1; KL 0,00856 en WikiText-2 | Apache 2.0 | Hugging Face (Xylolabs) |
| PaddleOCR-VL-1.8 (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PaddlePaddle) |
| PaddleOCR-VL-1.6 (base del entrenamiento) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PaddlePaddle) |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparación de rendimiento se limita a las métricas de fidelidad y throughput reportadas para la versión DEEPX.

## Limitaciones y advertencias

- El paquete está compilado exclusivamente para la NPU DEEPX DX-M1; no es ejecutable en GPU ni CPU sin el runtime y los grafos correspondientes.
- La cuantización a 8 bits introduce una pérdida de fidelidad medida: KL de 0,00856 en WikiText-2 y 0,01301 en Chat-8, con top-1 de 96,09 % y 5/8 respectivamente.
- El contexto de ejemplo es de 512 tokens; no se especifica la longitud máxima soportada por el modelo base.
- El modelo está orientado a OCR y parseo documental, no a razonamiento general ni a generación de código.
- Los idiomas declarados son inglés, chino y multilingüe; no se detalla la cobertura por idioma ni la calidad en cada uno.
- Riesgo de alucinación en la transcripción de documentos con baja calidad de imagen o tipografías poco habituales; no se documentan medidas específicas de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario y no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- La model card incluye notas TODO del autor sobre la confirmación de la cadena de licencia y del modelo base, lo que indica que algunos metadatos pueden no estar completamente verificados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-DEEPX
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv): arxiv:2612.04209
