# olaverse/YellowMIST-Punct-1.0

## Resumen

YellowMIST Punct 1.0 es una familia de modelos encoder de caracteres, de aproximadamente 15 millones de parámetros cada uno, especializados en la restauración de puntuación y en el truecasing (reconstrucción de mayúsculas y minúsculas) de texto plano. Lo desarrolla el usuario olaverse y se distribuye bajo licencia Apache-2.0. El modelo resuelve un problema muy concreto en pipelines de voz y mensajería: la salida de un sistema de reconocimiento automático de voz o de un chat rápido carece de signos de puntuación y de mayúsculas, lo que dificulta su lectura y su procesamiento posterior.

El repositorio no contiene un único modelo monolítico, sino doce submodelos organizados por región o sistema de escritura (WA, ESA, AMR, AP, EU, AR, INN, INS, CY, ET, OA y SEA), cada uno en su propia carpeta. Todos derivan por fine-tuning de la familia de encoders YellowMIST-Encoder-15M. La propuesta diferencial es la cobertura multilingüe masiva (más de 300 códigos ISO 639-3) con un modelo extremadamente pequeño, pensado para ejecutarse en el propio dispositivo (on-device) sin depender de la nube.

La relevancia actual reside en su perfil de despliegue: al tratarse de un modelo de 15M de parámetros con arquitectura de caracteres, puede ejecutarse en CPU y en dispositivos de bajos recursos, lo que lo hace apto para aplicaciones móviles, transcripción local y preprocesado de bajo coste. La versión 1.0 se publicó el 8 de diciembre de 2026 y unifica en un solo repositorio lo que antes eran repositorios separados por región.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de carácter (family YellowMIST-Encoder-15M) |
| Parámetros totales | ~15M por submodelo regional |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors y ONNX; cuantizaciones no especificadas) |
| Idiomas soportados | Más de 300 códigos ISO 639-3 agrupados en 12 regiones/escrituras |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

Cada submodelo es un encoder transformer que opera sobre caracteres en lugar de subpalabras, una decisión coherente con la tarea: la puntuación y el truecasing dependen de la secuencia exacta de caracteres y de su contexto inmediato, y un tokenizador BPE introduciría ruido en los límites de palabra. La tarea se formula como token-classification: para cada carácter de entrada se predice una etiqueta (por ejemplo, si debe ir seguido de coma, punto, signo de interrogación, o si debe ir en mayúscula). El pipeline declarado en Hugging Face es precisamente `token-classification`.

El modelo parte de los encoders YellowMIST-Encoder-15M (WA, ESA, AMR, AP, EU, AR, INN, INS, CY, ET, OA, SEA) mediante fine-tuning supervisado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. La innovación principal no es algorítmica sino de empaquetado: un enrutado por idioma que selecciona automáticamente la carpeta regional adecuada, de modo que el usuario no gestiona doce modelos distintos sino una única llamada de alto nivel a través de la librería `yellowmist` (Python y JavaScript).

## Capacidades

- Restauración de puntuación: inserta comas, puntos, signos de interrogación y exclamación, y otros signos propios de cada escritura (por ejemplo, signos árabes o indic).
- Truecasing: reconstruye mayúsculas y minúsculas a partir de texto todo en minúsculas o sin capitalización.
- Cobertura multilingüe amplia: más de 300 idiomas agrupados en doce grupos de escritura o región.
- Adaptación por escritura: cada submodelo conoce los signos de puntuación nativos de su sistema (latino, árabe, cirílico, etíope, indic, tailandés, etc.).
- Ejecución on-device: diseño orientado a CPU y dispositivos de bajos recursos.
- Integración ligera: API de una sola llamada (`yellowmist.punct.restore`) y exportación a ONNX para despliegue en navegador o móvil.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un modelo de etiquetado, no generativo.

## Casos de uso

- Postprocesado de transcripción ASR: tras un motor de reconocimiento de voz, el modelo inserta puntuación y mayúsculas para producir texto legible; su tamaño de 15M permite ejecutarlo en el mismo dispositivo que el ASR sin coste de red.
- Normalización de mensajes de chat: convierte mensajes rápidos sin puntuación en texto presentable antes de almacenarlo o mostrarlo en un historial.
- Preprocesado para NLP aguas abajo: muchos pipelines de traducción, resumen o análisis sintáctico rinden mejor con puntuación correcta; este modelo actúa como paso previo barato.
- Subtitulado automático: mejora la legibilidad de subtítulos generados por ASR en tiempo real, con latencia baja al ser un encoder pequeño.
- Aplicaciones móviles offline: mediante la exportación ONNX y la librería JavaScript, se puede integrar en apps que funcionan sin conexión y en varios idiomas.
- Archivado y digitalización de notas de voz: transcripciones de reuniones o dictados que necesitan formato legible antes de indexarse o buscarse.
- Atención al cliente basada en voz: transcripciones de llamadas que deben quedar registradas con formato correcto para revisión humana o auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tarjetas individuales de cada carpeta regional (`WA/README.md`, `ESA/README.md`, etc.) para consultar resultados, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~15M de parámetros, la inferencia en fp32 requiere del orden de 60 MB de pesos; en fp16, unos 30 MB. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (incluso integradas) acelera la inferencia, pero no es necesaria.
- Cabe en consumer GPU: sí, en todas, incluidas las de gama baja y las integradas.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, la librería `yellowmist` (Python y JavaScript) y descarga selectiva por región con `snapshot_download`.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| YellowMIST Punct 1.0 | ~15M por submodelo | No disponible | >300 | Apache-2.0 | safetensors, ONNX |
| Modelos de restauración de puntuación basados en BERT multilingüe | Típicamente 100M-300M | 512 tokens | Variable | Variable | safetensors |
| Modelos generativos grandes con postprocesado de puntuación | Miles de millones | Muy largo | Amplio | Variable | safetensors, GGUF |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada. La ventaja estructural de YellowMIST Punct 1.0 frente a alternativas basadas en BERT multilingüe es su tamaño mucho menor (15M frente a cientos de millones) y su empaquetado por escritura, a costa de una ventana de contexto no documentada.

## Limitaciones y advertencias

- No es un modelo generativo: solo etiqueta caracteres; no puede reescribir, resumir ni corregir el contenido léxico del texto.
- Longitud de contexto no documentada: se desconoce el máximo de caracteres procesables por pasada, lo que obliga a probar empíricamente en textos largos.
- Riesgo de errores en fronteras de idioma o en texto mixto (code-switching), ya que el enrutado es por idioma declarado.
- Sesgos: al entrenarse sobre datos probablemente sesgados hacia ciertos registros, puede fallar en jerga, dominios técnicos o texto muy informal.
- Riesgo de alucinación de puntuación: puede insertar signos donde no corresponden en estructuras atípicas (listas, código, URLs).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las tarjetas regionales por si documentan restricciones adicionales de los datos de entrenamiento.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y sin validación comunitaria amplia.
- Para producción, conviene evaluar por región e idioma concreto, ya que el rendimiento puede variar sustancialmente entre submodelos.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Tarjetas regionales (dentro del repo): WA/README.md, ESA/README.md, AMR/README.md, AP/README.md, EU/README.md, AR/README.md, INN/README.md, INS/README.md, CY/README.md, ET/README.md, OA/README.md, SEA/README.md
- Modelos base: olaverse/YellowMIST-Encoder-15M-WA, -ESA, -AMR, -AP, -EU, -AR, -INN, -INS, -CY, -ET, -OA, -SEA
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
