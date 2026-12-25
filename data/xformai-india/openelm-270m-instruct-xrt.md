# XformAI-india/OpenELM-270M-Instruct-xrt

## Resumen

OpenELM-270M-Instruct-xrt es una conversión del checkpoint OpenELM-270M-Instruct de Apple a ficheros únicos en formato `.xrt`, el runtime de inferencia on-device de XformAI. El modelo original es un transformer decoder-only de 270 millones de parámetros orientado a generación de texto en inglés y diseñado para ejecutarse en dispositivos de recursos limitados. XformAI publica seis variantes cuantizadas (de 16 a 3 bits por peso) generadas directamente desde los pesos publicados por Apple, sin reentrenamiento.

La relevancia de esta ficha radica en que documenta un formato propietario de despliegue en móvil (`.xrt`) con medidas concretas de velocidad: entre 38 y 112 tokens por segundo en un MediaTek Dimensity 1200 con cuatro hilos en CPU, con tamaños de pack que van de 544 MB (q16) a 142 MB (q3). No incluye tokenizador propio (se usa el de Llama 2) ni plantilla de chat, de modo que el modelo simplemente continúa el texto que recibe.

La licencia aplicable es la de Apple (apple-amlr), heredada del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 1,6 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OpenELM de Apple), convertido a formato `.xrt` |
| Parametros totales | 270 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (packs q16, q8, q6, q5, q4, q3) |
| Idiomas soportados | Ingles (la model card solo reporta salidas fluidas en ingles; no se enumeran idiomas oficiales) |
| Licencia | apple-amlr (licencia de Apple para OpenELM) |
| Formato de pesos | `.xrt` (single-file packs para el runtime XRT de XformAI) |

## Arquitectura y entrenamiento

El modelo base es OpenELM-270M-Instruct de Apple, un transformer decoder-only de 270M de parámetros. XformAI no reentrena: convierte directamente el checkpoint publicado por Apple al formato `.xrt`, cambiando únicamente el número de bits por peso entre las distintas variantes. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO.

Como validación de fidelidad de la conversión, la model card indica que el pack de 16 bits elige el mismo token que una implementación de referencia cargada con los pesos originales en 27 de 27 posiciones evaluadas, con una diferencia máxima en la puntuación de 0,00001. La variante q3 se redondea con calibración. El checkpoint no publica tokenizador propio y se distribuye con el tokenizador de Llama 2, siguiendo las indicaciones de los autores del modelo base. No hay plantilla de chat: el modelo continúa el texto de entrada tal cual.

## Capacidades

- Generación de texto en inglés, en modalidad texto a texto.
- Continuación de texto (completion) sin formato conversacional: no aplica plantilla de chat.
- Conocimiento de hechos sencillos, con fiabilidad parcial (la model card reporta aciertos en preguntas simples y fallos en otras, incluso a 16 bits).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés reportado.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Autocompletado de texto en aplicaciones móviles: los packs q3 (142 MB) y q4 (171 MB) permiten ofrecer sugerencias de continuación en inglés sin conexión a la red, con 112 tokens/s medidos en un Dimensity 1200 a cuatro hilos.
- Generación de texto embebida en dispositivos IoT o de gama baja: la variante de 3 bits reduce el peso a 142 MB, lo que facilita incluirlo en firmware o aplicaciones con almacenamiento limitado.
- Prototipado de chatbots simples en inglés: aun sin plantilla de chat, se puede construir un prompt con formato de diálogo y concatenar la respuesta; el pack q8 (274 MB, 92 tokens/s) ofrece un compromiso razonable entre calidad y velocidad.
- Filtrado o clasificación ligera de textos: usar el modelo para generar etiquetas o resúmenes cortos en pipelines on-device donde no hay acceso a una GPU.
- Evaluación de runtimes on-device: sirve como banco de pruebas para medir el rendimiento de XRT en un teléfono concreto (CPU frente a GPU parcial en productos matriciales).
- Educación y demostraciones de IA en el dispositivo: el modelo cabe en un móvil de gama media y permite ilustrar generación de texto sin infraestructura de servidor, con la advertencia de su fiabilidad factual limitada.
- Generación de texto en entornos aislados (air-gapped): al empaquetarse en un único fichero `.xrt` y no requerir descargas adicionales de tokenizador, simplifica el despliegue en dispositivos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares para este modelo ni comparativas con otros modelos).

