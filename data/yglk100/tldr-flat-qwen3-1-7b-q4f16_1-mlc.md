# YgLK100/tldr-flat-qwen3-1.7b-q4f16_1-MLC

## Resumen

TLDR Flat es un modelo derivado de Qwen/Qwen3-1.7B afinado con LoRA para una tarea muy concreta: extraer los costes mensuales de alquiler (renta, czynsz, extras fijos y depósito) de anuncios de alquiler de vivienda de la plataforma polaca OLX y devolverlos como JSON estructurado. Lo desarrolla el usuario YgLK100 como pieza central de la extensión de Chrome TLDR Flat, que muestra el coste real mensual en cada tarjeta de anuncio.

El modelo se distribuye en formato MLC/WebLLM con cuantización q4f16_1, pensado para ejecutarse íntegramente en el navegador mediante WebGPU sin que ningún anuncio salga de la máquina del usuario. El repo ocupa 1,0 GB y la arquitectura subyacente es la de Qwen3-1.7B (transformer denso de 1,7 mil millones de parámetros), sin cambios estructurales respecto al modelo base.

Su relevancia es metodológica: demuestra que un modelo de 1,7B cuantizado a 4 bits y ejecutado en cliente puede alcanzar un 92,4% de acierto en el importe total mensual y un 89,7% en la etiqueta completa en una tarea de extracción de información en polaco, frente al 22,8% de una heurística basada en campos y al 35,2% del modelo base sin afinar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B), sin cambios estructurales; LoRA fusionado |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | q4f16_1 (4 bits, formato MLC) |
| Idiomas soportados | Polaco (pl); el modelo base soporta mas idiomas, pero el afinado es solo para polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC LLM (params_shard_*.bin, tensor-cache.json, ndarray-cache.json), compatible con WebLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,7B parámetros, y se afina mediante LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales, en bf16, durante 3 épocas con tasa de aprendizaje 2e-4 (coseno), batch efectivo de 16 y pérdida calculada únicamente sobre los tokens de la respuesta. Se selecciona el checkpoint con menor pérdida de validación. Posteriormente el adaptador se fusiona con los pesos base y el resultado se cuantiza a q4f16_1 siguiendo el layout del build precompilado Qwen3-1.7B-q4f16_1-MLC de WebLLM.

Los datos de entrenamiento son 5.000 anuncios de alquiler de OLX en 7 ciudades polacas, etiquetados por DeepSeek V4.1 Flash (licencia MIT) usando una especificación de extracción como prompt. Se descartaron las etiquetas con importes ausentes en el texto o marcadas como ambiguas, quedando 4.717 ejemplos de entrenamiento y 246 de validación. Ningún anuncio del conjunto de test (ni reposts) está en el entrenamiento. El dataset no se publica por contener nombres y teléfonos de arrendadores.

## Capacidades

- Extracción de información estructurada: devuelve un JSON con los campos `rent`, `admin_status`, `admin`, `extras`, `metered` y `deposit` a partir de un anuncio de alquiler en polaco.
- Generación de texto en formato JSON estricto (99,3% de JSON válido en el conjunto de test).
- Clasificación de estado de gastos: distingue si el czynsz está indicado, ausente o desconocido (`stated`/`none`/`unknown`) y si hay consumos con contador (`metered`).
- Razonamiento limitado a la tarea: el modelo no suma importes; la suma la hace el código cliente.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No es un modelo de agentes ni de razonamiento multi-paso; está especializado en una única extracción por llamada.
- Capacidad multilingüe limitada al polaco en la práctica (el afinado es monolingüe).
- Modo thinking desactivado obligatoriamente (`enable_thinking: false`), con etiquetas think vacías al inicio de la respuesta que deben eliminarse antes de parsear el JSON.

## Casos de uso

- Extensión de navegador para comparar alquileres: integrada en TLDR Flat, muestra en cada tarjeta de OLX el coste mensual real (renta + czynsz + extras) calculado a partir del JSON devuelto, sin enviar datos a servidores externos.
- Extracción offline de inventario inmobiliario: procesar lotes de anuncios guardados en local para construir una base de datos de precios reales por ciudad y barrio, aprovechando que el modelo corre en el cliente.
- Filtrado y alertas de anuncios: comparar el importe total extraído con un umbral definido por el usuario para marcar anuncios que parecen baratos o caros respecto a la media de la zona.
- Normalización de datos para portales o agregadores: convertir descripciones en texto libre a un esquema JSON uniforme antes de alimentar un pipeline de análisis o una hoja de cálculo.
- Investigación de mercado inmobiliario: analizar la distribución de czynsz y extras fijos en distintas ciudades polacas a partir de muestras de anuncios, con la ventaja de que el modelo es ligero y ejecutable en portátil.
- Asistente de decisión para el arrendatario: calcular el coste total real y el depósito necesario antes de contactar con el arrendador, con verificación de cada importe contra el texto original.
- Prototipado de extracción de información en navegador: servir de plantilla para otras tareas de extracción JSON con modelos pequeños cuantizados a 4 bits y WebLLM.

