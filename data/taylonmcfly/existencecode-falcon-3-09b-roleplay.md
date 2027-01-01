# taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay

## Resumen

ExistenceCode Falcon 3.09B · Roleplay · English es un ajuste fino orientado a roleplay conversacional en inglés desarrollado por el usuario taylonmcfly. Parte del checkpoint taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU, a su vez derivado de Falcon H1 3B Instruct de TII, y continúa su entrenamiento con ejemplos en inglés del dataset taylonmcfly/ExistenceCode-Falcon-Dialogues-Roleplay. El objetivo declarado por el autor es mantener una identidad de hablante persistente entre turnos de diálogo previos.

El checkpoint completo contiene 3.090.939.287 parámetros e incluye componentes adicionales propios: proyecciones de memoria, un enrutador de diálogo y cabeceras de verificación y enrutamiento de evidencia. No es un transformer estándar cargable con AutoModel: requiere el cargador personalizado incluido en el repositorio (módulo `existence`). Además se publica una exportación GGUF Q5_K_M del decodificador de lenguaje de Falcon H1 con las actualizaciones LoRA fusionadas, destinada a llama.cpp.

Es relevante porque combina una base MoE híbrida de TII con una capa de memoria conversacional persistente, aunque con alcance muy limitado: el propio autor advierte que el wrapper mantiene como máximo tres intercambios previos dentro de un presupuesto de 1.024 tokens y que no hay métricas de calidad de respuesta ni de precisión factual en inglés. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Falcon H1 (falcon_h1), base derivada de Falcon H1 3B Instruct; factorización híbrida con cabeceras propias de memoria, enrutado de diálogo y verificación |
| Parametros totales | 3.090.939.287 (checkpoint completo, incluida la actualización LoRA de rango 12) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens de entrada en el wrapper GameChat (presupuesto del modelo base no indicado en la información disponible) |
| Tipos de cuantizacion | GGUF Q5_K_M (exportación standalone del decodificador con LoRA fusionada); el resto no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | falcon-llm-license (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (model.safetensors) y GGUF |

Otros datos del repositorio: tamaño del repositorio de 8,4 GB, pipeline text-generation, `inference: false` en los metadatos, etiqueta "custom-code".

## Arquitectura y entrenamiento

Sobre la base de Falcon H1 3B Instruct, el checkpoint incorpora actualizaciones de bajo rango (LoRA de rango 12) aplicadas a los últimos cuatro bloques del decodificador, junto con proyecciones de memoria, un enrutador de diálogo y cabeceras de verificación y enrutamiento de evidencia. Según la model card, el checkpoint contiene todos los componentes en un único fichero y "no requiere un segundo modelo de lenguaje", pero los cargadores genéricos de AutoModel omiten los componentes adicionales, por lo que hay que usar el código Python incluido.

El ajuste se realizó sobre 724.992 parámetros objetivo con 1.984 ejemplos filtrados en inglés que suman 33.508 tokens objetivo, y 96 ejemplos de validación distintos. Se seleccionó la época 2. La pérdida negativa de log-verosimilitud por token en validación pasó de 1,80254 a 1,64616, y la precisión de siguiente token con prefijo de referencia pasó de 54,17% a 57,98%. El autor advierte explícitamente que estas medidas no describen el porcentaje de respuestas con sentido.

La exportación GGUF Q5_K_M es un decodificador de lenguaje Falcon H1 independiente con las actualizaciones LoRA fusionadas. Se excluyen el almacén de memoria de nivel de aplicación, el enrutamiento de evidencia y las cabeceras de verificación; el contexto del personaje debe suministrarse manualmente en el prompt. El wrapper en Python usa solapamiento léxico con proyecciones de memoria compartidas para ordenar evidencia candidata; los componentes de recuperación y verificación heredados se desarrollaron para ruso, y para recall factual en inglés hay que pasar una clave de registro de confianza de forma explícita (las citas exactas se comprueban por igualdad de cadenas).

## Capacidades

- Generación de texto conversacional en inglés con identidad de hablante persistente entre turnos.
- Roleplay con hasta tres intercambios previos dentro de un presupuesto de 1.024 tokens de entrada.
- Persistencia opcional de registros de personaje en un fichero SQLite pasado como tercer argumento de GameChat.
- Inyección explícita de contexto de personaje mediante la clase Scope (ámbito, personaje, interlocutor).
- Verificación de citas exactas por igualdad de cadenas y enrutamiento de evidencia por solapamiento léxico.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio, matemáticas o razonamiento avanzado.
- Capacidad multilingüe: solo inglés declarado; el wrapper heredado de recuperación fue desarrollado para ruso.

## Casos de uso

- Prototipos de roleplay conversacional en inglés: el wrapper GameChat gestiona el historial acotado a tres intercambios y 1.024 tokens, suficiente para diálogos cortos de escena entre personajes.
- Personajes con memoria sensible en aplicaciones de juego o ficción interactiva: la opción de persistir registros en SQLite permite que un personaje recupere datos concretos entre sesiones, siempre que se inyecten como evidencia de confianza.
- Investigación sobre identidad de hablante en fine-tuning: el checkpoint permite estudiar la actualización de rango 12 sobre cuatro capas y su efecto en la pérdida de validación y la precisión de siguiente token.
- Evaluación de arquitecturas híbridas MoE con cabeceras propias: el repositorio incluye el cargador y la arquitectura de memoria y enrutado, útil para comparar rutas de inferencia frente a la exportación GGUF.
- Despliegue ligero en CPU con llama.cpp: el GGUF Q5_K_M permite generar texto en entornos sin GPU, con contexto de personaje escrito manualmente en el prompt.
- Generación de diálogo en inglés para prototipos de asistentes con guion: el modelo se ajustó específicamente sobre ejemplos de diálogo filtrados del dataset de roleplay, aunque sin métricas publicadas de calidad por respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos números aportados por el autor son de validación del propio ajuste:

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| NLL de token en validación (held-out) | 1,80254 | 1,64616 |
| Precisión de siguiente token con prefijo de referencia | 54,17% | 57,98% |
| Ejemplos de entrenamiento | — | 1.984 (33.508 tokens objetivo) |
| Ejemplos de validación | — | 96 |
| Parámetros actualizados | — | 724.992 (LoRA rango 12, últimas 4 capas) |

El autor indica que existe una comprobación descriptiva de 12 prompts cortos, tres de ellos con turnos previos, en `samples.json`, y que no se reclama ninguna puntuación de precisión factual en inglés.

## Requisitos de hardware

- El autor reporta la ejecución del checkpoint completo en Colab sobre una GPU Tesla T4 (16 GB de VRAM) con el wrapper GameChat; no se documenta consumo de memoria.
- El tamaño del repositorio es de 8,4 GB, lo que da una referencia del espacio en disco para el checkpoint en safetensors; el dato de VRAM exacto no está disponible.
- Cabe en GPU de consumo: la T4 (16 GB) está confirmada por el autor; el resto de modelos no está verificado en la información disponible.
- GGUF Q5_K_M: ejecutado en CPU con llama.cpp (revisión 6ea86e8) en Colab para una comprobación breve de generación de texto.
- Opciones de despliegue: cargador personalizado `load_model` del repositorio (device="cuda") y llama.cpp para el GGUF. No se documenta soporte con vLLM, TGI, Ollama ni transformers AutoModel.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExistenceCode Falcon 3.09B Roleplay | 3.090.939.287 | 1.024 tokens de entrada en el wrapper | NLL de validación 1,64616; sin benchmarks públicos | falcon-llm-license | safetensors + GGUF Q5_K_M en Hugging Face |
| Falcon H1 3B Instruct (TII) | 3B (modelo base citado) | no disponible en esta ficha | no disponible en esta ficha | falcon-llm-license | Hugging Face (tiiuae/Falcon-H1-3B-Instruct) |
| ExistenceCode Falcon 3.09B Standard RU | 3,09B (modelo base del ajuste) | no disponible | no disponible | falcon-llm-license | Hugging Face (taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU) |

No se han encontrado en la información proporcionada otras alternativas de roleplay de tamaño comparable con las que comparar cifras de benchmarks.

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte que las respuestas abiertas pueden confundir hablantes, inventar detalles o hacer preguntas innecesarias.
- No se reclama ninguna puntuación de precisión factual en inglés; los componentes heredados de recuperación y verificación se desarrollaron para ruso y requieren pasar una clave de registro explícita para recall factual.
- La verificación de citas se basa en igualdad de cadenas: una cita es tan fiable como la evidencia suministrada.
- Contexto muy acotado: máximo tres intercambios previos y un presupuesto de 1.024 tokens de entrada en el wrapper.
- La cuantización GGUF puede modificar las respuestas y omite el almacén de memoria, el enrutamiento de evidencia y las cabeceras de verificación.
- Los cargadores genéricos de AutoModel no cargan los componentes adicionales; es obligatorio revisar y ejecutar el código Python del repositorio y proceder de una copia completa sin el directorio GGUF opcional.
- Licencia falcon-llm-license (términos en falconllm.tii.ae): deben revisarse las condiciones de uso comercial y las obligaciones de atribución antes de producción.
- El modelo tiene 0 descargas y 0 likes y se publicó el 2026-12-31; no hay validación independiente ni soporte de inferencia gestionada (`inference: false`).
- Los resultados reportados se obtuvieron en Colab con una Tesla T4 y no miden rendimiento en juego ni calidad del GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay
- Colección ExistenceCode Falcon: https://huggingface.co/collections/taylonmcfly/existencecode-falcon-6b36b392e4e58d349414f1f4
- Dataset de entrenamiento: https://huggingface.co/datasets/taylonmcfly/ExistenceCode-Falcon-Dialogues-Roleplay
- Checkpoint base: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU
- Modelo base original: https://huggingface.co/tiiuae/Falcon-H1-3B-Instruct
- Licencia Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Pesos completos: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay/tree/main/model.safetensors
- GGUF Q5_K_M: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay/tree/main/GGUF/ExistenceCode-Falcon-3.09B-Roleplay-Q5_K_M.gguf
- Ejemplos de generación: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay/blob/main/samples.json
- Fichero de licencia: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay/blob/main/LICENSE
