# RHerAle/Centimo-Qwen2.5-VL-3B-Receipts

## Resumen

Centimo-Qwen2.5-VL-3B-Receipts es un modelo de visión-lenguaje (VLM) especializado en la extracción estructurada de datos de tickets y recibos en español. Lo desarrolla Ricardo Heredia Alessandrello, investigador independiente afiliado a Barcelona, como versión de referencia de 3B dentro del estudio Centimo-BitVLM v2.

El modelo parte de `Qwen/Qwen2.5-VL-3B-Instruct` y se afinó con LoRA de rango 32 sobre una mezcla de 16.000 ejemplos: un 30% de tickets públicos de CORD-v2 y un 70% de tickets sintéticos en español, sin fotografías reales de tickets españoles en entrenamiento. Se distribuye como GGUF cuantizado en Q4_K_M para ejecución con llama.cpp mediante `llama-mtmd-cli`, junto con una gramática GBNF de 9 reglas que restringe la salida a un esquema JSON de ticket español.

Es relevante porque demuestra que un VLM de 3B entrenado específicamente puede superar a alternativas de 1.5B y 2B en precisión de nombres y precios de ticket, con 86,62% de Price F1 y 82,92% de NP-F1 sobre 67 tickets reales españoles, a cambio de un coste de memoria de 4,49 GiB de RAM pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL) con encoder de visión congelado y LoRA de rango 32 sobre el modelo de lenguaje; inferencia en llama.cpp |
| Parametros totales | 3B (modelo base Qwen2.5-VL-3B-Instruct; 348 tensores LoRA mergeados, parámetros exactos tras merge no disponibles) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuración recomendada (`-c 4096`); el modelo base soporta contexto mayor |
| Tipos de cuantizacion | Q4_K_M (LLM en este repo); mmproj Q8_0 del repo base `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF` |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo ocupa 1,9 GB |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-VL-3B-Instruct afinado mediante LoRA de rango 32 con `alpha = 64`, que resultó en 348 tensores mergeados en el checkpoint. Los pesos del encoder de visión se mantuvieron congelados durante todo el entrenamiento; solo se adaptó el modelo de lenguaje para la tarea de lectura de recibos. La cuantización final de la parte de lenguaje es Q4_K_M y se acompaña del `mmproj` Q8_0 sin modificar del repositorio `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF`.

Los datos de entrenamiento corresponden a la mezcla Stage-2 del estudio Centimo, con 16.000 ejemplos: un 30% de tickets de train de CORD-v2 y un 70% de tickets sintéticos en español, sin fotos reales de tickets españoles. No se detalla en la información disponible si hubo RLHF, DPO ni otras fases de alineamiento posteriores. El autor recomienda ejecutar siempre con `-c 4096 --image-max-tokens 1280`; sin el límite de tokens de imagen, el baseline zero-shot de Qwen2.5-VL-3B alcanza 9,49 GiB de RAM pico y 172,71 s de tiempo mediano de pared.

## Capacidades

- Extracción JSON de tickets: comercio, total, líneas de producto con nombre, cantidad, precio y categoría (cat_id 0..14), bajo un esquema compacto de una línea.
- Generación con restricción de gramática: soporta decodificación guiada mediante el archivo `receipt_es.gbnf` de 9 reglas; en el benchmark ABBA de 20 tickets, las salidas con y sin GBNF producen el mismo JSON válido y las mismas Price F1 y NP-F1 (`delta = 0.00 pp`, `p = 1.0000`).
- Comprensión de imagen y texto: pipeline `image-text-to-text`, conversacional, con etiquetas think del modelo base.
- Visual grounding documental: en pruebas con ítems ocultos por OCR, el modelo detecta pérdidas significativamente mayores cuando el ítem está emparejado (drop de 89,7% en precio y 84,6% en nombre+cantidad) que cuando está intercambiado o en blanco (3,8% y 0,0% respectivamente).
- Multilingüe limitado: capacidad declarada en español e inglés, con especialización en tickets españoles.
- Integración con llama.cpp: `llama-mtmd-cli`, `--jinja`, cuantización Q4_K_M y decodificación greedy reproducible (`--temp 0 --repeat-penalty 1.0`).

## Casos de uso

