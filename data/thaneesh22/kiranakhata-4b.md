# Thaneesh22/KiranaKhata-4B

## Resumen

KiranaKhata-4B es un modelo de lenguaje de 4.000 millones de parametros derivado de `Qwen/Qwen3-4B-Base` mediante ajuste fino supervisado, desarrollado por Thaneesh V en el marco del programa Adaption Labs / Adaptive Intelligence Challenge. Su proposito es convertir notas y transcripciones de voz desordenadas de tenderos de barrio (kirana) en una mezcla de codigos romanizada de kannada, hindi e ingles (hinglish) en entradas de libro contable estructuradas en JSON con seis claves fijas: `customer`, `item`, `quantity`, `unit`, `amount` y `type`.

El modelo resuelve un problema muy concreto de digitalizacion del comercio minorista informal en la India: pasar de anotaciones manuscritas o habladas, con palabras numericas locales (*ondu*, *eradu*, *mooru*, *aadha*, *paav*), transacciones a credito (*udhaar*), pagos recibidos (*jama*) y pedidos con varios articulos, a un formato consumible por software de gestion. Es relevante porque demuestra un caso de adaptacion de dominio sobre un modelo base abierto pequeno, con un dataset curado de 800 filas ampliado a 1.802 ejemplos de entrenamiento.

El modelo tiene licencia Apache 2.0, se distribuye en formato safetensors para la libreria `transformers` y esta etiquetado como compatible con Text Generation Inference y endpoints. El repositorio ocupa 0,1 GB, lo que corresponde a pesos cuantizados o a un subconjunto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo de 0,1 GB sugiere pesos de baja precision, pero no se especifica el esquema) |
| Idiomas soportados | Ingles (`en`), kannada (`kn`), hindi (`hi`), con mezcla romanizada tipo hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

KiranaKhata-4B parte del modelo base `Qwen/Qwen3-4B-Base`, un transformer decoder-only de 4.000 millones de parametros de la familia Qwen3. Sobre el se aplico un ajuste fino de dominio dentro de la plataforma Adaption Labs (ejecucion `adaption_qwen3_4b_base_kirana_khata_clean_800_r_88709c25`), con 3 epocas, 69 pasos y una perdida final de evaluacion de 1,343.

El dataset original consta de 800 filas curadas de enunciados de libro contable kirana en kannada-hindi-ingles romanizado, emparejados con arrays JSON estrictos. Cubre tres tipos de transaccion (`cash`, `udhaar` para credito y `jama` para pago recibido), palabras numericas locales (*ondu* = 1, *eradu* = 2, *mooru* = 3, *aadha* = 0,5, *paav* = 0,25) y enunciados con varios articulos o pagos divididos, que deben separarse en filas JSON independientes. Los valores ausentes (precio o nombre de cliente) se codifican como `null`.

La expansion adaptativa de datos amplio el conjunto de 800 a 1.802 ejemplos de entrenamiento, mezclando enunciados del dominio con instrucciones generales de replay para mitigar el olvido catastrofico y reforzar el cumplimiento estricto del formato JSON.

## Capacidades

