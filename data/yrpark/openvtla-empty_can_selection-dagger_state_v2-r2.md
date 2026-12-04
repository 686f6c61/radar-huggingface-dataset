# yrpark/openvtla-empty_can_selection-dagger_state_v2-r2

## Resumen

`openvtla_empty_can_selection_dagger_state_v2-r2` es un fine-tune del modelo base `yrpark/openvtla-empty_can_selection`, desarrollado por el usuario de Hugging Face yrpark. Se trata de una política robótica multimodal (visión + tacto) construida sobre la arquitectura pi0.5 (un vision-language-action model) combinada con el encoder táctil AnyTouch2 y el framework OpenViTac. El modelo resuelve una tarea concreta de manipulación: seleccionar y sostener una lata vacía frente a una lata pesada en un entorno de simulación con sensores GelSight Mini.

La relevancia de esta versión (r2) radica en que incorpora un mecanismo novedoso de "token de estado de contacto": una cabeza de eventos clasifica el estado táctil actual (sin lata / lata vacía / lata pesada) y su distribución de probabilidad entra en el action expert como un token de prefijo. Además, se ha entrenado con DAgger (Dataset Aggregation), una técnica de aprendizaje por imitación interactivo que corrige la distribución de estados visitados por la política. El modelo tiene 6,4 GB de pesos y está pensado exclusivamente para investigación en manipulación táctil.

Es importante subrayar que no se trata de un modelo de lenguaje general: es un checkpoint de política para control robótico, con una licencia "other" no especificada y sin evaluación en simulador publicada todavía (marcada como "pending").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) + AnyTouch2 (encoder táctil), con action expert y cabeza de eventos de estado de contacto |
| Parametros totales | no disponible (repo de 6,4 GB; incluye LoRA sobre gemma_2b y gemma_300m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos; 18 tokens táctiles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, sin capacidades lingüísticas generales) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `yrpark/openvtla-empty_can_selection` en el paso 19999 y conserva sus estadísticas de normalización. Sobre esa base se aplica un fine-tune con LoRA (gemma_2b_lora + gemma_300m_lora) durante 5.000 pasos, con batch de 64, semilla 42, learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6 y warmup de 200 pasos. El entrenamiento se ejecutó en una NVIDIA B200 entre el 1 de diciembre de 2026 a las 06:37 y las 09:44 (hora coreana), aproximadamente tres horas.

La innovación técnica central es el token de estado de contacto. La cabeza de eventos clasifica el estado actual a partir de la entrada táctil (AnyTouch2, últimas 4 frames) y su distribución de clases entra en el action expert como un token de prefijo mediante un embedding aprendido con inicialización a cero. Durante el entrenamiento se usa el estado ground-truth con probabilidad 0,5 en las frames etiquetadas (`tactile_state_teacher`), mientras que en inferencia se usa siempre la predicción. No hay enmascaramiento de visión. La función de pérdida combina flow matching (behavior cloning) con 0,1 × entropía cruzada softmax de la cabeza de estado de contacto, con pesos de frecuencia de clase inversos a la raíz cuadrada. Los datos provienen de demos scripted de `openvitac/empty_can_selection_gelsight` y de DAgger de `openvitac/empty_can_selection_dagger_gelsight` (r1+r2: 88 episodios / 20.984 frames), muestreados 50:50. Las etiquetas están en `tactile/event_v2_state.npy` con tres clases: sin lata, sosteniendo lata vacía, sosteniendo lata pesada; las frames de demo no etiquetadas llevan -1. La pérdida final de entrenamiento quedó en 0,0054-0,0069 en los últimos 5 pasos registrados (hasta el paso 4950, incluyendo el término CE).

## Capacidades

