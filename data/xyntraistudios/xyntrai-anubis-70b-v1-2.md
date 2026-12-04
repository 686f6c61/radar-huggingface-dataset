# xyntraistudios/xyntrai-Anubis-70B-v1.2

## Resumen

Anubis 70B v1.2 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.3-70B-Instruct, publicado por el desarrollador independiente xyntraistudios bajo el identificador xyntrai-Anubis-70B-v1.2. La model card original corresponde al trabajo de TheDrummer, creador de la familia de modelos Anubis, y el repositorio aparece re-subido por xyntraistudios. El modelo está orientado a usos creativos: escritura de ficción, roleplay, narrativa y generación de prosa con baja alineación corporativa, en lugar de a tareas de razonamiento puro o corrección factual.

Técnicamente se trata de un transformer denso de 70.553.706.496 parámetros (aproximadamente 70,5 mil millones), derivado de la arquitectura Llama 3.3, con la plantilla de chat de Llama 3 como formato de conversación soportado. El repositorio ocupa 141,1 GB en formato safetensors, lo que corresponde a pesos en precisión de 16 bits. No se especifican en la información disponible la longitud de contexto oficial, los idiomas soportados ni la licencia concreta.

Su relevancia radica en que ejemplifica la corriente de fine-tunes comunitarios centrados en creatividad y entretenimiento, con testimonios de usuarios que destacan buena prosa, estructura de 4 a 6 párrafos, ausencia de problemas de formato con asteriscos y mantenimiento de personajes en conversaciones de hasta 24k-32k tokens. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su licencia no está declarada, lo que limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3) |
| Parametros totales | 70.553.706.496 (~70,5 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (los usuarios reportan uso estable hasta 24k-32k tokens) |
| Tipos de cuantizacion | No disponible en la model card (existen reportes de usuarios usando Q6) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.3-70B-Instruct |
| Plantilla de chat | Llama 3 Chat Template |
| Tamano del repositorio | 141,1 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Llama-3.3-70B-Instruct, que emplea atención multi-cabeza con RoPE, normalización RMSNorm y activación SwiGLU, junto con un tokenizador BPE de 128k entradas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o SFT específicas en este ajuste. La model card de TheDrummer describe la filosofía del proyecto como un esfuerzo por preservar la creatividad y la expresividad del lenguaje, evitando la sobre-alineación que, según el autor, limita la imaginación del modelo.

No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas. El único dato técnico verificable es el uso de la plantilla de chat de Llama 3, lo que facilita la integración con frameworks estándar de inferencia. La ausencia de información sobre el proceso de entrenamiento impide evaluar la calidad o reproducibilidad del ajuste.

## Capacidades

- Generación de texto creativo: prosa narrativa, ficción, diálogos y descripciones, con estructura de 4 a 6 párrafos según los usuarios.
- Roleplay y encarnación de personajes: mantiene manierismos y voces de personaje en conversaciones largas (reportes de 24k tokens con lorebook).
- Seguimiento de instrucciones y de system prompt: los usuarios reportan buena adherencia al prompt de sistema.
- Coherencia en contexto largo: uso estable hasta 24k-32k tokens según testimonios.
- Formato flexible: capacidad de generar formatos novedosos sin quedarse atascado en plantillas rígidas.
- Manejo de temas difíciles: menor tendencia al rechazo y a la positividad forzada, según la filosofía del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; los usuarios mencionan "algunos fallos de lógica y razonamiento".
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Escritura de ficción y narrativa: el modelo está optimizado para generar prosa creativa con estructura y estilo literario, lo que lo hace adecuado para borradores de relatos, novelas o guiones donde la expresividad prima sobre la corrección factual.
- Roleplay y personajes conversacionales: su capacidad para mantener la voz y los manierismos de un personaje a lo largo de conversaciones de 24k tokens lo hace útil en aplicaciones de entretenimiento interactivo y chatbots de personaje.
- Generación de contenido para juegos de rol de mesa: puede actuar como director de juego o intérprete de PNJ, gestionando lorebooks y manteniendo coherencia narrativa en sesiones largas.
- Prototipado creativo y brainstorming: útil para explorar ideas narrativas, tramas alternativas y diálogos, gracias a su dinamismo e imaginación según los testimonios.
- Asistencia en escritura con system prompt detallado: su buena adherencia al prompt de sistema permite configurar estilos, tonos y restricciones narrativas de forma fiable.
- Experimentación con fine-tunes de baja alineación: investigadores interesados en estudiar el efecto de la desalineación sobre la creatividad y la expresividad pueden usar este modelo como caso de estudio, siempre que respeten la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son testimonios cualitativos de usuarios que mencionan buena prosa, estructura de 4 a 6 párrafos, ausencia de problemas de formato con asteriscos, mantenimiento de personaje en 24k tokens y algunos fallos menores de lógica y razonamiento. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 los pesos ocupan aproximadamente 141 GB, por lo que se requieren al menos 2 GPU de 80 GB (A100/H100) o 4 GPU de 48 GB. En cuantización de 8 bits, unos 70-75 GB, lo que cabe en una sola A100/H100 de 80 GB. En 4 bits, unos 35-40 GB, lo que permite su ejecución en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas (Q3/Q4 con offloading) o en dos RTX 4090.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con RTX 4090 (2x o 4x) para cuantizaciones bajas.
- Cabe en GPU de consumo: solo con cuantizaciones de 4 bits o inferiores y, en la mayoría de casos, con offloading a RAM o múltiples GPU. Una sola RTX 4090 de 24 GB no es suficiente para FP16 ni para 8 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors. La plantilla de chat de Llama 3 facilita la integración.
- Latencia y throughput estimados: no disponibles. Dependen fuertemente del hardware y la cuantización; en A100 80 GB en FP16 se puede esperar un throughput moderado para un modelo de 70B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xyntrai-Anubis-70B-v1.2 | ~70,5 B | No disponible (uso reportado hasta 32k) | No disponible | Hugging Face (0 descargas) | Fine-tune creativo de Llama-3.3-70B-Instruct |
| meta-llama/Llama-3.3-70B-Instruct | ~70,5 B | 128k tokens | Llama 3.3 Community License | Hugging Face, ampliamente adoptado | Modelo base, alineado para instrucciones generales |
| TheDrummer Anubis 70B (versiones previas) | ~70 B | No disponible | No disponible | Hugging Face | Familia original de fine-tunes creativos de TheDrummer |
| Mistral Large 2 | ~123 B | 128k tokens | Mistral Research License / comercial | API y pesos | Alternativa de mayor tamaño, no directamente comparable |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas como Qwen 2.5 72B o Llama 3.1 70B. El modelo base Llama-3.3-70B-Instruct es la referencia más directa, con contexto oficial de 128k y licencia comunitaria que permite uso comercial bajo condiciones.

## Limitaciones y advertencias

- Licencia no declarada: al no especificarse la licencia, no se puede garantizar el uso comercial ni la redistribución. Se debe consultar la licencia del modelo base Llama-3.3-70B-Instruct (Llama 3.3 Community License) y verificar si el fine-tune la respeta.
- Riesgo de alucinación: los propios usuarios reportan "algunos fallos de lógica y razonamiento", lo que es esperable en un fine-tune orientado a creatividad y no a corrección factual.
- Sesgos conocidos: la filosofía del autor busca reducir la alineación corporativa y la positividad forzada, lo que puede traducirse en respuestas con menor filtro ético o con sesgos no documentados.
- Limitaciones de contexto: aunque los usuarios reportan uso estable hasta 32k tokens, no se ha confirmado oficialmente la longitud de contexto soportada; el modelo base soporta 128k, pero el fine-tune podría no preservar esa capacidad.
- Idiomas: no se especifican los idiomas soportados; se asume un rendimiento principal en inglés, dado el origen del modelo base y los testimonios.
- Cero descargas y cero likes: el repositorio no tiene tracción ni validación comunitaria, lo que aumenta el riesgo de que el ajuste no esté bien probado o documentado.
- Repositorio re-subido: la model card original pertenece a TheDrummer, pero el repositorio está bajo xyntraistudios; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines de automatización que requieran function calling fiable.

## Enlaces

- Hugging Face: https://huggingface.co/xyntraistudios/xyntrai-Anubis-70B-v1.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Perfil del autor original (TheDrummer): https://huggingface.co/TheDrummer
- Patreon del autor original: https://www.patreon.com/TheDrummer
- Linktree del autor original: https://linktr.ee/thelocaldrummer
