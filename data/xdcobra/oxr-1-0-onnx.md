# XDcobra/OXR-1.0-ONNX

## Resumen

OXR-1.0-ONNX es una exportacion cuantizada a ONNX Runtime del modelo de documentos SoMarkAI/OXR-1.0, publicada por el usuario XDcobra el 25 de diciembre de 2026. El modelo base es un sistema de parsing de documentos de tipo image-text-to-text que localiza los bloques de una pagina (titulos, texto, tablas, formulas, codigo, figuras, sellos o estructuras quimicas) y transcribe su contenido: texto plano, tablas en HTML, formulas en LaTeX, codigo y estructuras quimicas en SMILES.

La relevancia de esta exportacion reside en el objetivo declarado: ejecutar el modelo en la CPU de telefonos y ordenadores, sin GPU, algo poco habitual en un modelo de documentos de este tamano. El pack pesa 1,52 GB frente a los 3,15 GB del original en PyTorch, gracias a un decodificador Qwen3-0.6B cuantizado a 8 bits (operadores `MatMulNBits`, bloques de 32, simetricos) y a un encoder visual SigLIP2 tambien en 8 bits. La salida esta orientada a la familia `oxr` de la libreria react-native-sherpa-onnx.

Es una modificacion no oficial de SoMarkAI, distribuida bajo la OXR Open Source License, que anade condiciones comerciales sobre Apache 2.0. El modelo base no especifica numero de parametros totales ni longitud de contexto en la informacion disponible; el decodificador es Qwen3-0.6B y el encoder visual SigLIP2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: detector de layout D-FINE + encoder visual SigLIP2 + head visual a tokens + decodificador Qwen3-0.6B |
| Parametros totales | No disponible (decodificador Qwen3-0.6B incluido) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el manifest define la forma de la cache por capa) |
| Tipos de cuantizacion | Int8 en vision encoder y decoder; 4 bits en visual_head con embeddings de palabras en 8 bits; layout en float |
| Idiomas soportados | Principalmente chino e ingles; otras escrituras latinas se leen bien en muestras pequenas; arabe, hebreo y tailandes fallan |
| Licencia | OXR Open Source License (Apache 2.0 con terminos adicionales) |
| Formato de pesos | ONNX (`MatMulNBits`, contrib ops) con ficheros `.onnx_data` externos; libreria onnxruntime |

Tamano del repo: 1,5 GB. Contenido de `onnx/int8`: `layout.onnx` (79 MB), `vision_encoder.onnx` (474 MB), `visual_head.onnx` (265 MB), `embedding.onnx` (9 kB), `decoder.onnx` (688 MB), `tokenizer.json` (11 MB) y `ocr_manifest.json` (1 kB).

## Arquitectura y entrenamiento

El pack es un pipeline de cuatro etapas. `layout.onnx` (D-FINE, 79 MB en float) detecta los bloques de la pagina y los clasifica en 12 categorias: `title`, `text`, `table`, `formula`, `picture`, `caption`, `code`, `footnote`, `pageHeader`, `pageFooter`, `stamp` y `chemicalStructure`. A continuacion, `vision_encoder.onnx` (SigLIP2 en 8 bits) convierte los parches de imagen en caracteristicas y `visual_head.onnx` (4 bits, con embeddings de palabras en 8 bits) las proyecta a tokens de imagen. El decodificador es Qwen3-0.6B en 8 bits, con la cache en un unico buffer por capa, y genera el texto de cada bloque. `embedding.onnx` comparte la matriz de salida almacenada en `decoder.onnx_data` e inserta los dos marcadores que envuelven una imagen.

Los pesos usan el operador `MatMulNBits` con bloques de 32 y cuantizacion simetrica, por lo que se necesita ONNX Runtime con operadores contrib. El author no detalla datos de entrenamiento, numero de tokens ni procesos de alineacion (RLHF o DPO) del modelo base; esa informacion no esta disponible en la ficha. La eleccion de 8 bits en el decodificador esta justificada con mediciones: frente a un decodificador de 4 bits (220 MB menos), el pack de 8 bits obtiene un 93,8 % de texto identico, un 99,9 % de celdas de tabla identicas y un 97,6 % de formulas identicas, frente a 79,8 %, 91,7 % y 90,5 % respectivamente con 4 bits.

