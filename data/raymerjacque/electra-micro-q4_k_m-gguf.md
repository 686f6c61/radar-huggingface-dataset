# raymerjacque/Electra-Micro-Q4_K_M-GGUF

## Resumen

Electra-Micro es un ajuste fino (fine-tune) del modelo IBM Granite 4.0 H Tiny, desarrollado y mantenido por MakuluLinux para su sistema operativo AI-OS, con nombre en clave Rift. El modelo parte de la base `ibm-granite/granite-4.0-h-tiny` (licencia Apache 2.0) y se ha especializado en habilidades de escritorio del sistema Rift, prompts de identidad y marca, flujos de tool calling y ejemplos de Linux y programación. Se distribuye exclusivamente como cuantización GGUF Q4_K_M, lo que lo orienta a inferencia local en hardware de consumo.

El modelo hereda la arquitectura híbrida del Granite 4.0 H Tiny, con aproximadamente 6.940 millones de parámetros totales, y se empaqueta en un repositorio de 4,2 GB gracias a la cuantización de 4 bits. Su relevancia es acotada: se trata de una variante de nicho pensada para integrarse en el entorno de escritorio de MakuluLinux, no de un modelo de propósito general con benchmarks publicados.

No se dispone de información sobre idiomas soportados, pipeline declarado ni resultados de evaluación en la información proporcionada. El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que sugiere un despliegue muy reciente o de circulación restringida al ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (heredada de IBM Granite 4.0 H Tiny; detalles no disponibles) |
| Parametros totales | 6.939.037.248 (~6,94 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del IBM Granite 4.0 H Tiny, un transformer de aproximadamente 6,94 mil millones de parámetros. La model card indica que el ajuste se realizó sobre habilidades de escritorio de AI-OS Rift, prompts de identidad y marca, flujos de tool calling y ejemplos de Linux y programación. Posteriormente, los pesos se cuantizaron a GGUF Q4_K_M para su distribución.

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas propias del ajuste más allá de la especialización temática. La información sobre la arquitectura interna del modelo base (mecanismos de atención, posibles componentes híbridos) no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional, orientada a interacciones de escritorio.
- Tool calling y function calling, según la model card.
- Soporte de flujos de trabajo de agentes en el contexto del sistema AI-OS Rift.
- Conocimiento especializado en Linux y ejemplos de programación.
- Prompts de identidad y marca específicos de MakuluLinux.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Asistente de escritorio integrado en AI-OS Rift: el modelo está ajustado específicamente para responder a prompts de identidad y comandos del entorno Rift, por lo que encaja como capa conversacional del sistema operativo.
- Automatización de tareas de Linux: puede generar y explicar comandos de shell y scripts para operaciones habituales en un escritorio Linux, aprovechando los ejemplos de entrenamiento del autor.
- Orquestación de tool calling en el escritorio: su ajuste en flujos de llamadas a herramientas permite conectarlo a APIs locales del sistema (gestión de archivos, ajustes, lanzadores) en pipelines de agentes.
- Asistencia a la programación en local: al ejecutarse como GGUF Q4_K_M en hardware de consumo, sirve para autocompletado y explicación de código sin depender de la nube.
- Despliegue embebido en distribuciones Linux: su tamaño de 4,2 GB y formato GGUF facilitan la inclusión en imágenes de sistema o instaladores de MakuluLinux.
- Chat conversacional de bajo coste: para prototipos que requieran un modelo de ~7B con licencia permisiva y ejecución en CPU o GPU modesta, siempre que el dominio no exija cobertura multilingüe amplia ni benchmarks verificados.
- Personalización de marca: útil para generar textos con la identidad y el tono de MakuluLinux en documentación o mensajes del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 4-5 GB para el archivo GGUF Q4_K_M, más overhead de contexto; no se dispone de cifras oficiales.
- GPU recomendadas: no disponibles de forma específica; por tamaño, cabría esperar funcionamiento en GPUs de consumo con 6-8 GB o más de VRAM.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más (RTX 3060, RTX 4060, etc.), si bien no está confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Electra-Micro Q4_K_M | ~6,94 B | no disponible | Apache 2.0 | GGUF | Fine-tune de nicho para AI-OS Rift |
| IBM Granite 4.0 H Tiny | ~6,94 B | no disponible | Apache 2.0 | safetensors y otros | Modelo base sin especializar |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (referencia pública) | Apache 2.0 | safetensors, GGUF | Alternativa generalista con benchmarks publicados |
| Llama 3.1 8B Instruct | ~8 B | 128.000 tokens (referencia pública) | Llama 3.1 Community License | safetensors, GGUF | Alternativa generalista con amplia adopción |

Las cifras de los modelos comparativos provienen de sus especificaciones públicas habituales y deben verificarse en sus respectivas model cards; para Electra-Micro no hay datos de contexto ni de rendimiento publicados.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas.
- Especialización estrecha: el ajuste en identidad de marca y habilidades de AI-OS Rift puede degradar el rendimiento en tareas generales respecto al modelo base.
- Idiomas soportados no documentados: riesgo de comportamiento deficiente fuera del inglés o del idioma de entrenamiento.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Riesgo de alucinación inherente a modelos de ~7B, agravado por la falta de evaluación.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantías ni soporte documentado.
- Repositorio sin descargas ni validación comunitaria: madurez y mantenimiento inciertos.
- Solo se distribuye en Q4_K_M; no hay variantes de mayor precisión para evaluar pérdida por cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raymerjacque/Electra-Micro-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
