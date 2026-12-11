# todo1111/drawing-ocr-reader-2b-z2c

## Resumen

drawing-ocr-reader-2b-z2c es un modelo de vision-lenguaje especializado en la lectura de texto en planos de ingenieria mecanica, desarrollado por el usuario todo1111. Forma parte de un pipeline OCR de dos etapas (detector -> recorte -> lector): dado un recorte centrado en un elemento detectado de un plano, devuelve su tipo y su texto en formato JSON, o `none` si el recorte no contiene texto. El modelo se obtiene mediante un ajuste fino con LoRA (r16, una epoca) sobre Qwen/Qwen3.5-2B, con los pesos del adaptador fusionados en los pesos base.

Con 2.213.241.664 parametros (unos 2,2 mil millones) y una licencia Apache-2.0, el modelo esta pensado para integrarse en sistemas de digitalizacion de planos tecnicos, donde la extraccion fiable de cotas, tolerancias, roscas, simbolos de rugosidad y tablas es un cuello de botella habitual. Su interes radica en la taxonomia tan detallada de elementos que maneja (mas de 25 tipos, incluyendo convenciones del estilo chino GB) y en que el entrenamiento se hizo exclusivamente con datos sinteticos generados a partir de piezas Zero-To-CAD, lo que evita dependencias de datos propietarios.

El modelo se publico en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face. La evaluacion reportada por el autor sobre un conjunto propio de 120 planos reales arroja un F1 extremo a extremo de 88,89 con el detector Z18.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (derivada de Qwen3.5-2B, ajuste LoRA fusionado) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el prompt de entrenamiento menciona planos de estilo chino GB, lo que sugiere texto en chino e ingles tecnico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer vision-lenguaje de aproximadamente 2,2 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 durante una sola epoca, y posteriormente el adaptador se fusiono en los pesos base para producir un unico conjunto de safetensors. No se detalla la composicion interna de la arquitectura (numero de capas, dimension oculta, mecanismo de atencion ni codificador visual), por lo que esos datos deben consultarse en la model card de Qwen3.5-2B.

El entrenamiento utilizo 26.843 recortes a 1/8 de resolucion, generados a partir de planos sinteticos construidos unicamente con piezas de Zero-To-CAD (licencia Apache-2.0). Cada recorte corresponde a una caja dorada con cada borde perturbado en un +-8 %, y se incluyen ademas recortes vacios o de lineas etiquetados como `none`. No se menciona el uso de RLHF ni DPO. La innovacion principal es la formulacion de la tarea: el modelo no detecta, sino que clasifica y transcribe un unico elemento central segun una taxonomia de mas de 25 tipos (cotas basicas, de referencia, limites, ajustes, tolerancias, taladros, roscas, diametros, radios, angulos, chaflanes, GD&T, datums, rugosidad, tratamientos, soldadura, notas, cajetin, lista de materiales, tabla de revisiones, etc.), devolviendo JSON estructurado.

## Capacidades

- Lectura de texto en recortes de planos de ingenieria mecanica, devolviendo un objeto JSON con `type` y `text`.
- Clasificacion en mas de 25 tipos de elementos normalizados de dibujo tecnico.
- Reconocimiento de simbolos especificos: Φ, ±, °, ×, ↧ (profundidad), ⌴ (avellanado), ⌵ (avellanado conico), □ (cuadrado).
- Interpretacion de tolerancias expresadas como `20 +0.02/0`, cotas con ajuste (H7, g6) y limites superior/inferior.
- Manejo de estructuras tabulares: cajetin (title block), lista de materiales (BOM), tabla de revisiones y tablas de especificaciones (taladros, engranajes, resortes), devueltas como objetos con `fields`, `records` y `text`.
- Union de multiples lineas de una misma nota con saltos de linea.
- Deteccion de recortes sin texto y salida `none` para evitar alucinaciones.
- Soporte de convenciones de dibujo de estilo chino GB (mencionado en el prompt de entrenamiento).
- Capacidades generales heredadas de Qwen3.5-2B (generacion de texto, vision): no documentadas especificamente para este ajuste.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Digitalizacion masiva de archivos tecnicos: el modelo se integra tras un detector de elementos y convierte cada recorte en un par tipo/texto estructurado, lo que permite reconstruir digitalmente cotas, notas y tablas de planos escaneados en PDF o papel.
- Extraccion de listas de materiales (BOM): al devolver la tabla completa como `records` con cabeceras y celdas, el modelo alimenta directamente sistemas ERP o PLM sin necesidad de postprocesado manual de la tabla.
- Control de calidad documental: comparar el texto extraido de cotas y tolerancias con la especificacion de diseno para detectar discrepancias antes de fabricar, aprovechando la distincion fina entre `tol`, `fit`, `limit_dim` y `basic_dim`.
- Generacion de datos estructurados para inspeccion: los campos `type` y `text` permiten construir bases de datos de elementos de plano (por ejemplo, todas las roscas M8-6H de un lote) para auditorias o trazabilidad.
- Procesamiento de planos con convenciones chinas: la taxonomia incluye terminos como 通/穿 (pasante), 倒角 (chaflan) y 其余 (resto de superficies), lo que lo hace adecuado para proveedores o ingenierias que trabajan con planos GB.
- Extraccion de requisitos tecnicos y tratamientos: las notas generales, tratamientos termicos, durezas y recubrimientos se devuelven como items independientes, utiles para generar hojas de ruta de fabricacion.
- Preprocesado para asistentes CAD: el JSON de salida puede alimentar agentes que reconstruyan geometria o validen planos, ya que cada elemento queda etiquetado y transcrito de forma consistente.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre un conjunto propio de 120 planos reales, usando el detector Z18:

