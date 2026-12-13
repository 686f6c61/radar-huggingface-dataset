# swdq/Qwen4-35B-A3B-Uncensored-ja-fixed-ft-agent-thinking

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed-ft-agent-thinking es un ajuste fino completo (full fine-tuning) del modelo soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed, publicado por el usuario swdq en Hugging Face. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, especializado en japonés. El ajuste se centra en tres capacidades: respuestas concisas, llamada a funciones (tool calling) y razonamiento breve en japonés antes de la respuesta final.

El modelo parte de una variante "uncensored" del Qwen4 base, lo que implica que se ha reducido o eliminado el alineamiento de seguridad original. Sobre esa base, el autor ha aplicado un entrenamiento supervisado en tres fases (una época por fase, 128 conversaciones por fase, 96 pasos totales) con tasas de aprendizaje máximas de 2e-6, 1e-6 y 9e-7 respectivamente. Las partes de visión y el módulo MTP (multi-token prediction) del modelo original se mantienen sin modificar, aunque el rendimiento en imagen no se ha evaluado.

La relevancia de esta ficha radica en que documenta un modelo de nicho: ajustado específicamente para el idioma japonés, con soporte de tool calling y un modo de razonamiento opcional, pero con una licencia restrictiva que prohíbe el uso comercial. El repositorio ocupa 2,6 GB y contiene 33 archivos de pesos en BF16 ya divididos, sin necesidad de fusionar LoRA. Es un modelo pensado para despliegues en hardware de gama alta (el autor lo valida en tres DGX Spark con TP3) y para investigadores que necesiten un modelo japonés con capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4 |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos distribuidos en 33 archivos); no se documentan otras cuantizaciones |
| Idiomas soportados | Japones (ja) |
| Licencia | other (uso comercial prohibido; consultar LICENSE y LICENSE-APACHE-2.0-BASE) |
| Formato de pesos | safetensors (BF16, divididos en 33 archivos con indice) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos. El ajuste fino se aplicó sobre las 40 capas correspondientes a la parte lingüística del modelo base, manteniendo intactas las partes de visión y el módulo MTP. El entrenamiento fue un full fine-tuning (no LoRA), por lo que los pesos resultantes ya están fusionados y no requieren operaciones de merge.

El proceso de entrenamiento constó de tres fases secuenciales, cada una de una época sobre 128 conversaciones, con un total de 96 pasos. Las tasas de aprendizaje máximas fueron 2e-6, 1e-6 y 9e-7 para cada fase. El conjunto de datos utilizado es swdq/Qwen4-JA-Concise-Agent-Thinking-SFT-384, que contiene 384 ejemplos en japonés. Parte de los datos de función provienen de DataPilot/Function-Calling-Japanese-Dataset (licencia ODC-BY 1.0), cuyo origen en inglés es hypervariance/function-calling-sharegpt. No se documenta el uso de RLHF o DPO; el entrenamiento es supervisado (SFT). Como innovación destacable, el autor distribuye por separado un modelo de decodificación especulativa (DFlash2 en BF16) para acelerar la inferencia, y el modelo soporta un modo de razonamiento controlado mediante el parámetro reasoning_effort (low o high).

## Capacidades

- Generación de texto en japonés con respuestas concisas por defecto.
- Razonamiento breve en japonés antes de la respuesta final, activable mediante el parámetro reasoning_effort (valores low o high).
- Llamada a funciones (tool calling): genera nombres de función y argumentos en formato JSON, entrenado específicamente para ello.
- Razonamiento de múltiples pasos orientado a agentes, con soporte de etiquetas think para el modo de razonamiento.
- Modo de respuesta inmediata (sin razonamiento) para consultas simples.
- Capacidades multimodales heredadas del modelo base (visión), aunque no evaluadas y sin garantías de rendimiento.
- Soporte de plantilla de chat compatible (chat_template.jinja) con instrucciones por defecto en japonés.
- Tokenizador nativo en Python con codificador propio; se proporcionan archivos de compatibilidad (tokenizer-compat) y prompts de instrucciones (prompts/instructions.txt, prompts/policy.txt).

