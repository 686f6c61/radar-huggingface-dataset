# Suraponn/typhoon-ocr2-2b

## Resumen

Typhoon OCR V2 2B es un modelo de visión-lenguaje especializado en el análisis y parseo de documentos, desarrollado por el equipo de OpenTyphoon (publicado en Hugging Face bajo el usuario Suraponn). Su función principal es recibir la imagen de una página y devolver sus elementos de maquetación en orden de lectura, cada uno con una categoría (13 tipos posibles), una caja delimitadora y su texto asociado. Las tablas se emiten como HTML, las fórmulas como LaTeX y el resto del texto como Markdown, todo dentro de una lista JSON.

El modelo es un *fine-tune* de Infinity-Parser2-Flash (infly), sobre el que se aplicó primero un ajuste supervisado con datos tailandeses curados y datos públicos en inglés y chino, y después una etapa de GRPO con recompensas que penalizan las salidas que agotan el límite de tokens, orientada a corregir bucles de repetición en páginas fotografiadas. El objetivo declarado es elevar la precisión en tailandés sin degradar el rendimiento en inglés.

Con 2.213.241.664 parámetros en BF16 y arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), el modelo se posiciona como una alternativa ligera y de licencia Apache 2.0 para pipelines de digitalización documental en contextos bilingües tailandés-inglés. Se publica junto a una variante menor de 0.8B y cuenta con versiones GGUF, MLX, paquete en Ollama y una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), visión-lenguaje |
| Parametros totales | 2.213.241.664 (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8, INT4 (GGUF); MLX 8-bit y 4-bit; bf16 en MLX |
| Idiomas soportados | Tailandés (th) e inglés (en); los datos de entrenamiento incluyen chino, no evaluado por separado |
| Licencia | Apache 2.0 (sujeto a los Términos y Condiciones de OpenTyphoon) |
| Formato de pesos | safetensors (repo de 4.5 GB); GGUF y MLX disponibles en repos separados |
| Entrada | Una imagen de página; entrenado con imágenes de hasta 4 MP, benchmarks con hasta 16.7 MP |
| Salida | Lista JSON de elementos de maquetación en un bloque de código `json` |

## Arquitectura y entrenamiento

El modelo parte de Infinity-Parser2-Flash, un parser visual basado en la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), que combina un codificador visual con un decodificador de lenguaje para tareas de imagen-a-texto. Sobre esa base se aplicó un ajuste supervisado (SFT) con datos tailandeses curados y datos públicos en inglés y chino, seguido de una etapa de optimización con GRPO mediante un adaptador LoRA que después se fusionó en los pesos en fp32 y se almacenó en bf16.

La innovación técnica destacable es el uso de GRPO con recompensas que asignan cero a las salidas que alcanzan el límite de tokens, diseñado específicamente para mitigar los bucles de repetición que aparecen en páginas fotografiadas. El modelo está entrenado para emitir una estructura JSON con cajas delimitadoras y categorías de elemento, lo que lo distingue de la versión anterior (Typhoon OCR 1.5), que devolvía únicamente Markdown sin posiciones. Los datos concretos de número de tokens de entrenamiento y composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Parseo de documentos con maquetación: devuelve elementos en orden de lectura con categoría (13 tipos, como título, texto, tabla, fórmula, encabezado y pie de página) y caja delimitadora.
- Reconocimiento de tablas con salida en HTML y de fórmulas con salida en LaTeX.
- Conversión de la salida JSON a Markdown mediante código, con o sin encabezados y pies de página.
- Respuesta a preguntas visuales de forma libre sobre un documento (visual question answering).
- Clasificación de documentos.
- Extracción de información clave en formato JSON.
- Lectura de tablas, fórmulas y gráficos de forma aislada.
- Conversión de gráficos a datos (chart-to-data).
- Capacidades multilingües centradas en tailandés e inglés.
- No se menciona soporte de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo procesa imágenes de páginas y devuelve la estructura completa con cajas delimitadoras, lo que permite reconstruir el documento original y alimentar sistemas de gestión documental con metadatos de posición.
- Extracción de datos de facturas y formularios: mediante la tarea de extracción de información clave a JSON, se pueden obtener campos estructurados directamente de la imagen, adecuado para automatizar la entrada de datos en sistemas contables.
- Procesamiento de tablas financieras: la salida en HTML permite reconstruir tablas complejas de informes y balances para su posterior carga en bases de datos o hojas de cálculo.
- Conversión de documentación científica: las fórmulas se emiten en LaTeX, lo que facilita la migración de artículos escaneados a entornos de composición como LaTeX o Markdown con matemáticas.
- Atención al ciudadano y consulta de documentos: la capacidad de VQA permite responder preguntas libres sobre el contenido de una página, útil en portales de servicio público que reciben documentos escaneados.
- Digitalización de páginas fotografiadas con móvil: el entrenamiento con GRPO orientado a páginas fotografiadas (MDPBench fotografiadas de 65.3 a 79.7) lo hace adecuado para capturas con cámara en lugar de escáner.
- Clasificación automática de documentos entrantes: la tarea de clasificación permite enrutar documentos a distintos flujos de trabajo sin intervención manual.
- Despliegue en entornos con recursos limitados: con 2B parámetros y versiones GGUF/MLX, puede ejecutarse en hardware de consumo para procesar lotes pequeños de documentos.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo con su base, Infinity-Parser2-Flash, ejecutando ambos con el mismo prompt, ajustes y scripts, con vLLM 0.27.1 en modo eager.