| Metrica | Valor |
|---|---|
| F1 extremo a extremo (e2e F1) | 88,89 |
| Precision de texto (text acc) | 95,34 |
| Precision de tipo (type acc) | 94,03 |
| F1 del detector (det F1) | 93,24 |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la informacion disponible. Las cifras anteriores proceden exclusivamente del conjunto de evaluacion propio del autor y no son directamente comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,2 mil millones de parametros, en fp16 se requieren aproximadamente 4,4 GB solo para pesos, mas overhead de activaciones y del codificador visual; en cuantizacion de 8 bits, unos 2,2 GB; en 4 bits, alrededor de 1,2 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o A100/H100 sobran; una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB son suficientes. En cuantizacion 4 u 8 bits cabe en GPUs consumer de 6-8 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 6-8 GB en cuantizacion, o 8-12 GB en fp16.
- Opciones de despliegue: al ser un modelo vision-lenguaje basado en Qwen3.5, deberia poder servirse con vLLM, TGI o llama.cpp/Ollama si se generan pesos GGUF (no documentados). Para uso directo con safetensors, transformers con el procesador multimodal correspondiente.
- Latencia y throughput: no disponibles. Al procesar recortes pequenos (1/8 de tamano) y generar salidas JSON cortas, la latencia por recorte deberia ser baja, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-reader-2b-z2c | 2,2 B | no disponible | OCR de planos de ingenieria (lector de recortes) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2,2 B | no disponible | Vision-lenguaje general | Apache-2.0 (segun base) | Hugging Face |
| OCR especializados tipo PaddleOCR / PP-OCR | variable (tipicamente <100 M) | no aplica | OCR de texto general | Apache-2.0 | PaddlePaddle / Hugging Face |
| Modelos VLM generales (p. ej. Qwen2.5-VL-3B) | ~3 B | 32k (segun familia) | Vision-lenguaje general | Apache-2.0 | Hugging Face |

La comparacion directa con modelos de OCR generico no es del todo justa: drawing-ocr-reader-2b-z2c no detecta regiones ni lee texto libre, sino que clasifica y transcribe un unico elemento de plano segun una taxonomia tecnica muy especifica. Frente a un VLM general del mismo tamano, su ventaja es la salida estructurada y el conocimiento de convenciones de dibujo; su desventaja es que depende de un detector previo y no esta pensado para otros dominios.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados a partir de piezas Zero-To-CAD; el rendimiento sobre planos reales puede degradarse fuera de esa distribucion, aunque la evaluacion propia reporta cifras altas.
- Depende de un detector previo: el modelo solo lee recortes ya localizados; errores del detector se propagan al resultado final.
- No se documentan los idiomas soportados; el prompt menciona planos de estilo chino GB y simbolos tecnicos, pero no hay garantia sobre otros idiomas o normativas (ISO/ASME) mas alla de lo que comparta con la base.
- Riesgo de alucinacion en textos ambiguos o recortes con ruido: el prompt pide explicitamente "Do not invent text", pero no se aportan metricas de tasa de alucinacion.
- La taxonomia es cerrada: elementos que no encajen en ninguno de los mas de 25 tipos pueden clasificarse de forma incorrecta o como `none`.
- No se publican datos de sesgo, robustez ante rotaciones, baja resolucion o planos manuscritos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la base Qwen3.5-2B y de los datos Zero-To-CAD (ambos Apache-2.0 segun la informacion disponible).
- Modelo con cero descargas y sin validacion externa: tratarlo como un experimento de investigacion antes de usarlo en produccion.
- No se especifican requisitos de contexto ni limites de longitud de salida, lo que puede afectar a tablas grandes (BOM, cajetin).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-2b-z2c
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset Zero-To-CAD (mencionado en la model card): no disponible el enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
- Repositorio de codigo o demo: no disponible
