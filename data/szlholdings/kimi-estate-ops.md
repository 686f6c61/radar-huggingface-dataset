# SZLHOLDINGS/kimi-estate-ops

## Resumen

kimi-estate-ops es un modelo de lenguaje de 16.000 millones de parámetros (arquitectura DeepSeek-V2, según la model card) distribuido en formato GGUF con cuantización Q4_K_M y una ventana de contexto declarada de 131.000 tokens. Lo publica la cuenta SZLHOLDINGS como activo de su "estate" de IA gobernada, orientado a operaciones inmobiliarias ("estate operations") y ejecutado en producción sobre una máquina local con GPU Blackwell mediante un contenedor Ollama accesible solo por red tailnet.

El repositorio se presenta como una restauración de una copia remota anterior que dejó de estar disponible (404), reconstruida a partir del almacén local de Ollama. Incluye el GGUF de texto, un `Modelfile` para reproducir el modelo con `ollama create` y una capa proyectora de visión (CLIP, 447,55 millones de parámetros) que, ensamblada mediante un `Modelfile` con doble `FROM`, habilita capacidades de visión.

Su relevancia es limitada fuera del ecosistema del autor: no hay model card técnica convencional, no se publican datos de entrenamiento ni benchmarks, y la información disponible se centra en procedencia y verificación de integridad (hashes SHA-256) más que en capacidades medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V2 (transformer, según la model card) |
| Parametros totales | 15.960.110.208 (aproximadamente 16B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.000 tokens (131k, según la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + capa proyectora GGUF separada (618.098.624 bytes) |
| Proyector de vision | CLIP, 447,55M parámetros, embedding 1152, dimensiones 2048 |
| Tamano del repositorio | 11,2 GB |
| Libreria | gguf (compatible con Ollama) |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en la arquitectura DeepSeek-V2, un transformer con atención multi-cabeza latente (MLA) y mezcla de expertos en las variantes originales de DeepSeek. No obstante, no se especifica si esta instancia conserva el mecanismo MoE ni cuántos parámetros activos tiene por token, por lo que el dato queda como no disponible. El ensamblaje multimodal añade un proyector CLIP de 447,55 millones de parámetros con dimensión de embedding 1152 y proyección a 2048, que conecta representaciones visuales con el espacio del modelo de texto.

No se proporciona información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o ajuste por instrucciones. La model card se limita a describir la procedencia del artefacto: restauración desde el almacén de Ollama de un dispositivo y de una máquina Blackwell, con verificación por SHA-256 del GGUF de texto (`72253d82d21c546587139dfd12597d491c25a13c6540d2ce18ca1581967338c5`) y de la capa proyectora. Tampoco se documentan innovaciones técnicas propias más allá del ensamblaje dual-`FROM` para habilitar visión en Ollama.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad de visión cuando se ensambla con la capa proyectora CLIP incluida en el repositorio; la model card afirma verificación end-to-end con una pregunta sobre una imagen respondida correctamente a través de la API de Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución mediante Ollama con `ollama pull hf.co/SZLHOLDINGS/kimi-estate-ops`.
- Contexto largo declarado de 131.000 tokens, adecuado para documentos extensos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Gestión documental inmobiliaria: con 131.000 tokens de contexto, el modelo puede ingerir contratos de arrendamiento, escrituras o informes de tasación completos y responder preguntas sobre cláusulas concretas sin fragmentar el documento.
- Análisis de imágenes de propiedades: al ensamblar el proyector CLIP, el modelo puede recibir fotografías de inmuebles y generar descripciones, detectar estado de conservación o extraer características visibles para fichas de catálogo.
- Atención al cliente en portal inmobiliario: conversaciones multi-turno sobre disponibilidad, condiciones y procesos de alquiler, aprovechando el formato conversacional y la compatibilidad con Ollama para despliegue local.
- Asistente interno de operaciones: integrado en el rail tailnet-only del autor, el modelo sirve consultas de personal sobre procedimientos del estate sin exponer datos a servicios en la nube.
- Clasificación y resumen de correspondencia: procesamiento de correos y solicitudes de inquilinos para extraer incidencias, prioridades y datos de contacto en un flujo por lotes.
- Despliegue en hardware propio con requisitos de privacidad: al ser un GGUF Q4_K_M de aproximadamente 11 GB, cabe en una GPU de consumo y permite inferencia completamente local, adecuado para entornos donde los datos no pueden salir de la infraestructura.
- Prototipado de asistentes multimodales en Ollama: el patrón de doble `FROM` documentado sirve como referencia reproducible para combinar un modelo de texto GGUF con un proyector de visión en el mismo contenedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto estándar, y la única verificación reportada es cualitativa (una respuesta correcta a una pregunta sobre una imagen en el entorno del autor).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 10-12 GB con la cuantización Q4_K_M de 11,2 GB de pesos; el ensamblaje con visión añade aproximadamente 0,6 GB de proyector.
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM para el modelo de texto; la model card menciona ejecución en producción sobre una GPU Blackwell del autor.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090; en 8 GB requeriría cuantizaciones más agresivas no publicadas en el repositorio.
- Opciones de despliegue: Ollama (soporte principal documentado, con `Modelfile` incluido); llama.cpp y otros runners compatibles con GGUF son compatibles por formato, aunque no están verificados en la model card. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kimi-estate-ops | ~16B | 131k | Apache 2.0 | GGUF Q4_K_M | Model card mínima, sin benchmarks |
| DeepSeek-V2-Lite | 16B (2,4B activos) | 32k-128k según variante | MIT / DeepSeek License | safetensors, GGUF | Arquitectura base declarada; benchmarks publicados |
| Qwen2.5-14B-Instruct | 14B | 128k | Apache 2.0 | safetensors, GGUF | Benchmarks públicos, amplio soporte de herramientas |
| Gemma 2 9B | 9B | 8k | Gemma Terms | safetensors, GGUF | Menor tamaño y contexto, licencia con restricciones |

La comparación con DeepSeek-V2-Lite es la más directa por arquitectura declarada y tamaño, pero kimi-estate-ops no publica parámetros activos ni evaluaciones que permitan contrastar rendimiento. Frente a Qwen2.5-14B-Instruct, este modelo ofrece contexto similar y licencia permisiva, pero carece de documentación de entrenamiento, benchmarks y soporte verificado de tool calling.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre composición del dataset ni evaluaciones de sesgo.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluación de alineación, no puede estimarse su fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: el contexto se declara en 131k tokens, pero no hay verificación publicada de que el modelo aproveche eficazmente ventanas tan largas; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card añade marcas de gobernanza del "estate" del autor cuya aplicabilidad legal no está definida.
- Procedencia atípica: el repositorio es una restauración de una copia previa desaparecida, reconstruida desde almacenes locales; no hay trazabilidad del entrenamiento original ni del linaje respecto a DeepSeek.
- Ausencia de benchmarks y de documentación de entrenamiento: impide evaluar el modelo frente a alternativas antes de adoptarlo en producción.
- Soporte de visión condicionado: requiere ensamblar manualmente el proyector CLIP con un `Modelfile` de doble `FROM`; el repositorio no ofrece un GGUF multimodal único listo para usar.
- Tool calling y uso agéntico no documentados: no debe asumirse su funcionamiento sin pruebas propias.
- Mantenimiento incierto: la cuenta publicadora no presenta historial verificable de soporte y el repositorio tiene 0 likes y 766 descargas en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/kimi-estate-ops
- Índice de gobernanza (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings
- Documentación de Ollama para importar GGUF: https://github.com/ollama/ollama/blob/main/docs/import.md
