# soyelshyngys7/solemate-intake-lora

## Resumen

SoleMate intake LoRA es un adaptador de bajo rango (LoRA) de rango 8 publicado por el usuario soyelshyngys7, diseñado para extraer intenciones estructuradas de corredores a partir de conversaciones y actualizar un perfil de diálogo. Se construye sobre el checkpoint cuantizado a 4 bits `mlx-community/Qwen3.5-9B-4bit` y está pensado para ejecutarse en Apple Silicon mediante la librería MLX. El adaptador se entrenó con 88 ejemplos sintéticos verificados y 27 de validación, actualizando únicamente las ocho capas de lenguaje finales mientras el modelo base permanecía congelado.

El modelo es experimental y de alcance estrecho: no es un recomendador de zapatillas ni un sistema de conversación general, sino un componente de extracción de intenciones que alimenta un pipeline posterior de recomendación. La model card es explícita al señalar que las recomendaciones de idoneidad requieren evidencia de catálogo, comprobaciones de elegibilidad y un sistema de ranking separados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar materializados o que la métrica no se ha actualizado.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de adaptación LoRA sobre un modelo Qwen3.5 de 9B en formato MLX para una tarea de salida estructurada; por otro, sirve como ejemplo de buenas prácticas de reproducibilidad (digests SHA-256, revisión fijada del upstream, scripts de humo) en un artefacto de investigación de autor individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-9B; interfaz MLX-VLM |
| Parametros totales | no disponible (adaptador de rango 8; el base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base en 4 bits; adaptador en safetensors sin cuantizar |
| Idiomas soportados | en, ru (incluye casos mixtos en la evaluacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapters.safetensors`, `adapter_config.json`) |
| Libreria | mlx (mlx-vlm 0.7.12) |
| Rango del adaptador | 8 |
| Capas actualizadas | ultimas 8 capas de lenguaje |
| Modelo base | mlx-community/Qwen3.5-9B-4bit |
| Relacion con el base | adapter |
| Pico de memoria en entrenamiento | 12.85 GB (MLX, Mac de prueba) |
| Actualizaciones del optimizador | 44 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 que se aplica sobre el modelo base Qwen3.5-9B cuantizado a 4 bits y ejecutado mediante MLX-VLM en Apple Silicon. Durante el entrenamiento, el base permaneció congelado y solo se actualizaron las ocho capas de lenguaje finales, con 44 actualizaciones del optimizador y un pico de 12.85 GB de memoria MLX en el Mac de prueba. El adaptador se entrenó con 88 ejemplos sintéticos verificados y 27 ejemplos de validación procedentes de familias de escenarios separadas. Los datos consistieron en ejercicios sintéticos, sin diarios de corredores ni reseñas de zapatillas, lo que reduce el riesgo de fuga de datos privados pero también limita la diversidad lingüística real del entrenamiento.

La tarea objetivo es la extracción de intenciones estructuradas y la actualización de un perfil de diálogo. La model card menciona que el esquema de intención histórico incluye campos usados en experimentos de compra anteriores y que el servicio actual de SoleMate gestiona el alcance de recomendación antes de la interpretación. El adaptador se distribuye junto con `PROVENANCE.json` (digests SHA-256 y revisión fijada del upstream), `TRAINING.json` (parámetros de entrenamiento) y `smoke.py` (ejemplo de inferencia local que verifica cinco campos contra un ejemplo escrito). También se incluye un LoRA conversacional anterior en `experiments/conversational-v1/`, entrenado con 65 conversaciones sintéticas y 163 turnos, cuyos pesos seleccionados no se usaron como checkpoint de servicio.

## Capacidades

- Extracción de intención estructurada de corredores a partir de turnos de conversación, con salida en campos definidos por el esquema de la aplicación.
- Actualización de un perfil de diálogo multi-turno, manteniendo estado entre el primer y el segundo turno.
- Soporte de conversaciones en inglés, ruso y casos mixtos, según el conjunto de evaluación.
- Salida estructurada validada a nivel de aplicación mediante `llguidance` en el ejemplo de humo.
- Ejecución local en Apple Silicon mediante MLX-VLM, sin dependencia de GPU dedicada.
- No cubre recomendación de producto por sí mismo: la propia model card indica que la selección final requiere catálogo, elegibilidad y ranking.

## Casos de uso

- Extracción de intención en asistentes de running: el adaptador convierte frases libres del corredor en campos estructurados (tipo de entrenamiento, superficie, distancia, objetivo) que el backend puede consumir directamente.
- Actualización incremental de perfil de usuario: en una conversación multi-turno, el adaptador mantiene el estado del perfil y lo actualiza con cada nueva intervención, lo que encaja con formularios conversacionales de onboarding.
- Preprocesado para motores de recomendación: la salida estructurada alimenta un sistema de ranking separado que aplica reglas de elegibilidad y evidencia de catálogo, tal como describe la model card.
- Prototipado rápido en Mac: al ejecutarse sobre MLX con un base de 4 bits, permite iterar en local sin infraestructura GPU, útil para equipos pequeños o investigación individual.
- Evaluación de pipelines de salida estructurada: sirve como banco de pruebas para comparar decodificación restringida (`llguidance`) frente a generación libre en tareas de extracción.
- Filtrado y normalización de consultas entrantes: en un servicio de atención al usuario, el adaptador puede clasificar y estructurar la petición antes de enrutarla al módulo correspondiente.
- Investigación sobre LoRA de rango bajo: el repositorio documenta digests, revisión fijada y script de humo, lo que lo hace útil como referencia reproducible de un adaptador pequeño sobre un base cuantizado.

## Benchmarks y rendimiento

Los datos de evaluación provienen de 16 conversaciones sintéticas escritas de forma independiente, con casos en inglés, ruso y mixtos. Cada brazo arrastraba su propio estado al segundo turno.

| Checkpoint | Turnos exactos | Conversaciones completas de dos turnos | Turnos aceptados con error en campo duro |
|---|---:|---:|---:|
| Qwen3.5-9B original | 20/32 | 9/16 | 5 |
| SoleMate 9B destilado de profesor | 27/32 | 13/16 | 2 |
| Profesor original de 27B | 29/32 | 14/16 | 0 |

El adaptador corrigió ocho turnos que antes eran incorrectos y empeoró uno que antes era correcto. La model card subraya que estas son puntuaciones de perfil estructurado y que la satisfacción del corredor y la selección final de zapatilla son resultados separados que no se miden aquí.

Para el LoRA conversacional anterior, el test reservado dio 33/45 turnos exactos y 13/20 conversaciones completas, frente a 35/45 y 15/20 del base; por eso el base se mantuvo como checkpoint de servicio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el entrenamiento alcanzó 12.85 GB de pico en MLX sobre un Mac de prueba, por lo que la inferencia con el base de 4 bits debería quedar por debajo de esa cifra en memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para el base de 9B en 4 bits; no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no hay datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: MLX-VLM 0.7.12 con `llguidance` 1.9.1 y `huggingface-hub`, según el ejemplo `smoke.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoleMate intake LoRA | Adaptador rango 8 sobre base de 9B | no disponible | Extraccion de intencion estructurada | no disponible | Hugging Face (0 descargas) |
| Qwen3.5-9B base (4 bits) | 9B | no disponible | Modelo generalista | no disponible | mlx-community |
| Profesor de 27B citado en la model card | 27B | no disponible | Modelo generalista de mayor tamano | no disponible | no disponible |

La comparativa se limita a los artefactos mencionados en la propia documentación. No se dispone de datos sobre otros adaptadores LoRA comparables para extracción de intención en el dominio del running.

## Limitaciones y advertencias

- El adaptador es experimental y de alcance estrecho; no es un recomendador de producto ni un asistente conversacional general.
- El entrenamiento usó solo 88 ejemplos sintéticos y 27 de validación, lo que limita la generalización a dominios y estilos reales.
- Los datos de entrenamiento son sintéticos y no incluyen diarios de corredores ni reseñas reales; el rendimiento en lenguaje natural espontáneo puede degradarse.
- Los idiomas soportados son inglés y ruso; no hay evidencia de calidad en castellano ni en otros idiomas.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- El repositorio muestra 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que puede indicar que los pesos no están materializados o que las métricas no se han actualizado.
- La evaluación se basa en 16 conversaciones sintéticas; el propio autor advierte que la satisfacción del corredor y la selección final de zapatilla son resultados no medidos.
- El esquema de intención histórico incluye campos de experimentos de compra anteriores, lo que puede introducir ruido si se reutiliza sin adaptación.
- Riesgo de alucinación en campos estructurados no cubiertos por el esquema; se recomienda validación a nivel de aplicación, como hace el ejemplo con `llguidance`.
- No se documentan sesgos específicos, pero la naturaleza sintética y bilingüe del dataset limita la representatividad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soyelshyngys7/solemate-intake-lora
- Checkpoint base y shards de pesos: https://huggingface.co/soyelshyngys7/solemate-qwen3.5-9b-4bit
- Demo del sistema: https://huggingface.co/spaces/soyelshyngys7/solemate
- Datos de evaluación y replay: https://huggingface.co/datasets/soyelshyngys7/solemate-evaluations
- Procedencia del checkpoint raíz: PROVENANCE.json (en el repositorio del modelo)
- Parámetros de entrenamiento: TRAINING.json (en el repositorio del modelo)
- Ejemplo de inferencia local: smoke.py (en el repositorio del modelo)
- Procedencia del checkpoint conversacional anterior: experiments/conversational-v1/PROVENANCE.json (en el repositorio del modelo)
