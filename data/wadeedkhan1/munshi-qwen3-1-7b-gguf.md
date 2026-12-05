# wadeedkhan1/munshi-qwen3-1.7b-gguf

## Resumen

Munshi es un ajuste fino de Qwen3-1.7B especializado en una única tarea: convertir un mensaje corto en roman urdu (urdu escrito con alfabeto latino) en una entrada JSON de libro de contabilidad para pequeños comercios de Pakistán. Lo desarrolla wadeedkhan1 en el contexto del Qwen Local Hackathon 2026, y forma parte de la aplicación Munshi, un asistente de contabilidad offline. El modelo no calcula saldos ni toma decisiones: solo extrae campos estructurados (tipo de operación, contraparte, artículo, cantidad, unidad e importe) que el código de la aplicación almacena y procesa.

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros, y se ha afinado con QLoRA (rango 16, alpha 32) sobre una base cuantizada a 4 bits usando Unsloth y TRL SFTTrainer. El resultado se distribuye principalmente como GGUF Q4_K_M de 1,1 GB, pensado para ejecutarse en local con Ollama o llama.cpp en hardware modesto (el entrenamiento se hizo en una RTX 5060 de 8 GB en 21 minutos).

Su relevancia es acotada pero clara: demuestra que un modelo de 1,7B puede superar a modelos genéricos más grandes en una tarea de extracción de dominio muy específico, con latencias de alrededor de 2,3 segundos por petición en una GPU de consumo. La ventana de contexto no está documentada en la información disponible; el entrenamiento usó una longitud máxima de secuencia de 1024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con QLoRA |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrenamiento con max sequence length 1024) |
| Tipos de cuantización | Q4_K_M (GGUF); adaptador LoRA en 4 bits |
| Idiomas soportados | ur (roman urdu) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (adapter/) |

## Arquitectura y entrenamiento

La base es Qwen3-1.7B, un transformer denso. El ajuste se realizó con QLoRA sobre `unsloth/Qwen3-1.7B-unsloth-bnb-4bit` mediante Unsloth y TRL SFTTrainer, con rango 16, alpha 32, learning rate 2e-4 con decaimiento lineal, 3 épocas (1125 pasos), longitud máxima de secuencia 1024, batch size 1, acumulación de gradiente 4 y semilla 42. El entrenamiento se ejecutó en una NVIDIA RTX 5060 de 8 GB bajo WSL2 y duró 21 minutos (1265 s). La pérdida final de entrenamiento fue 0,068; la de validación, 0,110 tras la primera época y 0,097 tras la tercera. La exportación se hizo a GGUF Q4_K_M.

Los datos son sintéticos, generados con `generate_dataset.py` (semilla 42): 1500 ejemplos de entrenamiento, 150 de validación y 150 de evaluación, en formato chat. Los mensajes varían ortografía (`chawal`/`chawl`), unidades (`kilo`, `darjan`, `bori`), formas de expresar importes (`dedh hazar`, `5k`, `10,000`), mayúsculas y palabras de relleno. El conjunto de evaluación sintético usa nombres, artículos y formulaciones reservados, aunque algunas filas reutilizan formulaciones de entrenamiento y el vocabulario compartido de gastos, por lo que no es completamente fuera de distribución. Además existe un conjunto de evaluación real escrito a mano con 50 mensajes (15 udhaar, 11 payment, 9 sale, 8 expense, 7 purchase) que no aparecen en entrenamiento ni validación.

## Capacidades

- Extracción de entidades y estructuración a JSON: convierte un mensaje en roman urdu en un objeto con exactamente seis claves (`type`, `party`, `item`, `qty`, `unit`, `amount`).
- Clasificación de tipo de operación entre cinco categorías: `udhaar` (crédito), `payment`, `sale`, `purchase` y `expense`.
- Normalización de unidades a un conjunto cerrado: kg, litre, packet, dozen, bori, piece.
- Manejo de variación ortográfica, de formato numérico y de expresiones coloquiales de importes en rupias.
- Salida JSON válida de forma consistente: 150/150 y 50/50 en los conjuntos de evaluación.
- Ejecución local offline mediante Ollama o llama.cpp, con soporte de `"format": "json"` y `"think": false`.
- No soporta tool calling, agentes multi-paso, visión, audio ni razonamiento general; su alcance es exclusivamente la extracción de una entrada de libro.

## Casos de uso

- Contabilidad de crédito en pequeños comercios: el tendero escribe "Ahmed ko 5 kilo chawal udhaar diye" y el modelo devuelve la entrada `udhaar` con contraparte, artículo, cantidad y unidad, que la aplicación guarda y usa para calcular saldos pendientes.
- Registro de pagos de clientes: mensajes como el abono de una cantidad se convierten en entradas `payment` con importe en rupias, lo que permite conciliar deudas sin que el comerciante maneje hojas de cálculo.
- Registro de ventas al contado: la extracción del tipo `sale`, artículo, cantidad e importe permite construir un histórico de ventas diarias a partir de mensajes informales.
- Control de compras a proveedores: las entradas `purchase` capturan proveedor, artículo y cantidad para reponer stock y comparar precios entre proveedores.
- Registro de gastos del negocio: el modelo clasifica gastos en un vocabulario cerrado de ocho tipos, lo que facilita informes de gastos sin categorización manual.
- Asistente offline en hardware de bajo coste: al ejecutarse con Ollama sobre un GGUF Q4_K_M de 1,1 GB, cabe en equipos con GPU de 8 GB o incluso en CPU, lo que encaja con comercios sin conectividad fiable.
- Prototipado de pipelines de extracción de dominio: sirve como referencia de cómo un ajuste QLoRA pequeño y barato (21 minutos en una GPU de consumo) puede especializar un modelo de 1,7B para una tarea de extracción con formato fijo.

