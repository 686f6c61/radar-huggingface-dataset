# WadePTCZ/AxiomOCR-E6-dual-reader-ocria1

## Resumen

AxiomOCR-E6-dual-reader-ocria1 es el componente E6 de la familia AxiomOCR, un pipeline de OCR y extraccion de campos clave para documentos taiwane historicosis (facturas, recibos y comprobantes de gasto), desarrollado por WadePTCZ. El modelo implementa una estrategia de "doble lector": combina el pipeline OCR clasico de PaddleOCR (etapas E4/E5, con deteccion de texto PP-OCRv6_medium_det y los reconocedores PP-OCRv6_medium_rec y ch_RepSVTR_rec) con OCRia-1, un VLM de documentos de 4B parametros, como segundo lector y juez por campo.

Su relevancia practica reside en que el segundo lector solo se invoca para fusionar y desambiguar resultados campo a campo segun reglas declaradas en `fusion_params.json`; el autor documenta que en el conjunto de desarrollo de 10 documentos taiwaneses (182 campos) la fusion E6 alcanza el 96,7 % de acierto y el 98,4 % con la capa de conocimiento, frente al 82,4 % de OCRia-1 en solitario. No obstante, en un segundo lote de 37 documentos no vistos el rendimiento de los campos de reembolso baja al 56,8 %, muy cerca del 57,1 % de E4 sin VLM.

Se distribuye como un repositorio de 10,5 GB con 36 archivos, requiere GPU NVIDIA (unos 10,5 GB de memoria) y depende obligatoriamente de los repositorios E4 y E5 del mismo autor. La licencia es `ocria-1-license`, una version modificada de OpenRAIL-M que restringe el uso comercial a organizaciones con ingresos anuales superiores a 2 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: detector y reconocedores PaddleOCR (LCNet y CTC) mas VLM de documentos OCRia-1 (base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible para el pipeline completo; OCRia-1 declara 4B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona decodificacion sin compilar para Windows sin Triton, pero no lista cuantizaciones) |
| Idiomas soportados | zh, en |
| Licencia | ocria-1-license (modificada de OpenRAIL-M); otro en la model card |
| Formato de pesos | safetensors, compatible con PaddleOCR y el framework del repositorio |

## Arquitectura y entrenamiento

AxiomOCR-E6 no es un modelo unico entrenado de extremo a extremo, sino una combinacion de pesos preentrenados oficiales sin modificar. La rama A (E1 a E4) ejecuta PaddleOCR: PP-OCRv6_medium_det para deteccion de texto, PP-OCRv6_medium_rec como reconocedor CTC principal y ch_RepSVTR_rec como segundo reconocedor para campos de fecha. Sobre esa salida se aplican un analisis de layout, OCR multitrack, reconocimiento CTC con conjunto de caracteres restringido, un solucionador de restricciones de dominio y una capa de conocimiento (incluida una base de datos de registro fiscal taiwanes en SQLite). La rama B es OCRia-1 (llamaindex/OCRia-1, construitido sobre Qwen/Qwen3.5-4B), que relee la pagina completa en Markdown y actua como arbitro por campo; las reglas de fusion en `fusion_params.json` deciden que valor prevalece cuando ambos lectores discrepan, y la transcripcion de pagina completa se usa para recuperar campos sin caja detectada.

No se documenta un entrenamiento propio relevante en la informacion disponible. El autor indica que sus parametros propios (JSON de puerta, parametros del solucionador, ranker `.pkl` y un modelo LiLT de nombres de tienda) son de su propiedad y no tienen licencia elegida. Tampoco se especifican tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO. La innovacion principal es el enrutado selectivo: la puerta decide cuando invocar al VLM (un paso caro de unos 31 segundos por pagina en Windows sin Triton), y el postprocesado de `webapp/vlm_reader.py` trunca repeticiones degeneradas de la transcripcion (detiene tras 8 repeticiones y conserva un solo bloque a partir de 4).

## Capacidades

