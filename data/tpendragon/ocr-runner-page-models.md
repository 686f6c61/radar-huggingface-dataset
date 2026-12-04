# tpendragon/ocr-runner-page-models

## Resumen

`ocr-runner-page-models` es una colección de tres modelos ONNX de pequeño tamaño publicados por el desarrollador tpendragon como parte del proyecto OCR runner. No se trata de un modelo generativo, sino de un conjunto de clasificadores de imagen que se ejecutan antes de cualquier lectura de texto para determinar qué tipo de página se va a procesar y qué modelo de OCR conviene aplicarle. El paquete incluye un clasificador de página (10 MB), un modelo de identificación de escritura y orientación (5 MB) y una exportación ONNX de PP-DocLayoutV3 para detección de regiones y orden de lectura (68 MB en fp16, 134 MB en fp32).

La relevancia de esta publicación es práctica: empaqueta en un único repositorio de 0,2 GB las piezas de enrutamiento previo que un coordinador de OCR distribuye a sus voluntarios (navegadores y worker de línea de comandos). Los dos modelos propios están basados en MobileNetV4-small (2,5 M de parámetros) afinados sobre páginas de las colecciones digitales públicas de la Princeton University Library, con etiquetado asistido por un modelo profesor Qwen 3.5 y revisión manual de excepciones. El modelo de layout es una conversión directa de PaddlePaddle/PP-DocLayoutV3, sin reentrenamiento.

La licencia Apache 2.0 y el formato ONNX con normalización interna permiten desplegar los tres modelos con solo `onnxruntime`, `numpy` y `Pillow`, sin dependencias de frameworks de deep learning pesados. Es un componente de infraestructura para pipelines de digitalización, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-small (timm, preentrenado en ImageNet) para clasificador de página y modelo de escritura; PP-DocLayoutV3 exportado a ONNX para layout |
| Parametros totales | 2,5 M (clasificador de página), 2,5 M (modelo de escritura), no disponible para el modelo de layout |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de texto) |
| Tipos de cuantizacion | uint8 (clasificador de página), fp16 (modelo de escritura y layout), fp32 (layout para worker y coordinador) |
| Idiomas soportados | no disponible como lista cerrada; el modelo de escritura cubre 14 clases de escritura (incluye latin, greek, cyrillic, hebrew, devanagari entre las mostradas en ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) con ficheros de etiquetas JSON asociados |

## Arquitectura y entrenamiento

Los dos modelos propios son MobileNetV4-small de 2,5 M de parámetros, preentrenados en ImageNet vía timm y afinados para dos tareas concretas. El clasificador de página recibe un thumbnail de 512×512 px con letterboxing sobre lienzo blanco y produce cuatro salidas: `scripts` (multietiqueta, umbral 0,5), `material` (softmax, argmax), `layout` (softmax, argmax) y `has_text`. Se entrenó sobre 1.825 páginas. El modelo de escritura y orientación recibe ventanas de 224 px y devuelve, por ventana, la escritura (14 clases) y la rotación (0/90/180/270°); se entrenó sobre 3.767 páginas en 14 escrituras. Ambos toman píxeles RGB en uint8 y orden NHWC y normalizan dentro del grafo, de modo que el único preprocesado externo es el redimensionado.

El etiquetado de las páginas lo realizó un modelo profesor Qwen 3.5, con verificación manual de las excepciones. La agregación de las ventanas del modelo de escritura se hace por votación ponderada por texto: una ventana cuenta como texto si 1 − p(none) ≥ 0,7; con menos de 4 ventanas de texto la página se considera sin texto; la cuota de cada escritura es la media ponderada por texto de sus probabilidades y se reportan las que superan 0,35; la orientación es el argmax de la suma de log-probabilidades ponderada por texto, y solo se rota si al menos el 80 % del peso de texto vota esa orientación. El modelo de layout es PP-DocLayoutV3 exportado a ONNX con su cabeza de orden de lectura y convertido a fp16, sin reentrenamiento.

## Capacidades