## Benchmarks y rendimiento

Resultados de `evaluate.py` con temperatura 0 y Ollama; coincidencia exacta significa acertar los seis campos.

| Modelo | Conjunto | Coincidencia exacta | JSON válido | Por campo (type / party / item / qty / unit / amount) | Latencia media |
|---|---|---|---|---|---|
| qwen3:1.7b (base) | sintético (150) | 9/150 (6 %) | 150/150 | 49 / 53 / 30 / 54 / 53 / 75 % | 2,25 s |
| Munshi | sintético (150) | 94/150 (63 %) | 150/150 | 81 / 91 / 79 / 91 / 91 / 96 % | 2,24 s |
| qwen3:1.7b (base) | real (50) | 16/50 (32 %) | 50/50 | 64 / 64 / 64 / 60 / 72 / 82 % | 2,25 s |
| Munshi | real (50) | 34/50 (68 %) | 50/50 | 86 / 98 / 90 / 92 / 94 / 94 % | 2,35 s |
| qwen2.5:7b (sin ajuste) | sintético (150) | 46/150 (31 %) | 150/150 | 89 / 91 / 48 / 94 / 86 / 86 % | 2,72 s |
| qwen2.5:7b (sin ajuste) | real (50) | 31/50 (62 %) | 50/50 | 76 / 96 / 86 / 94 / 90 / 90 % | 2,62 s |
| llama3.2:3b (sin ajuste) | sintético (150) | 5/150 (3 %) | 150/150 | 61 / 57 / 34 / 66 / 49 / 71 % | 2,39 s |
| llama3.2:3b (sin ajuste) | real (50) | 3/50 (6 %) | 50/50 | 52 / 64 / 64 / 66 / 52 / 76 % | 2,33 s |

El error más frecuente es predecir un `payment` de cliente como `udhaar` (12/150 en sintético y 4/50 en real), normalmente con formulaciones ausentes del entrenamiento. La evaluación se hizo con una RTX 5060 de 8 GB, Ollama 0.40.18 y el GGUF Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5-2 GB con el GGUF Q4_K_M de 1,1 GB, más overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el autor evaluó y entrenó en una RTX 5060 de 8 GB. Funciona también en CPU mediante llama.cpp u Ollama.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 5060 y equivalentes; también en equipos integrados con suficiente RAM.
- Opciones de despliegue: Ollama (con el `Modelfile` del repositorio, que incorpora el system prompt), llama.cpp, y el adaptador LoRA sobre la base Qwen3-1.7B con transformers/Unsloth.
- Latencia y throughput: latencia media de 2,24-2,35 s por petición en la RTX 5060 según el conjunto de evaluación. No se han publicado cifras de throughput (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Coincidencia exacta (real, 50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Munshi (Qwen3-1.7B + QLoRA) | 1,72B | no disponible | 68 % | no disponible | GGUF y LoRA en Hugging Face |
| Qwen3-1.7B base | 1,72B | no disponible | 32 % | no disponible | Hugging Face |
| Qwen2.5-7B sin ajuste | 7B | no disponible | 62 % | no disponible | Hugging Face |
| Llama 3.2 3B sin ajuste | 3B | no disponible | 6 % | no disponible | Hugging Face |

La comparación relevante es que Munshi, con 1,72B parámetros, supera en coincidencia exacta a Qwen2.5-7B sin ajuste (68 % frente a 62 % en el conjunto real) y queda muy por encima de Llama 3.2 3B (6 %), con una latencia menor. La ventaja procede de la especialización en el dominio, no de la escala.

## Limitaciones y advertencias

- Entrenado con datos sintéticos y un vocabulario muy reducido: 25 nombres, 12 artículos, 6 unidades y 8 tipos de gasto. Mensajes reales con otros artículos, varios artículos por mensaje o urdu en alfabeto árabe quedan fuera de alcance.
- Todas las ventas del entrenamiento usan el verbo masculino "becha" y llevan precio; una venta con "bechi"/"beche" o sin precio (por ejemplo, "5 kilo cheeni bechi") puede clasificarse erróneamente como `purchase`.
- El modelo exige el system prompt exacto del entrenamiento; sin él (por ejemplo, en una aplicación de chat que no envía mensaje de sistema) no genera entradas de libro. El `Modelfile` del repositorio lo incorpora.
- No debe usarse para aritmética, cálculo de saldos, adivinar precios ausentes ni como asesoramiento financiero o legal; la aplicación exige confirmación humana de cada entrada antes de guardarla.
- Riesgo de alucinación en campos como `item` o `amount` cuando el mensaje es ambiguo o usa formulaciones no vistas; el error más común es confundir `payment` con `udhaar`.
- La licencia no está declarada en la información disponible, por lo que el uso comercial no puede verificarse; conviene contactar con el autor antes de desplegarlo en producción.
- El conjunto de evaluación sintético no es completamente fuera de distribución, ya que comparte formulaciones y vocabulario de gastos con el entrenamiento; los resultados reales deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wadeedkhan1/munshi-qwen3-1.7b-gguf
- Repositorio del proyecto Munshi: https://github.com/wadeedkhan1/munshi
- Dataset: https://github.com/wadeedkhan1/munshi/tree/master/data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Base cuantizada usada para el ajuste: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