| Benchmark | Infinity-Parser2-Flash | Typhoon OCR V2 2B | Cambio |
|---|---:|---:|---|
| MDPBench, páginas tailandesas ↑ | 61.3 | 81.3 | +20.0 |
| MDPBench, páginas inglesas ↑ | 75.4 | 78.4 | +3.0 |
| MDPBench, páginas fotografiadas ↑ | 65.3 | 79.7 | +14.4 |
| MDPBench, páginas digitales ↑ | 78.9 | 81.3 | +2.4 |
| MDPBench, global ↑ | 68.3 | 79.8 | +11.5 |
| ThaiOCRBench ↑ | 35.0 | 59.9 | +24.9 |
| SEA-DocBench, tailandés NED ↓ | 0.1268 | 0.1059 | −0.0209 (mejor) |
| SEA-DocBench, inglés NED ↓ | 0.1264 | 0.1248 | −0.0016 (mejor) |
| olmOCR-bench ↑ | 84.4 | 84.7 | +0.3 |
| OmniDocBench v1.6 ↑ | 91.03 | 90.97 | −0.06 |

La model card también reporta mejoras frente a la versión anterior Typhoon OCR 1.5 2B: MDPBench de 66.0 a 79.8 (páginas tailandesas de 68.9 a 81.3), olmOCR-bench de 62.0 a 84.7, OmniDocBench v1.6 de 70.97 a 90.97 y SEA-DocBench NED de 0.1726 a 0.1153 (menor es mejor). No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican directamente a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.4 GB en BF16 para los pesos (2.213 M de parámetros), con overhead adicional para el codificador visual y las activaciones; en INT8 en torno a 2.2 GB y en INT4 en torno a 1.1 GB, más el coste de procesar imágenes de alta resolución.
- GPU recomendadas: se indica el uso de vLLM 0.30.0 o superior; no se especifican modelos de GPU concretos en la información disponible.
- Cabe en GPU de consumo: sí, con las cuantizaciones INT8 e INT4 (GGUF/MLX) es viable en GPU domésticas con 8 GB o más de VRAM; en BF16 requiere al menos 8 GB y margen para imágenes grandes.
- Opciones de despliegue: vLLM (0.30.0 o superior), llama.cpp mediante los pesos GGUF, Ollama (`ollama run SuraponOCR/typhoon-ocr2-2b`, con etiquetas `bf16`, `int8` e `int4`), MLX para Apple Silicon, el paquete Python `typhoon-ocr2` y la API compatible con OpenAI de OpenTyphoon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisito operativo importante: toda imagen cuyo lado largo sea inferior a 1.600 px debe ampliarse a 1.600 px antes de enviarla; el paquete `typhoon-ocr2` lo hace automáticamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Typhoon OCR V2 2B | 2B | th, en | Apache 2.0 | Objeto de esta ficha; MDPBench global 79.8, olmOCR-bench 84.7 |
| Infinity-Parser2-Flash | no disponible | en, zh (débil en th) | no disponible | Modelo base; MDPBench global 68.3, tailandés 61.3 |
| Typhoon OCR 1.5 2B | 2B | th, en | no disponible | Versión anterior; sin cajas delimitadoras, MDPBench 66.0 |
| Typhoon OCR V2 0.8B | 0.8B | th, en | no disponible | Variante menor publicada junto a este modelo, para parseo a menor coste |

No se dispone en la información proporcionada de comparaciones con otros parsers documentales de la competencia (por ejemplo, modelos OCR generalistas de otros proveedores), por lo que la comparativa se limita a la familia Typhoon y al modelo base.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado principalmente para tailandés e inglés; el rendimiento en otros idiomas, incluido el chino presente en los datos de entrenamiento, no se ha evaluado de forma separada.
- Riesgo de bucles de repetición en páginas fotografiadas: la etapa de GRPO se diseñó precisamente para mitigarlo, pero la propia model card indica que era un problema del modelo base, por lo que conviene monitorizar salidas largas en producción.
- Requisito de preprocesado obligatorio: las imágenes con lado largo inferior a 1.600 px deben ampliarse; omitir este paso degrada los resultados.
- La salida es una lista JSON con cajas delimitadoras y categorías; los consumidores deben validar y parsear esa estructura, y la conversión a Markdown requiere código adicional.
- El uso está sujeto a los Términos y Condiciones de OpenTyphoon además de la licencia Apache 2.0, lo que conviene revisar antes de un despliegue comercial.
- No hay información disponible sobre sesgos específicos, tasas de alucinación medidas ni límites de longitud de contexto.
- Los benchmarks reportados usan imágenes de hasta 16.7 MP, mientras que el entrenamiento usó hasta 4 MP; el comportamiento con imágenes de resolución muy superior a la de entrenamiento no está documentado.
- Se recomienda vLLM 0.30.0 o superior; versiones anteriores pueden no ser compatibles con la arquitectura Qwen3.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraponn/typhoon-ocr2-2b
- Modelo base: https://huggingface.co/infly/Infinity-Parser2-Flash
- Versión 0.8B: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Versión anterior 1.5 2B: https://huggingface.co/typhoon-ai/typhoon-ocr1.5-2b
- Pesos GGUF: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-GGUF
- Pesos MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-8bit
- Ollama: https://ollama.com/SuraponOCR/typhoon-ocr2-2b
- Paquete Python: https://pypi.org/project/typhoon-ocr2/
- Código del paquete: https://github.com/srn-source/typhoon-ocr2
- Código de evaluación: https://github.com/srn-source/evaluation_thai_ocr
- Informe técnico: https://arxiv.org/abs/2611.27494
- Paper adicional: https://arxiv.org/abs/2601.14722
- Demo (Typhoon OCR Playground): https://playground.opentyphoon.ai/ocr
- Documentación de la API: https://docs.opentyphoon.ai/
- Términos y condiciones: https://opentyphoon.ai/tac
- Sitio web: https://opentyphoon.ai
