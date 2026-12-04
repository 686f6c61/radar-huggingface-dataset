# Serkan007/PaddleOCR_v5_mobile_det

## Resumen

PP-OCRv5_mobile_det es el modelo de deteccion de lineas de texto de la familia PP-OCRv5, desarrollada por el equipo de PaddleOCR (Baidu). No es un modelo generativo ni un LLM: es un detector de cajas de texto (text detection) que localiza regiones de texto en imagenes y devuelve poligonos con puntuaciones de confianza. Su proposito es alimentar la etapa de reconocimiento de un pipeline OCR completo, y su variante "mobile" esta optimizada para inferencia en CPU y dispositivos con recursos limitados.

El modelo esta pensado para escenarios dificiles: texto manuscrito, vertical, rotado, curvo, chino simplificado y tradicional, ingles y japones, con manejo robusto de layouts complejos y fondos variados. La model card reporta una precision media de 0,770 sobre un conjunto de doce categorias de evaluacion, con maximos de 0,910 en ingles impreso y minimos de 0,525 en texto artistico.

Este repositorio concreto es un espejo subido por el usuario Serkan007 con licencia Apache 2.0 y apenas 3 descargas; el modelo original y su documentacion viven en el proyecto PaddleOCR de Baidu. Es relevante para quien necesite una etapa de deteccion ligera y multilingue dentro de un pipeline OCR desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de texto de PaddleOCR (familia PP-OCRv5, variante mobile); topologia interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (la model card menciona ademas japones, chino tradicional y texto manuscrito) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; se carga via libreria PaddleOCR/PaddlePaddle) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (backbone, cabeza de deteccion ni funcion de perdida). Se sabe que pertenece a la serie PP-OCRv5_det y que la variante "mobile" prioriza eficiencia frente a la variante de mayor capacidad. El modelo opera como etapa de deteccion dentro del pipeline PP-OCRv5, que encadena modulos opcionales de clasificacion de orientacion de documento, correccion de curvatura (unwarping), clasificacion de orientacion de linea, deteccion y reconocimiento.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias. La model card unicamente aporta metricas de precision por categoria, lo que sugiere un entrenamiento orientado a cobertura multilingue y a robustez ante distorsiones geometricas.

## Capacidades

- Deteccion de lineas de texto en imagenes con salida de poligonos (`dt_polys`) y puntuaciones de confianza (`dt_scores`).
- Manejo de texto manuscrito, vertical, rotado, curvo y con distorsion geometrica.
- Soporte de chino simplificado, chino tradicional, ingles y japones, ademas de texto antiguo y pinyin.
- Procesamiento por lotes (`batch_size`) mediante la API `TextDetection` de PaddleOCR.
- Exportacion de resultados a imagen visualizada y a JSON (`save_to_img`, `save_to_json`).
- Integracion como modulo de deteccion dentro del pipeline OCR completo de PaddleOCR.
- Ejecucion en CPU y GPU (`--device gpu:0`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un detector.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo localiza las lineas de texto de cada pagina y las entrega al modulo de reconocimiento, lo que permite construir pipelines de extraccion de texto para archivos PDF o imagenes de archivo con layouts heterogeneos.
- Analisis de documentos cientificos y preprints: la model card demuestra su uso sobre un articulo de arXiv con formulas, afiliaciones y texto en varios idiomas, un escenario donde la deteccion robusta de lineas es critica antes del reconocimiento.
- Lectura de matriculas y senalizacion en escena: su tolerancia a rotacion y distorsion lo hace adecuado para detectar texto en fotografias de calle, vehiculos o carteles con perspectiva.
- Procesamiento de formularios y facturas: la deteccion de regiones de texto permite segmentar campos antes de aplicar reglas de extraccion o modelos de reconocimiento especializados.
- OCR multilingue en entornos con chino e ingles mezclados: util en comercio internacional, documentacion aduanera o catalogos bilingues.
- Preprocesado para pipelines de vision documental: al ser una variante mobile, puede ejecutarse en CPU o en GPUs de gama baja, lo que facilita su despliegue en servidores sin aceleradores dedicados.
- Indexacion y busqueda de archivos historicos: la cobertura de texto antiguo (0,581 de precision) y chino tradicional permite abordar fondos documentales digitalizados.

## Benchmarks y rendimiento

La model card reporta precision por categoria de evaluacion (no se especifica la metrica exacta, presumiblemente F1 o precision de deteccion):

| Categoria | Precision |
|---|---|
| Chino manuscrito | 0,744 |
| Ingles manuscrito | 0,777 |
| Chino impreso | 0,905 |
| Ingles impreso | 0,910 |
| Chino tradicional | 0,823 |
| Texto antiguo | 0,581 |
| Japones | 0,727 |
| Escena general | 0,721 |
| Pinyin | 0,575 |
| Rotacion | 0,647 |
| Distorsion | 0,827 |
| Texto artistico | 0,525 |
| Media | 0,770 |

No se han publicado en la informacion disponible comparaciones directas con otros detectores ni resultados de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de una variante mobile, la huella es reducida y cabe con holgura en GPUs de consumo, aunque no se aportan cifras.
- GPU recomendadas: cualquier GPU compatible con PaddlePaddle 3.0.0 (CUDA 11.8 o 12.6); la model card usa `--device gpu:0` sin especificar modelo.
- CPU: soportada explicitamente mediante la instalacion de PaddlePaddle para CPU.
- Cabe en GPU de consumo: previsiblemente si, dada la orientacion mobile, aunque no se confirma con datos de memoria.
- Opciones de despliegue: PaddleOCR (CLI `paddleocr text_detection` y API Python `TextDetection`), PaddlePaddle 3.0.0 como runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros detectores de texto (por ejemplo, variantes server de PP-OCRv5, EAST, DBNet o CRAFT) que permitan una comparacion rigurosa de parametros, contexto o rendimiento. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Es un detector, no un reconocedor: no devuelve el texto transcrito, solo las cajas y sus puntuaciones; requiere un modulo de reconocimiento para obtener cadenas.
- Precision baja en texto artistico (0,525) y pinyin (0,575), y moderada en rotacion (0,647) y texto antiguo (0,581).
- Los idiomas declarados oficialmente en el repo son en y zh; el soporte de japones y chino tradicional aparece en la model card pero no en el campo `language` del repositorio.
- El repositorio es un espejo de terceros (Serkan007) con 3 descargas y sin likes; conviene verificar la procedencia y preferir la distribucion oficial de PaddleOCR para produccion.
- El tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar alojados directamente o que el conteo es impreciso; verificar antes de depender de la descarga.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica al no ser generativo), pero la deteccion puede fallar en fondos de bajo contraste o tipografias muy decorativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v5_mobile_det
- Documentacion de deteccion de texto de PaddleOCR: https://paddlepaddle.github.io/PaddleOCR/latest/en/version3.x/module_usage/text_detection.html#iii-quick-start
- Instalacion de PaddlePaddle: https://www.paddlepaddle.org.cn/en/install/quick
- Paper de referencia citado en los tags (arXiv:1212.1442): https://arxiv.org/abs/1212.1442
