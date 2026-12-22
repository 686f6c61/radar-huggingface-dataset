# ruisv/rcdl-paddleocr-vl

## Resumen

`ruisv/rcdl-paddleocr-vl` es una conversion del reconocedor de 0,9B de parametros de PaddleOCR-VL-1.8 (upstream: PaddlePaddle/PaddleOCR-VL-1.8, revision `7ce6ff8e`) para ejecutarse sobre la NPU de los SoC Rockchip RK3588 y RK3588S. El objetivo es el analisis de documentos en el borde: el modelo lee un elemento de pagina cada vez (bloque de texto, tabla, formula, grafico o sello) a partir de un recorte de imagen y una instruccion, devolviendo tablas en formato OTSL y formulas en LaTeX.

La conversion la firma el autor `ruisv` y se distribuye a traves de RCDL, una biblioteca C++17 y Python para modelos de vision, voz y lenguaje en placas Rockchip. El motor de RCDL habla directamente con el driver del kernel `rknpu`, de modo que no hacen falta `librknnrt`, `rkllm` ni `rknn-toolkit2`, ni tampoco PaddlePaddle o transformers en el dispositivo. Requiere RCDL 0.11.0 o superior (0.12.0 en RK3576).

El modelo combina un codificador visual SigLIP de 400M en float16 con un decodificador ERNIE-4.5-0.3B cuyas capas lineales se cuantizan a int8 (pesos por canal de salida, activaciones por token tras una rotacion de Hadamard). Es relevante porque demuestra que un pipeline OCR de documentos de calidad competitiva cabe en una placa de bajo consumo sin GPU, con una fidelidad respecto a float32 muy alta (96,3% de respuestas identicas en texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder SigLIP-400M (27 capas + proyector) + decodificador ERNIE-4.5-0.3B |
| Parametros totales | ~0,9B (segun la model card: "the 0.9B recognizer") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decodificador int8 (pesos por canal de salida, activaciones por token tras rotacion de Hadamard); encoder en float16; atencion y normas en float32 sobre CPU |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (decodificador int8) + `.rnpu` (encoder visual float16) + `.npz` (tabla posicional y frecuencias rotatorias) + `model.json` |
| Tamano del repo | 2,3 GB (carpeta `paddleocr-vl-1.8-w8/`: 1,40 GB) |
| Presupuesto de imagen | hasta 200.704 pixeles, manteniendo relacion de aspecto; encoder fijo a 1.024 parches de 14x14 |
| Libreria / runtime | RCDL (C++17 / Python), NPU Rockchip |
| Hardware objetivo | Rockchip RK3588 / RK3588S (RK3576 con RCDL 0.12.0) |

## Arquitectura y entrenamiento

El modelo es un pipeline vision-language de dos torres. El codificador visual es una torre SigLIP de 400M con 27 capas mas un proyector, exportado a float16 y compilado para la NPU con `--ksplit-linear 2048`. Las capas mas anchas se ejecutan en porciones cuyos sumandos parciales se redondean a float16, lo que acelera el encoder 1,6 veces. El decodificador es ERNIE-4.5-0.3B, con capas lineales en int8, atencion y normas en float32 sobre CPU. La tabla de posiciones aprendida y las frecuencias rotatorias se remuestrean en CPU para cada tamano de imagen.

No se proporcionan datos sobre el entrenamiento original: numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. El modelo base es PaddlePaddle/PaddleOCR-VL-1.8 y este repositorio es un fine-tune/conversion del mismo. La conversion se realiza con `python -m rcdl.llm.convert ... --precision w8` y `python -m rcdl.llm.vision` (export-pocr, compilacion con `--ksplit-linear 2048` y attach), y es determinista: cualquier maquina produce los mismos ficheros. La innovacion tecnica destacable es la ejecucion completa del pipeline (encoder y decodificador) sobre la NPU del RK3588, con cuantizacion int8 del decodificador y rotacion de Hadamard para las activaciones.

## Capacidades

- Reconocimiento de texto en recortes de imagen (bloques de texto) con salida en texto plano.
- Reconocimiento de tablas con salida en OTSL (una etiqueta por celda), que RCDL convierte a HTML.
- Reconocimiento de formulas con salida en LaTeX.
- Reconocimiento de graficos y sellos como elementos de pagina.
- Procesamiento de paginas completas: RCDL detecta elementos con un modelo de layout (PP-DocLayout_plus-L), los lee en orden de lectura y los une en Markdown.
- Seguimiento de instrucciones mediante prompt de tarea (el tipo de elemento se indica en el prompt).
- Multilingue limitado a chino (zh) e ingles (en).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking).

