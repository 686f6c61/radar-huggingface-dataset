# zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Dual-v3-experimental

## Resumen

Qwen3.5-0.8B-WSP-Naming-Dual-v3-experimental es un checkpoint experimental publicado por el usuario zzzmahesh que aplica tecnicas de programacion en el espacio de pesos (weight-space programming, WSP) sobre el modelo base Qwen/Qwen3.5-0.8B. El objetivo declarado es modificar quirurgicamente el comportamiento del modelo en dos tareas concretas de etiquetado: predecir la excepcion que lanza un fragmento de codigo Python y clasificar tickets de soporte bancario con etiquetas cortas (adaptadas de Banking77).

El checkpoint combina una edicion previa de seis tensores orientada a la tarea de nombrado con una nueva proyeccion de salida de feed-forward supervisada, almacenando los pesos resultantes en su precision nativa. El autor lo clasifica como investigacion y advierte explicitamente de que el checkpoint no supera los criterios de composicion exploratoria definidos para la tarea de nombrado, aunque si cumple los criterios de ganancia en etiquetado y de control de canarios.

Con 873 millones de parametros y una licencia Apache 2.0, el modelo es relevante como ejemplo practico de edicion de modelos sin reentrenamiento completo, util para investigadores interesados en tecnicas de modificacion selectiva de pesos y en la evaluacion rigurosa de este tipo de intervenciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en precision nativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y no ha sido reentrenado de forma convencional. En su lugar se ha aplicado una edicion en el espacio de pesos: se conserva la edicion previa de seis tensores para la tarea de nombrado y se anade una nueva diferencia supervisada en una proyeccion de salida de feed-forward. Los estados de la capa final del modelo WSP anterior se reutilizaron con cada nueva proyeccion, y los pesos resultantes se almacenan en su precision nativa.

El autor documenta los cambios y las sumas de comprobacion de los tensores en `wsp.json`. La carga se realiza con Transformers en la precision original y en modo de evaluacion, sin necesidad de hooks de inferencia adicionales ni codigo remoto. No se mencionan datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO, ya que la intervencion es una modificacion supervisada de pesos y no un ajuste completo.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Clasificacion de excepciones de Python en tareas de siguiente token (TypeError, ValueError, IndexError, KeyError, AttributeError, AssertionError).
- Etiquetado de tickets de soporte bancario con ocho etiquetas cortas (activate, age, delivery, exchange, lost, pin, refund, duplicate).
- Tarea de nombrado de funciones Python tras un prefijo de codigo (`def`), evaluada mediante teacher forcing hasta el parentesis de apertura.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): el tag `image-text-to-text` aparece en los metadatos del Hub, pero la model card no describe capacidades de vision; el pipeline declarado es `text-generation`.

## Casos de uso

- Evaluacion de tecnicas de edicion de modelos: el checkpoint sirve como caso de estudio reproducible para investigadores que comparan metodos de modificacion selectiva de pesos frente a fine-tuning completo, con paneles de prueba documentados (120 items de excepciones Python, 320 items de Banking77, 32 items de nombrado y 96 items de control canario).
- Clasificacion de tickets de soporte: el modelo puede asignar etiquetas cortas a tickets bancarios en un flujo de enrutamiento, aunque el autor advierte de que no se automatizan decisiones sobre clientes y de que los resultados son mediciones locales de investigacion.
- Deteccion de excepciones en fragmentos de codigo: util como componente auxiliar en herramientas de analisis estatico o en pipelines de revision de codigo que necesiten predecir el tipo de error probable antes de ejecutar el codigo.
- Nombrado asistido de funciones Python: el checkpoint mejora la prediccion del nombre de funcion tras `def` en el panel de 32 items (30/32 decodificados frente a 15/32 del base), lo que puede aprovecharse en asistentes de autocompletado de codigo como senal experimental.
- Investigacion sobre control de cambios no relacionados: el panel canario de 96 items permite medir si una edicion de pesos altera comportamientos ajenos a la tarea objetivo, un caso de uso metodologico para validar intervenciones antes de desplegarlas.
- Baseline para experimentos de composicion de ediciones: el checkpoint documenta explicitamente el fallo de los criterios de composicion en la tarea de nombrado, por lo que resulta util como referencia negativa en estudios sobre composicion de ediciones WSP.
- Pruebas de carga en Transformers: al no requerir hooks ni codigo remoto, el modelo puede integrarse en entornos de evaluacion estandar con la libreria Transformers para validar la reproducibilidad de los pesos editados.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision de siguiente token y nombrado decodificado):

