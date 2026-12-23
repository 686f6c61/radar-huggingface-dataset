# nnopt-dev/granite-docling-v2-2b-OpenCL

## Resumen

`nnopt-dev/granite-docling-v2-2b-OpenCL` es un port nativo OpenCL de `ibm-granite/granite-docling-v2-2b`, el modelo de vision-lenguaje de IBM orientado a conversion de documentos (imagen de pagina a texto estructurado en DocLang). El repositorio no contiene un modelo nuevo: contiene el runtime propio de nnopt (host en C++ mas kernels OpenCL C, sin llama.cpp, LiteRT ni ONNX Runtime) junto con los pesos convertidos a fp16, verificado en un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, GPU Adreno 840) bajo Android 16.

El modelo base combina un codificador visual SigLIP de 27 capas con un modelo de lenguaje de 24 capas y aproximadamente 2.000 millones de parametros, disenado para tareas de OCR y reconstruccion de layout (titulos, parrafos, tablas, formulas) sobre paginas escaneadas o PDF. La relevancia de este port es que demuestra inferencia completa en la GPU de un telefono con precision fp16, sin cuantizacion, alcanzando 11,2 tokens/s en decodificacion y un pico de memoria de 613 MB.

La ficha se limita a los datos publicados en el repositorio y en la model card; los campos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador SigLIP de 27 capas + conector + modelo de lenguaje de 24 capas (transformer) |
| Parametros totales | ~2B (segun nombre del modelo y modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos y activaciones) con acumulacion fp32; sin cuantizacion en el port |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `build/weights/weights.bin` (4,40 GB, fp16) + `weights.idx` y `build/tokenizer.bin`; runtime binario Android preconstruido y codigo C++/OpenCL |

## Arquitectura y entrenamiento

El modelo base es un modelo de vision-lenguaje de tipo image-text-to-text: la imagen de una pagina se procesa con un codificador SigLIP de 27 capas, se remuestrea mediante un conector y se introduce en un modelo de lenguaje de 24 capas que emite texto en formato DocLang, el lenguaje de marcado de documentos de Docling con etiquetas de layout. El port de nnopt ejecuta todos los pasos numericos en la GPU Adreno 840: redimensionado y normalizacion de imagen, codificador visual, conector, modelo de lenguaje, `lm_head`, `argmax` y `top-k`; la CPU decodifica el JPEG, elige la rejilla de tiles, tokeniza y lanza los kernels.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni sobre innovaciones de decodificacion (el port indica explicitamente "one token per step, no speculative decoding"). La model card del port no documenta detalles del entrenamiento del modelo base de IBM.

## Capacidades

- Conversion de documentos: imagen de pagina a texto estructurado en DocLang, con etiquetas de layout (titulos, parrafos, tablas, formulas, listas).
- OCR y extraccion de texto de paginas escaneadas o renderizadas, incluido texto en columnas y encabezados bibliograficos (el ejemplo de la model card reproduce el encabezado de arXiv:2408.09869v5 y la cabecera de autores del informe tecnico de Docling).
- Procesamiento multimodal imagen-texto con prompt de tarea (por ejemplo, `<doclang>`).
- Ajuste de resolucion por tiles: el ejemplo de 640x480 usa 13 tiles.
- Ejecucion en dispositivo: inferencia completa en GPU movil (Adreno), sin dependencia de llama.cpp, LiteRT ni ONNX Runtime.
- Capacidades multi-turno, tool calling, agentes, audio, thinking mode y otras no estan documentadas en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en el telefono: el modelo convierte fotos o escaneos de paginas a DocLang directamente en la GPU del dispositivo, sin enviar el documento a un servidor, lo que resulta adecuado para documentos confidenciales.
- Extraccion estructurada de informes tecnicos y articulos: a partir de una imagen de pagina con el prompt `<doclang>` se obtiene texto con etiquetas de layout que puede parsearse aguas abajo; en el ejemplo publicado se generan 565 tokens con titulo, autores y abstract.
- Aplicaciones Android de lectura asistida: integracion del runtime y los pesos (4,40 GB) en una app o flujo adb para convertir paginas capturadas con la camara, con 2,98 s de carga de modelo y 613 MB de memoria pico.
- Archivado sin conexion: el port requiere unos 5 GB de memoria libre en un telefono Adreno, por lo que encaja en flujos de campo o entornos sin red donde se necesita OCR local.
- Procesamiento por lotes de paginas en movilidad: con 32,9 s hasta el primer token para una pagina de 640x480 (13 tiles) y 103 tokens/s de prefill, es viable para volcados nocturnos o procesos en segundo plano de pocas paginas.
- Pruebas de concepto de portabilidad: el repositorio sirve como referencia reproducible (`REPRO.md`, `report.html`) para portar y verificar modelos SigLIP+LLM en GPU movil con OpenCL.
- Evaluacion de precision sin cuantizacion: al usar fp16 con acumulacion fp32 y una tasa de acuerdo de next-token del 99,5% frente al codigo de referencia, sirve para validar que un port movil mantiene la salida del modelo original.

