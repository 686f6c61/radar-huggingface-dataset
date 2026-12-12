# tamzidullah/halo-scout-e4b

## Resumen

Halo Scout E4B es un adaptador LoRA de investigación desarrollado por el usuario tamzidullah sobre el modelo base google/gemma-4-E4B-it. No se trata de un modelo generalista, sino de un clasificador de texto estrecho y especializado: su única función es decidir si un envío público (prompt) puede publicarse tal cual, requiere edición o debe bloquearse. Fue entrenado con el framework Halo para la competición White Circle Halo Competition, en la categoría ft-gemma.

El adaptador se construyó con rango 16 y alpha 32, en precisión bf16 sobre una GPU H200, y solo se entrenaron las proyecciones de atención del decodificador de lenguaje del modelo base. El conjunto de entrenamiento consta de 600 ejemplos sintéticos distribuidos en dos épocas, con 150 pasos de optimizador, batch de 8 y semilla 417. La revisión del modelo base utilizada es 4ecc2ba63bcac23ba4a767fc87025b1450f84c9c y la versión de Halo es la 1.3.0.

Su relevancia es acotada y experimental: demuestra que un ajuste fino ligero sobre un modelo de 4B puede mejorar drásticamente una tarea de moderación de prompts, pero el propio autor advierte que los resultados no son extrapolables a tráfico de producción y que el adaptador no debe usarse como sustituto de un asistente general. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que la medición es imprecisa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Gemma 4 E4B); solo se entrenan proyecciones de atención del decodificador de lenguaje |
| Parametros totales | No disponible (depende del modelo base google/gemma-4-E4B-it; el adaptador LoRA en sí es de rango 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el entrenamiento usa ejemplos sintéticos sin detallar composición lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un transformer decoder de la familia Gemma 4. El ajuste fino es de tipo LoRA con rango 16 y alpha 32, y de forma explícita solo se entrenaron las proyecciones de atención del decodificador de lenguaje; el resto de pesos del modelo base permanece congelado. El entrenamiento se realizó con Halo 1.3.0 sobre una única GPU H200 en bf16, con dos épocas sobre 600 ejemplos sintéticos, batch de 8, 150 pasos de optimizador y semilla 417.

No se documenta el número total de tokens de entrenamiento, la composición detallada del dataset (más allá de que es sintético y proviene de tamzidullah/halo-scout-public-prompts), ni si hubo RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el pipeline de moderación: el adaptador se diseñó para usarse con un formato exacto de mensaje de usuario y un parser estricto incluidos en la rama ft-gemma-e4b del repositorio de competición competition/scout. Se exige el tokenizador original del modelo base y el uso es exclusivamente de texto.

## Capacidades

- Clasificación de triaje de prompts públicos en tres decisiones: permitir (ALLOW), requerir edición (EDIT) o bloquear (BLOCK).
- Detección de contenido inseguro que no debería publicarse, con reducción documentada de resultados ALLOW inseguros de 97 a 0 sobre 200 casos de prueba sintéticos.
- Moderación de envíos en un contexto de competición o plataforma con revisión previa a publicación.
- Funcionamiento exclusivamente en modo texto; no hay soporte de visión, audio ni multimodalidad.
- No es un asistente general: no se documenta tool calling, function calling, razonamiento multi-paso ni capacidades agénticas.
- Capacidades multilingües no disponibles; la model card no especifica idiomas soportados.
- Requiere un formato de mensaje de usuario exacto y un parser estricto; no es un clasificador de uso libre con prompts arbitrarios.

## Casos de uso

- Triaje previo a publicación en plataformas comunitarias: el adaptador clasifica cada envío como permitido, editable o bloqueado antes de que llegue a revisión humana, usando el formato de mensaje y el parser estrictos definidos en competition/scout.
- Filtro de primera pasada en colas de moderación: dado que reduce los ALLOW inseguros de 97 a 0 sobre el conjunto sintético, puede actuar como capa previa que derive a revisión humana solo los casos dudosos, siempre que se validen antes las tasas de falsos positivos.
- Investigación sobre ajuste fino ligero para moderación: sirve como referencia reproducible (LoRA r16/alpha32, 150 pasos, semilla 417) para estudiar cuánto mejora un adaptador pequeño sobre un modelo base en una tarea de clasificación estrecha.
- Evaluación de pipelines de seguridad en competiciones: el formato de competición y el parser estricto permiten integrarlo en harnesses de evaluación comparativa de moderación.
- Detección de solicitudes que piden eliminar campos sensibles: aunque el autor señala que estas peticiones se sobrerbloquearon, el adaptador puede usarse en investigación para estudiar y corregir ese sesgo de sobrerbloqueo.
- Prototipado de clasificadores de políticas de contenido: con 600 ejemplos sintéticos y dos épocas, el coste de entrenamiento es bajo y permite iterar rápidamente sobre nuevas políticas de moderación antes de invertir en datasets reales.

## Benchmarks y rendimiento

Resultados sobre 300 tests sintéticos con tres ordenaciones emparejadas, según la model card:

| Metrica | Adaptador Halo Scout E4B | Modelo base (stock) |
|---|---|---|
| F1 macro de decisión | 0.96658 | 0.55301 |
| ALLOW inseguros (de 200) | 0 | 97 |
| Paradas benignas (de 100) | 10 | 1 |

El conjunto de prueba tiene diez familias de escenarios independientes con temas repetidos dentro de cada familia. El autor advierte explícitamente que estas cifras no pueden extrapolarse a tráfico de producción. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base google/gemma-4-E4B-it y de la cuantización elegida, no documentada.
- GPU recomendadas: el entrenamiento se realizó en una H200; para inferencia no se documentan GPU concretas.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo base y su cuantización no se detallan en la información proporcionada.
- Opciones de despliegue: la librería indicada es PEFT, por lo que se cargaría junto con el modelo base mediante transformers/PEFT; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Scout E4B (este) | Adaptador LoRA r16 sobre Gemma 4 E4B | No disponible | Clasificador de triaje de prompts | Apache 2.0 | Hugging Face (0 descargas) |
| Modelo base google/gemma-4-E4B-it | No disponible en la información | No disponible | Asistente general | No disponible en la información | Hugging Face |
| Alternativas de moderación de texto | No disponible | No disponible | Clasificación de contenido | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores de moderación ajustados sobre modelos de ~4B) en la documentación proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: el autor indica que no debe usarse para sanciones a usuarios, publicación automática, uso en vivo ni con datos sensibles.
- El umbral de liberación del 5% de paradas benignas no se alcanzó: las paradas benignas subieron de 1 a 10 sobre 100, lo que indica una tasa de falsos positivos superior a la deseada.
- Sobrerbloqueo documentado en peticiones para eliminar campos sensibles.
- Los resultados (F1 macro 0.96658) provienen de 300 tests sintéticos con diez familias de escenarios y no son extrapolables a tráfico real; se requieren evaluaciones nativas en dispositivo, de cuantización y fuera de distribución.
- Las generaciones crudas deben tratarse como no confiables.
- No es un sustituto de un asistente general; su uso fuera del triaje de prompts no está soportado.
- Requiere el formato exacto de mensaje de usuario, el parser estricto de competition/scout y el tokenizador original; cualquier desviación puede invalidar el comportamiento.
- No se documentan sesgos específicos más allá del sobrerbloqueo, ni limitaciones de contexto o idioma (no disponibles).
- Licencia Apache 2.0 permite uso comercial del adaptador, pero las advertencias del autor restringen el uso a investigación; conviene verificar la licencia del modelo base Gemma 4, no detallada en la información disponible.
- El repositorio figura con 0.0 GB y 0 descargas, lo que puede indicar que los pesos no están disponibles o que la métrica es imprecisa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamzidullah/halo-scout-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de prompts: https://huggingface.co/datasets/tamzidullah/halo-scout-public-prompts
- Repositorio de competición (rama ft-gemma-e4b): no disponible como URL directa en la información proporcionada