- Control robótico de manipulación basado en visión y tacto: selección y agarre de latas en simulación.
- Clasificación de estado de contacto en tres clases (sin lata / lata vacía / lata pesada) mediante cabeza de eventos.
- Fusión multimodal de entrada visual y táctil (GelSight Mini, 18 tokens táctiles con cls_pool2).
- Política de imitación entrenada con DAgger, capaz de corregir desviaciones respecto a la distribución de demos.
- Generación de acciones con horizonte de 50 pasos mediante flow matching.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento lingüístico general.
- Capacidades multilingües: no aplicables (modelo de política, no de lenguaje).

## Casos de uso

- Investigación en manipulación táctil: servir como checkpoint de referencia para estudiar el efecto del token de estado de contacto en políticas viso-táctiles, comparando contra el modelo base sin este mecanismo.
- Selección de objetos en líneas de clasificación simuladas: el modelo distingue entre lata vacía y lata pesada usando señales táctiles, lo que permite entrenar políticas de pick-and-place con discriminación de peso.
- Benchmark de DAgger en robótica: al estar entrenado con 88 episodios de DAgger (r1+r2), sirve para evaluar la mejora de robustez frente a políticas entrenadas solo con demos scripted.
- Estudio de fusión sensorial visión-tacto: el uso de AnyTouch2 con 18 tokens y cls_pool2 permite analizar cómo la información táctil complementa la visión en tareas de agarre.
- Base para fine-tuning en tareas de ensamblaje: la arquitectura pi0.5 con LoRA permite adaptar el modelo a otras tareas de manipulación con pocos datos, reutilizando el token de estado de contacto.
- Validación de pipelines openpi: el checkpoint se sirve con `scripts/serve_policy.py` de tactile_base, por lo que es útil para probar infraestructura de despliegue de políticas en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending"). El único dato de rendimiento es la pérdida final de entrenamiento (0,0054-0,0069 en los últimos 5 pasos registrados), que no constituye un benchmark de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de 6,4 GB sugiere que los pesos en precisión original requieren al menos 8-10 GB, pero no se confirma.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA B200; para inferencia no se especifica GPU mínima.
- Cabe en GPU consumer: no confirmado; probablemente sí en GPUs con 12-16 GB o más si se aplica cuantización, pero no hay datos publicados.
- Opciones de despliegue: servidor openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_empty_can_selection_dagger_state_v2 --policy.dir checkpoints/.../4999`, dentro de un checkout de tactile_base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_empty_can_selection_dagger_state_v2-r2 | no disponible (6,4 GB) | horizonte 50 | Manipulación viso-táctil (lata vacía vs pesada) | other | Hugging Face |
| yrpark/openvtla-empty_can_selection (base) | no disponible | horizonte 50 | Manipulación viso-táctil | other | Hugging Face |
| Otros modelos pi0.5 / OpenViTac | no disponible | no disponible | Manipulación robótica | variable | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de política específico para una única tarea (`empty_can_selection`) en simulación; no generaliza a otras tareas sin fine-tuning.
- Evaluación en simulador pendiente: no hay evidencia publicada de éxito en la tarea.
- Licencia "other" sin texto de licencia visible en la información proporcionada; es imprescindible revisar los términos antes de cualquier uso comercial.
- Entrenado con solo 88 episodios / 20.984 frames, lo que limita la diversidad de estados cubiertos.
- Dependencia del sensor GelSight Mini y del framework AnyTouch2; no es portable a otros sensores sin reentrenamiento.
- Riesgo de sobreajuste al simulador: no hay validación en hardware real.
- El uso del estado ground-truth con p=0,5 durante entrenamiento (`tactile_state_teacher`) puede crear una discrepancia entre entrenamiento e inferencia si la cabeza de eventos comete errores.
- No apto para generación de texto, código ni tareas lingüísticas.
- Las frames de demo no etiquetadas (-1) reducen la supervisión efectiva de la cabeza de estado de contacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_state_v2-r2
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger (referenciada en la model card): `docs/dagger.md` dentro de tactile_base
- Dataset de demos scripted: `openvitac/empty_can_selection_gelsight` (referenciado, sin URL directa en la información)
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight` (referenciado, sin URL directa en la información)
