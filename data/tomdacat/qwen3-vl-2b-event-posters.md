# TomDaCat/qwen3-vl-2b-event-posters

## Resumen

TomDaCat/qwen3-vl-2b-event-posters es un ajuste fino (LoRA fusionado en los pesos) de Qwen/Qwen3-VL-2B-Instruct, un modelo multimodal de vision-lenguaje de 2.000 millones de parametros desarrollado originalmente por el equipo Qwen de Alibaba. El modelo ha sido especializado por TomDaCat para una tarea muy concreta: leer una fotografia de un cartel de evento y devolver un unico objeto JSON con seis campos estructurados (titulo, fecha, hora de inicio, lugar, direccion y precio), usando `null` cuando el dato no aparece en el cartel.

El ajuste se realizo para la competicion White Circle Halo (track `ft-hf`) con la herramienta Halo 1.3.0, entrenando sobre 42.000 filas renderizadas sinteticamente. La relevancia practica del modelo radica en su especializacion: frente al modelo base, mejora la precision por campo en carteles reales de 0,5351 a 0,9298 y reduce drasticamente la invencion de valores en campos ausentes (de 0,9167 a 0,0833 de tasa de invencion). Es un ejemplo claro de como un ajuste LoRA ligero sobre un VLM pequeno puede convertir un modelo generalista en un extractor de informacion fiable para un dominio acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), con torre de vision congelada durante el ajuste |
| Parametros totales | 2B (heredados de Qwen/Qwen3-VL-2B-Instruct; el recuento no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors y bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer multimodal que combina una torre de vision con un modelo de lenguaje para tareas de image-text-to-text. El ajuste se realizo mediante supervised fine-tuning con LoRA de rango 32 y alpha 64, aplicado unicamente a las proyecciones de atencion y MLP de las capas del lenguaje; la torre de vision permanece congelada. El adaptador LoRA se fusiono posteriormente en los pesos, de modo que el repositorio contiene un modelo listo para inferencia sin necesidad de cargar adaptadores por separado.

El entrenamiento se ejecuto con Halo 1.3.0 sobre una GPU H100 en Modal, con lote de 16, 1.500 pasos, tasa de aprendizaje de 1e-4 con schedule coseno, semilla 42 y filas de hasta 2.048 tokens. El conjunto de datos consta de 42.000 filas renderizadas sinteticamente: 20.000 carteles de eventos, 2.000 avisos que no son eventos y 20.000 carteles variados, todos generados por el script `generate.py` del proyecto. La resolucion de imagen usada en entrenamiento e inferencia esta acotada por `min_pixels=262144` y `max_pixels=1310720`, y la decodificacion recomendada es greedy (`do_sample=False`).

## Capacidades

- Extraccion de informacion estructurada desde imagenes de carteles de eventos a un objeto JSON con seis claves fijas: `title`, `date`, `start_time`, `venue`, `address` y `price`.
- Manejo explicito de campos ausentes mediante `null`, con una tasa de invencion muy baja (0,0833 en el conjunto real de prueba).
- Normalizacion de fechas (`YYYY-MM-DD` o `MM-DD`), horas en formato 24h (`HH:MM`) y precios en formato `<importe> <EUR|USD|GBP>` o `free`.
- Comprension de imagen y texto conversacional (pipeline `image-text-to-text`), con soporte de plantilla de chat.
- Capacidades generales heredadas del modelo base Qwen3-VL-2B-Instruct: respuesta a preguntas visuales (VQA), razonamiento matematico basico y lectura de texto en imagen (OCR implicito).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion de carteles de eventos culturales: el modelo convierte fotografias de carteles en fichas estructuradas listas para insertar en una base de datos o calendario, eliminando la introduccion manual de titulo, fecha, hora, lugar y precio.
- Agregadores de agenda de ocio: integrado en un pipeline que procesa imagenes subidas por usuarios o raspadas de redes sociales, el modelo normaliza fechas y precios a un esquema comun y marca como `null` los campos no visibles, lo que permite filtrar y ordenar eventos automaticamente.
- Extraccion de datos para taquilla o ticketing: al devolver el precio de puerta y la hora de inicio (no la de apertura de taquilla), el modelo alimenta sistemas de venta o de control de acceso con datos ya normalizados.
- Procesamiento de archivos historicos y carteles digitalizados: el modelo mantiene buena precision en carteles reales de dominio publico (por ejemplo, carteles de la WPA y del Federal Theatre Project), lo que lo hace util para proyectos de catalogacion patrimonial.
- Enriquecimiento de bases de datos de eventos en ingles: al estar entrenado solo con carteles en ingles y precios en EUR, USD o GBP, encaja en pipelines de eventos angloparlantes o internacionales con esas divisas.
- Clasificacion y descarte de avisos no-eventos: el modelo fue entrenado tambien con avisos que no son eventos y devuelve `null` en los campos ausentes con muy baja tasa de invencion (0,0043 en avisos renderizados), lo que permite filtrar imagenes irrelevantes antes de pasarlas a un extractor mas costoso.
- Prototipado rapido de un extractor de documentos: al ser un VLM de 2B con licencia Apache 2.0, sirve como base para experimentar con ajustes LoRA similares en otros dominios de extraccion de informacion visual.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el modelo ajustado con su base Qwen3-VL-2B-Instruct. La precision por campo es la proporcion de los seis campos que coinciden exactamente con la etiqueta tras la normalizacion del scorer.

| Conjunto | Qwen3-VL-2B-Instruct | Este modelo |
|---|---|---|
| 19 carteles reales de prueba, precision por campo | 0,5351 | 0,9298 |
| 19 carteles reales de prueba, todos los campos correctos | 0 de 19 | 14 de 19 |
| 19 carteles reales, campos ausentes con valor inventado (36 ausentes) | 0,9167 | 0,0833 |
| Carteles renderizados, semillas eval 0 / 1 / 2 (500 cada una) | 0,856 / 0,8437 / 0,8607 | 0,9987 / 0,9947 / 0,996 |
| Carteles renderizados variados, media semillas 0-2 | 0,7558 | 0,9922 |
| Avisos renderizados que no son eventos, campos ausentes con valor inventado, media semillas 0-2 | 0,818 | 0,0043 |
| TextVQA, 500 preguntas de validacion | 0,8127 | 0,8053 |
| VQAv2, 500 preguntas de validacion | 0,7967 | 0,7967 |
| MMLU, 500 preguntas de test | 0,498 | 0,51 |
| GSM8K, 200 preguntas de test | 0,85 | 0,845 |
| GSM8K, 1.119 otras preguntas de test | 0,8159 | 0,7873 |

En una semilla nueva no usada para decisiones (semilla 300, 500 carteles por categoria), la precision por campo fue de 0,996 en carteles de eventos, 0,9913 en carteles variados, 0,995 en avisos y 0,9917 en carteles sobre ilustraciones pintadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Al tratarse de un modelo de 2B en bfloat16, la huella de pesos ronda los 4 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: el autor entreno en una H100, pero no especifica GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de parametros (2B) es plausible en GPU de consumo con suficiente VRAM, pero no hay dato publicado.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoModelForImageTextToText` y `AutoProcessor`) con `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el tamano del repositorio es de 8,5 GB, dato que no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TomDaCat/qwen3-vl-2b-event-posters | 2B (base Qwen3-VL-2B) | No disponible | Precision por campo 0,9298 en 19 carteles reales | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible | Precision por campo 0,5351 en los mismos 19 carteles reales | Apache 2.0 | Hugging Face |
| Otros VLM de ~2B para extraccion de documentos | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos publicados es frente a su propio modelo base, donde el ajuste mejora notablemente la extraccion estructurada y reduce la invencion de campos ausentes, a costa de una ligera perdida en GSM8K (2,86 puntos en el conjunto de 1.119 preguntas).

## Limitaciones y advertencias

- Entrenado solo con carteles en ingles y precios en EUR, USD o GBP; no se garantiza su comportamiento con otros idiomas o divisas.
- El conjunto de prueba real es pequeno y antiguo (19 carteles, mayoritariamente del Federal Theatre Project y la WPA de EE. UU.), por lo que la generalizacion a carteles modernos o de otros paises no esta validada.
- El modelo esta especializado en un unico prompt: el autor indica que lee mejor con el prompt exacto de entrenamiento, por lo que variaciones del texto de instruccion pueden degradar el resultado.
- Riesgo de alucinacion en campos ausentes: aunque la tasa de invencion baja a 0,0833 en carteles reales, no es cero.
- La perdida en GSM8K (2,86 puntos) indica un cierto olvido de capacidades generales del modelo base tras el ajuste.
- La informacion sobre el comportamiento en titulos de carteles reales queda truncada en la model card, por lo que no se dispone del detalle completo de las limitaciones descritas por el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-2B-Instruct y de los datos de entrenamiento.
- El recuento de parametros de 2B no esta verificado por la plataforma; no debe usarse para inferir VRAM ni tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TomDaCat/qwen3-vl-2b-event-posters
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/TomDaCat/event-posters-train
- Dataset de carteles reales de prueba: https://huggingface.co/datasets/TomDaCat/event-posters-real
- Writeup del proyecto: https://event-poster-reader.lovable.app
- Codigo (rama `submission` en GitHub): https://github.com/tomdacatto/halo/tree/submission
- Herramienta Halo: https://github.com/whitecircle/halo