## Benchmarks y rendimiento

Conjunto de test de 145 anuncios etiquetados a mano de Warszawa, Wrocław, Gdańsk y Poznań, ejecutando este build de 4 bits en Chrome sobre un M4 Pro:

| Metrica | Este modelo | Sin modelo (precio + campo czynsz) | Profesor (DeepSeek V4.1 Flash) |
|---|---|---|---|
| Etiqueta completa correcta (total, flag de cota inferior y flag de contador) | 89,7% | 22,8% | 96,6% |
| Total mensual correcto | 92,4% | 64,8% | 98,6% |
| JSON valido | 99,3% | No disponible | No disponible |
| Todos los importes presentes en el texto del anuncio | 98,6% | No disponible | No disponible |
| Tiempo por anuncio (mediana / p95) | 1,07 s / 1,99 s | No disponible | No disponible |

El modelo base sin afinar obtiene un 35,2% de etiquetas completas correctas con las reglas de etiquetado completas en el prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,0 GB en q4f16_1; el modelo cabe holgadamente en GPUs integradas y en memoria unificada de Apple Silicon.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Apple M-series, GPUs AMD/NVIDIA recientes con drivers actualizados). No requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, incluso en GPUs integradas y en portátiles; el requisito real es soporte WebGPU en el navegador.
- Opciones de despliegue: WebLLM (navegador, vía MLC LLM) es el destino principal; también puede desplegarse con MLC LLM en local. No se distribuye en GGUF ni safetensors estándar.
- Latencia y throughput estimados: mediana de 1,07 s y p95 de 1,99 s por anuncio en un M4 Pro con Chrome; en GPUs más lentas será más lento (el autor lo advierte explícitamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TLDR Flat (este modelo) | 1,7B (q4f16_1) | No disponible | 89,7% etiqueta completa, 92,4% total | Apache 2.0 | Hugging Face, WebLLM |
| Qwen3-1.7B base | 1,7B | No disponible | 35,2% etiqueta completa con reglas en prompt | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | No disponible | No disponible | 96,6% etiqueta completa, 98,6% total | MIT | No disponible en el repo |
| Heuristica precio + czynsz | No aplica | No aplica | 22,8% etiqueta completa, 64,8% total | No aplica | No aplica |

## Limitaciones y advertencias

- Solo funciona con anuncios de alquiler de OLX en polaco; otros portales, otros idiomas y anuncios de venta quedan fuera de alcance.
- Aproximadamente 1 de cada 10 etiquetas es incorrecta; las causas habituales son redacciones ambiguas sobre si los consumos van con contador, czynsz estacionales y anuncios que se contradicen entre sí.
- Riesgo de alucinación de importes: aunque el 98,6% de los importes aparecen en el texto, conviene verificar cada cantidad contra el anuncio original, como hace la extensión.
- El modelo espera exactamente el prompt de entrenamiento (system prompt y formato de mensaje de usuario); desviarse de ese formato degrada la salida.
- Debe enviarse `enable_thinking: false`; la respuesta empieza con un bloque de etiquetas think vacío que hay que eliminar antes de parsear el JSON.
- En 1 de 145 casos de test el modelo escribió `"metered":0` en lugar de `false`; hay que interpretar cualquier valor distinto de `true` como falso.
- El modelo no suma importes; el código cliente debe calcular el total.
- Solo probado en una máquina (M4 Pro); GPUs más lentas tendrán mayor latencia.
- El dataset de entrenamiento no se publica por contener datos personales de arrendadores.
- Uso comercial permitido por la licencia Apache 2.0, pero la precisión del 89,7% en la etiqueta completa puede ser insuficiente para decisiones automáticas sin verificación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YgLK100/tldr-flat-qwen3-1.7b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio TLDR Flat: https://github.com/YgLK/tldr-flat
- Resultados de fine-tuning: https://github.com/YgLK/tldr-flat/blob/main/docs/fine-tuning-results.md
- Especificación de extracción: https://github.com/YgLK/tldr-flat/blob/main/docs/extraction-spec.md
- Script de cuantización: https://github.com/YgLK/tldr-flat/blob/main/research/train/mlc_quantize.py
- WebLLM: https://github.com/mlc-ai/web-llm