## Capacidades

- Deteccion de layout: localiza y clasifica bloques en 12 categorias, incluidos sellos y estructuras quimicas.
- Extraccion de texto impreso y manuscrito de documentos, fotos de documentos y capturas.
- Reconocimiento de tablas con salida en HTML, preservando celdas y su posicion.
- Reconocimiento de formulas matematicas con salida en LaTeX.
- Reconocimiento de codigo y de estructuras quimicas en SMILES.
- Ejecucion en CPU de telefono y ordenador mediante ONNX Runtime, sin GPU.
- Modo solo layout: `readKinds: []` devuelve unicamente los bloques, sin transcribir texto.
- Integracion con la familia `oxr` de react-native-sherpa-onnx (modelos `ocr` y `layout`).
- Orden de lectura de los bloques devuelto por la libreria.

No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento; es un modelo de vision-a-texto orientado al parsing de documentos.

## Casos de uso

- Digitalizacion de facturas y albaranes en movil: el pack corre en CPU y devuelve tablas en HTML y texto, por lo que una app React Native puede extraer lineas, importes y fechas de fotografias sin servidor.
- Extraccion de tablas de informes financieros y tecnicos: la salida HTML permite reconstruir la estructura de la tabla; en el conjunto de prueba, 68 de 72 tablas resultaron identicas celda a celda y un 98,8 % de celdas coincidieron en posicion.
- Conversion de articulos cientificos a Markdown o LaTeX: el modelo identifica formulas (99 % identicas al original en 94 regiones) y bloques de codigo, lo que facilita alimentar un pipeline de indexacion o de reproduccion de articulos.
- Reconocimiento de estructuras quimicas en manuscritos y patentes: la clase `chemicalStructure` y la salida SMILES permiten pasar dibujos de moleculas a un formato procesable por quimioinformatica.
- Segmentacion de paginas para otro modelo: usando solo `onnx/layout` (79 MB), se recortan titulos, tablas, figuras o regiones pulsadas por el usuario y se envian a un modelo distinto, con un coste de memoria muy inferior al pack completo.
- Aplicaciones de accesibilidad: en un telefono, el modo layout devuelve las cajas y el tipo de cada bloque en orden de lectura, lo que sirve para guiar la lectura por voz de una pagina compleja.
- Archivado de documentos historicos o manuscritos: el modelo reconoce escritura a mano con un 7,0 % de error de caracteres frente a la transcripcion de referencia (el original obtiene 6,9 %), lo que es util para preprocesado masivo con revision posterior.
- Parsing de documentacion tecnica multilingue: funciona bien con chino e ingles, los idiomas principales del modelo, y con otras escrituras latinas impresas en muestras pequenas.

## Benchmarks y rendimiento

El author publica una comparacion entre este pack (ejecutado por la libreria sobre un procesador ARM) y el modelo original en PyTorch float32 con decodificacion voraz, sobre 490 regiones y 30 paginas de documentos, fotos, manuscritos y paginas en 24 idiomas.

| Metrica | Resultado |
|---|---|
| Regiones con texto identico | 95 % (460 de 484) |
| Error de caracteres, media y mediana | 0,4 % y 0 % |
| Tablas con todas las celdas iguales | 68 de 72 |
| Celdas en la misma posicion (media de 72 tablas) | 98,8 % |
| Formulas iguales | 99 % (93 de 94) |
| Repeticiones sin fin o texto perdido nuevos | 0 y 0 |
| Manuscritos, error de caracteres frente a la verdad escrita | 7,0 % (original: 6,9 %) |
| Bloques encontrados igual que el pipeline oficial | 453 de 453 paginas |
| Paginas con bloques con el mismo texto | 97 % |

Comparacion de precision segun la profundidad del decodificador (257 regiones):

| Decodificador | Pack | Texto identico | Celdas identicas | Formulas identicas |
|---|---:|---:|---:|---:|
| 8 bits, este pack | 1,52 GB | 93,8 % | 99,9 % | 97,6 % |
| 4 bits, matriz de salida 8 bits (no publicado) | 1,30 GB | 79,8 % | 91,7 % | 90,5 % |

