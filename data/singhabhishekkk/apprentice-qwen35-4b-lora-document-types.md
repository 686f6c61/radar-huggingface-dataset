# singhabhishekkk/apprentice-qwen35-4b-lora-document-types

## Resumen

Apprentice Qwen3.5-4B LoRA (document type classification) es un adaptador LoRA publicado por el usuario singhabhishekkk sobre el modelo base Qwen/Qwen3.5-4B. Su unica funcion es clasificar un documento en una de diez categorias predefinidas (ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume y Scientific) a partir del texto OCR del documento. El adaptador se ha entrenado con 140 ejemplos anotados extraidos del dataset anirudh1112/corrected-tobacco-dataset-with-ocr y sigue el formato exacto del prompt de clasificacion de icereed/paperless-gpt.

El interes practico es que reproduce el rendimiento de un prompt optimizado con GEPA sobre claude-haiku-5-5 (80,00 frente a 80,56 de exact match en 60 filas reservadas) con un adaptador de 0,2 GB que se sirve sobre un modelo abierto de 4.000 millones de parametros y licencia Apache 2.0, lo que permite ejecutar la clasificacion en local sin depender de una API de terceros.

El alcance es deliberadamente reducido: un unico campo, un unico idioma de entrada (ingles) y una evaluacion de 60 filas. Es un adaptador experimental para integrar en pipelines de gestion documental como paperless-ngx, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only Qwen3.5-4B; rango r=16, alpha 16 |
| Parametros totales | No disponible el desglose del adaptador; el modelo base Qwen/Qwen3.5-4B tiene 4.000 millones de parametros (dato de la denominacion del modelo base, no publicado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el OCR de entrada se recorta a unos 4.000 caracteres |
| Tipos de cuantizacion | Entrenado con Unsloth en 4 bits; el adaptador se distribuye en safetensors y puede aplicarse sobre el base en cuantizaciones habituales (no detalladas) |
| Idiomas soportados | No disponibles de forma explicita; la model card indica que el prompt se rellena en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador LoRA); el base es Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango aplicado sobre el modelo base Qwen/Qwen3.5-4B. La model card especifica r=16 y alpha=16, con 3 epocas, tasa de aprendizaje 2e-4, batch de 2 con acumulacion de gradiente de 4 y cuantizacion de 4 bits de Unsloth sobre GPU de Colab. El adaptador ocupa 0,2 GB en el repositorio.

Los datos de entrenamiento son 140 ejemplos ("golden examples") derivados del dataset anirudh1112/corrected-tobacco-dataset-with-ocr, con una particion fija de semilla 42 sobre 200 filas muestreadas (140 de entrenamiento y 60 de evaluacion), identica para todos los modelos comparados en la tarea. La entrada es el prompt literal de clasificacion de tipos documentales de icereed/paperless-gpt, rellenado con el idioma "English", la lista de tipos permitidos, un titulo vacio y el texto OCR truncado a unos 4.000 caracteres. No se menciona RLHF, DPO ni otras fases de alineamiento adicionales; la tarea es de ajuste supervisado puro. El adaptador corresponde a un unico entrenamiento con una unica semilla, fechado el 2026-07-10.

## Capacidades

- Clasificacion de un documento en una de diez categorias: ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume y Scientific.
- Consumo de texto OCR en ingles con una ventana de entrada de aproximadamente 4.000 caracteres.
- Adherencia a un formato de prompt concreto: el prompt de icereed/paperless-gpt con idioma, lista de tipos, titulo y texto OCR.
- Integracion con entornos de inferencia compatibles con PEFT (libreria peft, transformers) y con runtimes que soportan adaptadores LoRA.
- No soporta tool calling, agentes, modo de razonamiento extendido, vision, audio ni generacion libre: la model card no documenta ninguna de estas capacidades y el ajuste esta orientado a una unica salida de clasificacion.

## Casos de uso

- Clasificacion automatica en paperless-ngx: el adaptador rellena el campo de tipo documental de cada documento ingerido ejecutando el prompt de icereed/paperless-gpt sobre el texto OCR, sin coste de API.
- Enrutado de correo y correspondencia entrante: distinguir entre Email, Letter, Memo y Note para dirigir cada documento a la cola o al flujo de revision correspondiente.
- Separacion de formularios y documentacion administrativa: identificar Form y ADVE para enviar los documentos a procesos de extraccion de campos estructurados.
- Triaje de curriculos: detectar la categoria Resume y desviar el documento a un pipeline de extraccion de datos candidato.
- Clasificacion de literatura tecnica y cientifica: separar Scientific y Report para indexar en un repositorio de conocimiento o en un buscador documental.
- Etiquetado retrospectivo de archivos: reprocesar el texto OCR ya almacenado de un fondo documental (por ejemplo, el dataset Tobacco3482) para poblar metadatos de tipo documental a escala.
- Prueba de concepto de sustitucion de API: validar en local una alternativa de coste cero frente a modelos como claude-haiku-5-5 o gpt-5.4-mini en la misma tarea, antes de comprometerse en produccion.

