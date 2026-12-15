# Reza2kn/Bina-0.4-Rizeh

## Resumen

Bina 0.4 Rizeh es un sistema de OCR para persa (farsi) desarrollado por Reza2kn, orientado a la lectura de paginas completas con texto impreso, manuscrito, formularios, capturas de pantalla, cartas, periodicos y matematicas sencillas. Forma parte de la familia Bina 0.4 y es el miembro pequeno y rapido de la misma: su nucleo suma unos 71,2 millones de parametros, repartidos entre un detector de lineas de 38,5 M (fine-tuning de la arquitectura Surya) y un reconocedor CTC de lineas de 32,8 M destilado de Bina 0.4 Koochik.

No es un modelo generativo de texto libre, sino un pipeline de vision para documentos: combina deteccion de layout con Surya, deteccion de lineas, reconocimiento CTC con lectores especializados (cuerpo de texto, etiquetas impresas y celdas de formulario, numerico y matematico, escaneos degradados) y una etapa de ensamblado que consolida filas, ordena columnas y tablas y aplica orden de lectura a nivel de pagina. El repositorio empaqueta pesos de produccion, pesos especialistas, datos de calibracion y codigo de ejecucion.

Su relevancia actual radica en que, segun el autor, los tres modelos de la familia Bina 0.4 superan en su benchmark de 193 recortes persas a los mejores modelos de Alibaba (Qwen 3.8 Flash, 22,53 de CER), Anthropic (Claude Opus 5 Fast, 22,62) y OpenAI (GPT-5.6 Sol, 31,75), quedando solo por detras de varios modelos de Google. Con 71 M de parametros y 1,4 GB de repositorio, es una alternativa ligera y desplegable en local para OCR persa de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision para OCR: detector de layout Surya + detectores de lineas (arquitectura Surya fine-tuneada) + reconocedor CTC de lineas con lectores especialistas + ensamblado de pagina |
| Parametros totales | 71.244.603 (38,5 M detector de lineas + 32,8 M reconocedor CTC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, ONNX y joblib) |
| Idiomas soportados | Persa (fa) |
| Licencia | bina-0.4-rizeh (licencia propia, etiquetada como "other") |
| Formato de pesos | safetensors, ONNX, joblib |
| Modelo base | Reza2kn/Bina-0.4-Koochik (fine-tune) |
| Tarea (pipeline) | image-to-text |
| Tamano del repositorio | 1,4 GB |
| Dependencia externa | datalab-to/surya_layout2 (revision fijada, descarga en la primera ejecucion) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas dentro de un pipeline de pagina. Primero, un modelo de layout de Surya (`datalab-to/surya_layout2`, revision fijada) segmenta la pagina. Segundo, detectores de lineas con arquitectura Surya fine-tuneada identifican lineas de cuerpo de texto, capa impresa y ruta de pagina manuscrita. Tercero, el reconocimiento lo realiza un estudiante CTC de Indra entrenado durante 95.000 pasos para cuerpo de texto, acompanado de lectores especialistas con la misma arquitectura para etiquetas impresas y de formulario, celdas cortas de formulario, contenido numerico y matematico, y escaneos degradados. Cuarto, una etapa de ensamblado aplica consolidacion de filas, ordenacion de columnas y tablas, admision de etiquetas impresas y ordenacion a nivel de pagina.

El reconocedor principal de 32,8 M de parametros es un destilado de Bina 0.4 Koochik, y el detector de lineas de 38,5 M deriva de un fine-tuning de la arquitectura de deteccion de texto de Surya. Los datos de entrenamiento provienen de dos conjuntos publicados por el autor: `Reza2kn/persian-handwriting-pages-3.69m` (3,69 millones de paginas manuscritas) y `Reza2kn/persian-printed-ocr-3.5m` (3,5 millones de ejemplos de OCR impreso). No se detalla en la informacion disponible si hubo fases de RLHF o DPO, ni la composicion exacta de los datasets mas alla de su nombre y tematica.

Una innovacion operativa destacable es la reparacion del runner publico del 24 de noviembre de 2026, que restaura helpers de recorte y tablas omitidos y expone los modos de entrada usados por el pipeline historico. El repositorio incluye codigo de ejecucion (`rizeh.py`), un script de benchmark (`benchmark_submitted10.py`) y datos de validacion.

## Capacidades

