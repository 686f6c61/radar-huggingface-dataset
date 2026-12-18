# YgLK100/tldr-flat-lfm2.5-1.2b-q4f16_1-MLC

## Resumen

TLDR Flat es un modelo derivado de LiquidAI/LFM2.5-1.2B-Instruct, ajustado con LoRA por el desarrollador YgLK100 para una tarea muy concreta: extraer los costes mensuales de alquiler de anuncios de pisos en OLX Polonia y devolverlos como JSON estructurado. El modelo se distribuye en formato MLC/WebLLM con cuantización q4f16_1, pensado para ejecutarse íntegramente en el navegador mediante WebGPU, dentro de la extensión de Chrome TLDR Flat.

Se trata de un fine-tune de un modelo base de 1.2B parámetros con arquitectura LFM2.5, adaptado a un dominio estrecho (alquiler de vivienda en Polonia) y a un formato de salida estricto. La relevancia práctica radica en que demuestra un caso real de inferencia en cliente sin servidor: ningún anuncio sale del equipo del usuario, con una latencia mediana de 0.62 s por anuncio en un Apple M4 Pro.

El repositorio ocupa 0.7 GB, no tiene descargas ni likes en el momento de la consulta y está publicado bajo la LFM Open License v1.0, con restricciones de uso comercial para organizaciones por encima de 10 millones de dólares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (modelo base LiquidAI/LFM2.5-1.2B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 1.2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4f16_1 (4 bits, formato MLC) |
| Idiomas soportados | pl (polaco) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | MLC/WebLLM (params_shard_*.bin, tensor-cache.json, ndarray-cache.json) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct y se ha ajustado mediante LoRA de rango 16 y alpha 32 sobre todas las capas lineales, en precisión bf16, durante 3 épocas con tasa de aprendizaje 2e-4 (coseno) y batch efectivo de 16. La pérdida se calcula únicamente sobre los tokens de la respuesta. Tras el entrenamiento, el adaptador se fusiona con el modelo base y se cuantiza a q4f16_1 siguiendo el layout del build precompilado de WebLLM para LFM2.5-1.2B-Instruct-q4f16_1-MLC.

Los datos de entrenamiento consisten en 5.000 anuncios de alquiler de OLX de 7 ciudades polacas, etiquetados por DeepSeek V4.1 Flash (licencia MIT) con una especificación de extracción como prompt. Se descartaron las etiquetas con importes ausentes en el texto o marcadas como ambiguas, quedando 4.717 ejemplos de entrenamiento y 246 de validación. Ningún anuncio de test ni republicación del mismo está en el conjunto de entrenamiento. El dataset no se publica por contener nombres y teléfonos de propietarios.

## Capacidades

- Extracción de información estructurada: devuelve un JSON con los campos rent, admin_status, admin, extras, metered y deposit a partir de un anuncio de alquiler en polaco.
- Generación de texto en formato JSON estricto: el 100% de las respuestas del test son JSON válido.
- Razonamiento sobre texto de dominio específico: distingue entre gastos fijos y consumos medidos (electricidad, gas, agua) a partir de formulaciones ambiguas del anuncio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está entrenado para una única extracción por turno.
- Capacidades multilingües: limitadas al polaco (etiqueta de idioma pl).
- Capacidad especial: no añade importes; el código cliente debe sumar rent + admin + extras.

## Casos de uso

- Extensión de navegador para comparar alquileres: el modelo se ejecuta en WebGPU vía WebLLM y muestra el coste mensual real (rent + czynsz + extras) sobre cada tarjeta de anuncio de OLX, sin enviar datos a un servidor.
- Extracción de costes en pipelines de scraping inmobiliario: integrado en un backend que procesa anuncios polacos y normaliza los campos a JSON para alimentar una base de datos de precios.
- Asistente de búsqueda de vivienda: dado un anuncio pegado por el usuario, devuelve el desglose de gastos fijos y variables para calcular el coste total antes de contactar al propietario.
- Filtrado de anuncios por presupuesto: el JSON de salida permite descartar automáticamente anuncios cuyo coste total supere un umbral definido por el usuario.
- Detección de anuncios con costes ocultos: la bandera metered identifica los anuncios en los que los suministros se facturan aparte, útil para alertar al usuario.
- Análisis agregado de mercado: procesar lotes de anuncios de varias ciudades y agregar los campos extraídos para estudiar la distribución de rentas y gastos administrativos.
- Verificación de importes: el modelo devuelve los importes tal como aparecen en el texto, lo que permite al código cliente comprobar cada cifra contra el anuncio antes de mostrarla.

## Benchmarks y rendimiento

Resultados sobre 145 anuncios de test etiquetados a mano de Warszawa, Wrocław, Gdańsk y Poznań, con este build de 4 bits en Chrome sobre un Apple M4 Pro:

| Metrica | Este modelo | Sin modelo (precio + campo czynsz) | Profesor (DeepSeek V4.1 Flash) |
|---|---|---|---|
| Insignia completa correcta (total, bandera de límite inferior y bandera ⚡) | 86.9% | 22.8% | 96.6% |
| Total mensual correcto | 91.7% | 64.8% | 98.6% |
| JSON valido | 100% | no disponible | no disponible |
| Todos los importes encontrados en el texto | 100% | no disponible | no disponible |
| Tiempo por anuncio (mediana / p95) | 0.62 s / 1.02 s | no disponible | no disponible |

El modelo base sin entrenar obtiene un 2.1% de insignias completas correctas con las reglas de etiquetado completas en el prompt.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0.7 GB en cuantización q4f16_1; el consumo en memoria del navegador será del orden de 1 GB o algo superior.
- GPU recomendadas: no se especifican; el modelo está diseñado para WebGPU en el navegador.
- Cabe en GPU de consumo: sí, al ser un modelo de 1.2B en 4 bits; se ha probado en un Apple M4 Pro.
- Opciones de despliegue: WebLLM (librería @mlc-ai/web-llm) mediante WebGPU; el formato MLC también es compatible con el runtime de MLC-LLM.
- Latencia y throughput: mediana de 0.62 s y p95 de 1.02 s por anuncio en M4 Pro; GPUs más lentas serán más lentas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TLDR Flat (este modelo) | 1.2B (4 bits) | no disponible | 86.9% insignias, 91.7% total mensual | LFM Open License v1.0 | Hugging Face, formato MLC/WebLLM |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1.2B | no disponible | 2.1% insignias con reglas completas en prompt | LFM Open License v1.0 | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | 96.6% insignias, 98.6% total mensual | MIT | no disponible |

## Limitaciones y advertencias

- Dominio restringido: solo anuncios de alquiler de pisos en OLX Polonia; otros portales, otros idiomas y anuncios de venta quedan fuera de alcance.
- Tasa de error aproximada de 1 de cada 8 insignias; las causas habituales son formulaciones ambiguas sobre si un suministro se factura aparte, gastos administrativos estacionales y anuncios contradictorios.
- El modelo no suma importes: el código cliente debe calcular rent + admin + extras.
- El prompt debe ser exactamente el de entrenamiento (system prompt y formato de mensaje de usuario); no se debe enviar el interruptor enable_thinking, que añade etiquetas think que el modelo no vio en entrenamiento y produce respuestas con formato incorrecto.
- El modelo no ha visto etiquetas think en entrenamiento; no debe usarse como modelo de razonamiento general.
- Riesgo de alucinación en importes: conviene verificar cada cifra contra el texto del anuncio, como hace la extensión.
- Licencia: uso comercial limitado a organizaciones con menos de 10 millones de dólares de ingresos anuales (sección 5 de la LFM Open License v1.0).
- Solo probado en una máquina (M4 Pro); no hay datos de rendimiento en otras GPUs.
- El dataset de entrenamiento no es público por contener datos personales de propietarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YgLK100/tldr-flat-lfm2.5-1.2b-q4f16_1-MLC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de la extensión TLDR Flat: https://github.com/YgLK/tldr-flat
- Resultados de fine-tuning: https://github.com/YgLK/tldr-flat/blob/main/docs/fine-tuning-results.md
- Especificación de extracción: https://github.com/YgLK/tldr-flat/blob/main/docs/extraction-spec.md
- Script de cuantización MLC: https://github.com/YgLK/tldr-flat/blob/main/research/train/mlc_quantize.py
- WebLLM: https://github.com/mlc-ai/web-llm
- Licencia LFM Open License v1.0: https://huggingface.co/YgLK100/tldr-flat-lfm2.5-1.2b-q4f16_1-MLC/blob/main/LICENSE
