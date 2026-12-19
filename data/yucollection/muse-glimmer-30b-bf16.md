# YuCollection/Muse-Glimmer-30B-BF16

## Resumen

Muse Glimmer 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Lab, publicado en agosto de 2026 bajo licencia Apache 2.0. Se trata de un modelo multimodal (entrada de texto e imagen, salida de texto) destilado de Muse Spark y diseñado específicamente para tareas agénticas autónomas en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red.

La arquitectura combina un transformer causal denso de 52 capas con un codificador de percepción ViT-G/14 de unos 1,8 mil millones de parámetros. El modelo integra razonamiento multi-paso, uso fiable de herramientas, recuperación ante fallos y comprensión multimodal en una única red con una longitud de contexto de 131.072 tokens o más.

Su relevancia actual radica en que demuestra que un modelo de 30B puede ejecutar flujos agénticos completos (llamadas a herramientas, depuración de código, planes de varios pasos) en una GPU de consumo de 24 GB o 32 GB mediante cuantización a 4 bits, con una degradación declarada de entre el 0,2 % y el 1,0 % en métricas de precisión, y con decodificación especulativa que multiplica por 3,1 la velocidad de generación en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub, incluye el codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), K-Quant-Dynamic (~32 GB VRAM), K-Quant-17GB (~24 GB VRAM); drafter DFlash cuantizado |
| Idiomas soportados | Mas de 100 idiomas en entrenamiento; lista explicita no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; ventana deslizante de 2048; atencion con compuerta (gated attention) |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen; salida: texto |
| Fecha de corte de conocimiento | 4 de enero de 2026 |
| Tamano del repositorio | 59,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con atencion hibrida por capas: tres capas locales con ventana deslizante de 2048 tokens seguidas de una capa de atencion global, patrón que se repite a lo largo de las 52 capas. La atencion usa GQA con 32 cabezas de consulta y solo 2 de clave-valor (ratio 16:1), atencion con compuerta y RoPE con theta de 500.000 aplicada únicamente en las capas locales. El codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y parche de 14, con hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes públicas, datos de terceros y productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. Se menciona que el modelo es destilado de Muse Spark y que fue entrenado y evaluado sobre capacidades agénticas concretas: finalización de tareas de extremo a extremo, uso fiable de herramientas, razonamiento multi-paso, recuperación ante fallos y compatibilidad con scaffolds como OpenClaw y Hermes Agent.

La innovación técnica más destacable es el sistema de decodificación especulativa DFlash: un modelo borrador de 5 capas que predice bloques de 16 tokens en un único pase hacia delante mediante difusión por bloques, y que el modelo principal verifica en paralelo. El drafter usa ventana deslizante de 2048 en todas sus capas, 32 cabezas de consulta y 8 de clave-valor, y toma características ocultas de las capas {1, 13, 25, 37, 49} de las 52 del modelo principal. También se ofrece un modo de esfuerzo de razonamiento controlable para ajustar calidad frente a velocidad.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos extensos.
- Comprensión multimodal: acepta texto e imágenes intercalados y puede interpretar capturas de pantalla, gráficos y documentos junto a la conversación.
- Uso de herramientas y function calling con esquemas precisos en flujos prolongados.
- Ejecución agéntica de extremo a extremo dentro de scaffolds, incluida escritura y depuración de código.
- Recuperación ante fallos: cuando una llamada a herramienta falla o devuelve un resultado inesperado, diagnostica el error y reintenta en lugar de detenerse.
- Razonamiento de código y resolución de tareas de ingeniería de software (evaluado en SWE-Bench).
- Multilingüe: entrenado con datos de más de 100 idiomas.
- Modo de esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Compatibilidad con patrones de orquestación agéntica como OpenClaw y Hermes Agent.
- Decodificación especulativa integrada mediante el drafter DFlash.

## Casos de uso

