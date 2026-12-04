# trymirai/Qwen4-35B-A3B-M

## Resumen

Qwen4-35B-A3B-M es una cuantización de tipo "medium" del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba, preparada por Mirai Labs (usuario trymirai en Hugging Face) para inferencia local eficiente en Apple silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según indica el sufijo A3B; el checkpoint cuantizado contiene 29.879.711.242 parámetros almacenados en safetensors. Es un modelo image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto.

La relevancia de esta ficha radica en que se trata de una cuantización de 4 bits con pesos seleccionados en 8 bits, orientada a reducir el uso de memoria y aumentar la velocidad de decodificación sin degradar en exceso la calidad, un compromiso habitual en el despliegue local de modelos grandes. El autor declara licencia Apache 2.0, lo que facilita su uso comercial, aunque conviene verificar las condiciones del modelo base original.

La información pública disponible es escasa: la model card se limita a describir el método de cuantización y el quickstart con la CLI `mirai`, y no incluye datos de entrenamiento, benchmarks ni lista de idiomas. Esta ficha refleja únicamente lo que puede confirmarse a partir de los metadatos y del texto proporcionado, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de tipo mixture-of-experts (MoE), según el modelo base Qwen4-35B-A3B |
| Parametros totales | 29.879.711.242 (checkpoint cuantizado; el modelo base se denomina 35B) |
| Parametros activos | Aproximadamente 3.000 millones por token (deducido del sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit asimétrica con escalas bfloat16 y group size 64; pesos seleccionados en 8 bits; proyecciones de visión en Hybrid INT8 con group size 64 y Hadamard-32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `uzu`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal con mezcla de expertos, diseñado para procesar entradas de imagen y texto y producir texto. El checkpoint aquí descrito no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento (PTQ) del original: no hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card remite al repositorio del modelo base para esos detalles.

La innovación técnica de esta versión reside en el esquema de cuantización. Se emplea cuantización entera asimétrica de 4 bits con escalas en bfloat16 y tamaño de grupo 64, con un subconjunto de pesos elevado a 8 bits para preservar precisión en capas sensibles. Las proyecciones del codificador de visión usan Hybrid INT8 con group size 64 y transformadas de Hadamard de tamaño 32 en ambos ejes. Además, se aplican transformadas de Hadamard aleatorias con estructura de bloque diagonal (block-diagonal Random Hadamard Transforms) para reducir los valores atípicos en activaciones y pesos, una técnica habitual para mejorar la fidelidad de la cuantización de baja precisión. El resultado se distribuye en formato safetensors y se ejecuta con la librería `uzu`, orientada a Apple silicon.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline declarado `image-text-to-text`.
- Comprensión de imágenes: el modelo base incluye un codificador visual cuyas proyecciones se cuantizan de forma específica (Hybrid INT8), lo que confirma el soporte de entrada visual.
- Razonamiento y generación de lenguaje natural heredados del modelo base Qwen4-35B-A3B; no se detallan capacidades concretas en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede recibir capturas de pantalla o fotografías junto con una pregunta en texto y generar una respuesta descriptiva, aprovechando el pipeline image-text-to-text y la optimización para Apple silicon mediante la CLI `mirai`.
- Análisis de documentos escaneados en el dispositivo: al aceptar imagen y texto, puede extraer y resumir información de facturas, formularios o páginas escaneadas sin enviar datos a la nube, lo que resulta adecuado para flujos con requisitos de privacidad.
- Prototipado de aplicaciones de visión-lenguaje en equipos de desarrollo con Mac: la instalación vía Homebrew (`brew install mirai`) y la ejecución con un solo comando facilitan pruebas rápidas de concepto sin infraestructura GPU dedicada.
- Descripción automática de imágenes para accesibilidad: generación de texto alternativo para catálogos de imágenes, aprovechando la cuantización de 4 bits para mantener el modelo en memoria unificada de un Mac de gama alta.
- Evaluación comparativa de cuantizaciones: investigadores que estudian el impacto de esquemas 4-bit/8-bit con Hadamard pueden usar este checkpoint como referencia frente al modelo base sin cuantizar en experimentos de calidad y latencia.
- Inferencia de bajo consumo en entornos de desarrollo: dado el tamaño del repositorio (62,5 GB) y la cuantización, es viable ejecutarlo en estaciones de trabajo Apple con memoria unificada amplia para tareas de generación de texto asistida por imagen en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 62,5 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos en el formato distribuido; no se especifica el pico de memoria durante la inferencia.
- GPU recomendadas: la model card está orientada explícitamente a Apple silicon (Mac con memoria unificada); no se documentan requisitos para GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? No hay datos confirmados. Por tamaño (62,5 GB de pesos) no cabría en GPUs consumer de 24 GB sin técnicas adicionales de offloading; en Apple silicon requeriría un equipo con memoria unificada igual o superior al tamaño del checkpoint.
- Opciones de despliegue: librería `uzu` y CLI `mirai` (Homebrew). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-M (este) | 29,88 B en checkpoint cuantizado (base 35B MoE) | no disponible | Apache 2.0 | Hugging Face, CLI `mirai` | Cuantización 4-bit/8-bit para Apple silicon |
| Qwen4-35B-A3B (base) | 35 B MoE | no disponible | Apache 2.0 (según metadatos del derivado) | Hugging Face | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas en la información proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas de mitigación específicas.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento del modelo base en la información disponible.
- La longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar un comportamiento multilingüe o conversaciones de contexto largo.
- La licencia declarada es Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un uso comercial, ya que la model card remite a su repositorio para los términos completos.
- El soporte de tool calling, agentes y modo de razonamiento no está confirmado; no debe asumirse en producción.
- La herramienta de despliegue (`uzu`) está orientada a Apple silicon; no hay evidencia de soporte para otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Guía de ejecución de Uzu: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
- Repositorio Uzu: https://github.com/trymirai/uzu