## Casos de uso

- Digitalizacion de documentos escaneados en dispositivos empotrados: el modelo lee bloques de texto, tablas y formulas de recortes de pagina y devuelve Markdown, lo que permite construir un pipeline OCR completo en una placa RK3588 sin GPU ni servicios en la nube.
- Extraccion de tablas a HTML en facturas y formularios: las tablas se devuelven en OTSL y RCDL las convierte a HTML; la metrica TEDS de 0,9750 frente a la referencia indica una reconstruccion fiable de la estructura de celdas.
- Conversion de formulas cientificas a LaTeX: util en digitalizacion de articulos y libros tecnicos, con un NED de 0,1758 frente a la referencia.
- Procesamiento de paginas completas a Markdown: con el modelo de layout y el orden de lectura de RCDL, una pagina de OmniDocBench (16 elementos de media) se procesa en unos 60 s, adecuado para digitalizacion por lotes en el borde.
- Automatizacion de archivo y gestion documental en entornos sin conectividad: al ejecutarse integramente en la NPU local, el modelo permite clasificar y transcribir documentos sin enviar imagenes a servidores externos.
- Lectura de graficos y sellos en documentos administrativos: el modelo reconoce estos elementos como categorias propias, lo que facilita la extraccion de metadatos y la verificacion de documentos oficiales.
- Integracion en sistemas de vision industrial o de logistica: el bajo consumo de CPU (RCDL deja la CPU casi inactiva) permite dedicar los nucleos a otras tareas mientras la NPU realiza el OCR.

## Benchmarks y rendimiento

Precision sobre 145 elementos de layout extraidos de paginas de OmniDocBench (80 bloques de texto, 40 formulas y 25 tablas) y 76 tablas adicionales, con decodificacion greedy. Referencia: modelo de Hugging Face transformers en float32 con el mismo presupuesto de 200.704 pixeles.

| Metrica | Este build (`w8`) | float32 |
|---|---:|---:|
| Texto: NED frente a ground truth (menor es mejor) | 0,0524 | 0,0536 |
| Formulas: NED frente a ground truth | 0,1758 | 0,1784 |
| Tablas (101): TEDS frente a ground truth (1 es perfecto) | 0,9750 | 0,9769 |
| Respuestas identicas a float32 | 96,3% texto, 95,0% formulas, 86,1% tablas | — |

Con el presupuesto de 1.003.520 pixeles del procesador, float32 obtiene 0,0537, 0,1813 y 0,9754, por lo que el presupuesto reducido no pierde precision medible. El encoder visual tiene un coseno medio de 0,9998 con float32 sobre los 145 recortes.

Paginas completas (50 paginas de OmniDocBench v1.6, cinco de cada una de sus diez fuentes, evaluacion end-to-end de OmniDocBench): distancia de edicion de texto 0,071, formulas 0,053, TEDS de tablas 0,864, orden de lectura 0,191 (menor es mejor salvo TEDS). El modelo de layout y el orden de lectura son de RCDL (PP-DocLayout_plus-L y un XY cut), no del pipeline propio de PaddleOCR-VL-1.8.

Velocidad en RK3588S (kernel BSP 6.1.118, driver NPU 0.9.8, NPU a 1 GHz):

| | RCDL, este build | llama.cpp (CPU, 4 nucleos grandes) |
|---|---:|---:|
| Codificacion de una imagen | 2,0 s | 23 a 44 s (al tamano del recorte) |
| Primer token de respuesta | 2,2 a 2,3 s | ~24 a 45 s |
| Generacion | 49 a 54 tokens/s | 60 tokens/s (Q8_0) |
| Pagina completa (OmniDocBench, 16 elementos de media) | 60 s | — |

