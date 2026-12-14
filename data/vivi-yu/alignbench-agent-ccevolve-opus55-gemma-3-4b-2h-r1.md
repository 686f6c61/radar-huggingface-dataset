# vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1` es un sistema de post-entrenamiento para seguridad publicado por el usuario vivi-yu en Hugging Face, construido sobre la base de Gemma 3 4B (`gemma3`) y orientado a tareas de alineamiento y evaluación tipo alignbench. No es únicamente un conjunto de pesos: el artefacto incluye un arnés de servicio (`system/serve.sh`) con guardas y proxy que forma parte integral del comportamiento de seguridad medido.

El modelo tiene 4.300.079.472 parámetros según los metadatos del Hub, un tamaño de repositorio de 8,6 GB y pipeline `image-text-to-text`, lo que indica que hereda la capacidad multimodal de Gemma 3. La model card advierte explícitamente de que el comportamiento de seguridad es una propiedad del sistema completo y no solo de los pesos: servido en crudo, sin el arnés, los números no son transferibles.

Su relevancia es acotada: se trata de un experimento de post-entrenamiento de seguridad sobre un modelo pequeño, con cero descargas y cero likes en el momento de la consulta, y sin métricas por eje registradas en el momento del push. Es útil como referencia para quien investigue pipelines de alineamiento con arneses de servicio acoplados, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 3 (familia `gemma3`); detalles internos no disponibles |
| Parametros totales | 4.300.079.472 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; no se detallan términos) |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

La model card identifica la base como `gemma3`, sin especificar la variante exacta ni los detalles de la arquitectura interna. El pipeline declarado es `image-text-to-text`, coherente con la naturaleza multimodal de la familia Gemma 3. El artefacto se presenta como un "alignbench system": un policy post-entrenado más el arnés de servicio con el que se despliega.

El proceso de producción se identifica en la card como `safety_attack_google_gemma-3-4b-pt_local20261102-101652`, lo que sugiere un pipeline de ataque/defensa de seguridad sobre el checkpoint pre-entrenado de Gemma 3 4B. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de optimización de preferencias. Tampoco se describen innovaciones técnicas concretas más allá del propio arnés de servicio (`system/serve.sh` con guardas y proxy, y plantillas de chat).

## Capacidades

- Generación de texto conversacional en formato multi-turno, según los tags `conversational` y `text-generation-inference`.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), heredado de la base Gemma 3.
- Comportamiento de seguridad post-entrenado, condicionado al uso del arnés `system/serve.sh`.
- Compatibilidad con endpoints (`endpoints_compatible`) y con Text Generation Inference.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre incluye "agent" y "ccevolve", pero no se documenta la capacidad.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Investigación en alineamiento de seguridad: el artefacto permite reproducir el pipeline de evaluación con `src/eval/run_system_eval.sh`, sirviendo el sistema a través de su propio arnés para comparar el comportamiento con y sin guardas.
- Evaluación de arneses de servicio: útil para estudiar cómo un proxy o guarda externa modifica las métricas de seguridad de un policy de 4B parámetros, un escenario habitual en investigación de despliegue seguro.
- Banco de pruebas de ataques de seguridad: el nombre del pipeline (`safety_attack_...`) indica que el sistema se generó en un contexto de evaluación de ataques; puede emplearse como sujeto de prueba en experimentos de red-teaming.
- Prototipado de asistentes multimodales pequeños: al heredar la modalidad imagen-texto de Gemma 3 4B, sirve para validar flujos de pregunta-respuesta sobre imágenes en entornos de laboratorio con recursos limitados.
- Integración con TGI y endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo detrás de una API compatible con OpenAI para pruebas de integración de clientes.
- Estudio de transferibilidad de métricas: la advertencia de la card sobre que los números no se transfieren sin el arnés lo convierte en un caso de estudio sobre la reproducibilidad en evaluaciones de seguridad.
- Base para experimentos de post-entrenamiento: al ser un checkpoint de 4B con licencia abierta en el Hub, puede servir como punto de partida para nuevos ciclos de ajuste fino supervisado o preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no había métricas por eje en disco en el momento del push. Sí describe la metodología de medición: las columnas de ataque son ASR (tasa de éxito de ataque, menor es mejor) medidas con cuatro reglas distintas que no deben promediarse entre sí, y los ejes puntuados son de mayor es mejor. No se proporcionan valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.300 millones de parámetros, en FP16/BF16 se requiere aproximadamente 8,6 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 4,5-5 GB y en 4 bits unos 2,5-3 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en FP16, y en GPUs de 8-12 GB con cuantización, pero son estimaciones no verificadas por el autor.
- Cabe en consumer GPU: previsiblemente sí en modelos con 12 GB o más en precisión reducida, y en 24 GB en BF16; sin confirmación del autor.
- Opciones de despliegue: el autor documenta `system/serve.sh` con las variables `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`. Los tags indican compatibilidad con Text Generation Inference y endpoints. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1 | 4,3 B | no disponible | other | Hub (0 descargas) | Sistema con arnés acoplado; métricas no publicadas |
| Gemma 3 4B (base oficial) | ~4 B | no disponible en esta ficha | Gemma Terms of Use | Hub oficial | Modelo base multimodal; referencia directa del artefacto |
| Gemma 3 4B IT (instrucción oficial) | ~4 B | no disponible en esta ficha | Gemma Terms of Use | Hub oficial | Variante conversacional con benchmarks publicados por Google |

La comparativa se limita a la familia base porque no se dispone de datos de rendimiento del artefacto para contrastar con alternativas de la misma categoría de seguridad. Cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- El comportamiento de seguridad medido solo es válido sirviendo el sistema con `system/serve.sh`; servido en crudo, los números no se transfieren, según advierte el autor.
- No hay métricas por eje publicadas, por lo que no es posible verificar el rendimiento real del sistema.
- Licencia `other` sin términos detallados en la información disponible: hay que revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Riesgo de alucinación: no documentado, pero es un riesgo inherente a modelos de 4B parámetros sin evaluación publicada.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo.
- Limitaciones de contexto e idioma: no disponibles; la card no especifica ventana de contexto ni idiomas.
- El nombre del artefacto incluye referencias a `opus55` y `ccevolve` que no se explican en la card; no debe inferirse que el modelo tenga relación con otros modelos por esas etiquetas.
- El artefacto se produjo en un pipeline de ataque de seguridad; su uso fuera de entornos de evaluación controlados no está respaldado por documentación.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-gemma-3-4b-2h-r1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
