# ryugyosoft/NeoHorse-1-4B-onw

## Resumen

NeoHorse-1-4B-onw es una conversión del modelo TokenRhythm/NeoHorse-1-4B, un fine-tuning de Qwen/Qwen3.5-4B orientado a uso como agente, tool calling, generación de código y seguimiento de instrucciones. El autor de la conversión es ryugyosoft, y su propósito no es reentrenar el modelo sino reempaquetarlo para que pueda ejecutarse íntegramente en la NPU integrada de los procesadores Intel Core Ultra mediante el motor onw (acrónimo de "ore no NPU ga konna ni ugoku wake nai", un guiño a la serie Evangelion).

La relevancia de esta ficha está en que demuestra inferencia de un LLM de 4B parámetros a velocidad utilizable (6,3-6,5 tok/s de generación) sin GPU dedicada, usando solo la NPU de un portátil con Core Ultra 9 285HX. El modelo es texto puro, con arquitectura híbrida Gated DeltaNet más atención con compuertas, 32 capas y un contexto no especificado en la información disponible.

El paquete pesa 2,4 GB y requiere unos 6 GB de memoria de trabajo tras la carga, lo que lo hace viable en equipos de 16 GB de RAM. La licencia es Apache 2.0, heredada del modelo base. Los idiomas declarados son japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas (24 Gated DeltaNet + 8 atención con compuertas), derivado de Qwen3.5 |
| Parametros totales | 4B (heredados del modelo base NeoHorse-1-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (grupos de 128 en las 4 secciones de capas), INT8 (capa de salida), INT4 (embeddings); pesos originales en bf16 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de onw: XML de segmentos (`seg*_S1.xml`, `seg*_S16.xml`, `seg*_S64.xml`) más ficheros binarios (`seg*.bin`, `seg*x.bin`, `shared.bin`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, TokenRhythm/NeoHorse-1-4B, es un fine-tuning de Qwen/Qwen3.5-4B sobre el que se aplicó entrenamiento adicional orientado a harness de agentes, tool calling, coding e instrucciones. Según la model card original, mejora a Qwen3.5-4B entre 6 y 10 puntos en evaluaciones de agentes y pasa de 58,9 a 64,9 en la media de 10 evaluaciones. La arquitectura es la de Qwen3.5: 32 capas combinando 24 capas Gated DeltaNet (atención lineal con estado recurrente) y 8 capas de atención con compuertas. Es un modelo solo de texto.

La conversión a onw no implica entrenamiento: los pesos se recuantizan y reorganizan. Las 32 capas se dividen en 4 secciones de 8 capas, cada una con cuantización INT4 de grupo 128. La capa de salida se comparte con los embeddings (tie word embeddings) y se almacena en INT8, mientras que los embeddings quedan en INT4 y se consultan desde el host. En la fase de prompt processing se omite el cálculo de logits, ya que no son necesarios. Para DeltaNet, la generación usa una forma matricial de un token, mientras que el procesamiento de prompts de 16 tokens emplea una forma de chunk paralelo con inversa exacta por bloques duplicados. Las salidas que se vuelven demasiado pequeñas en FP16 se escalan por 1024, y la RMSNorm con compuertas posterior se preprocesa para evitar desbordamiento. Los detalles completos están en el documento técnico del motor onw.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento en modo pensamiento: la traza de pensamiento se devuelve en el campo `reasoning_content` de la API compatible con OpenAI.
- Tool calling / function calling compatible con el parámetro `tools` de la API OpenAI, incluyendo llamadas paralelas (verificado con dos herramientas simultáneas).
- Uso de resultados de herramientas para construir la respuesta final (multi-step reasoning).
- Capacidades de agente y harness de herramientas, objetivo principal del fine-tuning del modelo base.
- Generación de código y tareas de instrucción (según la model card del modelo base).
- No soporta visión, audio ni otras modalidades: es texto puro.
- Multilingüismo limitado a japonés e inglés.

## Casos de uso

- Asistente local de escritorio sin GPU: al ejecutarse en la NPU de un Core Ultra, permite tener un chatbot privado en un portátil de 16 GB sin depender de la nube ni de una tarjeta gráfica dedicada.
- Agente de automatización de tareas en el propio equipo: el soporte de tool calling paralelo y de razonamiento multi-paso permite encadenar llamadas a APIs locales (sistema de ficheros, calendario, shell) con el modelo como planificador.
- Generación de código en entornos con restricciones de hardware: integrable vía API compatible con OpenAI en `http://localhost:8000/v1`, útil para autocompletado o generación de scripts en máquinas de desarrollo sin GPU.
- Procesamiento por lotes de documentos en japonés e inglés: con 1024 tokens de prompt procesados a unos 132 tok/s en la NPU 3720, es viable clasificar, resumir o extraer información de lotes moderados de texto.
- Prototipado de pipelines de agentes antes de escalar a modelos mayores: la API OpenAI estándar permite desarrollar contra NeoHorse-1-4B-onw y cambiar después de endpoint sin reescribir el código.
- Asistencia conversacional multi-turno en aplicaciones de escritorio: el modelo mantiene el contexto de conversación y separa la traza de pensamiento del texto visible, lo que facilita interfaces que ocultan el razonamiento interno.
- Despliegue en entornos con requisitos de privacidad: al no requerir conexión externa, los datos no salen del equipo, adecuado para documentos sensibles en empresas con portátiles Intel Core Ultra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible para esta conversión. La model card original del modelo base menciona una mejora de 6 a 10 puntos frente a Qwen3.5-4B en evaluaciones de agentes y una media de 58,9 a 64,9 en 10 evaluaciones, pero sin desglose por benchmark.

Los únicos datos de rendimiento medidos son de velocidad y fidelidad de la conversión:

| Metrica | Valor (NPU 3720, Core Ultra 9 285HX) |
|---|---|
| Velocidad de generación | 6,3-6,5 tok/s (aprox. 1,6x la de Qwen3.5-9B en la misma NPU) |
| Procesamiento de prompt (23 tokens) | Aprox. 0,8 s |
| Procesamiento de prompt largo (1024 tokens, onw 2.0+) | Aprox. 132 tok/s (el doble que los 16 tokens por bloque, aprox. 67 tok/s) |
| Tamano de descarga | 2,4 GB |
| Memoria de trabajo tras carga | Aprox. 6 GB |
| Primer arranque (compilación para NPU) | Aprox. 6 min |
| Arranques posteriores | Aprox. 20 s |
| Fidelidad con el original (teacher forcing, con pensamiento) | 24/24 tokens idénticos |
| Fidelidad con el original (sin pensamiento, hasta `<|im_end|>`) | Coincidencia total |
| Primer token en 20 preguntas en japonés | 18/20 coincidencias (las 2 restantes eran empates o diferencias mínimas también en el modelo original) |

## Requisitos de hardware

- NPU integrada en Intel Core Ultra de series 1, 2 y 3: Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake.
- Sistema operativo: Windows 11 o Ubuntu 22.04 o superior.
- Memoria: aproximadamente 6 GB de working set tras la carga; funciona con equipos de 16 GB de RAM.
- Almacenamiento: 2,4 GB para los pesos.
- No requiere GPU dedicada; el motor onw ejecuta toda la inferencia en la NPU.
- Despliegue mediante el motor onw: instalación con un script de PowerShell en Windows o `curl ... | bash` en Ubuntu; también admite `onw serve <carpeta>` tras descargar con `hf download`.
- API compatible con OpenAI en `http://localhost:8000/v1`, consumible desde el SDK de OpenAI en Python.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato de pesos es específico de onw.
- Latencia y throughput medidos en la NPU 3720: 6,3-6,5 tok/s de generación y 132 tok/s de prompt processing con 1024 tokens; los valores variarán según la NPU y la memoria del equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en NPU Intel | Notas |
|---|---|---|---|---|---|
| NeoHorse-1-4B-onw | 4B | No disponible | Apache 2.0 | Si, via onw | Conversion INT4/INT8 del fine-tuning de Qwen3.5-4B para agentes |
| TokenRhythm/NeoHorse-1-4B | 4B | No disponible | Apache 2.0 | No (bf16, CPU/GPU) | Modelo original; la conversion declara fidelidad casi total con el |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible en la informacion | No | Modelo base del fine-tuning; el original lo supera en 6-10 puntos en agentes |
| Qwen3.5-9B en la misma NPU | 9B | No disponible | No disponible en la informacion | Si, via onw | Referencia de velocidad: NeoHorse-1-4B-onw es aprox. 1,6x mas rapido |

## Limitaciones y advertencias

- Solo texto: no procesa imágenes, audio ni vídeo.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- La longitud de contexto no se especifica en la información disponible; conviene validarla antes de usos con documentos largos.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- El modelo base es un fine-tuning de Qwen3.5-4B; puede heredar sesgos de los datos de entrenamiento originales, no documentados en la información disponible.
- Requiere hardware específico (NPU Intel Core Ultra) y el motor onw; no es portable a otras plataformas de inferencia sin reconversión.
- El primer arranque tarda unos 6 minutos por la compilación para NPU; los arranques posteriores, unos 20 segundos.
- El formato de pesos es propietario; un `git clone` sin Git LFS no descarga los pesos y el motor lo detecta y aborta.
- La licencia Apache 2.0 permite uso comercial, pero se mantiene la atribución de copyright de Qwen incluida en el LICENSE original.
- La configuración recomendada por el autor del modelo base es temperature 1.0, top_p 0.95 y top_k 20; el motor onw usa generación greedy por defecto, lo que puede cambiar el comportamiento respecto al original.
- Las cifras de velocidad proceden de un único equipo de prueba (NPU 3720) y variarán según el modelo de NPU y la memoria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/NeoHorse-1-4B-onw
- Modelo base (NeoHorse-1-4B): https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- README en inglés: README_en.md (enlazado desde la model card del repositorio)
