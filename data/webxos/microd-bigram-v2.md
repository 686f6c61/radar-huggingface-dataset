# webxos/microd-bigram-v2

## Resumen

Microd-bigram-v2 es un modelo de lenguaje a nivel de caracter publicado por el usuario webxos en Hugging Face. No se trata de un transformer: es una tabla de transición de bigramas de 27×27 caracteres entrenada con un pipeline propio denominado Micro Distillery v2.5, una aplicación web de un solo archivo (PWA) que funciona íntegramente en el navegador. El modelo no contiene pesos neuronales, sino probabilidades de transición entre pares de caracteres, y se exporta como un paquete `.zip` con `config.json`, `vocab.json` y utilidades de prueba en Python.

El modelo se presenta como un experimento de destilación y entrenamiento reproducible más que como un modelo de propósito general. Su relevancia es fundamentalmente didáctica y de investigación: demuestra un flujo completo de captura de corpus, conteo de bigramas, ajuste mediante un bucle de refuerzo basado en reglas (estilo GRPO) y empaquetado listo para Hugging Face. El tamaño efectivo es mínimo (una tabla de 729 entradas), por lo que la inferencia es prácticamente instantánea y puede ejecutarse en cualquier entorno con Python 3.8+ o en el propio navegador.

La model card menciona componentes adicionales como "VAE fields" (registrados solo como metadatos), osciladores armónicos cuánticos simulados como PRNG determinista y una capa de predicción de código denominada Jev Code Nous. Estos elementos deben interpretarse como parte del entorno de entrenamiento y no como capacidades del modelo en sí. El modelo está etiquetado únicamente para inglés y no dispone de pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bigramas a nivel de caracter (tabla de transición 27×27); sin pesos de transformer |
| Parametros totales | 729 entradas de tabla de transición (no aplica el concepto de parámetros neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de bigramas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | JSON (`model.json` con la tabla de transición); bundle `.zip` con `config.json` y `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura es un modelo de bigramas de caracteres: se construye una tabla de 27×27 que cuenta las transiciones entre pares de caracteres a partir de un corpus de texto abierto (la model card cita `names.txt` de Andrej Karpathy como ejemplo). El entrenamiento se realiza en el navegador mediante Micro Distillery v2.5, que incluye un bucle de refuerzo basado en reglas descrito como "GRPO-style" para optimizar las trayectorias de caracteres. No hay tokenizador subword ni capas de atención.

La reproducibilidad se garantiza mediante una semilla entera fija (1251963776) generada por una simulación de cuatro osciladores armónicos cuánticos, que actúa únicamente como PRNG determinista al final del pipeline. Los "VAE fields" se registran como metadatos y no afectan a la tabla de transición. El bundle exportado incluye configuración, vocabulario, scripts de prueba (`test.py`), model card y diagramas de arquitectura (`pipeline.svg`). No se especifican número de tokens de entrenamiento ni composición detallada del corpus.

## Capacidades

- Generación de texto a nivel de caracter: produce secuencias mediante muestreo sobre la tabla de bigramas, sin comprensión semántica.
- Predicción de caracteres siguiente en dominios muy acotados (nombres, cadenas cortas) si el corpus de entrenamiento es representativo.
- Capa Jev Code Nous: harness local de predicción de tokens orientado a código (tokenize → contexto → candidatos → puntuación → selección → validación), con confirmación del usuario; es una utilidad del entorno, no una capacidad del modelo.
- Post-procesado fan-out opcional: integración con LanguageTool (gramática), MyMemory (parafraseo/traducción) y Datamuse (validez léxica) como capa externa de filtrado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia de fundamentos de NLP: ilustrar cómo se construye una tabla de bigramas, cómo se muestrea y por qué un modelo de este tipo no generaliza; el bundle incluye `test.py` para experimentar.
- Demostración de pipelines reproducibles: mostrar un flujo completo de captura de corpus, entrenamiento, semilla determinista y empaquetado para Hugging Face en una sola sesión de navegador.
- Generación de nombres sintéticos en dominios restringidos: si el corpus de entrenamiento son listas de nombres, el modelo puede producir variantes plausibles para pruebas de software.
- Pruebas de infraestructura de despliegue: validar integraciones de Hugging Face, carga de artefactos `.zip` y scripts de inferencia con un modelo de coste computacional nulo.
- Prototipado de capas de post-procesado: usar la integración con LanguageTool, MyMemory y Datamuse para ensayar arquitecturas de filtrado posteriores a la inferencia.
- Investigación sobre evaluación de modelos ligeros: servir como línea base extrema en estudios comparativos de calidad, latencia y huella de memoria frente a transformers pequeños como SmolLM2-135M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una tabla JSON de 729 entradas que ocupa unos pocos kilobytes.
- GPU: no requiere GPU; funciona en CPU y en el navegador.
- Consumer GPU: irrelevante, cabe en cualquier dispositivo con memoria despreciable.
- Despliegue: ejecución directa con Python 3.8+ mediante los scripts del bundle; la PWA Micro Distillery v2.5 se ejecuta en el navegador y puede funcionar offline una vez cargada.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo, la generación es prácticamente instantánea y el coste dominante es el de las APIs externas opcionales (LanguageTool, MyMemory, Datamuse).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webxos/microd-bigram-v2 | 729 entradas de tabla | no aplica | Bigramas de caracter | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M | 135 M | 8.192 tokens (según model card del base) | Transformer decoder | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 0,5 B | 32.768 tokens (según model card del base) | Transformer decoder | Apache 2.0 | Hugging Face |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1 B | 2.048 tokens (según model card del base) | Transformer decoder | Apache 2.0 | Hugging Face |

La comparación es asimétrica por diseño: los tres modelos base citados en las etiquetas son transformers reales con capacidades lingüísticas generales, mientras que microd-bigram-v2 es una tabla de transición sin comprensión semántica. No se dispone de datos de rendimiento comparables para este último.

## Limitaciones y advertencias

- Ausencia total de comprensión semántica: la generación se limita a dependencias de segundo orden entre caracteres.
- Riesgo elevado de texto incoherente y de alucinación estructural (secuencias gramaticalmente inválidas) fuera de dominios muy acotados.
- Contexto inexistente: no hay ventana de atención ni memoria más allá del carácter anterior.
- Solo inglés; no hay soporte multilingüe declarado.
- Las afirmaciones de la model card sobre "GRPO-style", "VAE fields" y "osciladores cuánticos" deben tratarse con cautela: son componentes del entorno de entrenamiento o metadatos, no innovaciones que mejoren la calidad del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para producción en tareas de lenguaje natural.
- Dependencia de APIs externas opcionales (LanguageTool, MyMemory, Datamuse) con cuotas diarias y posibles restricciones de CORS; no forman parte del artefacto.
- El pipeline no está declarado en Hugging Face y la librería `micro-distillery` es específica del autor, lo que puede complicar la integración con ecosistemas estándar (transformers, vLLM, llama.cpp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webxos/microd-bigram-v2
- Carpeta de la PWA en el repositorio: https://huggingface.co/webxos/microd-bigram-v2/tree/main/micro-distillery-pwa
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo base OLMo-2-0425-1B: https://huggingface.co/allenai/OLMo-2-0425-1B
- Modelo base TinyLlama-1.1B-Chat: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