- OCR de texto impreso en persa sobre paginas completas, con salida en orden de lectura.
- Reconocimiento de escritura manuscrita persa mediante una ruta de pagina especifica.
- Deteccion y lectura de formularios, incluidas celdas cortas y etiquetas impresas.
- Lectura de capturas de pantalla, cartas y periodicos.
- Reconocimiento de contenido numerico y matematicas sencillas.
- Manejo de escaneos degradados mediante lectores especialistas.
- Ordenacion de columnas y tablas (modos `ltr`, `rtl` y `auto`), con consolidacion de filas.
- Procesamiento de PDF multipagina renderizado a 200 dpi.
- Salida estructurada por linea: texto, caja delimitadora, capa (`printed`, handwriting o body) y confianza, en JSON.
- Modos de entrada `auto`, `page` y `crop` para paginas completas o regiones recortadas.
- No dispone de generacion de texto libre, tool calling, soporte de agentes ni capacidades de audio; es un modelo especializado de imagen a texto.

## Casos de uso

- Digitalizacion de archivos manuscritos persas: el pipeline detecta lineas manuscritas y las reconoce con el lector CTC especializado, devolviendo texto en orden de lectura junto con cajas y confianza, lo que permite indexar colecciones historicas.
- Procesamiento de formularios administrativos: los lectores especialistas de etiquetas impresas y celdas cortas de formulario extraen pares campo-valor de documentos escaneados, con ordenacion de columnas configurable.
- Extraccion de tablas en documentos financieros o periodicos: la etapa de ensamblado consolida filas y ordena columnas (`ltr`/`rtl`/`auto`), generando JSON estructurado por linea util para posteriores pipelines de datos.
- Digitalizacion de prensa historica: el modo de contenido `newspaper` y la ordenacion de columnas permiten reconstruir el flujo de lectura de paginas de periodico escaneadas.
- Conversion de PDF a texto buscable: `rizeh.py` acepta PDFs, los renderiza a 200 dpi y genera un `.txt` por pagina en orden de lectura, adecuado para digitalizar expedientes.
- Lectura de capturas de pantalla y documentos degradados: los lectores especializados en escaneos degradados y el modo `crop` permiten extraer texto de imagenes de baja calidad o regiones concretas.
- Reconocimiento de expresiones numericas y matematicas sencillas en documentos: el lector especializado en contenido numerico y matematico cubre este caso dentro del pipeline.
- Integracion en sistemas de gestion documental: la salida JSON por linea con capa y confianza facilita el filtrado por umbral de confianza y la trazabilidad de cada linea reconocida.

## Benchmarks y rendimiento

El autor publica resultados sobre el benchmark de 193 recortes persas `Reza2kn/persian-ocr-bench-submitted10-bbox-crops` (revision `906b97fb1225d77003584e8f082da6f41d1a0618`), con CER sin espacios tras normalizacion `fair_text` de Bina. El pipeline publico reparado completo 193/193 entradas:

| Metrica | Pipeline publico reparado (2026-11-24) | Predicciones archivadas de desarrollo | Run publico sin reparar (solo pagina) |
|---|---|---|---|
| Similitud media normalizada | 87,55 % | 87,52 % | 80,04 % |
| CER de corpus | 21,27 % | 21,43 % | No disponible |
| WER de corpus | 36,83 % | 37,14 % | No disponible |

Comparativa por laboratorio en el mismo scorer (CER general; menor es mejor):

| Modelo | Laboratorio | CER |
|---|---|---|
| Gemini 4 Argon / Neon / Carbon / Hydrogen, Gemini 3.7 Flash, Gemma 4 31B | Google | Mejor que la familia Bina 0.4 (valores no detallados) |
| Bina 0.4 (Microscopy, Rizeh, Koochik) | Reza2kn | Mejor que 22,53 |
| Qwen 3.8 Flash | Alibaba | 22,53 |
| Claude Opus 5 Fast | Anthropic | 22,62 |
| GPT-5.6 Sol | OpenAI | 31,75 |

Rangos de precision por categoria de los tres modelos Bina 0.4 (ejes ampliados, no valores individuales de Rizeh): formularios 91-94 %, pantallas 92-97 %, prosa 62-69 %, matematicas 84-88 %, periodico 81-92 %, tablas 40-61 %. No se publican en la informacion disponible los valores desglosados por categoria exclusivos de Rizeh.