- Deteccion y reconocimiento OCR de texto en chino y ingles sobre imagenes y PDF.
- Extraccion de campos clave para facturas, recibos y comprobantes taiwaneses: fecha, total, vendedor,numero de identificacion fiscal, articulos y pares relacionados.
- Fusion por campo entre dos lectores (PaddleOCR y OCRia-1) con reglas y marcadores de confianza.
- Limpieza de campos mediante solucionador de restricciones y capa de conocimiento (registro de empresas taiwanes).
- Lectura de marcas de verificacion (checkboxes) y codigos QR de facturas electronicas (e-invoice QR) como salidas opcionales.
- Transcripcion de pagina completa en Markdown a traves de OCRia-1 para recuperar campos sin deteccion.
- Procesamiento por lotes de PDF multipagina (cada pagina se convierte en una imagen).
- Escalado automatico de paginas cuando el texto es demasiado pequeno, reutilizado tambien por la rama VLM.
- Salida JSON unificada con estructura comun para E1-E6.
- No se documenta soporte de tool calling, agentes, razonamiento de multiples pasos ni capacidad conversacional.

## Casos de uso

- Gestion de gastos corporativos en Taiwan: el pipeline extrae fecha, total, vendedor y numero de identificacion fiscal de recibos y facturas y produce JSON estructurado; la fusion E6 aporta arbitraje en campos dudosos y la recuperacion de campos sin caja.
- Digitalizacion de archivos PDF de reembolso: el pipeline acepta PDF multipagina, convierte cada pagina a imagen y ejecuta la deteccion, el OCR y la fusion de forma automatica.
- Preparacion de declaraciones fiscales: la capa de conocimiento de E4, usando el registro fiscal de Taiwan, valida nombres y numeros de identificacion de empresa; E6 refuerza la seleccion del valor correcto.
- Verificacion de facturas electronicas: la salida opcional `einvoice_qr` permite leer QR de facturas electrronicas y contrastar los datos leidos con el texto impreso.
- Auditoria interna de gastos: la estructura `flags`, `gate` y los valores por sistema (`E1` a `E6`) permiten a un auditor ver que lector produjo cada campo y que restricciones fallaron.
- Extraccion de nombres de comercios mediante el modelo LiLT del ecosistema AxiomOCR incluido en E4, util para normalizar el vendedor en libros de gastos.
- Integracion en backend Python o web: la API `Pipeline.process_page` y `fuse_page` permite exponer un servicio local con `webapp/app.py`, aunque el autor no documenta un endpoint de produccion de alta concurrencia.

## Benchmarks y rendimiento

| Conjunto | Metrica | AxiomOCR E6 | Referencia |
|---|---|---|---|
| Conjunto de desarrollo, 10 documentos taiwaneses (182 campos) | Acierto de campo | 96,7 % | OCRia-1 solo: 82,4 % |
| Conjunto de desarrollo, con capa de conocimiento | Acierto de campo | 98,4 % | No disponible |
| Lote de 37 documentos taiwaneses no vistos | Acierto en campos de reembolso | 56,8 % | E4: 57,1 % |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no aparecen en la model card). Los datos anteriores son evaluaciones propias del autor no estandarizadas; el proprio recuerda que en documentos desconocidos no se ha medido efecto real de E6 frente a E4, y el rendimiento cae a unos 31 segundos por pagina en Windows sin Triton.

## Requisitos de hardware

