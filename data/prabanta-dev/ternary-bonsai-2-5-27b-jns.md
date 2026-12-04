# prabanta-dev/Ternary-Bonsai-2.5-27B-JNS

## Resumen

Ternary-Bonsai-2.5-27B-JNS es una conversión al formato JNS del modelo Ternary-Bonsai-2.5-27B, un modelo de lenguaje de 27.000 millones de parámetros con pesos ternarios (PTQ1_0) desarrollado originalmente por Prism ML y construido a partir de Qwen3.8-27B de Alibaba Cloud. La conversión la publica prabanta-dev para que el modelo pueda ejecutarse con Janas-LLM, un motor de inferencia escrito en C orientado a equipos de sobremesa y portátiles, con o sin GPU. El objetivo declarado es la inferencia local en CPU con requisitos de memoria moderados: el archivo completo ocupa 6,23 GB.

La relevancia de esta ficha reside en la combinación de tres factores: pesos ternarios de muy baja precisión que reducen drásticamente el espacio de almacenamiento y el ancho de banda de memoria necesario, un bloque de predicción multi-token (la capa 65, cuantizada en Q4_0) que acelera la decodificación, y un motor específico que explota ambas características. El autor reporta entre 10,2 y 10,4 tokens por segundo en la CPU de un portátil con Core Ultra 9 185H, y entre 12,9 y 13,7 con predicción multi-token, frente a los 5,33 y 8,75 de openset-llm en las mismas condiciones.

Se trata de un artefacto de conversión, no de un modelo entrenado desde cero: los pesos, la licencia y las capacidades heredan del modelo base de Prism ML, mientras que el formato y el motor son aportaciones del autor de la conversión. La fecha de creación del repositorio es el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con pesos ternarios (PTQ1_0) y bloque de prediccion multi-token adicional (capa 65, Q4_0) |
| Parametros totales | 27 000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 (trits y escalas) para todas las matrices salvo el embedding de tokens; Q4_0 para el bloque de prediccion multi-token; empaquetado propietario PTQ1_P en paneles de ocho filas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos de Prism ML); el motor Janas es GPL-3.0-or-later, el archivo convertido no |
| Formato de pesos | JNS (formato propio de Janas-LLM); convertible desde GGUF mediante `gguf2jns --panels` |
| Tamano del archivo | 6,23 GB (`bonsai-2.5-27b-ptq1_p.jns`) |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF, revision 28a7093cc25bc151cc2b284c5570f12ce343fdcf |
| Modelo de origen ultimo | Qwen3.8-27B (Alibaba Cloud, Apache 2.0) |
| SHA-256 del archivo | 49d5ddddda13f5d5dba17f93faeadc04c8cf70849c9405f04fe11a54b5ac86dc |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso derivado de Qwen3.8-27B, al que Prism ML aplicó cuantización ternaria post-entrenamiento (PTQ1_0): cada peso se representa con un trit y un factor de escala, lo que reduce el modelo a aproximadamente 6,2 GB en disco. A esta base se le añade un bloque de predicción multi-token implementado como una capa adicional (la 65), cuantizada en Q4_0 y no rotada, que permite proponer varios tokens por paso de decodificación y verificar después. El bloque procede de Prism ML y se inicializó a partir de Qwen3.8-27B mediante la conversión de unsloth, según el aviso legal del repositorio.

La conversión a JNS reorganiza los tensores en regiones propias del motor: los pesos ternarios se agrupan en paneles de ocho filas (PTQ1_P), todas las matrices excepto el embedding de tokens, de modo que el motor calcula las mismas sumas que con el diseño original de Prism ML. El resto de tensores se copian tal cual desde el GGUF. El motor Janas-LLM procesa el prompt en bloques de 16 tokens con resultado idéntico bit a bit al procesamiento token a token. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo original.

## Capacidades

- Generación de texto conversacional con el formato de chat del modelo base.
- Modo de razonamiento activable o desactivable (reasoning on/off), según la model card.
- Soporte de herramientas (tools) a través del motor Janas-LLM.
- Predicción multi-token para acelerar la decodificación en CPU.
- Procesamiento de imágenes no implementado todavía en Janas-LLM, aunque el modelo base parece tener capacidad multimodal.
- Inferencia en CPU, GPU mediante Vulkan y NPU de Intel (esta última verificada con Bonsai 2, no con este modelo).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en portátiles: el modelo cabe en 6,2 GB y corre a más de 10 tokens por segundo en una CPU Core Ultra 9 185H, lo que permite desplegar un chatbot privado sin conexión ni GPU dedicada, con el modo de razonamiento desactivable para respuestas rápidas.
- Procesamiento por lotes en equipos sin GPU: con 23,9 a 27,6 tokens por segundo de preprocesamiento de prompt, resulta adecuado para clasificar, resumir o extraer información de documentos en servidores de oficina convencionales.
- Desarrollo y pruebas de motores de inferencia: al ser una conversión de referencia con SHA-256 publicado y comparación de logits frente a llama.cpp (63 de 64 posiciones coincidentes, diferencia media de 0,016), sirve para validar implementaciones de cuantización ternaria y decodificación especulativa.
- Automatización de agentes con llamada a herramientas: el soporte de tools del motor permite construir flujos multi-paso (consulta de APIs, cálculo, agregación) ejecutados íntegramente en local, sin enviar datos a servicios externos.
- Escenarios con requisitos de privacidad o cumplimiento: al ejecutarse en hardware propio y bajo licencia Apache 2.0, encaja en entornos donde no se permite el envío de datos a la nube, como sanidad o administración.
- Evaluación de cuantización extrema: investigadores que estudien el impacto de pesos ternarios en calidad pueden comparar este artefacto con el GGUF original de Prism ML usando las mismas semillas y prompts, ya que el autor documenta la equivalencia numérica con llama.cpp.
- Prototipado en NPU de Intel: el formato JNS está soportado en la NPU según las pruebas del autor con Bonsai 2, lo que abre la puerta a experimentar con inferencia de bajo consumo en equipos Intel recientes.

