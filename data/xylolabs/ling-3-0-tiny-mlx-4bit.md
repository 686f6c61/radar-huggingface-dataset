# Xylolabs/Ling-3.0-tiny-MLX-4bit

## Resumen

Ling-3.0-tiny-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base emplea la arquitectura bailing_hybrid (un diseño híbrido propio de InclusionAI) y cuenta con 7.893.355.648 parámetros totales, según los pesos en safetensors del repositorio. Esta versión reduce el peso a 5,52 GB mediante cuantización mixta affine de 4, 6 y 8 bits con calibración Hessiana OBS y grupos de 64, manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 8.000 millones de parámetros en equipos Apple con memoria unificada desde 16 GB, con una ventana de contexto de 32K según la model card. La licencia MIT del modelo base facilita su uso comercial, y la librería MLX está optimizada para el hardware de Apple, lo que la convierte en una opción práctica para desarrollo local, prototipado y despliegue en estaciones de trabajo Mac.

No obstante, la información pública disponible es limitada: la model card no detalla la composición del dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K). Los únicos datos cuantitativos publicados son métricas de fidelidad de la cuantización frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (híbrida, según tag del repositorio) |
| Parametros totales | 7.893.355.648 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit affine, grupos de 64, OBS Hessian); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 5,5 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea la arquitectura bailing_hybrid, identificada en los tags del repositorio como `bailing_hybrid`. Se trata de un diseño híbrido, aunque la información disponible no especifica la combinación exacta de mecanismos (atención estándar, atención lineal, SSM u otros). El modelo cuenta con 7.893.355.648 parámetros totales y una ventana de contexto de 32K según la tabla de hardware publicada.

La model card de esta cuantización no aporta detalles sobre el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La innovación técnica documentada en esta versión es la cuantización: Xylolabs aplica cuantización affine mixta de 4, 6 y 8 bits con calibración Hessiana OBS (Optimal Brain Surgeon) y grupos de 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta una divergencia KL media de 0,054502 y una coincidencia top-1 del 90,10% frente a la referencia BF16 en WikiText-2, y de 0,032411 y 91,90% respectivamente en prosa reservada (held-out).

## Capacidades

- Generación de texto y conversación: el pipeline declarado es text-generation con etiqueta conversational.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni resultados que las respalden.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local en Apple Silicon mediante MLX y `mlx_lm`.

## Casos de uso

- Asistente conversacional local en Mac: con 5,52 GB de pesos y 32K de contexto, el modelo cabe en un MacBook Air de 16 GB de memoria unificada, lo que permite desplegar un chatbot privado sin conexión a servicios en la nube.
- Prototipado de aplicaciones de texto en desarrollo: la licencia MIT y el formato MLX facilitan integrar el modelo en proyectos experimentales sobre portátiles Apple sin depender de GPUs dedicadas.
- Procesamiento de documentos de longitud media: la ventana de 32K permite resumir o extraer información de contratos, informes o artículos de varias decenas de páginas en una sola pasada.
- Generación de borradores y redacción asistida: adecuado para tareas de escritura iterativa en local, con la ventaja de que los datos no salen del dispositivo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio útil para investigar el impacto de la cuantización mixta en modelos de ~8B.
- Despliegue en estaciones de trabajo Mac Studio: con 64 GB o más de memoria unificada, se pueden ejecutar varias instancias o servir el modelo en un entorno de desarrollo interno con latencia baja.
- Investigación sobre arquitecturas híbridas: al estar basado en bailing_hybrid, sirve para experimentar con modelos que combinan mecanismos de atención alternativos en hardware Apple.

## Benchmarks y rendimiento

La model card únicamente publica métricas de fidelidad de la cuantización frente al modelo BF16 de referencia. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 5,52 GB | 8,87 GB |
| WikiText-2 KL | 0,054502 | 0,009448 |
| WikiText-2 top-1 | 90,10% | 95,81% |
| Held-out KL | 0,032411 | 0,006069 |
| Held-out top-1 | 91,90% | 96,27% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,52 GB de pesos en 4 bits; con overhead de contexto y runtime, la model card indica que cabe desde 16 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No está pensado para GPUs NVIDIA o AMD, ya que el formato es MLX.
- Cabe en consumer: sí, en MacBook Air y Mac mini desde 16 GB; la model card lista configuraciones de 16, 24, 36, 48, 64, 128 y 256 GB, todas con contexto de 32K.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y por extensión el ecosistema MLX para Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario de MLX.
- Latencia y throughput: no disponible; la model card no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada. La única comparación documentada es interna, entre la cuantización de 4 bits y la de 8 bits del mismo autor.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---:|---|---|---|
| Ling-3.0-tiny-MLX-4bit (este) | 7,89B | 32K | MIT | MLX safetensors |
| Ling-3.0-tiny-MLX-8bit | 7,89B (base) | 32K | MIT | MLX safetensors |
| inclusionAI/Ling-3.0-tiny | 7,89B (base) | no disponible | MIT | safetensors |

## Limitaciones y advertencias

- La información pública sobre el modelo base es escasa: no se documentan idiomas, dataset de entrenamiento ni resultados de benchmarks de capacidad, lo que dificulta evaluar su calidad frente a alternativas.
- La cuantización de 4 bits introduce degradación medible: 90,10% de coincidencia top-1 en WikiText-2 frente al 95,81% de la versión de 8 bits; para tareas sensibles a la precisión puede ser preferible la variante de 8 bits.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación.
- Sesgos: no disponible; no se documentan análisis de sesgo.
- Limitación de plataforma: el formato MLX solo se ejecuta en Apple Silicon, lo que excluye su uso en GPUs NVIDIA, AMD o en servidores x86 convencionales.
- Restricciones de licencia: la licencia MIT del modelo base permite uso comercial, pero conviene verificar los términos del modelo original inclusionAI/Ling-3.0-tiny por si existieran condiciones adicionales no reflejadas en esta cuantización.
- Contexto: la ventana de 32K se mantiene según la model card, pero no se documenta el rendimiento en el extremo de esa ventana.
- Madurez: el repositorio tiene 60 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