La model card sí aporta mediciones de velocidad por variante en un MediaTek Dimensity 1200, cuatro hilos, en CPU:

| Variante | Bits por peso | Tamano del pack | Velocidad en telefono |
|---|---|---|---|
| q16 | 16 | 544 MB | 38 tokens/s |
| q8 | 8 | 274 MB | 92 tokens/s |
| q6 | 6 | 239 MB | 93 tokens/s |
| q5 | 5 | 205 MB | 93 tokens/s |
| q4 | 4 | 171 MB | 112 tokens/s |
| q3 | 3 | 142 MB | 112 tokens/s |

La GPU del teléfono puede ejecutar parte del modelo (productos matriciales) y produce texto razonable, pero es más lenta que la CPU en todas las anchuras, por lo que la CPU es la opción por defecto.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el pack completo ocupa entre 142 MB (q3) y 544 MB (q16); habrá que sumar la memoria de trabajo del runtime y la caché de atención, no especificada.
- GPU recomendadas: no se documentan requisitos de GPU; el caso principal es ejecución en CPU de teléfono.
- Cabe en GPU de consumo: sí, por tamaño (270M de parámetros en 3-16 bits), aunque la información proporcionada no reporta pruebas en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: runtime XRT de XformAI mediante el comando `xrt`, con el parámetro `--threads 4` en el ejemplo documentado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 38 tokens/s (q16) hasta 112 tokens/s (q3 y q4) en MediaTek Dimensity 1200, cuatro hilos, CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenELM-270M-Instruct-xrt (este) | 270M | no disponible | 38-112 tokens/s en Dimensity 1200 (CPU, 4 hilos) | apple-amlr | Hugging Face, 0 descargas |
| apple/OpenELM-270M-Instruct | 270M | no disponible | no disponible | apple-amlr | Hugging Face (modelo base) |
| Otras alternativas de ~270M cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento de modelos comparables, por lo que la comparación se limita a señalar el modelo base y la ausencia de benchmarks de referencia.

## Limitaciones y advertencias

- Riesgo de alucinación y errores factuales: la propia model card advierte de que el modelo falla preguntas sencillas (por ejemplo, el punto de congelación del agua) en todas las cuantizaciones, incluida la de 16 bits.
- Sin plantilla de chat: no es un modelo conversacional; solo continúa el texto recibido, lo que exige construir manualmente el formato de diálogo si se usa en aplicaciones conversacionales.
- Tokenizador de terceros: usa el tokenizador de Llama 2 en lugar de un tokenizador propio de Apple.
- Idiomas: solo se reporta inglés fluido; no hay datos de calidad en otros idiomas, incluido el castellano.
- Longitud de contexto no documentada, lo que impide dimensionar aplicaciones con contextos largos.
- Formato propietario: los packs `.xrt` requieren el runtime XRT de XformAI; no se documenta interoperabilidad con ecosistemas estándar (GGUF, safetensors, ONNX).
- Licencia apple-amlr: conviene revisar las condiciones de Apple antes de usos comerciales; no se ofrecen datos aquí sobre restricciones específicas de uso comercial.
- Modelo en fase inicial en Hugging Face: 0 descargas y 0 likes, creado el 16 de diciembre de 2026, sin señales de comunidad ni validación independiente.
- Las variantes de menor precisión (q3, q4) cambian la salida cualitativa en algunas preguntas respecto a la versión de 16 bits, según los ejemplos de la model card.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/XformAI-india/OpenELM-270M-Instruct-xrt
- Licencia (apple-amlr): https://huggingface.co/apple/OpenELM-270M-Instruct/blob/main/LICENSE
- Modelo base: apple/OpenELM-270M-Instruct (referenciado como `base_model`; sin URL directa en la información disponible)
- Paper, blog, repositorio de XRT y demos: no disponibles en la información proporcionada.