En dos escaneos densos de tablas numericas largas el pack pierde precision: en una tabla de 68 filas el original lee bien 41 de los 68 numeros de una columna y este pack 17; en otra, con dos tablas lado a lado, diez filas se desplazan una posicion (el original comete el mismo fallo en otras filas).

## Requisitos de hardware

- Disenado para CPU: el author indica explicitamente que el pack esta hecho para la CPU de telefonos y ordenadores, y las mediciones de la comparacion sociedades en un procesador ARM.
- Memoria: 1,52 GB de pesos; con las `MatMulNBits` en 8 bits la huella es inferior a la del original en float32 (3,15 GB de pesos). No se indica un minimo de RAM formal.
- GPU: no disponible; no se documenta aceleracion GPU ni requisitos de VRAM. El operador `MatMulNBits` requiere ONNX Runtime con contrib ops.
- Consumer GPU: no se reporta; el modelo esta pensado para CPUs, no se indican GPUs recomendadas.
- Despliegue: ONNX Runtime y react-native-sherpa-onnx (familia `oxr`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Modo ligero: `onnx/layout` (79 MB) permite reducir el consumo cuando solo se necesita la deteccion de bloques.

## Comparativa con modelos similares

| Modelo | Tramo | Formato | Int8/low-bit CPU | Licencia | Resultado frente al pack |
|---|---|---|---|---|---|
| SoMarkAI/OXR-1.0 (original) | PyTorch float32, 3,15 GB | Safetensors/PyTorch (no se especifica) | No | OXR Open Source License | Referencia; este pack coincide en 95 % de regiones y 99 % de formulas |
| Pack 4 bits del mismo exportador (no publicado) | 1,30 GB | ONNX | Si | OXR Open Source License | 79,8 % de texto identico frente a 93,8 % del de 8 bits |
| `onnx/layout` (solo layout) | 79 MB | ONNX | Si (float) | OXR Open Source License | Mismos 543 bloques en 30 paginas; no transcribe texto |

No se dispone de datos de otros modelos comparables de OCR o parsing de documentos en la informacion proporcionada.

## Limitaciones y advertencias

- Tablas largas y densas: el pack pierde numeros en escaneos densos (17 de 68 numeros correctos en un caso frente a 41 del original). Hay que revisar las cifras de tablas largas.
- Idiomas: chino e ingles son los principales; arabe, hebreo y thailandes fallan, igual que en el original.
- Manuscritos: error de caracteres del 7,0 %, ligeramente superior al 6,9 % del original; no sirve para transcripcion automatica sin revision.
- Repeticiones: el author senala que el modelo original repite texto sin emitir token de fin en 6 de 484 regiones; el pack no introduce repeticiones nuevas, pero el comportamiento del decodificador puede perseguirse.
- Alucinaciones: al ser un modelo generativo de vision-a-texto, no hay control formal de alucinacion en bloques ambiguos; la comparacion con el original mide fidelidad, no verificacion contra la verdad.
- Licencia: la OXR Open Source License exige licencia comercial a SoMark cuando la empresa y sus afiliados superan los 2.000.000 USD en financiacion total o ingresos anuales; los productos que usan el modelo para terceros deben mostrar "Powered by SoMark OXR" con enlace a https://github.com/SoMarkAI/OXR; hay que redistribuir `LICENSE`, `LICENSE-APACHE` y `NOTICE`.
- No es una release oficial: es una modificacion de XDcobra, no soportada por SoMark; las correcciones deben dirigirse al autor del export.
- Requiere ONNX Runtime con operadores contrib; los ficheros `.onnx` deben mantenerse junto a sus `.onnx_data`.
- El modelo no documenta contexto, tool calling ni capacidades de agente; no es adecuado para tareas conversacionales generales.

## Enlaces

- Hugging Face: https://huggingface.co/XDcobra/OXR-1.0-ONNX
- Modelo base: https://huggingface.co/SoMarkAI/OXR-1.0
- Repositorio SoMark OXR: https://github.com/SoMarkAI/OXR
- React Native Sherpa ONNX: https://github.com/XDcobra/react-native-sherpa-onnx
