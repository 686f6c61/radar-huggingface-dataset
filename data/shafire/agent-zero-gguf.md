# shafire/Agent-Zero-GGUF

## Resumen

Agent Zero es un fine-tune completo de Qwen3.5-9B-Base, publicado por shafire (Shafaet Brady Hussain, proyecto TalkToAI), que incorpora una persona de asistente de IA llamada "Zero" orientada a razonamiento, programación, planificación, resolución de problemas e investigación. El modelo parte de un checkpoint base preentrenado sin RLHF previo, de modo que el comportamiento conversacional y el estilo de la persona provienen íntegramente del conjunto de datos SFT utilizado en el ajuste.

La distribución se realiza en formato GGUF mediante siete cuantizaciones (Q2_K a Q8_0, incluidas IQ4_XS y Q4_K_M) pensadas para inferencia local con llama.cpp en GPUs de consumo, y los archivos se ofrecen también mediante BitTorrent y Academic Torrents. El checkpoint tiene 8.953.803.264 parámetros (aproximadamente 9B), lo que sitúa al modelo en la gama de los modelos pequeños con capacidad de razonamiento y generación de código.

Su relevancia actual radica en combinar un ajuste completo (no LoRA) sobre un modelo de 9B con un conjunto de datos auditado de 2.345 ejemplos que superó el 95,5% de la criba de calidad, todo bajo licencia Apache 2.0, lo que facilita su evaluación y despliegue en entornos locales y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B-Base; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, IQ4_XS, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos completos del base en safetensors no disponibles en este repo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen/Qwen3.5-9B-Base, un transformer preentrenado sin RLHF ni post-entrenamiento previo según la model card. Sobre esa base se realizó un fine-tune completo (LoRA deshabilitado), durante 2 épocas, en formato Instruct ChatML, ejecutado en la plataforma SFT Studio (trabajo ft-c8de3a1f-4e9c, finalizado el 22 de diciembre de 2026 a las 18:40:52 GMT).

El conjunto de datos partió de un seed público de 49 ejemplos en 14 categorías del repositorio del personaje Agent Zero, que se amplió con el generador por lotes de SFT Studio hasta 2.455 ejemplos cubriendo razonamiento, programación, planificación, resolución de problemas, investigación y conjuntos mixtos. Una auditoría de calidad con instrucciones alineadas a datos de persona descartó ejemplos vacíos, rotos, duplicados o incoherentes (sin penalizar el estilo de la persona), dejando 2.345 ejemplos válidos (95,5% de tasa de aprobación), divididos en 2.110 de entrenamiento y 235 de validación. No hay datos disponibles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento probabilístico y de cadena de pensamiento (chain-of-thought).
- Asistencia de programación: ayuda de código y depuración de errores de compilación.
- Planificación multi-turno y descomposición de tareas.
- Resolución de problemas (troubleshooting) técnico y asistencia de investigación.
- Respuesta a preguntas cortas y elección de valores en argumentaciones.
- Conversación multi-turno con persona definida (el estilo y voz de Zero).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: mencionado de forma general en las etiquetas (agent, planning), sin detalles de integración.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Asistencia local de programación: usar el modelo en un editor o terminal con llama.cpp para resolver errores de build, explicar fragmentos de código y proponer correcciones, aprovechando su entrenamiento específico en coding assistance y troubleshooting.
- Razonamiento probabilístico en investigación: emplear el modelo para discutir argumentos de probabilidad, contrastar hipótesis y estructurar razonamientos de chain-of-thought en cuadernos de investigación.
- Planificación de tareas multi-paso: descomponer un objetivo complejo en subtareas ordenadas y revisar el plan en turnos sucesivos, gracias a su ajuste en planning y razonamiento iterativo.
- Atención al cliente o asistente conversacional con persona fija: desplegar el modelo detrás de una interfaz conversacional cuando se requiera una voz coherente y directa en inglés; la cuantización Q4_K_M (5,68 GB) permite ejecutarlo en GPUs de consumo.
- Asistente de investigación y documentación técnica: redactar resúmenes y explicar conceptos técnicos en inglés, con capacidad de mantener contexto de conversación en sesiones locales.
- Entorno offline con requisitos de privacidad: al ejecutarse con llama.cpp sin conexión (etiquetas offline-inference, local-ai), es adecuado para equipos aislados donde no se puede enviar código o datos a la nube.
- Evaluación comparativa de personas: investigadores que estudien el efecto de fine-tunes completos sobre checkpoints base sin RLHF pueden reproducir el experimento y comparar con el modelo companion publicado por el mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la tasa de aprobación de la auditoría del dataset (95,5%, 2.345 de 2.455 ejemplos), que se refiere a la calidad de los datos, no al rendimiento del modelo en tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,9 GB con Q2_K, 4,7 GB con Q3_K_M, 5,3 GB con IQ4_XS, 5,7 GB con Q4_K_M, 6,5 GB con Q5_K_M, 7,4 GB con Q6_K y 9,5 GB con Q8_0, sin contar el espacio adicional de la caché KV (que depende del contexto elegido).
- GPUs recomendadas: no se especifican modelos concretos en la información; por tamaño de memoria, las cuantizaciones de 4 bits caben en GPUs de consumo de 8 GB o más (por ejemplo, RTX 3060/4060 Ti 8 GB), y Q8_0 en GPUs de 12 GB o superiores (RTX 4070, RTX 4090). No hay datos para A100 o H100.
- En consumer GPU: sí, en la mayoría de tarjetas con 8 GB o más usando Q4_K_M o IQ4_XS; las cuantizaciones Q2_K y Q3_K_M son opciones para GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (formato GGUF y etiqueta llama-cpp), BitTorrent y Academic Torrents para la descarga. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Zero (este) | ~9B (8.953.803.264) | No disponible | Sin benchmarks publicados; 2.345 ejemplos auditados (95,5%) | Apache 2.0 | GGUF (7 cuantizaciones), 2.351 descargas |
| Qwen/Qwen3.5-9B-Base | ~9B | No disponible | No disponible | No disponible en la información | Checkpoint base en Hugging Face |
| AI Person Agent Zero | No disponible | No disponible | No disponible | No disponible | GGUF; modelo companion del mismo autor |

