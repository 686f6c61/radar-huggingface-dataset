# szybkie-ai/SKROOT-LM-4B-WebGPU

## Resumen

SKROOT-LM-4B-WebGPU es una versión cuantizada a 4 bits de SKROOT-LM-4B, un modelo de lenguajes de 4.000 millones de parámetros desarrollado por szybkie-ai, empaquetada específicamente para el motor WebGPU de szybkie.ai. El objetivo es ejecutar el modelo directamente en el navegador de un escritorio, sin instalar dependencias ni enviar datos a servidores externos. El paquete ocupa 2,5 GB e incluye los pesos en 4 bits, una tabla de embeddings compartida (tied embedding) y una capa de predicción multi-token pensada para decodificación especulativa.

La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta al repositorio de Qwen3.5-4B, lo que sugiere que el modelo base podría derivar de la familia Qwen. No se publican datos sobre arquitectura interna, longitud de contexto, idiomas soportados ni benchmarks, por lo que la evaluación técnica queda limitada a lo que indica la model card y los metadatos de Hugging Face.

La relevancia de esta variante reside en su enfoque de despliegue: un modelo de 4B en formato WebGPU permite inferencia local en el navegador, algo poco común en modelos de este tamaño. La existencia de variantes adicionales en 16 bits, GGUF y MLX 4-bit indica que el proyecto busca cubrir tanto entornos de escritorio como móviles y servidores ligeros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia del modelo base; no se especifica variante exacta) |
| Parámetros totales | 4B (según el nombre del modelo) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (WebGPU); otras variantes: 16 bits, GGUF, MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del motor WebGPU de szybkie.ai (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, más allá de señalar que se trata de un transformer de 4B de parámetros. La variante WebGPU introduce dos modificaciones de empaquetado: pesos cuantizados a 4 bits y una tabla de embeddings compartida entre capas de entrada y salida, lo que reduce el espacio en memoria. Además, incorpora una capa de predicción multi-token que permite decodificación especulativa, técnica que acelera la generación al proponer varios tokens candidatos por paso y verificarlos en paralelo.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste con RLHF o DPO, ni innovaciones técnicas más allá de las mencionadas. El enlace de licencia apunta a Qwen3.5-4B, lo que sugiere que el modelo base deriva de esa familia, pero no hay confirmación explícita.

## Capacidades

- Generación de texto en el navegador mediante WebGPU, sin instalación local.
- Decodificación especulativa mediante capa de predicción multi-token, orientada a reducir latencia.
- Funcionamiento en motores de inferencia WebGPU (szybkie.ai).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles.
- Modo de razonamiento con etiquetas think: no mencionado en la model card.

## Casos de uso

- Asistentes de escritura en el navegador: el modelo puede integrarse en editores web para autocompletar, reescribir o resumir texto sin enviar datos a servidores externos, aprovechando la ejecución local en WebGPU.
- Privacidad en aplicaciones web: para escenarios donde los datos del usuario no deben salir del dispositivo, el modelo permite generar texto directamente en el navegador con 2,5 GB de pesos descargados una vez y cacheados.
- Prototipado rápido de aplicaciones de IA: desarrolladores que quieran probar un modelo de 4B sin levantar infraestructura de servidores pueden usar la demo en szybkie.ai o integrar el paquete WebGPU en su propia aplicación.
- Chatbots embebidos en páginas estáticas: el modelo puede ejecutarse en una landing page o documentación técnica para ofrecer respuestas contextuales sin backend, reduciendo costes de infraestructura.
- Educación y demos interactivas: útil para talleres o cursos donde se quiera mostrar inferencia local en el navegador sin instalar Python ni dependencias.
- Procesamiento offline en entornos restringidos: en entornos con políticas de red estrictas, el modelo puede descargarse una vez y ejecutarse completamente en el cliente, sin tráfico saliente posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un paquete de 2,5 GB en 4 bits, el modelo cabe en memoria de GPU de consumo; no se especifica huella exacta en inferencia.
- GPU recomendadas: no disponibles; el requisito es un navegador de escritorio con soporte WebGPU (Chrome, Edge u otros basados en Chromium).
- Cabe en GPU de consumo: sí, presumiblemente en tarjetas con al menos 4-6 GB de VRAM o en GPUs integradas con WebGPU; no se confirma.
- Opciones de despliegue: motor WebGPU de szybkie.ai (demo en https://www.szybkie.ai/en/skroot-lm/play/); variantes alternativas en 16 bits, GGUF y MLX 4-bit para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKROOT-LM-4B-WebGPU | 4B | No disponible | WebGPU 4-bit | Apache 2.0 | Hugging Face |
| SKROOT-LM-4B | 4B | No disponible | 16-bit | Apache 2.0 | Hugging Face |
| SKROOT-LM-4B-GGUF | 4B | No disponible | GGUF | Apache 2.0 | Hugging Face |
| SKROOT-LM-4B-MLX-4bit | 4B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar con otros modelos de 4B de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de idioma o contexto.
- La licencia Apache 2.0 permite uso comercial, pero el enlace de licencia apunta a Qwen3.5-4B; conviene verificar la procedencia y los términos aplicables al modelo base.
- El formato de pesos es específico del motor WebGPU de szybkie.ai, lo que limita la portabilidad a otros motores sin conversión.
- No hay información sobre el proceso de entrenamiento ni sobre evaluación de calidad, por lo que no se puede garantizar el rendimiento en tareas concretas.
- La ejecución en navegador depende del soporte WebGPU del cliente y de la memoria disponible en la GPU, lo que puede variar entre dispositivos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente (creado el 28 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-WebGPU
- Modelo base (16 bits): https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Variante GGUF: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-GGUF
- Variante MLX 4-bit: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-MLX-4bit
- Demo en navegador: https://www.szybkie.ai/en/skroot-lm/play/
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
