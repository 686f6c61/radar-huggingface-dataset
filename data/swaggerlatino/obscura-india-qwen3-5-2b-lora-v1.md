# swaggerlatino/obscura-india-qwen3.5-2b-lora-v1

## Resumen

obscura-india-qwen3.5-2b-lora-v1 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario swaggerlatino, especializado en la detección y extracción de datos personales de India (PII) en textos que mezclan inglés e hindi (hinglish) y escritura devanagari. El modelo devuelve una lista JSON corta con los datos personales encontrados, cubriendo etiquetas como AADHAAR, PAN, PHONE, EMAIL, UPI, ACCOUNT, CARD, OTP, NAME, ADDRESS, DOB, CVV y EXPIRY.

El adaptador está pensado para ejecutarse junto a reglas y validadores de checksum, nunca de forma aislada. El modelo no reescribe el texto: solo lista fragmentos que deben aparecer literalmente en la entrada, lo que permite que el código verifique cada coincidencia con validadores como Verhoeff, Luhn o el patrón PAN antes de aceptarla. Esta arquitectura híbrida (reglas más modelo) es lo que da sentido a la ficha.

Los pesos publicados son un adaptador de 0,1 GB (r=32, alpha=64, todas las proyecciones de atención y MLP), con licencia Apache 2.0 y entrenado con la herramienta AutoScientist de Adaption sobre 12.979 filas sintéticas construidas a partir de 1.635 plantillas. Es relevante porque aborda un dominio muy concreto (PII india en hinglish) con un modelo de 2B parámetros que cabe en GPU de consumo, y porque publica una evaluación honesta frente a alternativas como Presidio o el filtro de privacidad de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-2B (r=32, alpha=64, todas las proyecciones de atencion y MLP) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3.5-2B (2B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi); textos hinglish y devanagari |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer de 2B parámetros. El LoRA tiene rango 32, alpha 64 y se aplica a todas las proyecciones de atención y MLP. El adaptador se puede fusionar con el modelo base mediante `merge_and_unload()` de PEFT, y el tokenizador se carga desde el propio repositorio del adaptador. La model card indica que el adaptador se entrenó contra la misma arquitectura publicada como Qwen/Qwen3.5-2B, cuyo config referencia un espejo (togethercomputer/Qwen3.5-2B).

El entrenamiento usó el conjunto Hinglish PII de obscura-india: 12.979 filas sintéticas generadas a partir de 1.635 plantillas escritas con Adaption Invent y rellenadas localmente con datos falsos que pasan los checksums correspondientes. El método fue AutoScientist de Adaption en formato instrucción, con 3 iteraciones y unas 105 minutos de cómputo. El jurado propio de Adaption otorgó un win rate del 55,0% frente al modelo base, métrica del proveedor y no accuracy del proyecto. Una v2 con 35.176 filas y 2.793 plantillas más difíciles rindió peor en el test congelado, por lo que se publicó y sirve la v1.

## Capacidades

- Extracción de PII india en formato JSON: devuelve una lista de objetos `{type, text}` con las etiquetas AADHAAR, PAN, PHONE, EMAIL, UPI, ACCOUNT, CARD, OTP, NAME, ADDRESS, DOB, CVV y EXPIRY.
- Manejo de texto hinglish y devanagari: el ejemplo de la model card mezcla inglés, hindi romanizado y escritura devanagari en una misma frase.
- Discriminación de señuelos: en el ejemplo, un identificador de pedido que pasa el checksum de Aadhaar no se lista como PII.
- No reescritura del texto: el modelo solo lista fragmentos literales de la entrada, lo que permite verificación exacta por código.
- Integración con reglas y validadores: diseñado para ejecutarse junto a regex y validadores de checksum (Verhoeff, Luhn, patrón PAN).
- Modo sin razonamiento: la plantilla de chat se usa con `enable_thinking=False`.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Redacción de PII en tickets de soporte: el adaptador lista los datos personales de un ticket hinglish y el código los enmascara antes de almacenarlo o enviarlo a un tercero; encaja porque el modelo no reescribe el texto y las reglas validan los identificadores estructurados.
- Cumplimiento y auditoría de logs: procesar logs de aplicaciones con mezcla de inglés e hindi para localizar Aadhaar, PAN, teléfonos y correos, con verificación posterior por validadores de checksum.
- Anonimización previa a entrenamiento: filtrar datasets internos con texto indio antes de usarlos para fine-tuning, apoyándose en la salida JSON para sustituir solo los fragmentos verificados.
- Puerta de privacidad en gateways compatibles con OpenAI: el proyecto obscura-india expone un gateway OpenAI-compatible que intercepta peticiones y aplica reglas más adaptador antes de reenviarlas al modelo de destino.
- Aplicación de escritorio de privacidad: el adaptador alimenta la app de escritorio de obscura-india para revisar texto local antes de compartirlo.
- Detección de nombres, direcciones y fechas de nacimiento: donde las reglas no llegan, el modelo decide estas categorías no estructuradas, con la limitación documentada de que pierde un 6,3% de nombres.
- Clasificación de números ambiguos: el modelo resuelve números que las reglas no pueden decidir, siempre que el código verifique que el fragmento aparece literalmente en la entrada.