- Agentes autónomos de búsqueda y respuesta: el modelo puede resolver consultas complejas de varios pasos (evaluado en DeepSearch QA) encadenando llamadas a herramientas y manteniendo el plan a lo largo de ventanas de contexto de más de 131.000 tokens, lo que permite incluir documentos largos y resultados intermedios sin truncar.
- Automatización de ingeniería de software: integrado en un scaffold agéntico, puede leer un repositorio, escribir parches y depurar fallos (SWE-Bench), y su capacidad de recuperación ante fallos evita que un test roto detenga el bucle de trabajo.
- Atención al cliente con contexto largo: gestiona conversaciones multi-turno con historial extenso e imágenes adjuntas (capturas de error, facturas) gracias al codificador visual y a la ventana de 131.000 tokens.
- Orquestación de herramientas empresariales: el soporte de function calling con esquemas precisos y la compatibilidad con MCP-Atlas lo hacen adecuado para agentes que invocan API internas en flujos de trabajo prolongados.
- Análisis de documentos y gráficos en local: al ejecutarse sin red en una GPU de 24 GB, es apto para entornos con requisitos de privacidad donde se procesan capturas, gráficos y PDF convertidos a imagen.
- Asistentes de escritorio en tiempo real: con la decodificación especulativa DFlash (233,4 tok/s en RTX 5090) la latencia permite interacción conversacional fluida y agentes en tiempo real completamente en el dispositivo.
- Evaluación y prototipado de agentes: su compatibilidad con OpenClaw y Hermes Agent y su esfuerzo de razonamiento configurable permiten comparar estrategias de razonamiento en un mismo modelo sin cambiar de infraestructura.

## Benchmarks y rendimiento

La model card menciona evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no publica las puntuaciones numéricas obtenidas en esos benchmarks. Los únicos datos cuantitativos disponibles son de degradación por cuantización y de velocidad de generación.

| Metrica | Full Precision | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion media (15 benchmarks) | - | 0,2 % | 1,0 % |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

| GPU | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

Las mediciones de velocidad se realizaron con tamaño de lote 1 y decodificación voraz sobre un conjunto diverso de prompts.

No se han publicado resultados numéricos de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB para pesos completos en BF16; 32 GB con K-Quant-Dynamic; 24 GB con K-Quant-17GB (el modelo en 4 bits ocupa menos de 20 GB, dejando margen para la caché KV, el codificador visual y el drafter).
- GPU recomendadas: Nvidia RTX 5090 (validada, 233,4 tok/s con DFlash), Apple M4 Max y M5 Max (validados, 37,8 y 50,2 tok/s respectivamente). Para pesos completos se requiere un entorno de 64 GB de VRAM (por ejemplo, A100 80 GB o H100).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o 32 GB con las cuantizaciones K-Quant-17GB y K-Quant-Dynamic respectivamente.
- Opciones de despliegue: la librería declarada es transformers; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, por lo que su soporte no está confirmado en la información disponible. El formato de pesos publicado es safetensors.
- Latencia y throughput: 74,9 tok/s sin especulación y 233,4 tok/s con DFlash en RTX 5090; 23,7 y 37,8 tok/s en M4 Max; 26,6 y 50,2 tok/s en M5 Max (lote 1, decodificación voraz).

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 30B | ~29,6B (denso, incluye vision) | 131.072+ | Apache 2.0 | Hugging Face (YuCollection/Muse-Glimmer-30B-BF16) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de lenguaje generativo, puede producir contenido incorrecto; la model card no documenta tasas de alucinación.
- Sesgos: los datos de entrenamiento incluyen contenido de productos y servicios de Meta y de proveedores externos; no se detallan análisis de sesgo ni mitigaciones.
- Idiomas: se declara entrenamiento en más de 100 idiomas, pero no se publica la lista ni el rendimiento por idioma, por lo que la calidad fuera de los idiomas mayoritarios no está garantizada.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios.
- Cuantización: la degradación declarada es del 0,2 % (K-Quant-Dynamic) y del 1,0 % (K-Quant-17GB) en una media de 15 benchmarks; en tareas concretas la pérdida puede ser mayor y debe validarse en el caso de uso real.
- Hardware: los pesos completos en BF16 requieren 64 GB de VRAM; en GPUs de consumo solo son viables las versiones cuantizadas.
- Ecosistema de despliegue: la model card solo declara compatibilidad con transformers; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Repositorio: el modelo aparece publicado bajo la cuenta YuCollection, no en una organización oficial de Meta, y no registra descargas ni valoraciones en el momento de la consulta; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- Fecha de corte de conocimiento: enero de 2026; la información posterior no está cubierta.
- La model card está truncada en la información disponible (el texto de velocidad de generación termina a mitad de frase), por lo que pueden faltar secciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/YuCollection/Muse-Glimmer-30B-BF16
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper del drafter DFlash: https://arxiv.org/abs/2602.06036
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