- Clasificación de material de página: distingue, entre otros, `printed`, `typewritten` y escritura manual a partir de un thumbnail de 512 px.
- Clasificación de layout: etiqueta la página como `simple` o `complex`.
- Detección de presencia de texto (`has_text`) antes de invocar el OCR.
- Identificación de escritura en 14 clases mediante ventanas de 224 px y votación ponderada.
- Detección de orientación de página (0/90/180/270°) con umbral de confianza del 80 % del peso de texto.
- Detección de regiones y orden de lectura (texto, título, tabla, imagen, etc.) mediante PP-DocLayoutV3.
- Ejecución en navegador (versión fp16 del layout) y en worker de línea de comandos (fp32).
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Enrutamiento previo en pipelines de digitalización: el coordinador usa el clasificador de página para decidir si una página es texto impreso, mecanografiado o manuscrito, y así seleccionar el modelo de OCR adecuado antes de gastar cómputo en la lectura.
- Enderezado automático de escaneos: el modelo de escritura y orientación detecta páginas rotadas 90/180/270° y aplica la rotación necesaria, lo que evita que el OCR posterior falle sobre páginas mal orientadas.
- Filtrado de páginas en blanco o sin texto: la salida `has_text` permite descartar portadas, separadores o páginas en blanco antes de encolar el OCR, reduciendo coste y latencia.
- Segmentación y orden de lectura para OCR estructurado: PP-DocLayoutV3 localiza regiones (título, tabla, imagen) y su orden de lectura, lo que permite reconstruir el flujo del documento en la salida final.
- Procesamiento distribuido en navegador: la versión fp16 del layout (68 MB) está pensada para ejecutarse en navegadores de voluntarios, de modo que el trabajo de segmentación se reparte entre clientes sin instalar nada.
- Preprocesado en herramientas de línea de comandos: el worker usa la versión fp32 del layout (134 MB) y los dos modelos pequeños para preparar lotes de páginas antes de enviarlas al motor de OCR.
- Clasificación de colecciones digitales: sobre páginas de la Princeton University Library, el modelo de escritura acierta la escritura en 45 de 47 páginas de evaluación y la orientación en 205 de 216 copias rotadas, lo que lo hace útil para auditar y organizar fondos digitalizados.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de evaluación del propio proyecto sobre páginas transcritas a mano y mantenidas fuera del entrenamiento:

| Metrica | Clasificador de pagina | Modelo de escritura |
|---|---|---|
| Acierto de escritura (47 paginas) | 29/47 | 45/47 |
| Acierto de orientacion (216 copias rotadas) | 179/216 | 205/216 |
| Paginas dejadas en vertical (390 paginas verticales) | no disponible | 389/390 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los dos modelos pequeños (10 MB y 5 MB) caben en cualquier GPU consumer e incluso en CPU. El layout fp16 ocupa 68 MB y el fp32 134 MB en disco, con requisitos de memoria en ejecución del mismo orden.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) sirve, aunque por tamaño el modelo está pensado para CPU y navegador.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU; el caso de uso declarado incluye ejecución en navegadores de voluntarios.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con dependencias mínimas de `numpy` y `Pillow`; el coordinador sirve los modelos en `/models/router/` y `/models/layout/` y se descargan con `mix ocr.fetch_models page-models`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tpendragon/ocr-runner-page-models | 2,5 M (clasificador y escritura); layout no disponible | no aplica | Clasificacion de pagina, escritura, orientacion y layout | Apache 2.0 | Hugging Face, ONNX |
| PaddlePaddle/PP-DocLayoutV3 | no disponible | no aplica | Deteccion de layout y orden de lectura | no disponible en la informacion | Hugging Face, safetensors |
| Clasificadores de escritura tipo fastText o modelos ligeros de OCR | no disponible | no aplica | Identificacion de escritura | variable | variable |

La comparativa directa con alternativas de la misma categoria es limitada porque el paquete combina tres tareas distintas en un solo repositorio y no se han publicado comparaciones con otros clasificadores de escritura u orientación. El modelo de layout es, de hecho, una exportación de PP-DocLayoutV3, por lo que la comparación con este último es de identidad funcional, no de rendimiento.

## Limitaciones y advertencias

- El clasificador de página confunde escrituras de tipo pequeño y no detecta hebreo boca abajo; por eso el coordinador toma la escritura y la rotación del modelo de escritura y solo el material, el layout y `has_text` del clasificador.
- El modelo de escritura reporta las escrituras con cuota ≥ 0,35, lo que puede producir falsos positivos en páginas con tipografía mixta o decorativa (en el ejemplo de un póster griego moderno aparece `devanagari` de forma errónea).
- La orientación solo se corrige si al menos el 80 % del peso de texto vota la misma rotación; en páginas con poco texto o texto disperso puede no rotarse aunque esté torcida.
- El modelo de layout no fue reentrenado: hereda las limitaciones de PP-DocLayoutV3 y su licencia debe verificarse por separado para uso comercial, ya que en la información disponible no se detalla.
- No hay datos publicados de sesgos, tasas de alucinación (no aplica a clasificación) ni rendimiento en idiomas fuera de las 14 escrituras cubiertas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026, por lo que no hay evidencia de uso en producción fuera del proyecto OCR runner.
- La fecha de creación indicada (2026-11-29) es futura respecto a la mayoría de referencias; conviene verificar la vigencia del repositorio antes de integrarlo.
- La licencia Apache 2.0 permite uso comercial, pero al incluir un modelo de terceros (PP-DocLayoutV3) hay que comprobar la licencia de ese componente por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tpendragon/ocr-runner-page-models
- Modelo de layout original: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