| Prueba | Base original | WSP previo | Composicion | Ganado / perdido vs previo |
|---|---:|---:|---:|---:|
| Excepcion Python, siguiente token | 5/120 | 6/120 | 68/120 | 63 / 1 |
| Bank8, siguiente token | 41/320 | 41/320 | 237/320 | 196 / 0 |
| Tokens exactos del nombre hasta parentesis de apertura | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre decodificado hasta parentesis de apertura | 15/32 | 32/32 | 30/32 | 0 / 2 |

Criterios de evaluacion declarados por el autor: la tarea de etiquetado exige al menos diez puntos porcentuales de ganancia sobre el WSP previo; la precision de nombrado debe mantenerse estable y los cambios no relacionados en el panel canario deben quedar dentro del diez por ciento. Resultado: criterio de ganancia en etiquetado cumplido (True), criterio de nombrado no cumplido (False), criterio canario cumplido (True). El checkpoint falla los criterios exploratorios de composicion.

Notas metodologicas: los paneles de prueba ya se habian usado en trabajo anterior; los 32 items de nombrado cubren 16 operaciones con dos grafias; las decisiones se comprueban con greedy decoding bajo teacher forcing hasta la primera divergencia; no se evalua una funcion completa ni se reclama mejora en codificacion agentica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 873 millones de parametros en precision nativa (probablemente bf16/fp16, unos 1,75 GB de pesos) y un tamano de repositorio de 1,8 GB, la inferencia en precision completa requiere aproximadamente 2 a 3 GB de VRAM contando activaciones y cache.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es compatible con GPU consumer de gama media y alta (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y con GPU de datacenter (A100, H100) si se despliega en lote.
- Cabe en GPU consumer: si, por el tamano de pesos (1,8 GB en el repositorio), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: Transformers en la precision original y modo de evaluacion, sin hooks de inferencia adicionales ni codigo remoto. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas del panel | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-0.8B-WSP-Naming-Dual-v3-experimental | 873.438.784 | no disponible | 68/120 excepciones; 237/320 Bank8; 30/32 nombrado decodificado | Apache 2.0 | Hugging Face (37 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | 5/120 excepciones; 41/320 Bank8; 15/32 nombrado decodificado | Apache 2.0 (segun el checkpoint derivado) | Hugging Face |
| Qwen3.5-0.8B-weight-edited (WSP previo) | no disponible | no disponible | 6/120 excepciones; 41/320 Bank8; 32/32 nombrado decodificado | no disponible | Hugging Face (rama del autor) |

La comparativa se limita a los tres checkpoints de la misma familia documentados en la model card; no se dispone de datos de benchmarks de modelos alternativos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint falla los criterios exploratorios de composicion definidos por el autor: el criterio de nombrado no se cumple (False), con una perdida de 2 items en nombrado decodificado (30/32 frente a 32/32 del WSP previo).
- Los paneles de prueba ya se habian utilizado en trabajo anterior, por lo que no constituyen una evaluacion ciega ni independiente.
- Las mediciones son locales y bajo reglas de puntuacion especificas; no establecen habilidad general de codificacion, fiabilidad financiera ni preservacion en otras cargas de trabajo.
- El autor recomienda probar con entradas propias antes del despliegue y conservar el checkpoint original para rollback.
- No se evalua una funcion completa en la tarea de nombrado; solo decisiones hasta la primera divergencia bajo teacher forcing.
- No se reclama mejora en codificacion agentica.
- Los ejemplos de Banking77 fueron adaptados de PolyAI Banking77 (Casanueva et al., 2020, CC BY 4.0) con filtrado de clases, eliminacion de duplicados, seleccion de subconjunto y etiquetas cortas; no se automatizan decisiones sobre clientes.
- La modificacion es independiente y no implica aval de los autores originales de Qwen.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ni restricciones adicionales de licencia para uso comercial mas alla de Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Dual-v3-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- WSP previo (rama): https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia Apache 2.0: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Dual-v3-experimental/blob/main/LICENSE
- Registro de cambios y sumas de comprobacion: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Dual-v3-experimental/blob/main/wsp.json
- Registros de comparacion y casos: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Dual-v3-experimental/blob/main/comparison.json
