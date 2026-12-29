# ryugyosoft/Muse-Glimmer-1.5-30B-nf4-onw

## Resumen

Muse-Glimmer-1.5-30B-nf4-onw es una conversión cuantizada del modelo base Meta Muse-Glimmer-1.5-30B, publicada por el usuario ryugyosoft para ejecutarse en NPU de Intel mediante la aplicación onw y el runtime OpenVINO. No se trata de un modelo nuevo: es un empaquetado orientado al despliegue local en hardware Intel Lunar Lake y posteriores, con pesos cuantizados en NF4.

El modelo original es un transformer denso de 30.000 millones de parámetros y 52 capas, con una ventana de contexto efectiva limitada en la mayoría de capas a 2.048 tokens y solo una de cada cuatro capas con atención sobre el contexto completo. La conversión incorpora el modelo borrador oficial DFlash 2 para decodificación especulativa, verificando bloques de 16 tokens por paso para mejorar el rendimiento sin alterar la distribución de salida.

Es relevante porque demuestra una ruta práctica de inferencia de un modelo de 30B en NPU de consumo con unos 18 GB de memoria, ofreciendo entre 7 y 28 tokens por segundo según el tipo de contenido y una API compatible con OpenAI. La licencia Apache 2.0 y la inclusión de la política de uso de Meta facilitan su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas), con atención completa en 1 de cada 4 capas y ventana de 2.048 tokens en el resto |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica ventana de 2.048 tokens en la mayoría de capas y atención completa en 1 de cada 4) |
| Tipos de cuantizacion | NF4 por canal en atención y MLP con corrección de error GPTQ; LM head en INT8; embeddings en INT4 |
| Idiomas soportados | Inglés y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para onw/OpenVINO (tamaño del repo 16,3 GB; descarga aproximada de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros y 52 capas. Su diseño de atención es mixto: solo una de cada cuatro capas atiende al contexto completo, mientras que el resto se limita a los últimos 2.048 tokens, lo que reduce el crecimiento de memoria en contextos largos. La conversión mantiene el modelo a bf16 como referencia y aplica cuantización NF4 por canal en todas las capas de atención y MLP, compensando el error de redondeo mediante GPTQ; el LM head se cuantiza a INT8 y los embeddings a INT4 con carga selectiva de filas desde disco.

Para acelerar la inferencia se incluye el modelo borrador oficial DFlash 2 de Meta, que predice los siguientes 15 tokens en unos 35 ms. Dado que un paso de cómputo del modelo principal cuesta aproximadamente lo mismo para 1 token que para 16 (unos 245 ms), el sistema verifica siempre bloques de 16 tokens; la verificación garantiza que la calidad de salida no se degrade. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y resolución de problemas matemáticos, con mayor velocidad en tareas de cálculo (20-28 tok/s).
- Generación de código, alcanzando las mayores tasas de rendimiento en este tipo de contenido (13-16 tok/s).
- Soporte de tool calling / function calling.
- Modo de pensamiento interno: el modelo razona antes de responder; con el modo desactivado el razonamiento es breve y no se muestra, lo que introduce una latencia inicial antes de emitir la respuesta.
- Decodificación especulativa con el borrador DFlash 2 integrado.
- No admite entrada de imágenes (sin capacidad de visión).
- Exposición como API compatible con OpenAI a través de la aplicación onw.

## Casos de uso

- Asistente conversacional local en portátiles con NPU Intel Lunar Lake o Panther Lake: el modelo puede atender conversaciones multi-turno en inglés o japonés con un consumo de unos 18 GB de memoria y sin depender de la nube.
- Generación de código en entornos sin conexión: con 13-16 tok/s en contenido de código y soporte de tool calling, es adecuado para autocompletado y refactorización asistida en estaciones de trabajo aisladas.
- Resolución de problemas matemáticos paso a paso: el modo de pensamiento interno permite obtener razonamientos estructurados y la tasa en tareas de cálculo (20-28 tok/s) reduce el tiempo de espera.
- Integración en pipelines de automatización mediante la API compatible con OpenAI que expone la aplicación onw, permitiendo sustituir llamadas a servicios en la nube en flujos internos.
- Prototipado y evaluación de agentes con múltiples pasos: el soporte de tool calling y el modo de razonamiento permiten encadenar llamadas a herramientas en un entorno controlado.
- Despliegue en entornos regulados o con requisitos de privacidad: al ejecutarse íntegramente en NPU local con licencia Apache 2.0, los datos no salen del equipo.
- Servicio multilingüe inglés-japonés en atención interna: útil para soporte técnico o documentación bilingüe en equipos con hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento proporcionados son velocidades de inferencia y una medida de fidelidad frente al modelo original en bf16.

| Metrica | Valor | Entorno |
|---|---|---|
| Texto en inglés y japonés | 7-10 tok/s | Panther Lake, NPU 5010, 64 GB RAM |
| Código | 13-16 tok/s | Panther Lake, NPU 5010, 64 GB RAM |
| Problemas de cálculo | 20-28 tok/s | Panther Lake, NPU 5010, 64 GB RAM |
| Prefill (prompt 1K / 4K tokens) | 180 / 170 tok/s | Panther Lake, NPU 5010, 64 GB RAM |
| Memoria usada | 18 GB aprox. | Panther Lake |
| Divergencia KL frente a bf16 (192 puntos) | Mediana 0,01; media 0,05 | Panther Lake |
| Coincidencia del token más probable | 94 % aprox. | Panther Lake |

Las velocidades se midieron a temperatura 0 y a temperatura 1,0, la configuración estándar del modelo. No hay mediciones publicadas para Lunar Lake.

## Requisitos de hardware

- NPU Intel de generación Lunar Lake o posterior: el modelo está restringido a NPU 3720 (Lunar Lake) y NPU 5010 (Panther Lake); no funciona en Meteor Lake ni en Arrow Lake.
- Memoria del sistema: 32 GB como mínimo; el uso medido en panther Lake es de unos 18 GB.
- No hay estimaciones publicadas de VRAM para GPU; la conversión está orientada a NPU, no a CUDA.
- Despliegue mediante la aplicación onw (versión 3.22.0 o superior) sobre OpenVINO; expone una API compatible con OpenAI.
- Tiempo de carga: la primera compilación para NPU tarda unos 4 minutos; las cargas posteriores unos 25 segundos.
- Latencia por paso del modelo principal: unos 245 ms para bloques de 16 tokens; el borrador DFlash 2 añade unos 35 ms por predicción de 15 tokens.
- No se dispone de datos de throughput ni latencia en otras configuraciones de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-nf4-onw | 30B denso (NF4) | Ventana de 2.048 en la mayoría de capas | 7-28 tok/s en Panther Lake (NPU) | Apache 2.0 | Hugging Face (ryugyosoft) |
| Muse-Glimmer-1.5-30B (base, bf16) | 30B denso | Ventana de 2.048 en la mayoría de capas | No disponible (requiere más memoria) | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-assistant (DFlash 2) | Modelo borrador | No disponible | Predicción de 15 tokens en 35 ms | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en NPU 3720 (Lunar Lake) y NPU 5010 (Panther Lake); no es compatible con Meteor Lake ni Arrow Lake.
- Requiere al menos 32 GB de memoria del sistema.
- La cuantización NF4 con corrección GPTQ introduce divergencia frente al modelo bf16: KL mediana de 0,01 y media de 0,05, con una coincidencia del token más probable del 94 % aproximadamente.
- El modo de pensamiento añade latencia inicial antes de que empiece a mostrarse la respuesta.
- No dispone de capacidad de visión.
- Solo cubre inglés y japonés.
- Riesgo de alucinación propio de los modelos generativos; no se han publicado evaluaciones específicas de fiabilidad.
- La conversión es no oficial, realizada por un tercero (ryugyosoft) y no relacionada con Meta.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Aunque la licencia es Apache 2.0, el paquete incluye la política de uso de Meta (USAGE_POLICY.md), que debe revisarse antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-nf4-onw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
