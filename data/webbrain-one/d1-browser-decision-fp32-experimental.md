# webbrain-one/d1-browser-decision-fp32-experimental

## Resumen

d1 Browser Decision FP32 (identificador `webbrain-one/d1-browser-decision-fp32-experimental`) es un derivado experimental del modelo multimodal LiquidAI/d1-omni-600M, publicado por el proyecto WebBrain. No es un modelo generativo: se trata de un cabezal de decisión que puntúa directamente opciones con nombre para preguntas de tipo `choice`, `noul` y `score` ordinal, a partir de un estado de texto o JSON y, opcionalmente, capturas de pantalla. El modelo no genera texto ni tokens, por lo que no debe invocarse mediante `generate()` ni tratarse como un modelo conversacional causal.

El modelo conserva el codificador de texto, la torre de visión y el proyector del modelo base, pero elimina por completo la parte de audio y el cabezal de lenguaje (LM head). Sobre esa base se aplicó una adaptación LoRA de rango 4 y alpha 8 que actualizó 31 tensores del cabezal de decisión, cuatro del proyector y cuatro matrices Q/V del codificador; los 341 tensores restantes, incluidos los 197 de la torre de visión, permanecen idénticos a los valores originales. El checkpoint publicado corresponde a la época 06 del experimento balanced-V3, seleccionada únicamente con validación antes de evaluar el conjunto de test.

Su relevancia es acotada pero concreta: está empaquetado en FP32 sin cuantizar y exportado a ONNX para ejecutarse en WebGPU dentro del navegador (Chrome 154 en la medición del autor), lo que lo convierte en una pieza de infraestructura para agentes de navegador que necesitan decidir si una tarea está completada o seleccionar entre opciones sin depender de un LLM generativo. El repositorio ocupa 3,9 GB y el checkpoint declara 474.967.041 parámetros reales en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivado multimodal de d1-omni-600M: codificador de texto, torre de visión, proyector y cabezal de decisión; sin audio ni LM head |
| Parámetros totales | 474.967.041 (según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Solo FP32 sin cuantizar (los grafos ONNX son FP32 completos); el `config.json` heredado indica `float16` pero es incorrecto |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como `other` con `license_name: lfm1.0`) |
| Formato de pesos | safetensors (1.899.912.876 bytes) y tres grafos ONNX con datos externos (1.900.356.386 bytes en total) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-omni-600M (revisión `02b55d7076f15129e59ab3f94783f32c4b088674`) y elimina las componentes de audio y el cabezal de lenguaje, conservando 380 tensores limpios en FP32: codificador de texto, cabezal de decisión, torre de visión y proyector. La adaptación se realizó mediante una única fusión LoRA de rango 4 y alpha 8 que modificó 31 tensores del cabezal, cuatro del proyector y cuatro matrices Q/V del codificador. El resto de tensores, incluidos los 197 de la torre de visión, mantienen exactamente los valores originales. No se realizó ningún entrenamiento, selección nueva, transferencia de pesos, fusión, cuantización ni reexportación ONNX durante el empaquetado: los bytes publicados son los ya seleccionados en validación.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). El autor indica que los datos de calidad reportados proceden de páginas de navegador sintéticas escritas por IA, con etiquetas también generadas por IA y verificadas mediante revisión DOM/píxel automática, no por anotadores humanos expertos. La selección del checkpoint se fijó antes de la evaluación en held-out, lo que evita el reseleccionado sobre test pero no garantiza paridad con sitios web reales desarrollados de forma independiente.

## Capacidades

- Puntuación directa de opciones con nombre para preguntas de tipo `choice`, `noul` y `score` ordinal, a partir de estado de texto o JSON.
- Procesamiento opcional de capturas de pantalla mediante la torre de visión conservada.
- Detección de finalización de tareas (completion detection) en el contexto de automatización de navegador.
- No genera texto ni tokens; no soporta `generate()` ni decodificación autoregresiva.
- No dispone de tool calling ni function calling en el sentido habitual de un LLM.
- No se documentan capacidades multilingües ni modos de razonamiento extendido (thinking).
- No soporta audio (componente eliminada explícitamente).

## Casos de uso

- Detección de finalización en agentes de navegador: el modelo puntúa si una tarea web (rellenar un formulario, completar una compra) ha terminado, comparando el estado textual o la captura con las opciones candidatas. Es adecuado porque su salida es una puntuación calibrada por opción, no texto libre.
- Selección de siguiente acción en automatización: dado un estado JSON de la página y un conjunto de acciones posibles, el cabezal asigna probabilidades a cada opción para que el orquestador elija la más probable sin invocar un LLM generativo.
- Clasificación ordinal de progreso: para preguntas de tipo `score`, el modelo devuelve una puntuación ordinal (por ejemplo, grado de avance de un flujo), útil en pipelines de verificación por etapas.
- Ejecución local en el navegador vía WebGPU: al estar exportado a ONNX FP32, puede desplegarse en Chrome con WebGPU sin servidor, lo que encaja en extensiones o agentes que deben funcionar sin backend.
- Verificación post-acción en pruebas E2E: integrado en suites de test de interfaz, permite comprobar automáticamente si una secuencia de interacciones alcanzó el estado esperado a partir de capturas.
- Enrutamiento de decisiones en asistentes de escritorio: como clasificador ligero que decide entre rutas predefinidas (continuar, preguntar, abortar) a partir de estado estructurado, reduciendo la dependencia de modelos grandes.
- Filtrado de candidatos en pipelines de scraping guiado: puntuar opciones extraídas del DOM para priorizar elementos interactivos antes de un paso costoso.

