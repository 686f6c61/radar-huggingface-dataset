# prakly/aluminyum-pvc-dograma-kroki-okuma

## Resumen

Alüminyum / PVC doğrama kroki okuma es un adaptador LoRA publicado por prakly sobre el modelo base Qwen/Qwen3-VL-2B-Instruct. Su función es leer croquis de carpintería de aluminio y PVC (ventanas y puertas) y devolver, para cada posición del croquis, una línea de texto compacta con número de posición, cantidad, medidas exteriores, unidad, descripción, caja delimitadora normalizada y estructura de particiones (fijo, hoja, puerta, hueco, lambrí, divisiones verticales y horizontales, apertura según el lado de la bisagra). El modelo no calcula cortes, metrajes ni precios: solo transcribe lo que lee en el croquis.

El adaptador es extremadamente pequeño (17,4 millones de parámetros entrenados, unos 70 MB) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo base Qwen3-VL-2B-Instruct aporta el codificador visual (congelado durante el entrenamiento) y el decodificador de lenguaje, sobre el que se aplica LoRA únicamente en las capas q/k/v/o/gate/up/down.

La relevancia de esta ficha es acotada pero clara: demuestra un caso de uso vertical muy específico (sector de carpintería metálica y PVC en Turquía) resuelto con un adaptador de bajo coste sobre un VLM de 2B, entrenado íntegramente con datos sintéticos y desplegable en una GPU de consumo. El idioma de trabajo es exclusivamente turco (etiqueta `tr`), y el modelo está pensado para un único prompt fijo de sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (codificador visual + LLM decoder) con adaptador LoRA; base Qwen3-VL-2B-Instruct |
| Parámetros totales | 17,4 millones entrenados en el adaptador LoRA (tamaño del modelo base no indicado en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3-VL, no detalladas) |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-2B-Instruct, un modelo visión-lenguaje con codificador visual y decodificador de lenguaje. Durante el entrenamiento el codificador visual permaneció congelado y el LoRA se aplicó solo a las capas `q/k/v/o/gate/up/down` del modelo de lenguaje, con r=16, alpha=32 y dropout 0,05. Las imágenes se redimensionan a 1280 píxeles de lado largo y el procesador se configura para no reescalar por debajo de ese umbral (ajuste de `max_pixels` y `longest_edge` en el código de ejemplo).

El entrenamiento usó 10.000 croquis sintéticos generados por programa y 300 croquis sintéticos de validación; no se emplearon datos de clientes ni de empresas. No se menciona RLHF ni DPO. El proceso tuvo dos fases: 1500 pasos con learning rate 1e-4 y 50 pasos de warmup, seguidas de 1000 pasos adicionales desde el checkpoint del paso 1500 con learning rate 3,6e-5 y 10 pasos de warmup. El batch efectivo fue de 8 (1 × 8 de acumulación de gradientes) con AdamW, en una única NVIDIA RTX 4070 Ti en bf16. La pérdida de validación bajó de 0,0359 a 0,0298 en la segunda fase. El modelo se entrenó con un único prompt fijo, que el autor recomienda no modificar.

## Capacidades

- Lectura de croquis de carpintería de aluminio y PVC a partir de dibujo a mano, fotografía o imagen de pizarra.
- Extracción por posición de: número de posición, cantidad, ancho × alto, unidad (cm, mm o `?`), descripción opcional, caja delimitadora normalizada 0–1 y estructura de particiones.
- Codificación de particiones: fijo (`S`), hoja (`K:<apertura>`), puerta (`P:<apertura>`), hueco (`B`), lambrí (`/L`), división vertical (`D[...](...)`), división horizontal (`Y[...](...)`), sin travesaño central (`D*`) y subdivisiones dentro de hoja (`{...}`).
- Codificación de apertura según el lado de la bisagra: `tek-sol`, `tek-sag`, `cift-sol`, `cift-sag`, `vasistas`.
- Salida en formato de una línea por posición, con marcadores `?` para medidas ilegibles o no escritas.
- No realiza cálculo de medidas de corte, metraje ni presupuestos; esa parte debe hacerse en un paso posterior a partir de la lectura.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Digitalización de croquis de distribuidor: el modelo convierte una fotografía del croquis manuscrito en líneas estructuradas que después se cargan en un ERP o configurador de carpintería, evitando la reintroducción manual posición a posición.
- Prellenado de presupuestos: la salida con cantidad, medidas y estructura de particiones sirve como entrada de un motor de cálculo separado que aplica tarifas y metrajes, ya que el modelo deliberadamente no calcula precios.
- Control de calidad de pedidos: comparar la lectura automática del croquis con la orden de fabricación registrada para detectar discrepancias en cantidad, medidas o tipo de apertura antes de cortar perfiles.
- Asistencia al comercial en obra: el agente fotografía el croquis en la pizarra del cliente y obtiene una transcripción estructurada inmediata para revisar con el cliente antes de cerrar el pedido.
- Extracción de aperturas y hojas: la codificación `tek-sol`, `tek-sag`, `cift-sol`, `cift-sag`, `vasistas` y de divisiones `D`/`Y` alimenta directamente una herramienta de despiece o de configuración de herrajes.
- Clasificación y archivo de croquis históricos: procesar en lote imágenes de croquis antiguos para generar índices buscables por tipo de ventana, medidas o número de hojas.
- Formación interna: usar la lectura automática como referencia para nuevos comerciales que aprenden a interpretar la notación de croquis del sector.

