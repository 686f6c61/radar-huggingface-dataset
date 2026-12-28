# ruisv/rcdl-paddleocr-vl

## Resumen

`ruisv/rcdl-paddleocr-vl` es una conversión del reconocedor de documentos PaddleOCR-VL-1.8 (0,9B parámetros) de PaddlePaddle para ejecutarse en la NPU de los SoC Rockchip RK3588 y RK3588S, empaquetada para la librería RCDL (C++17/Python). El paquete elimina la dependencia de PaddlePaddle, transformers o rknn-toolkit2: el motor de RCDL habla directamente con el driver del kernel rknpu, de modo que el modelo se carga tal cual en la placa.

Resuelve el parseo de documentos en el borde (edge): el modelo lee un elemento de página cada vez (bloque de texto, tabla, fórmula, gráfico o sello) a partir de un recorte de imagen y devuelve texto, tablas en formato OTSL (convertibles a HTML) o fórmulas en LaTeX. Con el modelo de layout PP-DocLayout_plus-L y un corte XY de RCDL se procesan páginas completas en orden de lectura y se ensamblan como Markdown.

Es relevante porque demuestra OCR de documentos de calidad competitiva con cuantización int8 y encoder en float16 sobre hardware embebido sin GPU, con una velocidad de codificación de imagen de 2,0 s frente a 23-44 s de llama.cpp en la CPU de la misma placa. El repo ocupa 2,3 GB y la carpeta `paddleocr-vl-1.8-w8/` (1,40 GB) es autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder SigLIP-400M (27 capas + proyector) + decoder ERNIE-4.5-0.3B |
| Parametros totales | 0,9B (aproximado, segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decoder int8 (pesos por canal de salida, activaciones por token tras rotacion Hadamard); encoder float16; atencion y normas en float32 sobre CPU |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | `weights.safetensors` (decoder), `pocr_vision_1024.rnpu` (encoder compilado para NPU), `pocr_vision_tables.npz` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint upstream `PaddlePaddle/PaddleOCR-VL-1.8` (revisión `7ce6ff8e`), no un entrenamiento propio. La arquitectura combina un encoder visual SigLIP de 400M de parámetros (27 capas más proyector, exportado a formato `.rnpu` en float16, hasta 1.024 parches de 14×14 píxeles) con un decoder ERNIE-4.5-0.3B cuyas capas lineales se ejecutan en int8 con escala por canal de salida; la atención y las normas corren en CPU en float32.

Las imágenes conservan su relación de aspecto y se redimensionan como lo hace el procesador de imagen original, con un presupuesto máximo de 200.704 píxeles. Las capas más anchas del encoder se ejecutan en rodajas cuyos sumas parciales se redondean a float16, lo que aporta una mejora de velocidad de 1,6× sin pérdida medible de precisión. La conversión se realiza con `python -m rcdl.llm.convert --precision w8` y `python -m rcdl.llm.vision` (export-pocr, compilación con `--ksplit-linear 2048` y anexado), de forma determinista entre máquinas. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento de texto en recortes de documento (bloques de texto), con prompt de tarea.
- Reconocimiento de tablas con salida en OTSL (una etiqueta por celda), convertible a HTML.
- Reconocimiento de fórmulas matemáticas con salida en LaTeX.
- Identificación de gráficos y sellos como tipos de elemento de página.
- Procesado de páginas completas mediante detección de layout (PP-DocLayout_plus-L) y orden de lectura por corte XY, con ensamblado en Markdown.
- Soporte multilingüe limitado a chino (zh) e inglés (en).
- Ejecución íntegra en la NPU del RK3588/RK3588S, con atención y normas en CPU.
- No se documenta soporte de tool calling, agentes, visión general fuera del dominio OCR ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos administrativos en dispositivos embebidos: el modelo procesa páginas completas en orden de lectura y devuelve Markdown, adecuado para escáneres conectados o kioscos con RK3588 sin GPU.
- Extracción de tablas financieras a HTML: la salida OTSL permite reconstruir tablas con TEDS de 0,9750 en el conjunto de prueba, útil para pipelines de contabilidad en el borde.
- Reconocimiento de fórmulas en apuntes y libros técnicos: devuelve LaTeX directamente, con NED de 0,1758, para alimentar editores matemáticos o bases de conocimiento.
- Automatización de la entrada de formularios y facturas: cada campo o bloque se envía como recorte con su prompt de tarea, con unos 2,4 s por línea de texto de extremo a extremo.
- Procesado de documentación en entornos sin conexión: al no requerir PaddlePaddle ni transformers y ejecutarse todo en la placa, encaja en despliegues aislados con requisitos de privacidad.
- Análisis documental en tiempo casi real sobre hardware de bajo consumo: 49-54 tokens/s de generación y 2,0 s de codificación de imagen permiten servir una página de 16 elementos en unos 60 s.
- Clasificación y extracción de sellos y gráficos en documentos oficiales: el modelo trata sellos y gráficos como tipos de elemento reconocibles dentro del flujo de layout.

## Benchmarks y rendimiento

Precisión sobre 145 elementos de layout de OmniDocBench (80 bloques de texto, 40 fórmulas, 25 tablas) y 76 tablas adicionales, con decodificación greedy y referencia en float32 de transformers a 200.704 píxeles:

| Metrica | Este build (w8) | float32 |
|---|---:|---:|
| Texto: NED contra ground truth (menor mejor) | 0,0524 | 0,0536 |
| Formulas: NED contra ground truth | 0,1758 | 0,1784 |
| Tablas (101): TEDS contra ground truth (1 perfecto) | 0,9750 | 0,9769 |
| Respuestas identicas a float32 | 96,3% texto / 95,0% formulas / 86,1% tablas | — |

Con el presupuesto completo del procesador (1.003.520 píxeles), float32 obtiene 0,0537, 0,1813 y 0,9754. El encoder visual presenta un coseno medio de 0,9998 con float32 sobre los 145 recortes.

Páginas completas sobre 50 páginas de OmniDocBench v1.6 (5 por cada una de las 10 fuentes), con evaluación end-to-end de OmniDocBench:

| Metrica | Valor |
|---|---:|
| Distancia de edicion de texto | 0,071 |
| Formulas | 0,053 |
| Tablas TEDS | 0,864 |
| Orden de lectura (menor mejor) | 0,191 |

Velocidad en RK3588S (kernel 6.1.118, driver NPU 0.9.8, NPU a 1 GHz, CPU en modo `performance`) frente a llama.cpp en CPU (4 núcleos grandes):

| Tarea | RCDL (este build) | llama.cpp |
|---|---:|---:|
| Codificacion de imagen | 2,0 s | 23 a 44 s |
| Primer token de respuesta | 2,2 a 2,3 s | 24 a 45 s aprox. |
| Generacion | 49 a 54 tokens/s | 60 tokens/s (Q8_0) |
| Pagina completa (16 elementos de media) | 60 s | — |

El encoder tarda lo mismo con cualquier imagen porque siempre ejecuta sus 1.024 parches, con relleno incluido. Una placa RK3588 (kernel 6.1.141) produce las mismas 221 respuestas byte a byte.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU; en RK3576 se requiere RCDL 0.12.0 o superior.
- Memoria: el paquete cargable ocupa 1,40 GB (`weights.safetensors` 468,4 MB, `pocr_vision_1024.rnpu` 920,9 MB, tablas 3,4 MB, tokenizer 11,4 MB); el repo completo son 2,3 GB.
- No requiere GPU ni librerías rknn-toolkit2, librknnrt o rkllm; el motor de RCDL accede directamente al driver rknpu.
- CPU: la atención y las normas del decoder se ejecutan en CPU en float32; las mediciones usan 4 núcleos grandes.
- Versión mínima de software: RCDL 0.11.0 (0.12.0 en RK3576).
- Latencia esperada: codificación fija de 2,0 s por imagen, primer token en 2,2-2,3 s, 49-54 tokens/s de generación y unos 60 s por página completa en las condiciones medidas.
- No se documentan opciones de despliegue alternativas (vLLM, TGI, Ollama, llama.cpp) para este paquete concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Plataforma | Precisión documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/rcdl-paddleocr-vl` | 0,9B (approx.) | NPU RK3588/RK3588S | NED texto 0,0524, TEDS tablas 0,9750 | Apache-2.0 | Hugging Face, librería RCDL |
| `PaddlePaddle/PaddleOCR-VL-1.8` (upstream) | 0,9B (approx.) | GPU/CPU con PaddlePaddle | Referencia float32: NED texto 0,0536, TEDS 0,9769 | Apache-2.0 | Hugging Face |
| llama.cpp (CPU RK3588) | no disponible | CPU ARM | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es frente al checkpoint float32 original y frente a llama.cpp en velocidad de codificación de imagen; no se ofrecen datos sobre otros modelos OCR comparables.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se documenta soporte de español ni de otros idiomas.
- Solo procesa recortes de elemento individuales o páginas completas mediante el pipeline de layout de RCDL; el modelo no incluye detección de layout propia en este paquete.
- El encoder siempre ejecuta 1.024 parches con relleno, por lo que la codificación tiene un coste fijo de 2,0 s independientemente del tamaño del recorte.
- La cuantización int8 del decoder introduce diferencias frente a float32: 3,7% de respuestas de texto, 5,0% de fórmulas y 13,9% de tablas no coinciden.
- No hay información sobre sesgos, tasa de alucinación ni comportamiento fuera del dominio documental.
- El paquete requiere RCDL y hardware RK3588/RK3588S; no es portable a otras NPU o GPU sin reconversión.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales declaradas, pero no se especifican condiciones particulares del autor de la conversión.
- El modelo es una conversión de terceros (ruisv), no una publicación oficial de PaddlePaddle; la revisión upstream fijada es `7ce6ff8e`.

## Enlaces

- [Hugging Face: ruisv/rcdl-paddleocr-vl](https://huggingface.co/ruisv/rcdl-paddleocr-vl)
- [Modelo base: PaddlePaddle/PaddleOCR-VL-1.8](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8)
- [Repositorio RCDL](https://github.com/ruisv/rcdl)
- [Documentación de la pila NPU (OPEN_NPU.md)](https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md)
- [Guía de reconocimiento de documentos (LLM.md)](https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#document-recognition-paddleocr-vl)