## Benchmarks y rendimiento

Los datos disponibles son medidas de velocidad del motor, no de calidad en benchmarks académicos. Se presentan a continuación.

| Medida (CPU Core Ultra 9 185H, DDR5-5600) | Janas-LLM | openset-llm |
|---|---:|---:|
| Respuesta, tokens/s | 10,19-10,43 | 5,33 |
| Respuesta con predicción multi-token, tokens/s | 12,94-13,70 | 8,75 |
| Prompt, tokens/s | 23,9-27,6 | 20,5-21,4 |
| Respuesta con 8 GB de memoria y 8 hilos, tokens/s | 7,82 | 5,22 |
| Respuesta con predicción multi-token, 8 GB y 8 hilos, tokens/s | 9,95-10,09 | 8,79 |
| Prompt con 8 GB y 8 hilos, tokens/s | 16,9-18,6 | 14,2-14,7 |

Condiciones: seis prompts de `quick.sh`, 128 tokens por respuesta, decodificación greedy, mismo archivo `Ternary-Bonsai-2.5-27B-PTQ1_0-mtp.gguf`, medidas tomadas el 1 de diciembre de 2026. La coincidencia con llama.cpp sobre el archivo Q2_0 del mismo modelo es del 63 de 64 posiciones en el token más probable (la restante es un empate), con diferencia media de 0,016. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; el archivo ocupa 6,23 GB en disco y el autor reporta ejecuciones con 8 GB de memoria del sistema.
- GPU: el motor soporta Vulkan, por lo que puede ejecutarse en GPU de consumo, aunque las medidas publicadas son de CPU. No se especifican modelos de GPU concretos ni VRAM necesaria para el modo GPU.
- CPU: Intel Core Ultra 9 185H con DDR5-5600 como referencia; también se documentan ejecuciones con 8 hilos.
- NPU: soportada por el formato JNS según pruebas del autor con Bonsai 2, no verificada con este modelo.
- Cabe en equipos de consumo: sí, en portátiles y sobremesas con al menos 8 GB de memoria disponible.
- Opciones de despliegue: Janas-LLM (Linux, Windows, macOS) mediante `janas-get bonsai-2.5-27b` y `janas-chat bonsai-2.5-27b`; el archivo JNS solo lo lee Janas-LLM. Para otros motores (llama.cpp, vLLM, Ollama) habría que usar el GGUF original de Prism ML, no este artefacto.
- Latencia y throughput: 10,2-10,4 tokens/s de respuesta y 23,9-27,6 tokens/s de prompt en la configuración de referencia; 7,82 y 16,9-18,6 respectivamente con 8 GB y 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor / formato | Notas |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-JNS (este) | 27B (aprox.) | no disponible | Ternaria PTQ1_0 + Q4_0 en capa MTP | Apache 2.0 | Janas-LLM / JNS | 10,2-13,7 tok/s en CPU de portatil |
| Ternary-Bonsai-2.5-27B-GGUF (Prism ML) | 27B (aprox.) | no disponible | Ternaria PTQ1_0, Q2_0, con y sin MTP | Apache 2.0 | llama.cpp y compatibles / GGUF | Referencia de logits usada por el autor; 5,33-8,75 tok/s via openset-llm |
| Qwen3.8-27B (Alibaba Cloud) | 27B (aprox.) | no disponible | BF16/FP16 y otras | Apache 2.0 | Multiples (transformers, vLLM, etc.) | Modelo de origen; mayor precision y mayor huella de memoria |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a estas alternativas.

## Limitaciones y advertencias

- Artefacto de conversión, no un modelo nuevo: la calidad depende enteramente del modelo base de Prism ML y, en última instancia, de Qwen3.8-27B; el autor no aporta evaluación de calidad propia.
- Formato propietario: el archivo JNS solo lo lee Janas-LLM; no es compatible con llama.cpp, vLLM, Ollama ni TGI. Para esos motores debe usarse el GGUF original.
- Multimodalidad incompleta: el motor Janas-LLM procesa texto, pero no imágenes, pese a que el modelo base parece tener capacidad de visión.
- Idiomas y contexto no documentados: la model card no especifica la lista de idiomas ni la longitud de contexto soportada, lo que dificulta planificar despliegues multilingües o con documentos largos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización ternaria puede agravar la degradación en tareas de razonamiento fino, aunque el autor documenta equivalencia numérica con llama.cpp en la comparación de logits.
- Sesgos: no se documentan sesgos conocidos del modelo base en la información disponible.
- Licencia: los pesos son Apache 2.0, pero el motor Janas es GPL-3.0-or-later; el archivo convertido no hereda la GPL, según el autor. Es necesario revisar `NOTICE.txt` para el cumplimiento de atribuciones a Prism ML y Alibaba Cloud.
- Soporte del motor: el bloque de predicción multi-token y la entrada de catálogo solo están disponibles en versiones de Janas posteriores al 1 de diciembre de 2026; versiones anteriores no podrán leer el archivo correctamente.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Ternary-Bonsai-2.5-27B-JNS
- Modelo base en GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Motor Janas (README): https://github.com/prabanta-dev/janas#readme
- Descargas de Janas: https://github.com/prabanta-dev/janas/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