## Benchmarks y rendimiento

Resultados sintéticos en held-out publicados por el autor. Test nuevo: 72 pantallas, 144 preguntas (126 categóricas choice/noul, 18 score ordinal). Test antiguo: 60 pantallas, 120 preguntas (90 categóricas, 30 score).

| Etapa histórica | Categórico nuevo | Precisión completion | Recall completion | Unknown correcto | MAE score nuevo | Categórico antiguo | MAE score antiguo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original A | 48/126 | 21/59 | 21/24 | 6/28 | 0,736238 | 43/90 | 0,973761 |
| Solo cabezal | 51/126 | 11/27 | 11/24 | 9/28 | 0,723945 | 42/90 | 0,913887 |
| Proyector + cabezal | 93/126 | 22/23 | 22/24 | 23/28 | 0,574737 | 52/90 | 0,605605 |
| Publicado (proyector + cabezal + LoRA texto) | 92/126 | 22/23 | 22/24 | 23/28 | 0,574219 | 52/90 | 0,570224 |

La etapa publicada comete un falso positivo de finalización entre 48 casos nuevos no completos o inciertos (0/24 negativos conocidos y 1/24 inciertos) y pierde dos positivos nuevos. Las cuatro etapas fallan los siete ejemplos positivos de finalización del test antiguo, por lo que la precisión de completion en ese conjunto es indefinida. La etapa LoRA no mejora la exactitud categórica del test nuevo respecto a proyector + cabezal; se mantiene como candidata porque la selección fue solo en validación.

En cuanto a paridad de ejecución, el autor midió el checkpoint FP32 original frente a ONNX de escritorio y Chrome 154 WebGPU real sobre una NVIDIA RTX 5090 (adaptador no software), con 72 capturas de validación y 20 peticiones de texto neutras: 92 peticiones y 169 preguntas, no ejemplos de calidad held-out. Cada ruta de navegador tuvo dos calentamientos y diez repeticiones en caliente; las 145 preguntas categóricas coincidieron en todas las repeticiones en caliente.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser FP32 sin cuantizar y con 474,9 M de parámetros, el peso ronda 1,9 GB; con activaciones y buffers ONNX conviene reservar al menos 3-4 GB.
- GPU recomendadas: el autor validó en NVIDIA RTX 5090; cualquier GPU de escritorio con suficiente VRAM para FP32 debería poder ejecutarlo. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante y RTX 4090, aunque no hay mediciones publicadas para esas tarjetas.
- Opciones de despliegue: ONNX Runtime con WebGPU en Chrome 154 (ruta medida por el autor); ONNX Runtime de escritorio; no se anuncia cargador `AutoModel.from_pretrained()` ni código Python remoto ejecutable.
- Latencia y throughput: no se publican cifras concretas de latencia ni tokens por segundo; solo se confirma la coincidencia de decisiones en repeticiones en caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1 Browser Decision FP32 | 474,9 M | No disponible | Puntuación de opciones, sin generación | lfm1.0 | Hugging Face, ONNX + safetensors |
| LiquidAI/d1-omni-600M (base) | ~600 M | No disponible | Multimodal ómnibus con audio y LM | No disponible en la información | Hugging Face |
| LLM generativo pequeño (p. ej. 0,5-1 B) | 0,5-1 B | Variable | Generación de texto y decisiones vía prompting | Variable | Amplia |

La comparación directa con alternativas de la misma categoría (clasificadores de decisión para agentes de navegador) no está disponible en la información proporcionada. El modelo base d1-omni-600M es el referente inmediato, pero sus especificaciones completas no se detallan aquí.

## Limitaciones y advertencias

- Los datos de calidad proceden de páginas sintéticas con regularidades de maquetación, texto y color, y con etiquetas generadas por IA; no hay conjunto de sitios reales desarrollados de forma independiente.
- El modelo falla los siete positivos de finalización del test antiguo y pierde dos positivos en el nuevo; el cero de falsos positivos en negativos conocidos no demuestra reconocimiento fiable de finalización.
- Presencia de asociación residual entre el identificador Ready y la finalización (0,622556 bits en grupos objetivo dispersos) y asociación conjunta familia/posición de opción (0,584963 bits).
- La independencia condicional de viewport medida en los grupos de QC no prueba independencia universal frente a nuisance.
- El `config.json` heredado declara `float16` y `architectures: [NoAudioModel]`, lo que contradice la precisión real FP32; no debe deducirse la precisión de esa etiqueta.
- No genera texto: usarlo como modelo causal o llamar a `generate()` produce resultados incorrectos.
- Licencia lfm1.0: es necesario revisar el archivo LICENSE para confirmar condiciones de uso comercial, que no se detallan en la información disponible.
- No se documentan idiomas soportados ni sesgos conocidos; el riesgo de alucinación se sustituye por riesgo de sobreconfianza y separación entre pérdida de entrenamiento y validación.
- La suite de regresión original de 58 peticiones y 70 preguntas no es un benchmark de exactitud: la etapa publicada cambia 9/46 decisiones choice/noul frente al original A (deriva máxima de probabilidad 0,734239; deriva máxima de score esperado 1,496044).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/d1-browser-decision-fp32-experimental
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M/tree/02b55d7076f15129e59ab3f94783f32c4b088674
- WebBrain: https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
- Licencia (archivo LICENSE del repositorio del modelo): https://huggingface.co/webbrain-one/d1-browser-decision-fp32-experimental/blob/main/LICENSE