- VRAM estimada: el autor indica que E6 "necesita GPU NVIDIA (aproximadamente 10,5 GB)". No se dan cifras por cuantizacion porque no se listan cuantizaciones de OCRia-1 ni del resto de componentes.
- GPU recomendadas: no disponible de forma explicita; dado el requisito de memoria, encajan tarjetas con al menos 12 GB y soporte para PaddleOCR y el backend del VLM, como RTX 3080/3090/4090, RTX 4080, A100 o H100. No se especifica una lista oficial.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB), que superan ampliamente los 10,5 GB indicados; en tarjetas de 12 GB no se documenta margen suficiente.
- Despliegue: el repositorio oficial usa Python con PaddleOCR, FastAPI (`webapp/app.py`) y el script de descarga `hf download`; tambien se mencionan Triton para acelerar la decodificacion (en Windows sin Triton la decodificacion no se compila y cada pagina tarda unos 31 segundos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: aproximadamente 31 segundos por pagina en Windows sin Triton; no se publican throughput ni latencias por GPU concreta.
- Almacenamiento: 10,5 GB del repositorio E6 mas los repositorios E4 y E5 obligatorios.

## Comparativa con modelos similares

| Aspecto | AxiomOCR-E6-dual-reader-ocria1 | llamaindex/OCRia-1 | PaddleOCR (PP-OCRv6_medium) |
|---|---|---|---|
| Tipo | Pipeline OCR + VLM de documentos | VLM de documentos | OCR clasico |
| Parametros | 4B en el VLM mas modelos OCR | 4B | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Evaluacion documentada | 96,7 % en 182 campos de desarrollo; 56,8 % en 37 documentos no vistos | 82,4 % en el mismo conjunto de desarrollo | No disponible |
| Licencia | ocria-1-license (restricciones de uso) | OCRia-1 License | Apache-2.0 |
| Disponibilidad | Hugging Face, 36 archivos, depende de E4 y E5 | Hugging Face | Hugging Face |

La alternativa natural es ejecutar OCRia-1 directamente como VLM de documentos: es mas sencilla de instalar pero rinde menos en el conjunto de desarrollo del autor. PaddleOCR por si solo es Apache-2.0 y mas ligero, pero no ofrece extraccion de campos ni fusion. No se han aportado comparaciones con otros VLM de documentos (por ejemplo, modelos OCR de 2B-4B de otros laboratorios) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos y errores de alucinacion: al usar un VLM como segundo lector, OCRia-1 puede generar transcripciones repetitivas o campos falsos; el autor documento un caso en que los falsos campos pasaron de 357 a 9 tras corregir la degradacion de repeticiones.
- Rendimiento real limitado: en 37 documentos taiwaneses no vistos el acierto en campos de reembolso es del 56,8 %, casi identico al 57,1 % de E4 sin VLM; el propio autor reconoce que en documentos desconocidos no se ha medido efecto real de E6.
- Dependencias y despliegue: E6 requiere los repositorios E4 y E5; ademas, el rendimiento se degrada notablemente en Windows sin Triton (unos 31 segundos por pagina).
- Restricciones de licencia fuertes: la OCRia-1 License (modificada de OpenRAIL-M) impide el uso, salvo fines personales o de investigacion, a organizaciones con ingresos anuales superiores a 2 millones de dolares y prohibe servicios competidores; el repositorio incluye la licencia original y el descargador queda vinculado a ella.
- Parametros propios sin licencia definida: los JSON de puerta, parametros del solucionador, rankers `.pkl` y el modelo LiLT no tienen licencia elegida; ademas `.pkl` es un archivo de pickle de scikit-learn y solo debe cargarse si se confia en el origen.
- Cobertura linguistico y de dominio: solo chino e ingles, orientado a documentos taiwaneses; no hay evidencia de funcionamiento en otros formatos o paises.
- Metodologia de evaluacion limitada: los conjuntos son pequenos (10 y 37 documentos), no hay benchmarks publicados (MMLU, etc.) y las cifras son autorreportadas.
- No se documentan capacidades de cuantizacion, despliegue en vLLM o llama.cpp, ni latencias por GPU, lo que dificulta planificar capacidades de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Repositorio de codigo: https://github.com/wadePTCZ/AxiomOCR
- Licencia OCRia-1 incluida: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1/blob/main/OCRia-1/LICENSE
- Repositorio dependiente E4: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Repositorio dependiente E5: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Variantes E1 a E3: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr , https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once , https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote , https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- OCRia-1 original: https://huggingface.co/llamaindex/OCRia-1
- Modelos base PaddleOCR: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det , https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec , https://huggingface.co/PaddlePaddle/ch_RepSVTR_rec
- Familia PaddleOCR en Hugging Face: https://huggingface.co/PaddlePaddle