## Benchmarks y rendimiento

Datos de verificacion publicados por nnopt en el dispositivo (Samsung Galaxy S26+, Android 16, SM8850, Adreno 840, fp16):

| Metrica | Valor |
|---|---|
| Acuerdo de next-token vs. referencia | 99,5% (umbral minimo 98,0%), 16/16 casos |
| Overlap top-10 | 97,6% |
| Decodificacion | 11,2 tokens/s (un token por paso, sin decodificacion especulativa) |
| Prefill | 103 tokens/s (112 -> 94 tokens/s por calentamiento termico entre la primera y la ultima pasada) |
| Time to first token | 32,9 s (pagina 640x480, 13 tiles) |
| Tiempo de carga | 2,98 s |
| Memoria pico | 613 MB |
| Salida de ejemplo | 565 tokens DocLang con prompt `<doclang>` |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 613 MB de pico en ejecucion segun la medicion publicada; el repositorio ocupa 4,4 GB por los pesos fp16 (`weights.bin`) y requiere unos 5 GB de memoria libre en el dispositivo para el despliegue.
- GPU probada: Adreno 840 en Snapdragon 8 Elite Gen 5 (SM8850), Samsung Galaxy S26+ con Android 16.
- Compatibilidad: se requiere un telefono Adreno; no se documentan otras GPU moviles ni escritorio.
- Cabe en GPU de consumo: no se documenta; la ejecucion verificada es en GPU movil de gama alta. En una GPU de escritorio con 4,4 GB de pesos fp16 mas activaciones, un port equivalente requeriria al menos ~6 GB de VRAM, pero es una estimacion no verificada en la informacion disponible.
- Opciones de despliegue: runtime propio de nnopt (host C++ + kernels OpenCL C) mediante `fetch.sh` y `deploy.sh` por adb; no usa vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Reconstruccion desde el checkpoint original: Linux x86-64 o macOS arm64 con git, curl, python3 (venv) y compilador C.
- Latencia y throughput: TTFT 32,9 s, prefill 103 tokens/s, decode 11,2 tokens/s, carga 2,98 s; se observa degradacion termica de hasta un 16% en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnopt-dev/granite-docling-v2-2b-OpenCL (este) | ~2B | no disponible | Port OpenCL de granite-docling-v2-2b para Android/Adreno | Apache 2.0 | Repositorio HF con runtime y pesos fp16; 0 descargas, 0 likes |
| ibm-granite/granite-docling-v2-2b | ~2B | no disponible | Modelo base IBM de conversion de documentos a DocLang (SigLIP 27 capas + LLM 24 capas) | Apache 2.0 | Hugging Face; pesos originales |
| Docling (pipeline completo) | no disponible | no disponible | Paquete de conversion de PDF con DocLayNet y TableFormer | MIT | Open source (arxiv:2408.09869) |

El port mantiene la salida del modelo base con 99,5% de acuerdo de next-token en las pruebas de nnopt; no hay comparativas de calidad frente a otros modelos OCR (como Florence-2 o Donut) en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es un port de infraestructura, no un modelo nuevo; la calidad depende del modelo base de IBM.
- No se documentan sesgos del modelo base ni evaluaciones de wiki de sesgo en esta informacion.
- Riesgo de alucinacion en OCR no cuantificado: no hay metricas de exactitud de caracteres ni de palabras en la model card.
- La salida de ejemplo presenta errores de transcripcion en nombres ("maksym Lysak", "maksym" en minusculas), lo que sugiere fidelidad imperfecta en OCR de nombres propios.
- Rendimiento termico variable: el prefill cae de 112 a 94 tokens/s durante ejecuciones sostenidas por calentamiento del telefono.
- Requisitos especificos de hardware: solo probado en Samsung Galaxy S26+ con Adreno 840 y Android 16; requiere unos 5 GB de memoria libre y `adb` para el despliegue.
- No hay informacion sobre contexto maximo, idiomas soportados ni rendimiento fuera del caso 640x480 con 13 tiles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE`; los pesos son de IBM y el runtime del port es obra de nnopt.
- El proyecto tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente (creado el 2026-12-23) sin validacion externa independiente.
- No usar como unica fuente de verificacion en produccion sin reproducir `REPRO.md` en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/granite-docling-v2-2b-OpenCL
- Modelo base IBM: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Carpeta del port (pesos y runtime): https://huggingface.co/nnopt-dev/granite-docling-v2-2b-OpenCL/tree/main/sm8850-gpu-fp16
- Plataforma nnopt: https://nnopt.dev
- Paper de referencia Docling (arxiv:2408.09869): https://arxiv.org/abs/2408.09869
- Fichero `config.json` del repositorio: https://huggingface.co/nnopt-dev/granite-docling-v2-2b-OpenCL/resolve/main/config.json