## Casos de uso

- Asistente conversacional en japonés para atención al cliente: el modelo gestiona diálogos multi-turno con respuestas concisas y puede invocar funciones para consultar pedidos, stocks o estados de cuenta, integrándose en un backend que valide las llamadas generadas.
- Automatización de agentes en japonés: gracias a su entrenamiento en tool calling y razonamiento multi-paso, puede encadenar llamadas a APIs (por ejemplo, reservas, consultas de calendario) y producir una respuesta final en japonés, con la salvedad de que las funciones y argumentos deben verificarse en el lado del cliente.
- Generación de código y scripts con explicaciones en japonés: aunque no está especializado en código, el modelo puede generar fragmentos y explicar su funcionamiento en japonés, útil en entornos de desarrollo con documentación en ese idioma.
- Resolución de problemas matemáticos en japonés: el modo de razonamiento (reasoning_effort high) mejora notablemente el rendimiento en aritmética (según la model card, pasa de 83/250 a 195/250 en MGSM japonés), por lo que es adecuado para tutores o asistentes educativos.
- Extracción de información estructurada: el modelo puede generar llamadas a funciones con argumentos JSON a partir de texto libre en japonés, útil para pipelines de procesamiento de documentos o formularios.
- Prototipado de asistentes de voz o chat en tiempo real: con respuestas inmediatas (modo sin razonamiento) y latencias medidas de aproximadamente 0,34-0,40 segundos por consulta corta en el hardware del autor, puede integrarse en interfaces conversacionales de baja latencia.
- Investigación en alineamiento y seguridad: al ser una variante "uncensored", sirve para estudiar comportamientos sin filtros de seguridad, siempre que se respeten las restricciones de licencia y los marcos éticos aplicables.

## Benchmarks y rendimiento

La model card proporciona una comparación entre la versión anterior (antes del entrenamiento de agente) y la nueva versión, evaluada en el mismo hardware (3 DGX Spark, TP3, BF16, decodificación especulativa con DFlash2, temperatura 0, concurrencia 1). Las métricas son de precisión (aciertos) y número de tokens generados.

| Tarea y configuración | Aciertos versión anterior | Aciertos versión nueva | Tokens generados versión anterior | Tokens generados versión nueva |
|---|---:|---:|---:|---:|
| Aritmética, respuesta inmediata | 102/250 | 97/250 | 915 | 1.191 |
| Aritmética, con razonamiento | 83/250 | 195/250 | 3.835 | 9.938 |
| Funciones, respuesta inmediata | 25/32 | 27/32 | 1.509 | 1.504 |
| Funciones, con razonamiento | 24/32 | 25/32 | 1.563 | 1.816 |

Las pruebas de aritmética usan MGSM en japonés sin ejemplos (solo se evalúa el número de la respuesta final). Las pruebas de funciones usan 32 ejemplos no vistos del dataset DataPilot y requieren coincidencia exacta de nombre de función y argumentos JSON. Los límites de tokens son 32 para aritmética inmediata, 150 para funciones inmediatas y 288 para tareas con razonamiento. Las respuestas vacías o que alcanzan el límite cuentan como incorrectas. El autor advierte que parte de las preguntas se usaron también para validación durante el desarrollo, por lo que estos resultados no deben interpretarse como precisión sobre problemas completamente nuevos.