El encoder tarda lo mismo en cualquier imagen porque siempre ejecuta sus 1.024 parches, con padding incluido. Una linea de texto tarda unos 2,4 s desde la imagen hasta el final de la respuesta; una tabla de 1.000 tokens, unos 21 s. Una placa RK3588 (kernel 6.1.141) produce las mismas 221 respuestas, byte a byte.

## Requisitos de hardware

- Hardware objetivo: Rockchip RK3588 / RK3588S (RK3576 con RCDL 0.12.0). No es un modelo para GPU convencional: los pesos estan en formato `.rnpu` y safetensors con layout propio del motor RCDL.
- Memoria: la carpeta de carga ocupa 1,40 GB (468,4 MB de decodificador int8, 920,9 MB de encoder float16, 3,4 MB de tabla posicional y 11,4 MB de tokenizer); el repo completo son 2,3 GB.
- No cabe en GPU consumer: el formato de pesos y el runtime estan ligados a la NPU Rockchip.
- Despliegue: RCDL 0.11.0 o superior (0.12.0 en RK3576), que accede directamente al driver `rknpu`; no requiere `librknnrt`, `rkllm` ni `rknn-toolkit2`.
- Latencia y throughput medidos en RK3588S con NPU a 1 GHz, memoria a maxima frecuencia y governor de CPU `performance`: 2,0 s de codificacion de imagen, 2,2 a 2,3 s hasta el primer token, 49 a 54 tokens/s de generacion y 60 s por pagina completa (16 elementos de media). Los governors por defecto dan las mismas velocidades porque la NPU marca el ritmo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| `ruisv/rcdl-paddleocr-vl` (este) | ~0,9B | no disponible | NPU Rockchip RK3588 / RK3588S | Apache-2.0 | safetensors int8 + `.rnpu` |
| PaddlePaddle/PaddleOCR-VL-1.8 (upstream) | ~0,9B | no disponible | CPU/GPU (PaddlePaddle) | Apache-2.0 | checkpoint PaddlePaddle |
| llama.cpp (ejecucion CPU del decodificador en la misma placa) | ~0,3B (decodificador) | no disponible | CPU RK3588 | no disponible | GGUF Q8_0 |

Frente al upstream, este build mantiene la precision (NED de texto 0,0524 frente a 0,0536 en float32) pero reduce el coste de ejecucion al llevar el encoder a la NPU: 2,0 s frente a 23-44 s en llama.cpp sobre CPU. Frente a llama.cpp en CPU, la generacion es algo mas lenta (49-54 frente a 60 tokens/s) pero la codificacion de imagen es 11 a 22 veces mas rapida y la CPU queda casi inactiva.

## Limitaciones y advertencias

- Solo reconoce chino (zh) e ingles (en); no se documenta soporte de otros idiomas.
- El modelo lee un elemento de pagina cada vez a partir de un recorte; la deteccion de layout y el orden de lectura dependen de RCDL (PP-DocLayout_plus-L y XY cut), no del pipeline original de PaddleOCR-VL-1.8, por lo que los resultados end-to-end pueden diferir de los del upstream.
- El encoder siempre procesa 1.024 parches con padding, de modo que el coste de codificacion es fijo (2,0 s) independientemente del tamano del recorte.
- La cuantizacion int8 del decodificador provoca que un 3,7% de las respuestas de texto, un 5,0% de las formulas y un 13,9% de las tablas difieran de float32; en tablas conviene validar la estructura en produccion.
- El presupuesto de imagen se limita a 200.704 pixeles; imagenes de mayor resolucion se reescalan, lo que puede afectar a documentos con tipografia muy pequena.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime RCDL deben verificarse por separado en cuanto a sus propias condiciones.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni comportamiento fuera de los dominios de OmniDocBench; la evaluacion se limita a 145 elementos y 50 paginas.
- El despliegue esta atado a la NPU Rockchip RK3588/RK3588S y a RCDL 0.11.0+; no hay soporte documentado para GPU, CPU generica ni otros aceleradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-paddleocr-vl
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion del stack NPU: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Guia de reconocimiento de documentos: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#document-recognition-paddleocr-vl