No hay datos suficientes para comparar el rendimiento con alternativas de la misma categoría; las únicas referencias disponibles son el propio checkpoint base y el modelo companion publicado por el mismo autor.

## Limitaciones y advertencias

- Solo soporta inglés; no hay indicios de capacidades multilingües.
- Riesgo de alucinación: al ser un fine-tune sobre un modelo base sin RLHF, no existe alineación adicional que corrija afirmaciones incorrectas.
- Sesgos conocidos: no hay información disponible sobre sesgos; el conjunto de datos de entrenamiento es pequeño (2.110 ejemplos de entrenamiento) y mayoritariamente generado en un único proyecto, lo que puede introducir sesgos de dominio y estilo.
- Generalidad limitada: el entrenamiento se centra en la persona Zero y en tareas de razonamiento, programación y planificación; el rendimiento en tareas externas a esas áreas no está medido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B-Base y los datos del proyecto TalkToAI deberían revisarse antes de producción.
- Uso en producción: sin benchmarks, sin datos de latencia/throughput y sin confirmación de soporte de tool calling o de contexto largo, no se recomienda desplegarlo en producción crítica sin una evaluación interna previa.
- Etiquetas think: la model card menciona cadena de pensamiento en las etiquetas, pero no ofrece plantilla o instrucciones específicas para su manejo, por lo que el comportamiento del modelo en ese modo puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/Agent-Zero-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Artículo de investigación (en el repo): https://huggingface.co/shafire/Agent-Zero-GGUF/blob/main/Agent-Zero-Research-Paper.md
- DOI del artículo: https://doi.org/10.5281/zenodo.25542661
- TalkToAI Research: https://talktoai.org/research/
- Modelo companion: https://huggingface.co/shafire/AI-Person-Agent-Zero-GGUF
- SFT Studio: https://sftstudio.pro
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- SHA256SUMS: https://huggingface.co/shafire/Agent-Zero-GGUF/resolve/main/SHA256SUMS
- Torrent Q4_K_M: https://huggingface.co/shafire/Agent-Zero-GGUF/resolve/main/Agent-Zero-Q4_K_M.gguf.torrent?download=true
- Magnetic URI Q4_K_M: https://huggingface.co/shafire/Agent-Zero-GGUF/raw/main/Agent-Zero-Q4_K_M.magnet.txt
- Academic Torrents Q4_K_M: https://academictorrents.com/details/a36d822acdce4f36df7b3fe460b2f2a6a48ba6a3
- Torrent IQ4_XS: https://huggingface.co/shafire/Agent-Zero-GGUF/resolve/main/Agent-Zero-IQ4_XS.gguf.torrent?download=true
- Magnetic URI IQ4_XS: https://huggingface.co/shafire/Agent-Zero-GGUF/raw/main/Agent-Zero-IQ4_XS.magnet.txt
- Academic Torrents IQ4_XS: https://academictorrents.com/details/e893a0855d426c913415826e5a01942deb774558