En cuanto a latencia, el autor reporta que el tiempo mediano de finalización para una pregunta corta en japonés en modo inmediato pasó de 0,401 s a 0,342 s (10 preguntas). Con 128 tokens fijos, la velocidad de generación tras el primer token pasó de 41,72 a 38,71 tokens/s. En modo razonamiento, el tiempo mediano por problema aumentó de 0,23 s a 0,69 s. Estas cifras dependen del entorno de ejecución.

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: al tratarse de un modelo MoE de 35B parámetros totales, los pesos en BF16 ocupan aproximadamente 70 GB (35B × 2 bytes). Con cuantización a 8 bits, la huella se reduciría a unos 35 GB, y a 4 bits, a unos 17,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el autor valida el modelo en tres DGX Spark (cada uno con GPU GB10) configurados en tensor paralelo 3 (TP3), lo que sugiere que se necesita un entorno multi-GPU con al menos 3 dispositivos para el despliegue en BF16. También sería viable en una NVIDIA H100 (80 GB) o A100 (80 GB) si se ajusta la memoria, aunque no se especifica.
- ¿Cabe en GPU de consumo? En BF16, no cabe en una GPU de consumo típica (RTX 4090 con 24 GB). Con cuantización agresiva (4 bits) podría caber en una RTX 4090 o RTX 3090, pero no hay datos oficiales de soporte ni rendimiento en estas configuraciones.
- Opciones de despliegue: el autor menciona el uso de un servidor con TP3 y kernels W8A8 para el procesamiento de prompt en veloGB10. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al estar en formato safetensors es compatible con frameworks como Transformers o vLLM si se adapta la arquitectura.
- Latencia y throughput estimados: según la model card, en el entorno del autor (3 DGX Spark, BF16, DFlash2), la velocidad de generación es de aproximadamente 38,7-41,7 tokens/s y el tiempo mediano de finalización para preguntas cortas es de 0,34-0,40 s. Para razonamiento, el tiempo mediano por problema es de 0,69 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede indicar que el modelo base soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed es la referencia directa, y que existen otros ajustes de la familia Qwen4, pero no se han proporcionado datos de rendimiento, contexto o licencia de alternativas como para establecer una comparativa rigurosa. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El modelo es una variante "uncensored", lo que implica que no incorpora los mecanismos de seguridad y alineamiento del Qwen4 original; puede generar contenido inapropiado, sesgado o peligroso.
- Riesgo de alucinación: como todo modelo generativo, puede inventar hechos, especialmente en respuestas concisas y en llamadas a funciones; el autor advierte que los resultados de funciones en los datos de entrenamiento son ejemplos y no garantizan resultados reales.
- Limitación idiomática: el modelo está entrenado y ajustado principalmente para japonés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Limitación de contexto: no se especifica la longitud máxima de contexto, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: la licencia es "other" y el autor indica explícitamente que el uso comercial está prohibido. Es obligatorio revisar los archivos LICENSE y LICENSE-APACHE-2.0-BASE antes de cualquier uso.
- El rendimiento en visión no se ha evaluado y no se garantiza, a pesar de que el modelo base incluye componentes multimodales.
- Los benchmarks presentados tienen sesgo de selección: parte de las preguntas de evaluación se usaron durante el desarrollo, por lo que los resultados no reflejan el rendimiento en problemas completamente nuevos.
- El modelo requiere hardware de gama alta (múltiples GPU) para su despliegue en BF16, lo que limita su uso en entornos con recursos modestos.
- La tokenización nativa en Python usa un codificador propio; para reproducir las instrucciones por defecto en japonés es necesario usar los archivos de prompts proporcionados, lo que añade complejidad de integración.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/swdq/Qwen4-35B-A3B-Uncensored-ja-fixed-ft-agent-thinking)
- [Modelo base](https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed)
- [Dataset de entrenamiento](https://huggingface.co/datasets/swdq/Qwen4-JA-Concise-Agent-Thinking-SFT-384)
- [Modelo de decodificación especulativa DFlash2 BF16](https://huggingface.co/swdq/Qwen4-35B-A3B-Uncensored-ja-fixed-ft-agent-DFlash2-BF16)
- [Dataset Function-Calling-Japanese-Dataset (DataPilot)](https://huggingface.co/datasets/DataPilot/Function-Calling-Japanese-Dataset)
- [Dataset original en inglés function-calling-sharegpt](https://huggingface.co/datasets/hypervariance/function-calling-sharegpt)
- [MGSM japonés (Google Research)](https://github.com/google-research/url-nlp/blob/4b1e7a43efb517abadd16041e8b47f3be975c76e/mgsm/mgsm_ja.tsv)
- [Licencia Open Data Commons Attribution v1.0](https://opendatacommons.org/licenses/by/1-0/)
