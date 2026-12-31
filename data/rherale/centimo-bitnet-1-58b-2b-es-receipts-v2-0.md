# RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0

## Resumen

Centimo-BitNet-1.58b-2B-ES-Receipts v2.0 es un ajuste fino (fine-tune) del modelo Microsoft BitNet b1.58 2B-4T centrado en el análisis de recibos y tickets españoles. El modelo está pensado para clasificar líneas de ticket en 15 categorías de producto y para detectar líneas no-producto (pies de pago como TARJETA, TOTAL o IVA) de forma independiente de la posición. Su entrenamiento se realizó exclusivamente con datos sintéticos a partir de un catálogo de 2.923 productos (1.623 de Open Food Facts España, 256 de Open Beauty Facts España y 1.044 escritos manualmente), sin datos privados ni tickets reales.

Es relevante porque demuestra el ajuste fino en formato ternario 1.58-bit distribuido como GGUF `TQ2_0` de solo 816,24 MB, con requisitos de memoria extremadamente bajos (llega a un envoltorio de 3 GB en un Redmi Note 5), lo que lo hace apto para despliegue en dispositivo (edge). Se distingue por un contrato de uso muy estricto (prompt de sistema exacto, formato `0:TEXT` y decodificación greedy determinista) y por un aviso crítico de ejecución: el GGUF declara `bitnet.hidden_activation = "relu2"`, pero las compilaciones estándar de llama.cpp ejecutan `SiLU` en su lugar, corrompiendo las salidas sin error, por lo que se requiere aplicar un parche antes de ejecutarlo.