## Benchmarks y rendimiento

Evaluacion sobre 60 filas reservadas, exact match, con la misma particion para todas las filas. Un fila equivale a 1,67 puntos.

| Sistema | Exact match (%) | Fecha | Semillas |
|---|---|---|---|
| claude-haiku-5-5, prompt original de paperless-gpt | 76,67 | diciembre 2026 | no disponible |
| claude-haiku-5-5, GEPA-optimizado | 80,56 (rango 80,00-81,67) | diciembre 2026 | media de 3 |
| Qwen3.5-4B sin ajustar | 71,67 | no disponible | no disponible |
| Qwen3.5-4B ajustado (este adaptador) | 80,00 | 2026-07-10 | 1 |
| gpt-5.4-mini, prompt original | 78,33 | 2026-07-10 | 1 |
| gpt-5.4-mini, optimizado | 81,67 | 2026-07-10 | 1 |

El propio autor advierte que una diferencia de una o dos filas es ruido y que una mejora de 8,33 puntos (5 filas) solo es interpretable de forma indicativa con semilla unica. El adaptador empata practicamente con el prompt GEPA-optimizado de claude-haiku-5-5 en esta muestra.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,2 GB y el base Qwen3.5-4B en cuantizacion de 4 bits ronda los 2,5-3 GB de VRAM, una estimacion derivada del tamano del modelo base y no publicada por el autor.
- GPU recomendadas: cualquier GPU con capacidad de inferencia del base; el autor uso una GPU de Colab para el entrenamiento (modelo concreto no especificado).
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas con el base en 4 bits (estimacion no verificada por el autor).
- Opciones de despliegue: transformers + peft (ejemplo de codigo en la model card) o cualquier runtime habilitado para adaptadores LoRA. No se documentan recetas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (60 filas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3.5-4B) | 4.000 M (base) + LoRA r=16 | Recorte a ~4.000 caracteres de OCR | 80,00 | apache-2.0 | Hugging Face, 52 descargas |
| Qwen3.5-4B sin ajustar | 4.000 M (base) | No disponible | 71,67 | no disponible en la model card | Hugging Face (Qwen/Qwen3.5-4B) |
| claude-haiku-5-5 (prompt GEPA) | no disponible | no disponible | 80,56 (media de 3) | propietaria | API de Anthropic |
| gpt-5.4-mini (prompt optimizado) | no disponible | no disponible | 81,67 (1 semilla) | propietaria | API de OpenAI |

No se dispone de datos de otros adaptadores abiertos para la misma tarea de clasificacion de tipos documentales en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion sobre 60 filas y un unico campo: la model card recomienda revalidar sobre los tipos documentales propios de paperless-ngx antes de usar en produccion.
- Un sola semilla de entrenamiento (2026-07-10); las comparativas con claude-haiku-5-5 y gpt-5.4-mini se hicieron en fechas distintas y con protocolos de semillas diferentes.
- Degradacion posible de precision al aplicar el adaptador: no se documentan curvas de entrenamiento ni metricas de validacion por clase.
- Entrada en ingles y recorte del OCR a unos 4.000 caracteres: los documentos con OCR en otro idioma o mas extensos pueden perder senal.
- Dependencia estricta del formato de prompt de icereed/paperless-gpt; modificar la plantilla puede degradar el resultado porque el adaptador se ajusto sobre ese texto literal.
- Ajuste sobre 140 ejemplos derivados de un dataset especifico (Tobacco3482 con OCR corregido), con el sesgo de dominio y etiquetado de esa fuente.
- Licencia Apache 2.0 para el adaptador; el uso comercial esta permitido, pero la licencia del modelo base es un dato no disponible en la model card y debe verificarse.
- El codigo de ejemplo de la model card emplea AutoModelForImageTextToText, que carga la clase multimodal del modelo base; para esta tarea de solo texto y clasificacion conviene confirmar en el entorno que el uso es homogeneo.

## Enlaces

- Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-qwen35-4b-lora-document-types
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/anirudh1112/corrected-tobacco-dataset-with-ocr
- Repositorio de la tarea y metodos: https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/document-type-classification
- GitHub del autor: https://github.com/singhabhishekkk
- LinkedIn del autor: https://www.linkedin.com/in/singhabhishek2308
- Apprentice: https://runapprentice.com
- Proyecto paperless-gpt: https://github.com/icereed/paperless-gpt
