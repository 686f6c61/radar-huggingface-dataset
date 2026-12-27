# Xylolabs/Mistral-7B-v0.3-MLX-4bit

## Resumen

Xylolabs/Mistral-7B-v0.3-MLX-4bit es una cuantización a 4 bits del modelo base Mistral-7B-v0.3 de Mistral AI, empaquetada específicamente para la librería `mlx-lm` de Apple. Los pesos ocupan 4,203 GB en el repositorio (4,2 GB) y están pensados para ejecutarse en Apple Silicon, con soporte de hasta 32K tokens de contexto según la model card. El autor es Xylolabs y la licencia es Apache-2.0.

El modelo resuelve el problema de desplegar Mistral-7B-v0.3 en hardware de Apple con memoria unificada limitada, reduciendo el tamaño de referencia BF16 a una fracción manteniendo una fidelidad de decodificación medida frente al modelo original. Según el autor, la versión 4-bit alcanza un acuerdo Top-1 medio del 93,7% con BF16 (93,2% en WikiText-2, 94,8% en chat y 93,1% en texto held-out) y una divergencia KL de 0,0176 en WikiText-2.

Es relevante ahora porque permite ejecutar localmente un transformer de 7B en equipos Mac sin GPU convencional, evitando servicios en la nube, y porque el autor publica métricas de degradación cuantizada comparables entre configuraciones de 3, 4, 6 y 8 bits, datos poco habituales en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base Mistral-7B-v0.3; detalles de bloques no disponibles) |
| Parametros totales | No disponible (modelo base de 7B; el recuento no ha sido verificado por la plataforma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (hasta 32K en Apple Silicon según la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica además variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors cuantizados para MLX (`mlx-lm`) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización post-entrenamiento (PTQ) del modelo `mistralai/Mistral-7B-v0.3`. La arquitectura subyacente es un transformer de tipo decoder-only; la información proporcionada no detalla el número de capas, dimensión oculta, cabezas de atención ni la composición exacta del dataset de entrenamiento del modelo base.

No se dispone de datos sobre procesos de RLHF, DPO ni otras etapas de alineamiento en la información disponible. La información técnica destacable se centra en la metodología de cuantización: el autor publica mediciones de fidelidad frente a BF16 mediante divergencia KL y acuerdo Top-1 sobre tres corpus (WikiText-2, chat y texto held-out), tanto para la versión 4-bit como para las variantes de 3, 6 y 8 bits. Las variantes de 3 y 4 bits se sitúan por debajo de 4,5 bpw para configuraciones con memoria restringida. La cuantización se destina a `mlx-lm` y no se incluye información sobre calibrators, grupos de cuantización ni esquemas por capa.

## Capacidades

- Generación de texto autoregresiva con `mlx-lm` (pipeline `text-generation`).
- Contexto extenso: la model card indica que los pesos de 4,2 GB funcionan en Apple Silicon con hasta 32K tokens de contexto.
- Ejecución local en Apple Silicon con memoria unificada, sin GPU dedicada.
- Compatibilidad con el ecosistema `mlx-lm` (`mlx_lm.generate`, etc.).
- La fidelidad medida frente a BF16 es de ~93-95% Top-1, lo que permite tareas de generación general con degradación acotada respecto al modelo original.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en esta cuantización; dichas capacidades dependerían del modelo base y no están verificadas aquí.

## Casos de uso

- Generación de texto local en Mac: ejecutar el modelo con `mlx_lm.generate` sobre Apple Silicon para prototipado, redacción asistida o completado de texto sin enviar datos a un servicio externo.
- Complemento de aplicaciones de escritorio en macOS: integración embebida en herramientas nativas que necesiten generación de texto offline con una huella de ~4,2 GB.
- Evaluación de cuantizaciones: usar la variante 4-bit como referencia reproducible (con métricas de KL y Top-1 frente a BF16 publicadas) para comparar pipelines de inferencia cuantizada en MLX.
- Procesamiento de documentos de longitud media: aprovechar la ventana de hasta 32K tokens para resumir informes o extraer información de textos largos en local.
- Pipeline de desarrollo y pruebas sin coste de API: validar prompts y flujos de generación en un equipo Mac antes de portarlos a un entorno de producción con GPU.
- Prototipado de asistentes privados: desplegar un generador de texto que permanece en el dispositivo para casos donde la residencia local de los datos sea requisito.
- Bases de comparación de rendimiento: servir como punto de referencia de calidad/fidelidad frente a las variantes de 3, 6 y 8 bits del mismo autor para elegir el equilibrio tamaño/fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas finales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16:

| Variante | Size (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 3,528 | 0,0576 | 89,6% | 0,0449 | 90,9% | 0,0401 | 90,6% |
| **MLX 4-bit** | 4,203 | 0,0176 | 93,2% | 0,0129 | 94,8% | 0,0162 | 93,1% |
| MLX 6-bit | 6,070 | 0,0011 | 98,3% | 0,0008 | 98,8% | 0,0009 | 98,4% |
| MLX 8-bit | 7,701 | 0,0005 | 98,7% | 0,0005 | 99,1% | 0,0007 | 98,9% |

La model card señala además un acuerdo Top-1 medio del 93,7% con BF16 para la versión 4-bit. Los textos y el método de medición se remiten a `BENCHMARKS.md`.

## Requisitos de hardware

- Huella en disco y peso de carga: 4,203 GB de pesos 4-bit en safetensors; el repositorio ocupa 4,2 GB.
- Hardware objetivo: Apple Silicon con memoria unificada; la model card indica ejecución en Apple Silicon con hasta 32K de contexto.
- VRAM estimada: no disponible como dato publicado; la ejecución en MLX utiliza memoria unificada del sistema, y el tamaño de pesos (4,203 GB) es el dato concreto disponible para dimensionar.
- GPU recomendadas: no se especifican GPU NVIDIA/AMD; el modelo está empaquetado para `mlx-lm` y no se documenta su uso en CUDA.
- Compatibilidad con GPU de consumo: no se confirma en la información disponible para GPU dedicadas; el enfoque declarado es Apple Silicon.
- Opciones de despliegue: `mlx-lm` (`pip install mlx-lm`, `mlx_lm.generate --model Xylolabs/Mistral-7B-v0.3-MLX-4bit`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano (GB) | Contexto | Fidelidad frente a BF16 (Top-1 medio declarado) | Licencia |
|---|---|---:|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 4-bit MLX | 4,203 | hasta 32K | 93,7% (según el autor) | Apache-2.0 |
| Xylolabs/Mistral-7B-v0.3-MLX-3bit | 3-bit MLX | 3,528 | no disponible | ~90,4% (media de las tres columnas Top-1) | Apache-2.0 (según variante) |
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 6-bit MLX | 6,070 | no disponible | ~98,5% (media de las tres columnas Top-1) | Apache-2.0 (según variante) |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 8-bit MLX | 7,701 | no disponible | ~98,9% (media de las tres columnas Top-1) | Apache-2.0 (según variante) |
| mistralai/Mistral-7B-v0.3 (BF16, referencia) | 16-bit | no disponible | hasta 32K (modelo base) | referencia | Apache-2.0 |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, cuantizaciones GGUF o AWQ sobre el mismo modelo base) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: con 4-bit se pierde aproximadamente entre el 5% y el 7% de acuerdo Top-1 frente a BF16 según el corpus, y la divergencia KL es de 0,0129-0,0176. Para tareas sensibles a errores de token, considera las variantes de 6 u 8 bits.
- No se documentan sesgos específicos del modelo cuantizado ni del modelo base en la información disponible; el modelo base hereda los sesgos propios de Mistral-7B-v0.3.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo no incluye mecanismos de citación o verificación.
- Idiomas soportados: no disponible; no se confirma el comportamiento multilingüe de esta cuantización.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con obligación de conservar avisos de licencia; los cambios respecto al modelo base se listan en `NOTICE`.
- Alcance de plataforma: los pesos están en formato MLX y dependen de `mlx-lm`, por lo que no son directamente utilizables en vLLM, TGI, llama.cpp u Ollama sin conversión.
- El recuento de parámetros no ha sido verificado por la plataforma y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La longitud de contexto de hasta 32K se declara para Apple Silicon; no se detallan los requisitos de memoria exactos para aprovechar 32K en la información disponible.
- Para la versión 4-bit se indica que está por debajo de 4,5 bpw, lo que implica un margen menor frente a configuraciones de 6 y 8 bits en calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-4bit/
- Gráfica de KL: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Gráfica de Top-1: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Metodología de benchmarks: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit/blob/main/BENCHMARKS.md
