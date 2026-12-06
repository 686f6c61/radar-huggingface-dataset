# sahenjp/Sav-4B

## Resumen

Sav-4B es un modelo de decisión calibrado desarrollado por sahenjp, obtenido mediante ajuste fino supervisado de Qwen/Qwen3.5-4B. Su propósito no es la generación de texto libre, sino responder preguntas estructuradas de tipo sí/no, elección múltiple y puntuación numérica en un único paso hacia adelante (single forward pass), devolviendo probabilidades calibradas sin decodificación token a token. Esto lo sitúa en la categoría de modelos de clasificación y decisión, no en la de asistentes conversacionales generales.

La propuesta técnica central es la calibración: el modelo incorpora parámetros de calibración (incluidos en el directorio `merged/` junto al tokenizer y la plantilla de chat) que ajustan las probabilidades de salida para que reflejen frecuencias empíricas reales. Según la model card, alcanza un 84,0 % de precisión en JevBench-231 con un ECE (Expected Calibration Error) de 0,057, y un 98,3 % en Safety-JA con 0 % de falsos positivos. Con 4.326.350.848 parámetros, se distribuye principalmente en formato GGUF para su uso con llama.cpp, con cuantizaciones desde Q4_K_M (2,69 GB) hasta Q8_0 (4,40 GB).

Su relevancia práctica radica en la latencia: al resolver la decisión en un solo paso, reporta una latencia P50 de aproximadamente 148 ms en GPU local, lo que lo hace apto para filtros de seguridad, enrutamiento y validación en pipelines de producción. Existe además un modelo compañero más pequeño, Sav-0.8B, diseñado para una cascada automática que resuelve los casos fáciles con el modelo pequeño y deriva los difíciles al grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); el autor no detalla modificaciones estructurales |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal); directorio `merged/` con tokenizer, plantilla de chat y parametros de calibracion (~16 MiB) |

## Arquitectura y entrenamiento

Sav-4B parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.300 millones de parámetros. El autor no documenta en la información disponible la composición del dataset de ajuste fino, el número de tokens empleados ni si se aplicaron técnicas de RLHF o DPO; la model card solo indica que se trata de un ajuste fino supervisado orientado a decisión calibrada. La innovación declarada no está en la arquitectura del backbone, sino en el procedimiento de calibración posterior: el modelo devuelve probabilidades que se corrigen mediante parámetros de calibración empaquetados aparte, de modo que la confianza declarada se aproxima a la precisión observada (ECE de 0,057 en JevBench-231).

El modo de inferencia es igualmente distintivo: en lugar de generar una respuesta token a token, evalúa las opciones candidatas (sí/no, alternativas de elección múltiple o valores numéricos) y produce una distribución de probabilidad sobre ellas en un único forward pass. Esto elimina la varianza de la decodificación autoregresiva y reduce la latencia de forma drástica, a costa de restringir el modelo a preguntas cerradas y predefinidas.

## Capacidades

- Clasificación binaria sí/no sobre preguntas formuladas de forma estructurada.
- Elección múltiple entre un conjunto finito de opciones proporcionadas por el usuario.
- Puntuación numérica (Score) con salida de probabilidad calibrada.
- Calibración explícita de la confianza: las probabilidades devueltas son comparables con frecuencias empíricas.
- Clasificación de seguridad en japonés, con 98,3 % de acierto y 0,0 % de falsos positivos en el conjunto Safety-JA de 60 ítems.
- Integración con llama.cpp mediante servidor compatible con endpoints, según los tags del repositorio.
- Modo cascada con Sav-0.8B para enrutar consultas fáciles al modelo pequeño.
- Soporte multilingüe limitado a inglés y japonés.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Filtro de seguridad en producción: el modelo evalúa si una entrada cumple o no una política concreta y devuelve una probabilidad calibrada; el 0,0 % de falsos positivos en Safety-JA lo hace adecuado para no bloquear contenido legítimo en japonés.
- Enrutamiento de consultas: dado un ticket o mensaje, decide a qué cola, modelo o pipeline derivarlo mediante una pregunta de elección múltiple, con latencia de ~148 ms que permite hacerlo en línea.
- Moderación de contenido en inglés y japonés: clasificación binaria de textos de usuario antes de publicarlos, usando el umbral de probabilidad como control operativo ajustable.
- Validación de respuestas de otro LLM: comprobar si una respuesta generada satisface un criterio (por ejemplo, si cita una fuente o si responde a la pregunta) mediante una decisión sí/no calibrada.
- Extracción de señales numéricas: asignar una puntuación de relevancia o calidad a documentos en un pipeline de búsqueda o ranking, aprovechando la salida Score.
- Puerta de calidad en cascada: desplegar Sav-0.8B para la mayoría de decisiones y derivar al 4B solo los casos con probabilidad cercana al umbral, reduciendo coste de cómputo manteniendo la precisión del modelo grande.
- Clasificación por lotes en CPU o GPU de gama baja: con la cuantización Q4_K_M (2,69 GB) cabe en 4 GB de VRAM y permite procesar grandes volúmenes de decisiones sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | Sav-4B (Q8_0) |
|---|---|
| JevBench-231 Accuracy | 84,0 % (ECE 0,057) |
| Safety-JA (60 items) | 98,3 % (0,0 % false positive rate) |
| Latencia P50 (GPU local) | ~148 ms |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos de decisión.

## Requisitos de hardware

- VRAM estimada según cuantización: Q8_0 requiere 8 GB o más (4,40 GB de pesos); Q6_K, 6 GB o más (3,40 GB); Q5_K_M, 6 GB (3,03 GB); Q4_K_M, 4 GB o más (2,69 GB).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM según la cuantización elegida; el autor no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 4 GB y con Q8_0 en tarjetas de 8 GB o más.
- Despliegue: llama.cpp mediante el servidor incluido en el repositorio (script `setup_llama_server.sh`), con endpoints compatibles; el cliente Python `SavClient` facilita la integración.
- Latencia: ~148 ms P50 en GPU local con Q8_0, según la model card. No se documenta throughput en tokens por segundo, ya que el modelo no genera texto secuencial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sav-4B | 4,33 B | no disponible | Decisión calibrada en un paso | Apache-2.0 | GGUF en Hugging Face |
| Sav-0.8B | no disponible | no disponible | Decisión calibrada, modelo compañero de cascada | no disponible | Hugging Face (sahenjp/Sav-0.8B) |
| Qwen/Qwen3.5-4B | ~4 B (modelo base) | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de decisión calibrada en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para preguntas cerradas (sí/no, elección múltiple, score numérico); no es un generador de texto libre ni un asistente conversacional.
- Solo soporta inglés y japonés; no hay evidencia de rendimiento en castellano.
- La ventana de contexto no está documentada, lo que impide planificar entradas largas con garantías.
- Los benchmarks reportados (JevBench-231, Safety-JA) son conjuntos propios o de nicho; no hay validación independiente publicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la adopción comunitaria y el mantenimiento a largo plazo no están contrastados.
- Riesgo de alucinación estructural: al forzar una distribución sobre opciones predefinidas, el modelo siempre devuelve una probabilidad, incluso ante entradas ambiguas o fuera de distribución; el umbral debe calibrarse por caso de uso.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B antes de un despliegue comercial.
- La calibración se validó en los conjuntos indicados; puede degradarse con dominios, idiomas o formatos de pregunta distintos de los de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/Sav-4B
- Modelo compañero Sav-0.8B: https://huggingface.co/sahenjp/Sav-0.8B
- Repositorio de código y servidor API: https://github.com/sahenjp/sav
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