- Digitalización de tickets en aplicaciones de gasto: ejecutar el GGUF en llama.cpp sobre CPU o GPU modesta para convertir fotos de recibos españoles en JSON compacto con precio, líneas y categoría, sin depender de servicios en la nube.
- Extracción de líneas de supermercado: con NP-F1 del 84,92% en tickets de supermercado, es adecuado para alimentar sistemas de conciliación de compras o bases de datos de consumo doméstico.
- Procesamiento en dispositivo (edge): el consumo de 4,49 GiB de RAM pico permite desplegarlo en portátiles o servidores pequeños que no pueden alojar un VLM de 7B o 72B.
- Auditoría de gasto empresarial: el esquema JSON fijo y la gramática GBNF reducen salidas no estructuradas, facilitando pipelines de validación y contabilidad automática.
- Conciliación de tickets con bancos: las métricas de Total Exact (67,16%) y Reconciled (44,78%) sirven como referencia para decidir cuándo usar un modelo de 3B frente a alternativas más pequeñas o más grandes.
- Detección de ítems faltantes por OCR: con el grounding visual documentado, el modelo puede señalar líneas que el OCR no recuperó correctamente, útil en validación de capturas de baja calidad.
- Generación de datasets sintéticos de ticket: los resultados por categorías sintéticas (NP-F1 92,91% en catálogo) y por ítems no vistos (81,15%) indican su utilidad en tareas de evaluación de extractores.

## Benchmarks y rendimiento

### C++ nativo `llama-mtmd-cli` (N = 67 tickets reales españoles)

Decodificación greedy en CPU x86 de 8 hilos, con `-c 4096 --image-max-tokens 1280 -t 8 --temp 0 --repeat-penalty 1.0 -n 256 --grammar-file receipt_es.gbnf`:

| Build | Disco | RAM pico | Mediana pared | Mediana decodificacion | JSON valido | Price F1 | NP-F1 | Total Exact | Reconciled |
|---|---|---|---|---|---|---|---|---|---|
| `Q4_K_M` + base `mmproj-Q8_0` (GBNF) | 2,58 GiB | 4,49 GiB | 104,3 s | 9,34 tok/s | 95,52% | 86,62% | 82,92% | 67,16% | 44,78% |

Nota del autor: frente al checkpoint PyTorch seed-42 en GPU, C++ cambia Price F1 en -1,52 pp (`p = 0,6519`) y Name+Price F1 en +0,40 pp (`p = 0,9024`). Frente a Centimo-BitVLM-2B-v2 en C++ (`N = 67`), esta versión gana +28,23 pp en Price F1 y +50,05 pp en NP-F1 (`p = 0,0001`), a 2,10 veces la RAM pico y 2,01 veces el tiempo de pared.

### Metricas PyTorch GPU (semilla s42)

| Benchmark | Metrica | Valor |
|---|---|---|
| CORD-v2 test (N = 100) | Price F1 / NP-F1 | 97,09% / 96,51% |
| Real ES 67 (N = 67) | Price F1 / NP-F1 | 88,14% / 82,53% |
| Real ES 67 (N = 67) | Total Exact | 68,66% |
| Supermercado (N = 48) / No supermercado (N = 19) | NP-F1 | 84,92% / 76,49% |
| Items de catalogo sintetico (n = 68) / Items no vistos (n = 220) | NP-F1 | 92,91% / 81,15% |
| Grounding visual, 2 items ocultos (N = 39) | Drop-Price / Drop-NP (emparejado vs intercambiado vs blanco) | 89,7% / 84,6% vs 3,8% / 1,3% vs 0,0% / 0,0% |
| Grounding visual, total oculto + 1 item (N = 51) | Drop-Price / Drop-NP (emparejado vs intercambiado vs blanco) | 86,3% / 82,4% vs 5,9% / 0,0% vs 2,0% / 0,0% |

El afinado supera al baseline zero-shot Qwen2.5-VL-3B-Instruct en PyTorch en +58,39 pp de CORD Price F1 y +67,38 pp de CORD NP-F1, además de +13,93 pp de ES67 Price F1 (`p = 0,0167`) y +15,19 pp de ES67 NP-F1 (`p = 0,0093`).

## Requisitos de hardware

- RAM pico en CPU (C++ con `-c 4096 --image-max-tokens 1280`): 4,49 GiB.
- Disco: 2,58 GiB (LLM Q4_K_M de 1.929.909.600 bytes más mmproj Q8_0 del repo base).
- VRAM en GPU: no publicada por el autor; debe considerarse el tamaño del GGUF más el `mmproj` y las activaciones, no inferible de forma fiable a partir del repo de 1,9 GB.
- GPU recomendadas: no disponible en la información proporcionada; las pruebas publicadas son en CPU x86 de 8 hilos.
- Cabe en GPU de consumo: no se aporta dato de consumo de VRAM; sí es viable en CPU con más de 4,5 GiB de RAM disponible.
- Opciones de despliegue: `llama.cpp` con `llama-mtmd-cli` (método documentado); integración con `--jinja`; endpoints compatibles declarados.
- Latencia y throughput: mediana de 9,34 tok/s en decodificación y 104,3 s de tiempo de pared mediano para 67 tickets en el benchmark C++ de 8 hilos.

