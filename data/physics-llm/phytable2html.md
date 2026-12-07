# Physics-LLM/PhyTable2HTML

## Resumen

PhyTable2HTML es un modelo de vision-lenguaje especializado en el reconocimiento de tablas presentes en articulos de fisica. Recibe como entrada una imagen de tabla y devuelve su estructura y contenido en formato OTSL (Open Table Structure Language), que posteriormente se convierte a HTML. Lo desarrolla el colectivo Physics-LLM como un ajuste fino completo (full fine-tune) del modelo MinerU2.5-Pro-2605-1.2B de OpenDataLab, que a su vez es un transformer multimodal basado en Qwen2-VL.

El modelo resuelve un problema concreto y acotado: la extraccion fiable de tablas cientificas con notacion matematica y fisica, un dominio donde los reconocedores de tablas genericos suelen fallar por la presencia de simbolos, subindices y unidades. Con 1.156 millones de parametros y un repositorio de 2,3 GB en safetensors, es lo bastante pequeno para desplegarse en una GPU de consumo.

Es relevante ahora porque demuestra que un ajuste fino dirigido sobre un modelo base pequeno puede mejorar de forma medible la precision en un subdominio cientifico concreto, con una licencia Apache-2.0 que facilita su integracion en pipelines de extraccion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2-VL (encoder de vision + modelo de lenguaje) |
| Parametros totales | 1.156.026.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos almacenados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2-VL a traves de MinerU2.5-Pro-2605-1.2B: un encoder de vision que procesa la imagen de la tabla y un modelo de lenguaje que genera la secuencia OTSL. El ajuste fino afecta a todos los pesos, tanto al encoder de vision como al modelo de lenguaje y al modulo merger que conecta ambos.

El entrenamiento se realizo durante 3 epocas con AdamW, learning rate de 2e-5 para el modelo de lenguaje y el merger y 5e-6 para el encoder de vision, 100 pasos de warm-up, decaimiento coseno, batch global de 16, autocast en bf16 y semilla 0. Los pesos de salida se guardaron en float16 (el entrenamiento produjo float32). El conjunto de datos consta de 16.461 tablas extraidas de articulos de fisica, con etiquetas derivadas automaticamente de LaTeX y verificadas mediante reglas. El dataset no se distribuye con el repositorio.

## Capacidades

- Reconocimiento de tablas a partir de imagen y generacion de su estructura y contenido en formato OTSL.
- Conversion de OTSL a HTML mediante la utilidad `otsl2html` de MinerU.
- Manejo de tablas cientificas con notacion matematica y fisica (simbolos, subindices, unidades).
- Generacion de texto condicionada por imagen (pipeline image-to-text).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de tablas de articulos de fisica: se procesa la imagen de cada tabla de un PDF y se obtiene su representacion OTSL/HTML para poblar bases de datos cientificas o repositorios de resultados experimentales.
- Digitalizacion de literatura cientifica heredada: conversion de tablas escaneadas en publicaciones antiguas a HTML estructurado, aprovechando la robustez del modelo ante notacion matematica.
- Construccion de datasets de investigacion: generacion automatica de pares imagen-tabla estructurada para entrenar o evaluar otros modelos de reconocimiento documental.
- Pipelines de mineria de datos cientificos: integracion en flujos ETL que extraen magnitudes, unidades y resultados de tablas para analisis posterior o meta-estudios.
- Indexacion y busqueda semantica de contenido tabular: transformar tablas a HTML permite indexarlas y hacerlas consultables en motores de busqueda documental.
- Verificacion y control de calidad editorial: comparacion de la tabla extraida con la version LaTeX original para detectar erratas en la composicion de articulos.
- Despliegue en entornos con recursos limitados: al tener 1,16 mil millones de parametros y pesos en float16 (unos 2,3 GB), puede ejecutarse en una unica GPU de consumo para tareas de extraccion por lotes.

## Benchmarks y rendimiento

Resultados de TEDS en OmniDocBench frente a las etiquetas automaticas (no una referencia humana), medidos sobre los pesos float32:

| Split | Base MinerU | PhyTable2HTML |
|---|---|---|
| Validacion, 1.001 tablas | 0,9223 | 0,9681 |
| Test, 1.485 tablas | 0,9243 | 0,9658 |

El autor indica que el archivo float16 genero el mismo texto que float32 en 30 tablas reales, probado en una GPU de Apple y en una GPU de NVIDIA. No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3-3 GB con pesos en float16, mas el espacio para las activaciones y el procesamiento de imagen.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, con holgura en modelos de 8 GB o mas.
- Opciones de despliegue: transformers (probado con la version 5.23.0), text-generation-inference y endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: con transformers 4.49.0 la configuracion requiere fijar `rope_scaling` a `{"type": "default", "rope_type": "default", "mrope_section": [8, 12, 12]}`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TEDS (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyTable2HTML | 1,16 B | no disponible | 0,9658 | Apache-2.0 | Hugging Face |
| MinerU2.5-Pro-2605-1.2B (base) | 1,16 B | no disponible | 0,9243 | Apache-2.0 | Hugging Face |
| Otros reconocedores de tablas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros reconocedores de tablas especializados.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con tablas de articulos de fisica; su rendimiento en tablas de otros dominios (finanzas, administracion, biomedicina) no esta documentado y podria degradarse.
- Etiquetas automaticas: los resultados TEDS se miden contra etiquetas derivadas de LaTeX y verificadas por reglas, no contra una referencia humana, por lo que pueden sobreestimar la calidad real.
- Riesgo de alucinacion: como modelo generativo, puede producir celdas, simbolos o valores inexistentes en la imagen, especialmente en tablas densas o de baja resolucion.
- Idioma: no se documentan los idiomas soportados; el entrenamiento se centra en contenido cientifico, mayoritariamente en ingles.
- Contexto: la longitud de contexto no esta disponible; la decodificacion usada limita la salida a 4.096 tokens nuevos, lo que puede truncar tablas muy grandes.
- Licencia: los pesos se distribuyen bajo Apache-2.0, pero el software MinerU tiene su propia licencia con terminos adicionales (licencia comercial separada por encima de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales, y obligacion de declarar el uso de MinerU en servicios online a terceros).
- Formato de salida: requiere un paso posterior de conversion de OTSL a HTML con la utilidad de MinerU.
- Configuracion sensible: versiones antiguas de transformers requieren ajustar manualmente `rope_scaling`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Physics-LLM/PhyTable2HTML
- Modelo base: https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B
- Repositorio de MinerU: https://github.com/opendatalab/MinerU
- Licencia de MinerU: https://github.com/opendatalab/MinerU/blob/master/LICENSE.md
