# suryavanshi/halo-cedar-ministral-8b

## Resumen

Halo Cedar Ministral 8B es un adaptador LoRA de rango 16 sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, publicado por el usuario suryavanshi. No se trata de un modelo completo, sino de un ajuste fino ligero (0,1 GB de pesos) entrenado con la herramienta Halo para la competición White Circle Halo. Su tarea es muy concreta: dado un conjunto de políticas sintéticas de tipo Cedar, datos de entidades y una petición especificada, devuelve una etiqueta JSON de tipo allow o deny.

El adaptador se entrenó durante 80 pasos de optimizador en una única NVIDIA H200, partiendo de ejemplos supervisados extraídos de fixtures de autorización UltraCyber y UltraTerminal con etiquetas oracle. Las familias de políticas de validación y test se excluyeron del entrenamiento para evitar filtraciones. El modelo base está fijado a la revisión fb3313d27dd71163eb24636a1845883489b542f2.

La relevancia de esta ficha es limitada pero ilustrativa: muestra un patrón habitual en el ecosistema open source, el de adaptadores LoRA hiperespecializados para tareas de clasificación estructurada (decisiones de autorización), empaquetados sobre modelos instruct de 8B. Conviene subrayar que la evaluación cubre solo casos sintéticos y que el propio autor advierte de que la decisión real de autorización debe tomarla un motor de políticas, no el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only (Ministral 3 8B Instruct) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado a Ministral 3 8B Instruct, un transformer decoder-only de la familia Mistral. El entrenamiento se realizó con Halo durante 80 pasos de optimizador en una sola GPU NVIDIA H200. Los datos de entrenamiento son ejemplos supervisados procedentes de fixtures de autorización UltraCyber y UltraTerminal con etiquetas oracle, y el dataset asociado es suryavanshi/halo-cedar-decisions. Las familias de políticas usadas en validación y test se excluyeron explícitamente del conjunto de entrenamiento.

La innovación técnica es modesta y de dominio específico: en lugar de generar texto libre, el adaptador está orientado a producir una salida JSON con una etiqueta allow o deny a partir de políticas Cedar sintéticas. No se documentan técnicas como decodificación especulativa, atención lineal ni etapas de RLHF o DPO; el ajuste es supervisado y de bajo rango.

## Capacidades

- Clasificación de decisiones de autorización: recibe políticas Cedar sintéticas, datos de entidades y una petición, y devuelve una etiqueta JSON allow o deny.
- Generación de texto estructurado en formato JSON para integración con pipelines.
- Especialización en el dominio de control de acceso y políticas de autorización.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- No se documenta un modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Prototipado de motores de autorización: el adaptador puede usarse para generar etiquetas allow o deny sobre políticas Cedar sintéticas y comparar su salida con la de un motor de políticas real durante el desarrollo.
- Evaluación de políticas de control de acceso: permite generar decisiones de referencia sobre fixtures de autorización y detectar discrepancias con el motor de políticas antes de desplegarlo.
- Generación de datos sintéticos de decisión: útil para crear conjuntos de ejemplos etiquetados en tareas de autorización cuando no se dispone de datos reales.
- Docencia y demostraciones: sirve para ilustrar cómo un LoRA de rango bajo sobre un modelo instruct de 8B puede especializarse en una tarea de clasificación estructurada.
- Investigación en adaptadores PEFT: ejemplo reproducible de ajuste ligero con Halo en una sola GPU H200 y con separación de familias de políticas entre train, validación y test.
- Integración en pipelines de CI para pruebas de regresión de políticas: el adaptador puede actuar como oráculo aproximado en tests automatizados de autorización, siempre con revisión humana.
- No se recomienda su uso como decisor final de autorización en producción, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la evaluación cubre casos sintéticos y no proporciona métricas numéricas (exactitud, F1, latencia ni throughput).

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB en safetensors; requiere cargar además el modelo base Ministral 3 8B Instruct en BF16.
- VRAM estimada para inferencia: alrededor de 16 GB en BF16 para el modelo base más el adaptador; no disponible una cifra oficial.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 o H100 para inferencia en BF16; no se documentan pruebas en otras GPUs.
- En GPU de consumo: un modelo de 8B en BF16 puede caber en GPUs con 24 GB o más (por ejemplo, RTX 4090) si se dispone de cuantización, aunque no se documenta soporte de cuantización para este adaptador.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Cedar Ministral 8B (este) | LoRA r16 sobre 8B | no disponible | Clasificacion allow/deny sobre politicas Cedar | apache-2.0 | Hugging Face |
| Ministral 3 8B Instruct (base) | 8B | no disponible | Generacion de texto general e instrucciones | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA especializados en clasificacion | variable | no disponible | Clasificacion estructurada | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Evaluación limitada a casos sintéticos: el autor indica explícitamente que la evaluación cubre solo casos sintéticos.
- No apto como decisor final: la model card advierte de que un motor de políticas debe tomar la decisión real de autorización.
- Riesgo de alucinación: al ser un modelo generativo, puede producir etiquetas JSON mal formadas o decisiones inconsistentes con las políticas de entrada.
- Idiomas: solo inglés según la model card.
- Contexto: no se especifica la longitud de contexto efectiva del adaptador ni del modelo base en la información disponible.
- Licencia: apache-2.0 para el adaptador; conviene verificar la licencia del modelo base Ministral 3 8B Instruct antes de uso comercial.
- Sin métricas publicadas: no hay benchmarks ni cifras de latencia o throughput que permitan estimar su fiabilidad en producción.
- Sin soporte documentado de cuantización ni de motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp, Ollama).
- Trazabilidad: el modelo base está fijado a una revisión concreta; cambios en dicha revisión pueden romper la reproducibilidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/suryavanshi/halo-cedar-ministral-8b
- Dataset y procedencia: https://huggingface.co/datasets/suryavanshi/halo-cedar-decisions
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
