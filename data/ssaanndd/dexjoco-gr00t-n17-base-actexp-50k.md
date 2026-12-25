# ssaanndd/dexjoco-gr00t-n17-base-actexp-50k

## Resumen

dexjoco-gr00t-n17-base-actexp-50k es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. Se trata de un ajuste fino (fine-tuning) sobre el benchmark DexJoCo para manipulación diestra con mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones. El modelo conserva el backbone congelado del GR00T-N1.7-3B original y entrena únicamente el "action expert" (cabeza de acción), acumulando 50.000 pasos de entrenamiento desde el modelo base.

El checkpoint corresponde al paso 30.000 de su propia ejecución y se distribuye como modelo completo (backbone más cabeza de acción) en formato safetensors, con un total de 3.144.016.000 parámetros y un tamaño de repositorio de 12,6 GB. Su relevancia radica en que sirve como línea base ("base", sin SaND) para comparar variantes experimentales de manipulación diestra dentro de una colección de checkpoints del mismo autor.

El modelo se publica bajo la licencia NVIDIA Open Model License y su pipeline es de robótica. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo base nvidia/GR00T-N1.7-3B); backbone congelado más cabeza de acción ("action expert") |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B y aplica un ajuste fino específico para el benchmark DexJoCo. Según la model card, la receta parte de un checkpoint intermedio denominado "base-ddp-20k": el backbone permanece congelado y se entrena únicamente el action expert durante 30.000 pasos adicionales, con SaND desactivado. Esto da un total acumulado de 50.000 pasos desde GR00T-N1.7-3B, y el checkpoint publicado corresponde al paso 30.000 de su propia ejecución (checkpoint-30000).

El entrenamiento emplea un tamaño de lote global de 128. La nomenclatura del autor sigue el patrón `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, donde "base" indica ajuste fino simple de GR00T-N1.7 y "sand" indica variantes con SaND; este checkpoint es la línea base "base" emparejada con la variante "sand-temporal-actexp-50k". El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con las rutas locales reemplazadas por relativas. No se dispone de más detalles sobre la composición del dataset de entrenamiento ni sobre el número de tokens o episodios utilizados.

## Capacidades

- Control robótico para manipulación diestra: ajustado específicamente para el benchmark DexJoCo con mano Allegro en seis tareas de un solo brazo.
- Generación de acciones de 22 dimensiones (22-D action) como salida del action expert.
- Integración con el pipeline de robótica GR00T (configuraciones y estadísticas de normalización incluidas en el repositorio).
- No se dispone de información sobre capacidades de generación de texto, razonamiento, código, matemáticas o visión en la información proporcionada.
- No se dispone de información sobre soporte de tool calling, agentes o capacidades multilingües.
- No se dispone de información sobre modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigación en manipulación diestra: el modelo sirve como línea base reproducible para comparar variantes experimentales (por ejemplo, con SaND) en el benchmark DexJoCo, dado que el autor publica checkpoints emparejados con la misma receta y número de pasos.
- Evaluación de recetas de fine-tuning de GR00T: al mantener el backbone congelado y entrenar solo el action expert, permite aislar el efecto del entrenamiento de la cabeza de acción frente a otras estrategias.
- Control de mano Allegro en tareas de un brazo: el modelo genera acciones de 22 dimensiones adecuadas para los seis entornos de DexJoCo, lo que lo hace utilizable directamente en esos escenarios de simulación.
- Reproducción de experimentos: el repositorio incluye `experiment_cfg/` y `processor/` con las estadísticas de normalización, lo que facilita reproducir la inferencia y el preprocesado del entrenamiento.
- Punto de partida para nuevos ajustes finos: al ser un modelo completo (backbone más cabeza de acción) en safetensors, puede servir como inicialización para fine-tuning adicional en tareas de manipulación relacionadas.
- Comparación de arquitecturas de acción: sirve para contrastar el rendimiento del action expert estándar frente a variantes con SaND en el mismo conjunto de tareas y con el mismo presupuesto de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño, un modelo de 3.144 millones de parámetros en precisión completa (fp32) ocuparía aproximadamente 12,6 GB de pesos, y en fp16/bf16 alrededor de 6,3 GB, sin contar activaciones ni el resto del pipeline de robótica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el modelo se distribuye en safetensors y depende del pipeline GR00T; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-base-actexp-50k | 3.144.016.000 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| nvidia/GR00T-N1.7-3B (modelo base) | no disponible en la ficha | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (nvidia) |
| sand-temporal-actexp-50k (variante emparejada con SaND) | no disponible | no disponible | no disponible | no disponible | mencionada en la model card del autor |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para el benchmark DexJoCo (mano Allegro, seis tareas de un solo brazo, acciones de 22 dimensiones); su uso fuera de ese dominio no está documentado.
- La model card advierte de que cargar las variantes SaND requiere el código del action head de SaND, que se publicará junto con el paper; este checkpoint es de tipo "base", por lo que no debería requerir ese código, pero conviene verificarlo.
- Licencia NVIDIA Open Model License: es una licencia "other", no estándar; deben revisarse sus términos antes de cualquier uso comercial o redistribución.
- No se dispone de información sobre sesgos, riesgo de alucinación (concepto propio de modelos de lenguaje, no directamente aplicable a un modelo de acciones) ni limitaciones de contexto o idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado con segundos de diferencia; se trata de un checkpoint experimental de investigación sin validación externa conocida.
- No se han publicado resultados de benchmarks, por lo que no es posible verificar su rendimiento en las tareas objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
