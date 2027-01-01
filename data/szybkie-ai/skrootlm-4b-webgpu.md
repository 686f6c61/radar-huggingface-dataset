# szybkie-ai/SkrootLM-4B-WebGPU

## Resumen
SkrootLM-4B-WebGPU es una version cuantizada a 4 bits de SKROOT-LM-4B, empaquetada por szybkie-ai para su motor de inferencia basado en WebGPU. El objetivo es ejecutar un modelo de lenguaje de 4.000 millones de parametros directamente en un navegador de escritorio, sin servidores intermedios y sin aceleracion por hardware dedicado mas alla de la GPU integrada en el propio equipo.

El modelo base, SKROOT-LM-4B, se distribuye bajo licencia Apache 2.0, con enlaces de licencia que apuntan al repositorio de Qwen3.5-4B, lo que sugiere una relacion de derivacion o de compatibilidad con esa familia. El repositorio empaquetado ocupa 2,5 GB e incorpora una tabla de embeddings compartida (tied embedding table) y una capa de prediccion de multiples tokens orientada a decodificacion especulativa, pensada para reducir la latencia de generacion en el navegador.

Es relevante porque demuestra una ruta tecnica concreta para despliegue de LLM en cliente: cuantizacion agresiva, pesos preparados para WebGPU y decodificacion especulativa multiplican la velocidad percibida, reduciendo la dependencia de infraestructura en la nube. La ficha se limita a lo que la model card y los metadatos del repositorio exponen; muchos datos tecnicos no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con tabla de embeddings compartida (tied embeddings) y capa de multi-token prediction; no disponible el detalle de bloques y dimensiones |
| Parametros totales | aproximadamente 4.000 millones (por el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (WebGPU empaquetado); el autor ofrece tambien 16-bit, GGUF y MLX 4-bit en repositorios separados |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos empaquetados para el motor WebGPU de szybkie.ai; no se especifica el formato exacto (el repo mantiene el tag `base_model:quantized`) |

## Arquitectura y entrenamiento
La model card describe un modelo base de aproximadamente 4.000 millones de parametros con una arquitectura tipo transformer. En la version WebGPU, el autor destaca tres decisiones tecnicas: pesos cuantizados a 4 bits, una unica tabla de embeddings compartida entre la capa de entrada y la de salida (tied embedding table) y una capa adicional de multi-token prediction diseccionada a la decodificacion especulativa. Esta ultima predice varios tokens por paso de paso y el motor los verifica, lo que reduce el numero de pasos secuenciales en la generacion.

No se publican en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni la existencia de fases de ajuste como RLHF o DPO. Tampoco se detalla si la cuantizacion a 4 bits se aplica solo a las capas lineales o a los pesos de embedding, ni que esquema de cuantizacion se usa.

## Capacidades
- Generacion de texto autoregresiva en el navegador, en principio sin backend remoto.
- Multi-token prediction y decodificacion especulativa en el propio modelo para acelerar la inference.
- Base de 4.000 millones de parametros, adecuada para tareas conversacionales y de razonamiento ligero, segun la familia base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se enumeran idiomas ni niveles de calidad.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Demostracion interactiva en navegador: usar el enlace oficial de szybkie.ai para probar el modelo en un equipo de escritorio equipado con WebGPU, sin servidor y sin instalar dependencias.
- Asistentes embebidos en aplicaciones web: integrar la generacion de texto en una pagina para tareas de redaccion o resumen cortas, aprovechando la inferencia local para evitar costes de API y datos salientes.
- Prototipado de chatbots en cliente: validar flujos conversacionales y UX antes de mover cargas a un backend con GPUs dedicadas.
- Privacidad de datos en entornos sensibles: procesar texto del usuario en el dispositivo, por ejemplo en aplicaciones sanitarias o legales donde no conviene enviar contenido a la nube.
- Educacion y herramientas offline: generacion de texto y preguntas de repaso en aulas con conectividad limitada, con el modelo ejecutandose en los propios equipos.
- Comparacion de formatos de despliegue: usar los repositorios 16-bit, GGUF y MLX 4-bit del mismo modelo base para medir latencia, calidad y consumo de memoria frente a la version WebGPU.
- Decodificacion especulativa en cliente: escenarios donde interesan respuestas rapidas en portatiles con GPUs integradas, aprovechando la capa de multi-token prediction incluida en el paquete.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput para este empaquetado WebGPU.

## Requisitos de hardware
- VRAM estimada para inferencia: no se publica valor concreto. Con cuantizacion a 4 bits y alrededor de 4.000 millones de parametros, la huella de pesos se situa teoricamente en un rango de 2 a 3 GB, pero no es un dato confirmado por el autor.
- GPU recomendadas: no disponibles; el unico requisito declarado es disponer de WebGPU en un navegador de escritorio.
- Cabe en GPU consumer: no confirmado, aunque por su tamano es previsible en GPUs integradas y dedicadas modernas con WebGPU.
- Opciones de despliegue: motor WebGPU propietario de szybkie.ai (version principal), y repositorios alternativos del mismo modelo base en 16-bit, GGUF y MLX 4-bit.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| SKROOT-LM-4B-WebGPU | ~4B (por el nombre) | no disponible | 4 bits (WebGPU) | Apache 2.0 | Motor WebGPU de szybkie.ai |
| SKROOT-LM-4B (16-bit) | ~4B | no disponible | 16 bits | Apache 2.0 | Backend tradicional |
| SKROOT-LM-4B-GGUF | ~4B | no disponible | GGUF (no especificada) | Apache 2.0 | llama.cpp, Ollama, otros clientes GGUF |
| SKROOT-LM-4B-MLX-4bit | ~4B | no disponible | 4 bits | Apache 2.0 | MLX (Apple Silicon) |

No se dispone de datos de rendimiento comparativo con estos formatos ni con modelos de otros autores.

## Limitaciones y advertencias
- La documentacion del repositorio es minima: no se indican los idiomas soportados, la longitud de contexto, el esquema de cuantizacion ni los datos de entrenamiento.
- Al ser un modelo base de 4.000 millones de parametros, se espera una tasa de alucinacion mayor que en modelos mas grandes, aunque no hay evaluaciones publicadas.
- La cuantizacion a 4 bits degrada la calidad respecto al modelo en 16-bit; el impacto no esta cuantificado.
- Sesgos conocidos: desconocidos, al no publicarse informacion del corpus de entrenamiento.
- La licencia Apache 2.0 se aplica al empaquetado, pero el enlace de licencia apunta a Qwen3.5-4B; conviene revisar las condiciones del modelo base antes de uso comercial.
- Depende de WebGPU: en navegadores o sistemas sin soporte, o con drivers antiguos, el modelo no es utilizable.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un modelo reciente y poco validado por la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/szybkie-ai/SkrootLM-4B-WebGPU
- Demo Playground: https://www.szybkie.ai/en/skroot-lm/play/
- Modelo base 16-bit: https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Version GGUF: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-GGUF
- Version MLX 4-bit: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-MLX-4bit
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