Advertencia del autor: este benchmark de desarrollo se ha reutilizado repetidamente y no es un conjunto de test held-out intacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 71,2 M de parametros en el nucleo (mas el modelo de layout Surya descargado aparte) el peso de los reconocedores es reducido, pero el consumo real depende del modelo de layout y del tamano de pagina.
- GPU recomendadas: el autor indica "NVIDIA GPU recommended"; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el requisito de GPU NVIDIA y el pipeline de layout sugieren que es viable en GPU de consumo, pero no hay dato explicito.
- Opciones de despliegue: ejecucion local mediante `rizeh.py` (Python 3.10, `pip install -r requirements.txt`), con soporte de dispositivo `cuda`; helper de tablas aislado en CPU (`setup_table_runtime.py`); pesos en safetensors, ONNX y joblib. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en benchmark 193 recortes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bina 0.4 Rizeh | 71,2 M (38,5 M detector + 32,8 M CTC) | No aplica (vision) | Mejor que 22,53 (valor individual no detallado) | bina-0.4-rizeh (other) | Hugging Face, repo de 1,4 GB |
| Bina 0.4 Koochik | No disponible | No aplica (vision) | Mejor que 22,53 (valor individual no detallado) | No disponible | Hugging Face (modelo base) |
| Bina 0.4 Microscopy | No disponible | No aplica (vision) | Mejor que 22,53 (valor individual no detallado) | No disponible | Hugging Face |
| Qwen 3.8 Flash | No disponible | No disponible | 22,53 | No disponible | No disponible |
| Claude Opus 5 Fast | No disponible | No disponible | 22,62 | No disponible | No disponible |
| GPT-5.6 Sol | No disponible | No disponible | 31,75 | No disponible | No disponible |

Los tres modelos de la familia Bina 0.4 comparten el benchmark y se comparan entre si en el radar del autor, pero los valores individuales de Rizeh no se detallan en la informacion proporcionada. Los modelos de Google (Gemini 4 Argon, Neon, Carbon, Hydrogen, Gemini 3.7 Flash, Gemma 4 31B) superan a la familia Bina 0.4 en el scorer, sin valores concretos disponibles.

## Limitaciones y advertencias

- El benchmark de 193 recortes es un conjunto de desarrollo reutilizado repetidamente; el propio autor advierte que no es un test held-out intacto y que los numeros pueden estar optimistas.
- La precision en prosa (62-69 % en el rango de la familia) y especialmente en tablas (40-61 %) es notablemente inferior a la de formularios y pantallas, por lo que el uso en documentos con mucho texto corrido o tablas complejas requiere revision humana.
- El modelo solo soporta persa (fa); no hay capacidades multilingues declaradas.
- La licencia es propia (`bina-0.4-rizeh`, etiquetada como "other"): no se detallan en la informacion disponible los terminos exactos ni si permite uso comercial, por lo que debe revisarse el texto de la licencia antes de desplegar en produccion.
- El pipeline descarga en la primera ejecucion el modelo de layout `datalab-to/surya_layout2` desde un repositorio externo con revision fijada; esto introduce una dependencia de red y de un tercero.
- La primera ejecucion edita en sitio archivos de texto incluidos para enlazar rutas al checkout, y se vuelve a ejecutar automaticamente si se mueve la carpeta: comportamiento a tener en cuenta en entornos contenedorizados o de solo lectura.
- El modelo es un OCR especializado: no genera texto libre, no soporta tool calling ni razonamiento multi-paso, y no debe usarse para tareas fuera de imagen a texto.
- Riesgo de alucinacion en OCR: como cualquier reconocedor, puede producir caracteres o palabras incorrectas en lineas de baja calidad; la salida incluye confianza por linea para filtrar.
- Los datos de entrenamiento (3,69 M de paginas manuscritas y 3,5 M de ejemplos impresos) no detallan su composicion ni posibles sesgos de dominio, por lo que el rendimiento fuera de documentos persas tipicos no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Bina-0.4-Rizeh
- Modelo base: https://huggingface.co/Reza2kn/Bina-0.4-Koochik
- Dataset de manuscritos persas: https://huggingface.co/datasets/Reza2kn/persian-handwriting-pages-3.69m
- Dataset de OCR impreso persa: https://huggingface.co/datasets/Reza2kn/persian-printed-ocr-3.5m
- Benchmark de 193 recortes: https://huggingface.co/datasets/Reza2kn/persian-ocr-bench-submitted10-bbox-crops
- Modelo de layout Surya: https://huggingface.co/datalab-to/surya_layout2
- Radar comparativo: https://huggingface.co/Reza2kn/Bina-0.4-Rizeh/resolve/main/assets/bina04-radar.png
- Grafico de CER y anillos de precision: https://huggingface.co/Reza2kn/Bina-0.4-Rizeh/resolve/main/assets/bina04-bars-rings.png
- Radar solo familia Bina 0.4: https://huggingface.co/Reza2kn/Bina-0.4-Rizeh/resolve/main/assets/bina04-radar-bina-only.png