- Extraccion estructurada: convierte texto libre en un array JSON de objetos con las seis claves del esquema (`customer`, `item`, `quantity`, `unit`, `amount`, `type`).
- Comprension de texto code-mixed: maneja enunciados en kannada, hindi e ingles romanizados, incluidos prestamos y palabras numericas locales.
- Clasificacion de transacciones contables: distingue `cash`, `udhaar` (credito) y `jama` (pago recibido).
- Descomposicion de pedidos multiples: genera una entrada JSON por articulo cuando el enunciado menciona varios productos.
- Manejo de campos ausentes: emite `null` cuando falta el importe o el nombre del cliente.
- Normalizacion de unidades y cantidades: interpreta palabras numericas locales y las convierte a valores numericos.
- Generacion de texto general: al derivar de un modelo base de 4B, conserva capacidad generativa general, aunque el ajuste esta orientado a la tarea de extraccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Digitalizacion de libros de fiado en tiendas de barrio: el modelo recibe una frase como la transcripcion de una nota del tendero y devuelve las filas JSON listas para insertarse en una base de datos de clientes y deudas, eliminando la transcripcion manual.
- Integracion con asistentes de voz para comercio minorista: en un pipeline de reconocimiento de voz a texto, la salida se pasa directamente a KiranaKhata-4B para obtener el registro contable estructurado de cada venta o pago.
- Conciliacion de creditos y pagos: al distinguir `udhaar` de `jama`, permite actualizar automaticamente el saldo pendiente de cada cliente a partir de enunciados hablados.
- Normalizacion de inventario y ventas para analitica: las entradas JSON con `item`, `quantity` y `unit` alimentan informes de productos mas vendidos y control de stock.
- Extraccion de datos en entornos multilingues: util en aplicaciones de fintech o microcredito que operan en zonas donde los comerciantes alternan kannada, hindi e ingles en una misma frase.
- Generacion de conjuntos de datos sinteticos de dominio: el modelo puede usarse para etiquetar o ampliar corpus de enunciados kirana con su representacion JSON, apoyando el entrenamiento de otros sistemas.
- Procesamiento por lotes de notas historicas: permite convertir registros manuscritos transcritos de forma masiva a un formato tabular para auditoria o migracion de sistemas.

## Benchmarks y rendimiento

Evaluacion publicada en el benchmark AutoScientist de Adaption Labs, comparando el modelo ajustado con el base sin entrenar:

| Modelo | Tasa de victoria AutoScientist | Ganancia sobre el baseline |
|---|---|---|
| Qwen/Qwen3-4B-Base (baseline sin entrenar) | 19,0 % | — |
| KiranaKhata-4B (`_88709c25`) | 81,0 % | +62,0 puntos porcentuales |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La perdida final de evaluacion del ajuste fue de 1,343 tras 3 epocas y 69 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 4B en fp16 se situaria en torno a 8-10 GB; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estas cifras son estimaciones genericas para 4B, no datos publicados para este modelo.
- GPU recomendadas: no disponible. Por tamano, cabria en GPU de consumo como RTX 4090 (24 GB) en fp16 y en RTX 3090 o RTX 4080 con cuantizacion.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas segun cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: `transformers` (libreria declarada), Text Generation Inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KiranaKhata-4B | 4B | no disponible | Extraccion JSON de dominio kirana multilingue | Apache 2.0 | Hugging Face (375 descargas) |
| Qwen/Qwen3-4B-Base | 4B | no disponible en la informacion | Modelo base generalista | Apache 2.0 | Hugging Face |
| Alternativas de extraccion JSON multilingue de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el propio modelo base `Qwen/Qwen3-4B-Base`, frente al que KiranaKhata-4B obtiene una tasa de victoria del 81 % en el benchmark AutoScientist. No se dispone de datos de otros modelos de extraccion estructurada comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta especializado en notas de libro contable kirana; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion en campos ausentes: aunque el modelo esta entrenado para emitir `null`, podria inventar importes, nombres de cliente o articulos si el enunciado es ambiguo.
- Cobertura linguistica limitada: solo se documentan ingles, kannada y hindi romanizados; no hay evidencia de soporte para otras lenguas o para escritura nativa en devanagari o kannada.
- Longitud de contexto no especificada: no hay datos publicados sobre la ventana maxima, lo que dificulta planificar entradas largas o conversaciones multi-turno.
- Esquema rigido: la salida esta fijada a seis claves; cambios en el esquema requeririan reentrenamiento o postprocesado.
- Datos de entrenamiento pequenos: 1.802 ejemplos pueden no cubrir la variabilidad real de expresiones dialectales, abreviaturas o ruido de transcripcion.
- Sin datos de benchmarks estandar: no hay evaluaciones independientes de MMLU, HumanEval u otras, por lo que no se puede comparar su calidad general con otros modelos de 4B.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Base impone sus propios terminos, que deben revisarse.
- Repositorio de 0,1 GB: el peso real de los archivos sugiere pesos cuantizados o parciales; conviene verificar la integridad y el formato antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thaneesh22/KiranaKhata-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thaneesh22/Kirana-khata-multilingual-800
- Aplicacion interactiva (Ledger Extraction Studio): https://huggingface.co/spaces/Thaneesh22/Ledger-Extraction-Studio
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