## Benchmarks y rendimiento

Evaluación sobre 300 croquis sintéticos no vistos durante el entrenamiento, con 719 posiciones:

| Métrica | Resultado |
|---|---|
| Croquis con número de posiciones correcto | 98,3 % |
| Medida exterior correcta | 92,5 % |
| Cantidad correcta | 97,6 % |
| Estructura de particiones correcta | 90,8 % |
| Estructura de particiones + medidas correctas | 87,1 % |
| Posición completamente correcta | 80,9 % |
| Apertura de hoja (811 hojas) | 100,0 % |

De las 719 posiciones, 5 no se detectaron y no se generaron posiciones extra; 5 líneas no respetaron el formato compacto. El tiempo medio de lectura fue de 7,4 segundos por croquis en una RTX 4070 Ti, procesando de uno en uno (sin batching). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 70 MB; el modelo base Qwen3-VL-2B-Instruct descarga aproximadamente 4,3 GB en el primer uso.
- Entrenamiento realizado en una única NVIDIA RTX 4070 Ti en bf16, lo que indica que la inferencia cabe holgadamente en GPUs de consumo.
- VRAM estimada para inferencia en bf16: en torno a 5–6 GB para el modelo base más el adaptador y las activaciones de imagen a 1280 píxeles; no se ha publicado una medición oficial.
- GPU recomendadas: RTX 4070 Ti o superior para el rendimiento medido (7,4 s por croquis); GPUs de gama media con suficiente VRAM pueden funcionar con mayor latencia.
- Es posible ejecutar en CPU, pero el autor advierte que es muy lento.
- Opciones de despliegue: `transformers` (>= 5.26) con `peft` (0.22) y `accelerate`, tal como muestra el script `dene.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- El prompt debe ser el fijo de entrenamiento; cambiarlo reduce la precisión según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| prakly/aluminyum-pvc-dograma-kroki-okuma | LoRA sobre Qwen3-VL-2B-Instruct | 17,4 M entrenados (adaptador) | no disponible | Apache 2.0 | Lectura de croquis de carpintería en turco |
| Qwen/Qwen3-VL-2B-Instruct | VLM base | 2B (aproximado, según nombre) | no disponible | no disponible en la información proporcionada | Visión-lenguaje general |
| Alternativas de OCR/VLM de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de lectura de croquis de carpintería en la documentación consultada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con croquis sintéticos; el propio autor advierte que el rendimiento en croquis reales de distribuidor (manuscritos, mala iluminación, etc.) puede diferir.
- El idioma de trabajo es únicamente turco; no se ha validado en castellano ni en otros idiomas.
- Requiere un prompt fijo de sistema; modificarlo degrada la precisión según el autor.
- El modelo solo lee: no calcula medidas de corte, metrajes ni precios, y esas operaciones deben hacerse en un paso separado.
- La tasa de posición completamente correcta es del 80,9 %, por lo que en producción conviene validar o revisar las líneas generadas, especialmente medidas exteriores (92,5 %) y estructura de particiones (90,8 %).
- Puede emitir `?` para medidas ilegibles o no escritas; el sistema consumidor debe manejar esos marcadores.
- Riesgo de alucinación en croquis fuera de distribución: no se documenta un estudio específico, pero al ser un adaptador entrenado solo con datos sintéticos, la generalización a estilos de dibujo no vistos es incierta.
- No se documentan sesgos demográficos ni de otro tipo; el dominio es técnico y acotado.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, con las obligaciones habituales de la licencia (incluir aviso de copyright y licencia).
- El rendimiento medido (7,4 s por croquis) corresponde a una RTX 4070 Ti en inferencia individual; el throughput en lote no se ha publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prakly/aluminyum-pvc-dograma-kroki-okuma
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