## Benchmarks y rendimiento

Evaluación sobre un benchmark congelado de PII hinglish: 300 textos, 698 valores plantados y 324 señuelos, nunca usados en entrenamiento. Los números provienen del `ml/eval.py` del proyecto (`data/results.json`).

| Sistema | Valores visibles | Señuelos ocultos | Texto intacto | Latencia p50 |
|---|---|---|---|---|
| Reglas + este adaptador (L4 GPU, HTTP) | 2,9% | 6,5% | 99,0% | 3,0 s |
| Este adaptador solo | 6,5% | 1,5% | 99,8% | 2,9 s |
| Qwen3.5-2B sin fine-tuning | 100% | 0% | 100% | 6,1 s |
| Solo reglas | 42,5% | 4,9% | 99,2% | <1 ms |
| Filtro de privacidad de OpenAI (CPU) | 12,0% | 88,3% | 80,9% | 231 ms |
| Presidio + reconocedores de India (CPU) | 33,8% | 54,9% | 80,2% | 9 ms |

Con las reglas, los valores visibles por etiqueta son: NAME 6,3%, PHONE 2,6%, ADDRESS 1,9%, EXPIRY 6,7%; el resto de etiquetas, 0%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 2B parámetros, por lo que en bfloat16 requiere del orden de 4-5 GB y en cuantizaciones de 4 bits del orden de 1,5-2 GB (estimación a partir del tamaño del modelo base, no publicada por el autor).
- GPU recomendadas: el proyecto sirve el modelo en una GPU L4 según la tabla de evaluación; cabe en GPU de consumo por el tamaño del modelo base.
- CPU: el autor advierte que es lento en CPU; obscura-india sirve en GPU y cae a las reglas tras 8 segundos.
- Opciones de despliegue: PEFT + transformers (ejemplo de la model card), con `merge_and_unload()`; el proyecto incluye `deploy/modal_app.py` para despliegue en Modal.
- Latencia: 2,9 s p50 para el adaptador solo y 3,0 s p50 para reglas más adaptador sobre L4 vía HTTP, con `max_new_tokens=128` y decodificación greedy.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obscura-india-qwen3.5-2b-lora-v1 | 2B (base) + LoRA r=32 | No disponible | PII india hinglish, salida JSON | Apache 2.0 | Hugging Face, 2 descargas |
| Presidio + reconocedores de India | No aplica (reglas) | No aplica | PII por reglas y reconocedores | Open source (MIT) | Ampliamente disponible |
| Filtro de privacidad de OpenAI | No disponible | No disponible | PII genérica | No disponible | Producto de OpenAI |
| Qwen3.5-2B sin fine-tuning | 2B | No disponible | Modelo general | No disponible | Hugging Face |

En el benchmark del proyecto, reglas más adaptador deja visible un 2,9% de los valores frente al 12,0% del filtro de OpenAI y el 33,8% de Presidio, aunque con latencias muy superiores (3,0 s frente a 231 ms y 9 ms). Presidio y el filtro de OpenAI ocultan más señuelos (54,9% y 88,3%) que reglas más adaptador (6,5%), un compromiso relevante según el caso de uso.

## Limitaciones y advertencias

- Es lento en CPU; el proyecto lo sirve en GPU y cae a las reglas tras 8 segundos.
- Pierde algunos nombres (6,3% visibles con las reglas) y trunca algunas direcciones.
- Solo cubre hindi como lengua índica; no maneja números escritos con palabras.
- Entrenado solo con texto sintético generado por LLM, más limpio que tickets y logs reales.
- Es una ayuda a la detección, no una herramienta de cumplimiento; no debe usarse como única salvaguarda.
- El modelo no reescribe el texto, pero su salida debe verificarse siempre contra la entrada y los validadores de checksum.
- Riesgo de alucinación en la lista JSON si se usa sin la capa de verificación por código.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe revisarse por separado.
- Solo 2 descargas y 0 likes en el momento de la consulta; tracción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/swaggerlatino/obscura-india-qwen3.5-2b-lora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/devesh-narang/obscura-india
- Demo en vivo: https://obscura-india.onrender.com
