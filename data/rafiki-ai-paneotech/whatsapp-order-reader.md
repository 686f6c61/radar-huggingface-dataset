# rafiki-ai-paneotech/whatsapp-order-reader

## Resumen
WhatsApp order reader es un modelo de clasificación de tokens (NER) desarrollado por Rafiki AI (PANEOTECH) para extraer automáticamente los componentes de un pedido enviado por clientes a pequeños comercios a través de WhatsApp. Detecta siete tipos de entidades: producto, cantidad, unidad, variante, lugar de entrega, hora y forma de pago, en mensajes en kiswahili, sheng, inglés y francés.

El modelo parte de jhu-clsp/mmBERT-small (MIT) y se ha ajustado como clasificador BIO de 15 etiquetas con una ventana máxima de 96 tokens y la matriz de embeddings congelada. Con unos 140 millones de parámetros y 563 MB en float32, está pensado para ejecutarse en CPU (mediana de 0,10 s por mensaje), lo que lo hace viable en entornos de bajos recursos.

Es relevante ahora porque aborda un problema real de las economías informales africanas (dukas, farmacias, ferreterías, tiendas de gas) con datos sintéticos sin información de clientes reales y con una evaluación explícita de sus límites: los campos `variant` y `pay` siguen siendo poco fiables (F1 0,47 y 0,40), y el modelo está diseñado como borrador para que un humano o agente confirme el pedido, no como decisor autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: jhu-clsp/mmBERT-small), ajustado como clasificador BIO de 15 etiquetas |
| Parametros totales | 140.647.311 (~140 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens (máximo de entrenamiento) |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 safetensors |
| Idiomas soportados | sw (kiswahili y sheng), en, fr |
| Licencia | MIT (modelo base también MIT) |
| Formato de pesos | safetensors (float32, 563 MB) |

## Arquitectura y entrenamiento
El modelo se construye sobre jhu-clsp/mmBERT-small (revisión `abc32620`), un encoder transformer multilingüe de la familia ModernBERT. Se ajustó durante 2 epochs en CPU (41 minutos) con la matriz de embeddings de 256k tokens mantenida congelada, produciendo un clasificador BIO de 15 etiquetas cuyas salidas son spans con offsets de caracteres `{"start", "end", "label"}`.

El entrenamiento usó 4.500 mensajes compuestos por scripts con semilla (3.000 de la ronda 1, semilla 20261223; 1.500 de la ronda 2, semilla 20261224) a partir de fragmentos escritos con asistencia de IA, marcas ficticias y nombres de lugar públicos. Los datos cubren cantidades con artículo, palabras de dinero en sheng ("mbao", "soo", "thao") que nunca se etiquetan como cantidad, tamaños pegados al producto ("2kg", "500ml"), 42 frases adicionales de pago, correcciones del tipo "make it 3 not 2", muletillas de notas de voz y 26 productos nuevos. No se usó información de clientes reales. Un test de fuga comprueba que ninguna frase de los conjuntos reservados comparte seis palabras consecutivas con el entrenamiento (con una excepción si se separa "I'm" en dos palabras). Las puntuaciones de span con probabilidad media por debajo de `min_confidence` = 0,3 se descartan.

## Capacidades
- Extracción de entidades en mensajes de WhatsApp/SMS: `product`, `qty`, `unit`, `variant`, `place`, `time` y `pay`.
- Reconocimiento de cantidades numéricas y en forma de artículo ("a crate", "un sac", "mbili", "deux").
- Detección de tamaños pegados al producto ("6kg", "12,5 kg", "500ml").
- Comprensión de formas de pago locales: "M-Pesa", "nitatuma doo", "en liquide", "paying on arrival".
- Tratamiento específico de Sheng: las palabras de dinero ("mbao", "soo", "thao") no se etiquetan como cantidad.
- Manejo de correcciones y muletillas en mensajes de voz transcritas ("make it 3 not 2").
- Clasificación monolingüe por mensaje en kiswahili, sheng, inglés y francés.
- No siguen una conversación, no leen precios ni totales y no ofrecen tool calling ni razonamiento multi-paso.

## Casos de uso
- Borrador de pedidos en comercios de barrio: el modelo lee el mensaje del cliente y genera un borrador estructurado que el dueño de la duka, tienda o farmacia confirma antes de preparar la mercancía; su tamaño pequeño permite ejecutarlo en un móvil o PC básica.
- Integración en un bot de WhatsApp para tiendas: un agente recupera los spans `product`, `qty` y `unit` y se los lee de vuelta al cliente ("¿un paquete de 6 kg, entregado en X?") antes de confirmar.
- Investigación en extracción de información en kiswahili, sheng y francés africano de chat: el modelo puede usarse como punto de partida o comparable para experimentos con datos multilingües de bajo recurso.
- Triage de pedidos en agregadores de comercios: en lugar de reenviar mensajes en bruto a operadores humanos, pre-parsear las entidades permite enrutar el pedido a la tienda correcta o priorizar los que incluyen lugar y hora de entrega.
- Extracción de dirección y franja horaria para logística de última milla en zonas urbanas africanas, usando `place` y `time` como pistas preliminares que luego se validan.
- Análisis agregado de patrones de demanda: contar cuántos clientes piden un producto o forma de pago (M-Pesa frente a efectivo) sobre un corpus de mensajes, sin la necesidad de un LLM grande.
- Detección de menciones de pago en flujos semi-automáticos: el campo `pay` sirve para señalar "se mencionó un método de pago" y disparar la confirmación humana correspondiente.

## Benchmarks y rendimiento
Exact-span F1 (un span solo cuenta si coincide en inicio, fin y etiqueta). Conjunto reservado de la ronda 2 (120 mensajes escritos por un redactor independiente que no vio los datos de entrenamiento ni sus generadores: sw 35, sheng 25, en 30, fr 30). Ronda 1 es la versión anterior no publicada, entrenada solo con los primeros 3.000 mensajes.

| Conjunto reservado | Modelo | Todos los campos | product | qty | unit | variant | place | time | pay | Mensajes exactos |
|---|---|---|---|---|---|---|---|---|---|---|
| Ronda 2 | round 1 | 0,73 | 0,75 | 0,90 | 0,90 | 0,36 | 0,71 | 0,63 | 0,15 | 13 |
| Ronda 2 | round 2 | 0,80 | 0,82 | 0,95 | 0,93 | 0,47 | 0,85 | 0,74 | 0,40 | 24 |
| Ronda 1 | round 1 | 0,74 | 0,70 | 0,88 | 0,88 | 0,42 | 0,77 | 0,66 | 0,60 | 11 |
| Ronda 1 | round 2 | 0,77 | 0,73 | 0,89 | 0,91 | 0,50 | 0,86 | 0,64 | 0,57 | 13 |

Desglose por idioma en el conjunto de la ronda 2 (todos los campos, ronda 1 / ronda 2): sw 0,71 / 0,78, sheng 0,69 / 0,77, en 0,77 / 0,88, fr 0,72 / 0,76. En los casos difíciles: palabras de dinero en sheng mal etiquetadas como cantidad (7 de 24 en ronda 1 frente a 1 de 24 en ronda 2), cantidades con artículo (45 / 48 de 48) y tamaños pegados al producto (F1 0,49 / 0,76).

## Requisitos de hardware
- Modelo de ~140 M de parámetros y 563 MB en float32: no cabe únicamente por tamaño en GPU, pero está pensado para CPU, con 0,10 s de mediana por mensaje.
- No requiere GPU: puede ejecutarse en placas ARM, portátiles modestos o fragmentos SBOM de bajo coste.
- En caso de usar GPU, cualquier tarjeta con >1 GB de VRAM server; no hay tests publicados en A100/H100/RTX 4090.
- Despliegue con `transformers` 4.48 o superior (entrenado con 5.19.0) y `torch`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (los pesos son safetensors, no GGUF).
- No hay cifras publicadas de throughput batched ni de latencia en GPU.

## Comparativa con modelos similares
El autor indica que los chat models generalistas puntúan mejor en el mismo conjunto reservado (0,82 a 0,88 frente a 0,74 en la ronda 1), pero no publica los nombres ni las fichas de esos modelos.

| Modelo | Parámetros | Contexto | F1 (todos los campos) | Licencia | Ejecución |
|---|---|---|---|---|---|
| WhatsApp order reader (ronda 2) | ~140 M | 96 tokens | 0,80 (conjunto ronda 2) | MIT | CPU |
| Round 1 (versión anterior, no publicada) | ~140 M | 96 tokens | 0,73 (conjunto ronda 2) | MIT | CPU |
| Chat models generalistas (no especificados) | no disponible | no disponible | 0,82-0,88 (conjunto ronda 1) | no disponible | no disponible |

## Limitaciones y advertencias
- Los spans de pago raramente coinciden exactamente (F1 0,40): el modelo encuentra una frase de pago en 43 de los 44 mensajes que lo tienen, pero los límites del span difieren del anotador humano. Tratar `pay` como "se mencionó un pago" y no como un dato fiable.
- `variant` es el campo más débil (F1 0,47), con problemas para tamaños, marcas y tipos.
- Los modelos chat generalistas puntúan mejor en el mismo conjunto; este modelo prioriza tamaño, coste y ejecución local, no la precisión máxima.
- Datos de entrenamiento completamente sintéticos (marcas ficticias, lugares públicos) y conjuntos reservados pequeños escritos con asistencia de IA, no por hablantes nativos de cada idioma. Medir con mensajes reales propios.
- Contexto máximo de 96 tokens: los mensajes largos se truncan o deben dividirse manualmente.
- No funciona en modo conversacional: no sigue hilos, no corrige entre mensajes, no lee precios ni totales, y no produce direcciones aptas para sistemas de reparto.
- Licencia MIT, sin restricciones de uso comercial conocidas, pero el modelo se publica como material de investigación y borrador, no como decisor autónomo.
- El código en `code/` se distribuye solo para lectura y espera la estructura del repositorio original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/whatsapp-order-reader
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper de referencia (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Organización: https://huggingface.co/rafiki-ai-paneotech
