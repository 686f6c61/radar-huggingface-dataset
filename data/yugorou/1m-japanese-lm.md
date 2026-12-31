# YUGOROU/1m-japanese-lm

## Resumen

`YUGOROU/1m-japanese-lm` es un modelo de lenguaje japonés de aproximadamente 1 millón de parámetros publicado por el usuario YUGOROU en Hugging Face, con licencia MIT. No es un modelo de propósito general: es un experimento de prueba de concepto en el que la red aprende una **lengua artificial diseñada** (un lenguaje intermedio estructurado con gramática explícita) y un conversor basado en reglas se encarga únicamente de la realización superficial en japonés. La cadena de conversión entre significado, secuencia de tokens de la lengua artificial y oración japonesa es reversible sin pérdida.

Se publican dos checkpoints: v0.1 (682.240 parámetros, vocabulario de 193 tokens, 300 millones de tokens de entrenamiento) y v0.2 (693.248 parámetros, vocabulario de 279 tokens, 500 millones de tokens, con vocabulario y dominios ampliados). Ambos usan una arquitectura **Looped Transformer** (preludio de 1 capa, bloque recurrente de 2 capas iterado 8 veces y coda de 1 capa), con dimensión oculta 128, FFN de 256 y 4 cabezas de atención.

Su relevancia es de investigación, no de producto: demuestra que un modelo diminuto puede aprender de forma fiable gramáticas composicionales y generalizar a combinaciones no vistas, manteniendo cero violaciones de restricciones en generación incondicional incluso al multiplicar el espacio semántico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (preludio 1 + recurrente 2 x 8 iteraciones + coda 1) |
| Parametros totales | 682.240 (v0.1) / 693.248 (v0.2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `checkpoint.pt` / `checkpoint-v02.pt`, sin versiones GGUF) |
| Idiomas soportados | japonés (`ja`), mediante realizador basado en reglas |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pt`, `checkpoint-v02.pt`) |

Detalles adicionales por checkpoint:

| Parametro | v0.1 | v0.2 |
|---|---|---|
| Vocabulario | 193 | 279 |
| Dimension oculta | 128 | 128 |
| Dimension FFN | 256 | 256 |
| Cabezas de atencion | 4 | 4 |
| Tokens de entrenamiento | 300M | 500M |
| Pasos de entrenamiento | 195.313 | 244.141 |
| Loss final | 1,0495 | 1,2266 |
| Hardware de entrenamiento | NVIDIA L4 (HF Jobs) | RTX Pro 6000 (HF Jobs) |
| Tiempo de entrenamiento | 2 h 10 min 54 s | ~1 h 52 min |

## Arquitectura y entrenamiento

La arquitectura es un **Looped Transformer**: una capa de preludio, un bloque recurrente de 2 capas que se aplica 8 veces sobre el mismo estado, y una capa de coda. Con 128 dimensiones ocultas, FFN de 256 y 4 cabezas de atención, el modelo pesa menos de un millón de parámetros. El entrenamiento se realizó en HF Jobs (v0.1 sobre una NVIDIA L4; v0.2 sobre una RTX Pro 6000) durante 300M y 500M tokens respectivamente, con pérdidas finales de 1,0495 y 1,2266.

La innovación no está en el escalado, sino en el **diseño del lenguaje objetivo**. El modelo no genera japonés directamente: genera secuencias de una lengua artificial con gramática explícita. En v0.1 la gramática cubre marcos de declaración/interrogación, cortesía, tiempo y polaridad, más slots de tiempo, lugar, meta, compañía y objeto, con un léxico de 26 verbos, 49 nombres y 19 expresiones temporales del dominio de conversación cotidiana (comida, agendas). v0.2 añade un segundo tipo de oración (predicativa), modificación adjetival, slots de adverbio, clasificadores numéricos y nuevos dominios (aficiones, viajes, familia/mascotas), con 38 verbos, 65 nombres, 22 expresiones temporales, 22 adjetivos, 10 adverbios y 10 clasificadores. Una función `normalize()` corrige automáticamente contradicciones de entrada (la orientación de la expresión temporal prevalece sobre el tiempo del marco; las violaciones de slot se descartan con notificación). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de secuencias en una lengua artificial con gramática formal estricta (marcos de declaración/interrogación, cortesía, tiempo, polaridad).
- Generación condicionada por prefijo: se especifica solo el marco de habla (por ejemplo, cortesía) o el marco más tiempo y lugar, y el modelo completa el resto.
- Composición de slots: tiempo, lugar, meta, compañía, objeto, adverbio, clasificadores numéricos y predicados adjetivales (v0.2).
- Conversión reversible sin pérdida entre significado, tokens de lengua artificial y oración japonesa, mediante codificador/analizador exacto y realizador por reglas.
- Generalización a combinaciones de slots no vistas durante el entrenamiento.
- Interfaz de chat por CLI y por Web UI, además de API de Python.
- No dispone de tool calling, ni modo de razonamiento con etiquetas think, ni capacidades de visión o audio.

## Casos de uso

- Investigación sobre gramáticas composicionales: permite estudiar hasta qué punto un transformer recurrente de menos de un millón de parámetros aprende reglas formales y generaliza a composiciones no vistas, con métricas de validez gramatical y limpieza de restricciones.
- Estudio de arquitecturas recurrentes con pesos compartidos: el esquema preludio + bloque recurrente x 8 iteraciones + coda sirve como banco de pruebas de bajo coste (menos de 2 horas de entrenamiento en una GPU de consumo profesional).
- Generación controlada de oraciones japonesas en dominios cerrados: dado un marco de cortesía y un tiempo, el modelo produce una oración japonesa válida dentro del léxico definido (comida, agendas, viajes, aficiones, familia), útil como generador de datos sintéticos etiquetados.
- Evaluación de separación entre semántica y realización superficial: el diseño con realizador basado en reglas permite aislar errores de contenido frente a errores de forma, algo difícil de medir en modelos de lenguaje estándar.
- Enseñanza y demostración de lingüística computacional: el modelo y su gramática explícita son un ejemplo didáctico de lenguaje intermedio con inversión exacta, ejecutable en local sin GPU dedicada.
- Pruebas de normalización y validación de entradas: la función `normalize()` y las métricas de violaciones de restricciones permiten validar pipelines de entrada con contradicciones de tiempo o slots.
- Prototipado de interfaces de conversación en japonés con vocabulario restringido: mediante la API de Python (`build_prefix`, `generate_utterance`) se pueden construir demos interactivas con el Web UI integrado.

## Benchmarks y rendimiento

| Metrica | v0.1 (300M tokens) | v0.2 (500M tokens) |
|---|---|---|
| Tasa de validez gramatical | 1,000 | 1,000 |
| Tasa de limpieza de restricciones | 1,000 (0 violaciones) | 1,000 (0 violaciones en 128) |
| Continuación de prefijo limpia (distribución de entrenamiento) | 1,000 | 1,000 |
| Continuación de prefijo limpia (composiciones no vistas) | 1,000 | 0,984 |
| Brecha de generalización | +0,000 | +0,016 |
| Juez LLM: naturalidad | 3,94 / 5,00 | 3,94 / 5,00 |
| Juez LLM: correspondencia de significado | 5,00 / 5,00 | 4,88 / 5,00 |
| Juez LLM: adecuación al dominio | 3,50 / 5,00 | 4,50 / 5,00 |

El autor destaca que v0.2 mantiene cero violaciones de restricciones en generación incondicional pese a pasar de 193 a 279 tokens de vocabulario y ampliar el espacio semántico en aproximadamente 12.000 millones de veces, y que la ampliación de dominios mejora la adecuación de dominio de 3,50 a 4,50. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los checkpoints rondan los 682.000 y 693.000 parámetros en precisión estándar de PyTorch, por lo que caben holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: ninguna en particular; el entrenamiento se realizó en NVIDIA L4 y RTX Pro 6000, pero la inferencia funciona en cualquier hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: el repositorio del autor (`github.com/YUGOROU/1m-lm`) con `uv sync`, CLI (`python -m m1_japanese_lm.chat --ckpt checkpoint-v02.pt`) y Web UI (`--serve --port 8000`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YUGOROU/1m-japanese-lm | ~0,68-0,69 M | no disponible | Lengua artificial + realizador por reglas | MIT | Hugging Face + GitHub |
| GPT-2 small (referencia de tamano) | ~124 M | 1.024 tokens | LM estándar en inglés | MIT | Ampliamente disponible |
| TinyStories (referencia de tamano) | ~1-33 M | no disponible | LM en inglés para narrativa simple | no disponible | Hugging Face |

La comparación es únicamente orientativa: no se dispone de modelos comparables en la misma categoría (lengua artificial con realizador por reglas para japonés). Frente a un LM estándar del mismo orden de magnitud, este modelo no busca fluidez abierta, sino validez formal y reversibilidad exacta.

## Limitaciones y advertencias

- No es un modelo de lenguaje de propósito general: solo genera secuencias válidas dentro de la gramática artificial definida y el léxico cerrado de cada versión.
- El japonés de salida lo produce un realizador basado en reglas, no la red; la calidad depende del diccionario y de las reglas del repositorio.
- El vocabulario es muy reducido (193 y 279 tokens) y los dominios están acotados (comida, agendas, aficiones, viajes, familia/mascotas); fuera de ellos no hay cobertura.
- La generalización a composiciones no vistas es alta pero no perfecta en v0.2 (0,984, brecha de +0,016), frente al 1,000 de v0.1.
- La pérdida final de v0.2 (1,2266) es mayor que la de v0.1 (1,0495), coherente con un vocabulario y un espacio semántico más amplios; no debe interpretarse como mejora en métricas estándar.
- La evaluación se basa en métricas internas y en un juez LLM, con naturalidad de 3,94/5,00; no hay benchmarks externos publicados.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni soporte.
- El tamaño del repositorio es de 0,0 GB y el número de descargas es muy bajo (59), lo que sugiere un proyecto de investigación sin mantenimiento garantizado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto más allá de las propias de un modelo de este tamaño y alcance.

## Enlaces

- Hugging Face: https://huggingface.co/YUGOROU/1m-japanese-lm
- Repositorio GitHub: https://github.com/YUGOROU/1m-lm