## Comparativa con modelos similares

| Modelo | Tipo / cuantizacion | Disco | RAM pico (C++) | Tiempo pared mediano | ES67 Price F1 | ES67 NP-F1 | ES67 Total Exact | Reconciled |
|---|---|---|---|---|---|---|---|---|
| Centimo-BitVLM-2B-v2 | 1,58-bit TQ2_0 + mmproj Q8_0 | 1,67 GiB | 2,14 GiB | 51,8 s | 58,39% | 32,87% | 86,57% | 13,43% |
| Centimo-DenseVLM-1.5B-v2 | Q4_K_M + mmproj Q8_0 | 1,46 GiB | 2,32 GiB | 50,7 s | 59,77% | 27,51% | 77,61% | 16,42% |
| Centimo-Qwen2.5-VL-3B-Receipts | Q4_K_M + mmproj base Q8_0 | 2,58 GiB | 4,49 GiB | 104,3 s | 86,62% | 82,92% | 67,16% | 44,78% |
| Qwen2.5-VL-3B-Instruct zero-shot | baseline sin afinado | no disponible | 9,49 GiB con `-c 0` sin limite de image-max-tokens | 172,71 s | -13,93 pp frente al afinado en PyTorch | -15,19 pp | no disponible | no disponible |

Para tareas de precio y nombre de línea, esta versión de 3B domina claramente a las variantes de 1,5B y 2B de la misma familia, con +28,23 pp de Price F1 y +50,05 pp de NP-F1 frente a BitVLM-2B-v2 (`p = 0,0001`). A cambio, duplica el consumo de RAM y el tiempo de pared. Las variantes pequeñas sacan mayor Total Exact en algunos agregados, por lo que la elección depende de qué métrica priorice la aplicación.

## Limitaciones y advertencias

- Depende de dos archivos: el GGUF del LLM y el `mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf` del repo `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF`; no es autosuficiente como descarga única.
- Entrenado con 70% de tickets sintéticos y 0% de fotos reales de tickets españoles: aunque los resultados en ES67 son buenos, la generalización a dominios visuales divergentes está limitada por esa composición.
- Rendimiento general: por debajo del 70% de Total Exact en ES67 (67,16% en C++, 68,66% en PyTorch) y 44,78% de tickets reconciliados; no apto como único mecanismo de conciliación contable sin revisión humana.
- Sensible al contexto de imagen: sin `--image-max-tokens 1280` el modelo base dispara el consumo de RAM a 9,49 GiB y el tiempo a 172,71 s; el autor recomienda fijar siempre estos límites.
- Idiomas limitados a español e inglés, con especialización única en recibos; no es un VLM de propósito general.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas de visual grounding reducen el riesgo de inventar líneas, pero no lo eliminan (0–5,9% de caídas en casos intercambiados/blanco).
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución y revisarse las obligaciones del modelo base, que también es Apache-2.0.
- Solo se ha evaluado un único seed (s42) y muestras pequeñas (N = 67, 100, 39, 51); las diferencias deben interpretarse con cautela estadística.

## Enlaces

- Hugging Face: https://huggingface.co/RHerAle/Centimo-Qwen2.5-VL-3B-Receipts
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repo mmproj base: https://huggingface.co/ggml-org/Qwen2.5-VL-3B-Instruct-GGUF
- Centimo-BitVLM-2B-v2: https://huggingface.co/RHerAle/Centimo-BitVLM-2B-v2
- Centimo-DenseVLM-1.5B-v2: https://huggingface.co/RHerAle/Centimo-DenseVLM-1.5B-v2
- Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Preprint Zenodo (DOI 10.5281/zenodo.25774824): https://doi.org/10.5281/zenodo.25774824
- DOI de concepto Zenodo: https://doi.org/10.5281/zenodo.25774823
- Paper 1 (DOI 10.5281/zenodo.25774274): https://doi.org/10.5281/zenodo.25774274
- LinkedIn del autor: https://www.linkedin.com/in/ricardoherediaalessandrello
- ORCID del autor: https://orcid.org/0009-0006-7448-736X
