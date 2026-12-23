# veripazari/MoganOCR-TR-1.5

## Resumen

MoganOCR-TR-1.5 es un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros especializado en OCR y comprension de documentos en turco. Desarrollado originalmente por moganai y archivado en Hugging Face por VeriPazari, recibe como entrada la imagen de una pagina completa y produce como salida esa misma pagina en Markdown respetando el orden de lectura, con las tablas convertidas a HTML y las formulas a LaTeX.

Es la evolucion directa de MoganOCR-TR (mismo tamano, mismo prompt, mismo formato de salida), por lo que funciona como sustituto directo. La version 1.5 corrige tres problemas criticos de la anterior: la generacion de texto memorizado en paginas en blanco, los bucles de repeticion hasta agotar el limite de tokens y el deterioro en paginas escaneadas. En el benchmark propio TurkishOCR-Bench pasa de 89,9 a 91,9 puntos, con mejoras concretas en tablas (TEDS de 82,5 a 86,9) y en usabilidad de texto escaneado (de 71,0 a 78,4).

El modelo esta construido sobre la arquitectura `qwen3_5` (segun los tags del repositorio), con licencia Apache 2.0 y soporte para turco e ingles. Su relevancia actual radica en que cubre un nicho poco atendido: el OCR de alta fidelidad para documentos turcos con estructura compleja (tablas, formularios, formulas), donde los modelos genericos suelen degradar la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en `qwen3_5` (encoder de vision + LLM), segun los tags del repositorio |
| Parametros totales | 2B (indicado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (`--max-model-len 32768` en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bfloat16) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`; incluye `mtp.safetensors` para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo image-text-to-text que combina un codificador de vision con un modelo de lenguaje. La model card no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5`, pero si documenta el proceso de ajuste fino: se parte de MoganOCR-TR con el codificador de vision congelado y se aplican tres fases.

La primera fase es un entrenamiento con GRPO (refuerzo) usando la perdida DAPO sobre TRL y vLLM: 125 pasos, con 8 paginas y 8 muestras por paso, seleccionando paginas donde las muestras del propio modelo discrepaban. La recompensa combina similitud de texto, F1 de filas y numeros de tabla, salida vacia en paginas en blanco, y penalizacion cero para bucles y salidas truncadas. La segunda fase es un SFT corto (1 epoca, 1.086 paginas) con paginas en blanco que el refuerzo no pudo corregir y con salidas de alta puntuacion del propio modelo para evitar olvido. La tercera fase es un promedio de pesos (50% modelo RL + 50% modelo SFT), ya que el modelo SFT por si solo corregia las paginas en blanco pero omitia cerca del 5% de las paginas de texto.

Como innovacion tecnica, el repositorio incluye una cabeza MTP (multi-token prediction) heredada de MoganOCR-TR, activable con decodificacion especulativa (`num_speculative_tokens: 3`), aunque la aceleracion no se ha vuelto a medir para la version 1.5.

## Capacidades

- OCR de pagina completa: convierte una imagen de pagina en Markdown respetando el orden de lectura.
- Extraccion de tablas: las representa como HTML, con un TEDS de 86,9 en el benchmark propio.
- Reconocimiento de formulas: las convierte a LaTeX, con un CDM de 97,8.
- Manejo de paginas escaneadas y de baja calidad: usabilidad de texto de 78,4 en paginas escaneadas.
- Gestion de paginas en blanco: devuelve salida vacia o solo los elementos realmente presentes (numero de pagina, `<figure/>`, casillas de formulario), sin texto memorizado.
- Soporte multilingue limitado a turco e ingles, con pruebas especificas de caracteres turcos (99,2 en el benchmark).
- Modo de razonamiento desactivable: la plantilla de chat permite `enable_thinking: False`; las etiquetas think estan presentes en la plantilla pero el uso recomendado es con el razonamiento desactivado.
- Compatible con endpoints de tipo OpenAI a traves de vLLM.
- No se documentan capacidades de tool calling, function calling ni uso como agente.

## Casos de uso

- Digitalizacion de archivos historicos turcos: el modelo convierte paginas escaneadas de libros y publicaciones en Markdown estructurado, con capacidad demostrada en paginas de dominio publico y articulos academicos, gracias a su robustez en escaneos (78,4 de usabilidad de texto).
- Extraccion de tablas de informes financieros o tecnicos: la salida HTML con TEDS de 86,9 permite alimentar pipelines de datos que necesitan reconstruir la estructura de la tabla, no solo el texto.
- Procesamiento de formularios y documentos administrativos: al devolver en paginas en blanco solo los elementos realmente presentes (casillas, numeros de pagina), es adecuado para lotes mixtos donde algunas paginas estan vacias.
- Conversion de articulos cientificos con formulas: el CDM de 97,8 en formulas LaTeX lo hace util para repositorios academicos que necesitan recompilar contenido matematico.
- Integracion en pipelines de ingestia documental via vLLM: el ejemplo oficial con la API compatible de OpenAI permite desplegarlo como servicio centralizado con `temperature: 0` y hasta 8.000 tokens nuevos por pagina.
- Reemplazo directo en despliegues existentes de MoganOCR-TR: al mantener tamano, prompt (`Sayfayı markdown olarak yaz.`) y formato de salida, se puede sustituir sin cambiar el codigo de integracion y se eliminan los bucles de repeticion (de 2 a 0 paginas en el benchmark).
- Benchmarking y evaluacion de OCR turco: el modelo y su pipeline publicado (`oku_puanla.py` + `tob_v3.py`) sirven como referencia para comparar otros sistemas de OCR en turco.

## Benchmarks y rendimiento

Resultados en TurkishOCR-Bench (488 paginas dificiles, 10 categorias, imagenes de hasta 4.194.304 pixeles, hasta 8.000 tokens nuevos):

| Metrica | MoganOCR-TR | MoganOCR-TR-1.5 |
|---|---|---|
| Puntuacion TOB | 89,9 | 91,9 |
| Text_TR | 89,4 | 91,0 |
| Tabla (TEDS) | 82,5 | 86,9 |
| Formula (CDM) | 97,8 | 97,8 |
| Paginas limpias | 65,8% | 68,3% |
| Paginas no fiables | 26,8% | 24,7% |
| Pruebas de caracteres turcos | 97,6 | 99,2 |
| Paginas con bucle hasta el limite de tokens | 2 | 0 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2B parametros en bfloat16 el peso ronda los 4 GB, y el tamano del repositorio es de 4,6 GB. La VRAM real dependera de la longitud de contexto (hasta 32.768 tokens) y de la resolucion de imagen (hasta 4.194.304 pixeles).
- GPU recomendadas: no se especifican en la model card. Por tamano, una GPU consumer de 8-12 GB deberia ser suficiente para inferencia en bfloat16; no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente si, pero no hay confirmacion del autor.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 32768 --limit-mm-per-prompt '{"image": 1, "video": 0}'` y decodificacion especulativa MTP opcional) y Transformers (`AutoModelForImageTextToText` con `dtype="bfloat16"` y `device_map="auto"`).
- Latencia y throughput: no disponibles. La model card indica que la aceleracion por MTP no se ha vuelto a medir para la version 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoganOCR-TR-1.5 | 2B | 32.768 | TOB 91,9 | Apache 2.0 | Hugging Face (veripazari y moganai) |
| MoganOCR-TR | 2B | 32.768 | TOB 89,9 | Apache 2.0 | Hugging Face (moganai) |
| Otros modelos de OCR turco | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con su predecesor MoganOCR-TR, del que mejora todas las metricas salvo las formulas (CDM identico en 97,8). No se dispone de datos sobre alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El prompt esta fijado a `Sayfayı markdown olarak yaz.`; desviarse de el puede degradar la salida.
- Se recomienda decodificacion greedy (`temperature: 0`), razonamiento desactivado y un maximo de 8.000 tokens nuevos; otros ajustes no estan validados.
- El limite de imagen del procesador (4.194.304 pixeles) es el que produjo los mejores resultados; reducirlo o aumentarlo puede afectar la calidad.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: la version 1.5 reduce el texto memorizado en paginas en blanco, pero el 24,7% de paginas del benchmark sigue clasificado como "no fiable".
- Cobertura linguistica limitada a turco e ingles; no hay datos para otros idiomas.
- La cabeza MTP incluida es la de MoganOCR-TR, no reentrenada para 1.5; su aceleracion no esta medida en esta version.
- La model card no especifica restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El repositorio de veripazari es un archivo del modelo original de moganai; conviene verificar cual es la fuente canonica para actualizaciones.

## Enlaces

- Modelo en Hugging Face (archivo de VeriPazari): https://huggingface.co/veripazari/MoganOCR-TR-1.5
- Modelo original (moganai): https://huggingface.co/moganai/MoganOCR-TR-1.5
- Version anterior: https://huggingface.co/moganai/MoganOCR-TR
- Benchmark TurkishOCR-Bench: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Plataforma VeriPazari: https://veripazari.com.tr
