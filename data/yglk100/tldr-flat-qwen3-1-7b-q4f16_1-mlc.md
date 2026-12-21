# YgLK100/tldr-flat-qwen3-1.7b-q4f16_1-MLC

## Resumen
TLDR Flat es un ajuste fino por LoRA del modelo Qwen3-1.7B de Alibaba, cuantizado a 4 bits (q4f16_1) y empaquetado con el formato de MLC LLM para ejecutarse en el navegador mediante WebLLM y WebGPU. Su tarea es muy concreta: leer un anuncio de alquiler de piso de la plataforma polaca OLX y devolver en JSON los costes mensuales desglosados (alquiler, czynsz o cuota de administración, extras fijos, servicios medidos por consumo y fianza).

El modelo fue desarrollado por el usuario YgLK100 como componente central de la extensión de Chrome TLDR Flat, que muestra el coste real mensual sobre cada tarjeta de anuncio sin enviar datos a ningún servidor. Con 1.700 millones de parámetros en formato de 4 bits, el repositorio ocupa aproximadamente 1 GB, lo que permite inferencia local en el navegador en equipos con WebGPU.

Su relevancia radica en que demuestra un flujo completo de destilación y despliegue en el borde: etiquetado automático con un modelo profesor (DeepSeek V4.1 Flash), ajuste LoRA sobre 4.717 ejemplos, cuantización y ejecución cliente-side con latencias de alrededor de 1 segundo por anuncio en un Apple M4 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con LoRA y cuantizado a q4f16_1 |
| Parametros totales | 1.700 millones (heredados de Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4f16_1 (4 bits en pesos, activaciones en fp16) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards binarios de MLC LLM (`params_shard_*.bin`) con `tensor-cache.json` y `ndarray-cache.json`; tokenizer y configuración en JSON |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso. Sobre él se aplicó un ajuste LoRA de rango 16 y alpha 32 en todas las capas lineales, en precisión bf16, durante 3 épocas con tasa de aprendizaje 2e-4 (decaimiento coseno), tamaño de lote efectivo 16 y cálculo de pérdida únicamente sobre los tokens de la respuesta. Se seleccionó el checkpoint con menor pérdida de validación.

Los datos de entrenamiento proceden de 5.000 anuncios de alquiler de OLX de 7 ciudades polacas, etiquetados automáticamente por DeepSeek V4.1 Flash (licencia MIT) siguiendo una especificación de extracción. Se descartaron las etiquetas con importes ausentes en el texto o marcadas como ambiguas, quedando 4.717 ejemplos de entrenamiento y 246 de validación. Ningún anuncio del conjunto de test (145 ejemplos etiquetados a mano de Varsovia, Breslavia, Gdansk y Poznan) ni repeticiones de estos aparecen en el entrenamiento. Tras el ajuste, el modelo se fusionó y se cuantizó a q4f16_1 siguiendo el diseño del build precompilado de Qwen3-1.7B de WebLLM. Los datos de entrenamiento no se publican por contener nombres y teléfonos de arrendadores.

## Capacidades
- Extracción estructurada de información: devuelve JSON con los campos `rent`, `admin_status`, `admin`, `extras`, `metered` y `deposit` a partir de un anuncio de alquiler en polaco.
- Generación de texto conversacional básica heredada del modelo base, aunque el ajuste está orientado a la tarea de extracción.
- Razonamiento desactivable mediante el parámetro `enable_thinking: false` (etiquetas think), tal como se usó en entrenamiento.
- Salida en una sola línea JSON con una tasa de validez del 99,3% en el conjunto de test.
- No soporta tool calling, visión, audio ni capacidades de agente multi-paso.
- Multilingüe limitado: el ajuste está especializado en polaco y no se documenta rendimiento en otros idiomas.

## Casos de uso
- Extensión de navegador para comparar costes reales de alquiler: el modelo se ejecuta en WebGPU mediante WebLLM y calcula al vuelo el coste mensual total (alquiler + czynsz + extras) de cada anuncio de OLX sin salir del equipo del usuario.
- Filtrado y ordenación de anuncios por coste real: al devolver un JSON estructurado con todos los componentes, el cliente puede ordenar o filtrar tarjetas por coste total o detectar anuncios con servicios medidos por consumo.
- Detección de anuncios con información incompleta: el campo `admin_status` distingue entre cuota declarada, inexistente o desconocida, lo que permite marcar anuncios que requieren verificación manual.
- Extracción de fianzas y extras para herramientas de presupuesto personal: los campos `deposit` y `extras` alimentan calculadoras de coste de entrada y gastos fijos.
- Prototipado de pipelines de extracción de información en el borde: sirve como ejemplo reproducible de destilación desde un profesor (DeepSeek V4.1 Flash) a un modelo pequeño cuantizado ejecutable en cliente.
- Investigación sobre cuantización y despliegue web: el repositorio documenta el proceso completo de ajuste LoRA, fusión y cuantización a q4f16_1 con MLC LLM, útil como referencia metodológica.
- Validación de importes contra el texto original: la extensión comprueba que cada importe devuelto aparezca en el anuncio, un patrón reutilizable en otras tareas de extracción con verificación.

## Benchmarks y rendimiento
Evaluación sobre 145 anuncios de test etiquetados a mano (Varsovia, Breslavia, Gdansk, Poznan), con el build de 4 bits en Chrome sobre un Apple M4 Pro:

| Metrica | Este modelo | Sin modelo (precio + campo czynsz) | Profesor (DeepSeek V4.1 Flash) |
|---|---|---|---|
| Insignia completa correcta (total, marca de límite inferior y marca de consumo) | 89,7% | 22,8% | 96,6% |
| Total mensual correcto | 92,4% | 64,8% | 98,6% |
| JSON valido | 99,3% | No aplica | No disponible |
| Todos los importes presentes en el texto del anuncio | 98,6% | No aplica | No disponible |
| Tiempo por anuncio (mediana / p95) | 1,07 s / 1,99 s | No aplica | No disponible |

El modelo base sin entrenar obtiene un 35,2% de insignias completas correctas con las reglas de etiquetado completas en el prompt.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB para los pesos cuantizados a q4f16_1, más overhead de contexto y buffers de WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU; el autor probó en un Apple M4 Pro. No se documentan pruebas en GPU dedicadas.
- Cabe en GPU de consumo: sí, en tarjetas con WebGPU (por ejemplo, RTX serie 30/40 en Chrome) y en Apple Silicon, aunque solo se verificó en M4 Pro.
- Opciones de despliegue: WebLLM (navegador, vía WebGPU) y MLC LLM; el modelo está empaquetado específicamente para el layout de MLC LLM.
- Latencia y throughput: mediana de 1,07 s y p95 de 1,99 s por anuncio en M4 Pro. GPUs más lentas serán más lentas; no se publican más cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TLDR Flat (este modelo) | 1,7 B (q4f16_1) | No disponible | 89,7% insignias correctas; 92,4% total mensual | Apache 2.0 | Hugging Face, formato MLC/WebLLM |
| Qwen3-1.7B base | 1,7 B | No disponible | 35,2% insignias correctas con reglas en el prompt | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | No disponible | No disponible | 96,6% insignias correctas; 98,6% total mensual | MIT | No disponible como modelo local en el navegador |

No se han localizado otros modelos comparables especializados en extracción de costes de alquiler de OLX en la información proporcionada.

## Limitaciones y advertencias
- Alcance restringido a anuncios de alquiler de OLX en Polonia; otros portales, idiomas o anuncios de venta quedan fuera del dominio.
- Aproximadamente 1 de cada 10 insignias es incorrecta; las causas habituales son redacciones ambiguas sobre si un servicio se factura por consumo, cuotas de administración estacionales y anuncios contradictorios.
- El modelo no suma importes: el código cliente debe calcular `rent + admin + extras`; no confiar en que el modelo realice operaciones aritméticas.
- El prompt debe coincidir exactamente con el usado en entrenamiento (system prompt y formato de mensaje de usuario).
- Con `enable_thinking: false`, la respuesta comienza con un bloque think vacío que debe eliminarse antes de parsear el JSON.
- En 1 de 145 casos el modelo devolvió `"metered":0` en lugar de `false`; conviene tratar cualquier valor distinto de `true` como falso.
- Riesgo de alucinación en importes no presentes en el texto; el autor recomienda verificar cada importe contra el anuncio original.
- Solo se probó en una máquina (M4 Pro); el rendimiento en GPUs más lentas no está caracterizado.
- Licencia Apache 2.0, compatible con uso comercial, pero el modelo base y el ajuste no incluyen garantías de exactitud para decisiones contractuales o financieras.

## Enlaces
- Hugging Face: https://huggingface.co/YgLK100/tldr-flat-qwen3-1.7b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio TLDR Flat: https://github.com/YgLK/tldr-flat
- Resultados de ajuste fino: https://github.com/YgLK/tldr-flat/blob/main/docs/fine-tuning-results.md
- Especificación de extracción: https://github.com/YgLK/tldr-flat/blob/main/docs/extraction-spec.md
- Script de cuantización: https://github.com/YgLK/tldr-flat/blob/main/research/train/mlc_quantize.py
- WebLLM: https://github.com/mlc-ai/web-llm
