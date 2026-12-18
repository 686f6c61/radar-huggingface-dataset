# Thaneesh22/KiranaKhata-4B

## Resumen

KiranaKhata-4B es un modelo de lenguaje de 4.000 millones de parámetros especializado en la extracción estructurada de registros contables a partir de notas y transcripciones de voz de tenderos de ultramarinos (*kirana*) en la India. Lo desarrolla Thaneesh V mediante la plataforma Adaption Labs, dentro de la Adaptive Intelligence Challenge, y parte del modelo base Qwen/Qwen3-4B-Base con licencia Apache 2.0.

El modelo resuelve un problema concreto: convertir enunciados desordenados y con mezcla de idiomas (kannada romanizado, hindi e inglés, también conocido como hinglish) en arrays JSON de seis claves (`customer`, `item`, `quantity`, `unit`, `amount`, `type`) que representan transacciones de tipo `cash`, `udhaar` (crédito) o `jama` (pago recibido). Es relevante porque los pequeños comercios indios registran sus cuentas en papel o de viva voz, y automatizar esa digitalización requiere modelos capaces de manejar code-switching, palabras numéricas locales (*ondu*, *eradu*, *aadha*, *paav*) y pedidos con múltiples artículos.

Se trata de un ajuste fino supervisado sobre Qwen3-4B-Base, con un dataset semilla de 800 filas ampliado a 1.802 ejemplos de entrenamiento. El autor reporta una tasa de victoria del 81,0 % frente al 19,0 % del modelo base en el benchmark AutoScientist de Adaption Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Base) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), kannada (kn), hindi (hi); incluye mezcla code-switched hinglish y kannada romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Base, un modelo denso de 4.000 millones de parámetros. El ajuste fino se realizó mediante Adaption Labs con un run identificado como `adaption_qwen3_4b_base_kirana_khata_clean_800_r_88709c25`, durante 3 épocas y 69 pasos, con una pérdida de evaluación final de 1,343.

El dataset de entrenamiento parte de 800 filas semilla con enunciados de tenderos en kannada-hindi-inglés romanizado emparejados con arrays JSON estrictos. Posteriormente se aplicó una expansión adaptativa de datos hasta alcanzar 1.802 ejemplos, mezclando enunciados del dominio con instrucciones de replay de dominio general para mitigar el olvido catastrófico y reforzar el formato JSON estricto. El dataset cubre tres tipos de transacción (`cash`, `udhaar`, `jama`), palabras numéricas locales (*ondu* = 1, *eradu* = 2, *mooru* = 3, *aadha* = 0,5, *paav* = 0,25), pedidos con múltiples artículos que deben dividirse en filas JSON separadas y campos ausentes representados como `null`. No se detalla en la información disponible si se emplearon técnicas de RLHF, DPO u otras etapas de alineación adicionales.

## Capacidades

- Generación de texto y extracción estructurada de información en formato JSON con un esquema fijo de seis claves.
- Procesamiento de lenguaje code-switched: kannada romanizado, hindi e inglés mezclados en una misma frase.
- Interpretación de palabras numéricas locales del sur de la India (*ondu*, *eradu*, *mooru*, *aadha*, *paav*).
- Segmentación de enunciados con múltiples artículos en filas JSON independientes.
- Manejo de campos ausentes mediante valores `null` (por ejemplo, importe no mencionado o nombre de cliente omitido).
- Clasificación de transacciones en tres categorías: efectivo (`cash`), crédito (`udhaar`) y pago recibido (`jama`).
- Salida compatible con pipelines de extracción JSON y con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Digitalización de libros de cuentas de ultramarinos: el modelo recibe una transcripción de voz o una nota manuscrita transcrita como "Ramesh ko do kilo cheeni udhaar" y devuelve un array JSON con cliente, artículo, cantidad, unidad, importe y tipo de transacción, listo para insertarse en una base de datos o en una hoja de cálculo.
- Aplicaciones móviles para tenderos: integrado en una app de facturación para pequeños comercios, el modelo permite al tendero dictar una venta o un pago y obtener el registro contable estructurado sin teclear campos manualmente.
- Conciliación de créditos y pagos: al distinguir entre `udhaar` (crédito concedido) y `jama` (pago recibido), el modelo facilita el cálculo automático de saldos pendientes por cliente a partir de notas acumuladas.
- Extracción de pedidos con varios artículos: cuando un cliente pide varios productos en una sola frase, el modelo divide la entrada en filas JSON separadas, lo que simplifica el inventariado y la facturación por línea.
- Análisis de datos de comercio minorista: los registros JSON generados pueden agregarse para obtener estadísticas de productos más vendidos, volumen de crédito por cliente o distribución de tipos de transacción.
- Integración en pipelines de automatización de back-office: la salida JSON estricta permite conectar el modelo a sistemas de contabilidad o ERP mediante parsers sin necesidad de post-procesado complejo.
- Soporte multilingüe en atención al cliente: el modelo puede interpretar mensajes de clientes en hinglish o kannada romanizado para convertirlos en registros normalizados que alimenten sistemas de seguimiento de pedidos.