La arquitectura del modelo base es compatible con transformers de tipo BitNet b1.58, con 2.412.820.480 parámetros de pesos completos según los metadatos del Hub y un formato de pesos ternario (valores en {-1, 0, +1}) cuantizado en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo BitNet b1.58 (activación `relu2`), ajustado fino sobre `microsoft/bitnet-b1.58-2B-4T-bf16` |
| Parametros totales | 2.412.820.480 (metadatos del Hub; pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de despliegue usa `-c 2048` |
| Tipos de cuantizacion | GGUF `TQ2_0` (tensores ternarios, 2.0625 bpw en 210 tensores; 2.71 bpw en el archivo completo con embeddings `Q6_K`) |
| Idiomas soportados | español (`es`) |
| Licencia | MIT (atribución del catálogo sintético a Open Food Facts / Open Beauty Facts bajo ODbL 1.0) |
| Formato de pesos | GGUF (archivo de 816,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/bitnet-b1.58-2B-4T-bf16`, un transformer con pesos ternarios (1.58 bits por peso) y activación `ReLU^2` (`relu2`). El ajuste fino utiliza el método SN-TLoRA (Scale-Normalized Ternary LoRA, `r=32`, `alpha=64`, 210 capas lineales, `lr=1.2e-3`) junto con Clamped Soft Crystallization (`beta: 0.65 -> 1.00`) durante 150 pasos con semilla canónica 42. El resultado presenta un 42,21 % de dispersión (sparsity) de ceros en los pesos ternarios y un 2,91 % de trits invertidos respecto al modelo base.

Los datos de entrenamiento son 100 % sintéticos: tickets españoles generados a partir de un catálogo de 2.923 productos (1.623 de Open Food Facts España, 256 de Open Beauty Facts España y 1.044 entradas genéricas escritas a mano). No se usaron tickets reales ni datos privados. El estudio de escalado (Paper v3.0) indica que ampliar el entrenamiento de 150 a 847-848 pasos no mejora el rendimiento en el conjunto en español `S_CITC` (71,12 -> 71,49), degrada `ood_new19` (54,14 -> 52,28) y, sobre CORD-200 v3.0 auténtico (`valid_line`, N=200), reduce ligeramente la J de Youden (73,58 -> 72,49, p = 0,303), aumenta los descartes falsos (11,91 % -> 18,55 %, p = 0,0001) e incrementa la reescritura excesiva de nombres extranjeros (27,89 % -> 41,14 %). Por eso el checkpoint de 150 pasos es la versión canónica.

## Capacidades

- Clasificación de líneas de ticket en 15 categorías de producto (fruta/verdura, carne/pescado/embutido, lácteos/huevos, pan/bollería, despensa/pasta/aceite, preparados/pizza/congelados, bebidas, snacks/dulces, higiene, limpieza/hogar, bazar/ropa, bar/restaurante, farmacia, gasolina/transporte/parking y descuento).
- Filtrado de líneas no-producto y pies de pago (TARJETA, TOTAL, IVA, etc.) de forma independiente de su posición en el ticket, devolviendo la categoría `-1`.
- Generación de salida en JSON compacto de una sola línea con el esquema `[[i,"Nombre limpio",c],...]`, sin texto ni markdown adicional.
- Normalización limitada de nombres de producto (limpieza básica); el modelo no está recomendado como normalizador de cadenas sin restricciones.
- Procesamiento de texto español; el modelo declara únicamente el idioma `es`.
- Decodificación determinista mediante `temperature = 0.0` y `repeat_penalty = 1.05`, obligatoria para reproducir el comportamiento de entrenamiento.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con `llama-server` mediante `--jinja`.
- No dispone de visión, audio, tool calling generalista ni razonamiento multi-paso; su alcance es el análisis de tickets.

## Casos de uso

- Digitalización de tickets en dispositivos móviles: el modelo cabe en un envoltorio de memoria de 3 GB (validado en un Redmi Note 5), lo que permite categorizar líneas de ticket en el propio teléfono sin enviar datos a la nube, usándolo con `bitnet.hidden_activation = "relu2"` parcheado.
- Aplicaciones de finanzas personales y gestión de gastos: se clasifica cada línea de ticket en una de las 15 categorías para generar informes de gasto por tipo de producto a partir del JSON compacto devuelto.
- Integración en sistemas de OCR de recibos: el modelo recibe líneas con formato `0:TEXT` procedentes del OCR y filtra pies de pago (`-1`) y categoriza productos, admitiendo contexto de hasta 2048 tokens en el ejemplo de servidor.
- Procesamiento en lote en entornos sin GPU: con 816,24 MB de pesos se puede ejecutar inferencia CPU con llama.cpp en contenedores o servidores modestos para procesar lotes de tickets de forma asíncrona.
- Análisis de la cesta de la compra y datos de retail: la salida estructurada por categorías permite agregar compras por tipo (por ejemplo, peso de lácteos frente a bebidas) en estudios de consumo sobre tickets sintéticos o anonimizados.
- Filtrado de líneas no-producto en pipelines de extracción de datos: el modelo etiqueta con `-1` totales, IVA y métodos de pago, lo que simplifica la limpieza posterior y evita que ruido contable contamine las categorías.
- Evaluación y reproducción de investigación: al estar documentado con parche, semilla y prompts exactos, sirve como referencia reproducible para estudios de ajuste fino ternario (SN-TLoRA) en BitNet.

## Benchmarks y rendimiento

La model card no presenta una tabla directa de benchmarks por tarea, pero sí cita métricas del estudio de escalado y validación:

| Metrica | Valor | Conjunto / condicion |
|---|---|---|
| `S_CITC` (español) | 71,12 (150 pasos) frente a 71,49 (847-848 pasos) | Conjunto en español citado en la card |
| `ood_new19` | 54,14 (150 pasos) frente a 52,28 (847-848 pasos) | Conjunto fuera de dominio |
| Youden J | 73,58 (150 pasos) frente a 72,49 (847-848 pasos), p = 0,303 | CORD-200 v3.0, `valid_line`, N=200 |
| Descartes falsos | 11,91 % (150 pasos) frente a 18,55 % (847-848 pasos), p = 0,0001 | CORD-200 v3.0 |
| Reescritura excesiva de nombres extranjeros | 27,89 % (150 pasos) frente a 41,14 % (847-848 pasos) | CORD-200 v3.0 |
| Ganancia media de expansión de abreviaturas con entrada real | -2,16 | Respecto a `CER_in = 25,96 %` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unidad de memoria estimada: el archivo GGUF ocupa 816,24 MB (`2,71 bpw` en el total); el ejemplo y las figuras citadas validan un envoltorio de memoria de 3 GB en un Redmi Note 5, por lo que la inferencia en CPU con memoria compartida es viable en dispositivos de 3 GB o más.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño, cualquier GPU con unos pocos GB de memoria libre puede alojarlo, aunque el foco declarado es edge/CPU.
- Cabe en GPU de consumo: sí, por tamaño; la card no enumera modelos concretos (RTX 4090, etc.), así que no hay validación específica publicada.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja --port 8080 -c 2048 -t 4`) y cualquier cliente compatible con endpoints, con la advertencia de aplicar antes `llama_cpp_bitnet_2b4t.patch`.
- Latencia y throughput: no disponibles; la card solo aporta el microbenchmark ARMv8.0-A GEMV v2 en un Redmi Note 5 sin cifras concretas en el texto proporcionado.
- Requisito crítico: el GGUmus incluye `bitnet.hidden_activation = "relu2"`; las compilaciones de llama.cpp sin soporte para esa clave ejecutan `SiLU` en silencio, por lo que hay que parchear (`conversion/bitnet.py`, `gguf-py/gguf/tensor_mapping.py`, `src/models/bitnet.cpp`) antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Centimo-BitNet-1.58b-2B-ES-Receipts v2.0 | 2.412.820.480 (pesos completos) | no disponible (ejemplo con 2048) | MIT | GGUF `TQ2_0` | Clasificación de líneas de ticket en español, edge |
| microsoft/bitnet-b1.58-2B-4T-bf16 (base) | misma arquitectura base | no disponible | MIT | safetensors/bf16 y cuantizaciones derivadas | Modelo generalista ternario |
| Otros modelos de análisis de tickets en español | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas documentadas en la información disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Ejecución incorrecta por defecto: sin el parche `llama_cpp_bitnet_2b4t.patch`, llama.cpp ejecuta `SiLU` en lugar de `ReLU^2` y corrompe todas las salidas sin lanzar error (referencias a PRs 25885, 26751 y 33441 e issue 33597 de ggml-org/llama.cpp).
- No recomendado como normalizador de nombres de producto sin restricciones: la ganancia media en expansión de abreviaturas con entrada real es de -2,16 puntos, por lo que conviene conservar el texto OCR original o limpiado por reglas para mostrar.
- Contrato de uso estricto: exige el prompt de sistema exacto, el formato `0:TEXT` sin espacio tras los dos puntos y decodificación greedy (`temperature = 0.0`, `repeat_penalty = 1.05`); parafrasear o alterar el espaciado degrada el cumplimiento del esquema y la puntuación. El GGUF hereda valores de muestreo por defecto (`temperature = 0.6`, `top_p = 0.9`) que introducen no determinismo si no se sobrescriben.
- Sesgo de dominio y datos sintéticos: entrenado solo con tickets españoles sintéticos generados desde un catálogo cerrado de 2.923 productos; el rendimiento fuera de ese dominio cae (`ood_new19` 54,14) y la expansión de abreviaturas reales no mejora.
- Categorías fijas: solo 15 categorías y la regla `-1` para pies de pago; no cubre otras taxonomías ni otros idiomas.
- Riesgo de alucinación: un modelo de 2B puede desviarse del esquema JSON ante entradas atípicas; conviene validar la salida en producción.
- Licencia MIT, pero el catálogo sintético incluye datos de Open Food Facts y Open Beauty Facts atribuidos bajo ODbL 1.0, por lo que hay que mantener la atribución correspondiente.
- Diseño de escalado: según el estudio Paper v3.0, ampliar el entrenamiento más allá de 150 pasos no mejora los resultados y empeora la reescritura de nombres extranjeros y los descartes falsos; el checkpoint de 150 pasos es el recomendado.
- La etiqueta `BitLoRA-STE` en `general.description` del GGUF corresponde al nombre antiguo; en el paper se denomina `SN-TLoRA`.

## Enlaces

- Hugging Face: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16
- Preprint (Zenodo, DOI): https://doi.org/10.5281/zenodo.25774274
- Concept DOI: https://doi.org/10.5281/zenodo.25774273
- Autor (LinkedIn): https://www.linkedin.com/in/ricardoherediaalessandrello
- Autor (ORCID): https://orcid.org/0009-0006-7448-736X
- Repositorio de referencia citado para el parche: `ggml-org/llama.cpp` (PRs #25885, #26751, #33441 e issue #33597)