## Benchmarks y rendimiento

El autor reporta resultados del benchmark AutoScientist de Adaption Labs, comparando el modelo ajustado con el modelo base sin entrenar:

| Modelo | Tasa de victoria AutoScientist | Ganancia sobre el baseline |
|---|---|---|
| Qwen/Qwen3-4B-Base (baseline sin entrenar) | 19,0 % | — |
| KiranaKhata-4B (`_88709c25`) | 81,0 % | +62,0 puntos porcentuales |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La pérdida de evaluación final del entrenamiento fue de 1,343 tras 3 épocas y 69 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 8 GB para los 4.000 millones de parámetros, más overhead de activaciones y contexto.
- En cuantización de 8 bits: aproximadamente 4-5 GB de VRAM; en 4 bits: aproximadamente 2,5-3 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados por el autor.
- GPU recomendadas para producción: NVIDIA A100, H100 o L40S para despliegues con concurrencia; RTX 4090 o RTX 3090 para inferencia de baja latencia en un único usuario.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16, y en tarjetas de 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se confirma soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KiranaKhata-4B | 4B | No disponible | 81,0 % win rate AutoScientist frente a Qwen3-4B-Base | Apache 2.0 | Hugging Face (67 descargas) |
| Qwen/Qwen3-4B-Base | 4B | No disponible en la información | 19,0 % win rate en el mismo benchmark | Apache 2.0 | Hugging Face |
| Otros modelos de extracción JSON multilingüe para el dominio kirana | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible se limita al modelo base Qwen3-4B-Base, sobre el que KiranaKhata-4B obtiene una ventaja de 62 puntos porcentuales en la tarea específica de extracción de registros. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (extracción estructurada multilingüe para comercio minorista indio).

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (registros de ultramarinos kirana en kannada-hindi-inglés romanizado); su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al de un modelo generalista.
- El ajuste fino sobre un dataset pequeño (1.802 ejemplos) puede provocar sobreajuste a los patrones del dataset y escasa generalización a vocabulario, nombres de productos o estructuras de frase no vistas durante el entrenamiento.
- Riesgo de alucinación en campos numéricos e importes: el modelo podría inventar cantidades o precios cuando la entrada sea ambigua o incompleta, aunque el esquema contempla `null` para campos ausentes.
- No se documentan evaluaciones de sesgo ni de robustez frente a entradas adversariales o malformadas.
- La longitud de contexto no está especificada, por lo que no se puede garantizar el manejo de notas o transcripciones largas.
- El modelo solo cubre tres idiomas (en, kn, hi) y en particular variantes romanizadas; no se ha evaluado en escritura kannada o devanagari nativa.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye como ajuste experimental de un challenge, con solo 67 descargas y sin validación externa conocida; para producción se recomienda evaluar exhaustivamente con datos propios.
- No se confirma soporte de cuantizaciones GGUF ni de formatos de despliegue ligeros como Ollama, lo que puede limitar su uso en entornos locales sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thaneesh22/KiranaKhata-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset: https://huggingface.co/datasets/Thaneesh22/Kirana-khata-multilingual-800
- Aplicación interactiva (Ledger Extraction Studio): https://my-app-rbhgsf.adaptionlabs.app
