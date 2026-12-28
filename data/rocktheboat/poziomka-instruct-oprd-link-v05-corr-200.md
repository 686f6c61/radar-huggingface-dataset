# RockTheBoat/poziomka-instruct-OPRD-Link-v05-corr-200

## Resumen
Poziomka Instruct OPRD-Link v0.5 (corr, step 200) es un checkpoint experimental de ajuste fino del modelo base polaco `cpral/poziomka_instruct_eksperyment_bieg15_5214`, publicado por el usuario RockTheBoat en Hugging Face. Se trata de un modelo de arquitectura MoE (según el tag `bailing_moe`) con aproximadamente 4.120 millones de parámetros totales almacenados en pesos safetensors y un tamaño de repositorio de 8,2 GB. El idioma declarado es exclusivamente polaco (`pl`).

El checkpoint procede de una ejecución de entrenamiento denominada Run15, documentada en el repositorio de código OPRD-Link, en la que cada paso combinó 64 respuestas on-policy con 8 conversaciones supervisadas de replay. La variante seleccionada, `corr`, activa un objetivo secundario de geometría durante 76 pasos (el primero en el paso 125), con una fracción final de NLL fija de 0,72269 y una tasa de truncamiento del 28,12 %. El propio autor advierte de que la calidad conversacional no había sido evaluada en el momento de la publicación.

Su relevancia radica en que documenta de forma transparente una metodología de destilación de conocimiento on-policy (OPRD-Link) sobre un modelo MoE pequeño orientado al polaco, con controles explícitos de geometría y replay. Es, por tanto, un artefacto principalmente de interés para investigación en métodos de entrenamiento más que para despliegue directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`bailing_moe`) |
| Parametros totales | 4.119.797.632 (~4,12 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura `bailing_moe`, una variante de mezcla de expertos (MoE) implementada con código personalizado (`custom_code`). Los metadatos del Hub confirman 4.119.797.632 parámetros en los pesos, pero no proporcionan el número de parámetros activos por token, la dimensión de la capa, el número de expertos ni la ventana de contexto, datos que no están disponibles en la información consultada.

El entrenamiento se realizó mediante destilación de conocimiento on-policy con el framework OPRD-Link, partiendo del checkpoint `cpral/poziomka_instruct_eksperyment_bieg15_5214`. Se ejecutaron 200 pasos, cada uno con 64 respuestas generadas on-policy y 8 conversaciones de replay supervisado, con un pico de learning rate de 1e-5 y cinco pasos de calentamiento (warmup). Las cuotas objetivo de norma de gradiente se repartieron al 50 % entre geometría y replay. En las ejecuciones no de control, la cuota secundaria dentro de la geometría asciende de 0 % a 75 % a medida que la media móvil de Var de los 50 pasos previos desciende de 0,030 a 0,020, y puede volver a bajar. No se aplicó PowerOPD. La geometría parte de emparejamiento de desviación estándar (Var). En la variante `corr` seleccionada, el objetivo secundario permaneció activo en 76 pasos, comenzando en el paso 125. No se menciona RLHF, DPO ni datos de entrenamiento adicionales fuera de los indicados.

## Capacidades
- Generación de texto en polaco, heredada del modelo base ajustado con instrucciones.
- Conversaciones de tipo instructivo, aunque el autor indica que la calidad conversacional no se ha evaluado en el momento de la publicación.
- Destilación on-policy integrada en el proceso de entrenamiento (no como capacidad de inferencia).
- Soporte de `tool calling` o `function calling`: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al polaco según el campo `language`.
- Capacidades especiales (modo de razonamiento, visión o audio): no disponibles.

## Casos de uso
- Investigación en destilación de conocimiento on-policy: reutilizar el checkpoint para reproducir o comparar la variante `corr` frente al control de Var en el marco OPRD-Link, dado que el autor documenta los hiperparámetros y la evolución de la cuota de geometría.
- Estudio de estabilidad de entrenamiento en modelos MoE pequeños: el registro de NLL fija (0,72269) y la tasa de truncamiento (28,12 %) permiten analizar el efecto del objetivo secundario activado en 76 pasos.
- Generación de texto en polaco de baja exigencia: usar el modelo como generador en tareas de texto libre en polaco donde no se requiera calidad conversacional verificada, asumiendo que no hay evaluación al respecto.
- Base para experimentos de ajuste fino posteriores: al estar construido sobre `cpral/poziomka_instruct_eksperyment_bieg15_5214`, puede servir como punto de partida para experimentos de instrucción en polaco.
- Reproducción de experimentos del repositorio OPRD-Link: validar los pasos de calentamiento, la cuota 50/50 de geometría y replay y la evolución de Var documentados por el autor.
- Análisis de seguridad de código personalizado: al requerir `trust_remote_code`, es un caso adecuado para auditorías de código de modelo antes de su uso, tal como recomienda el propio autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas de entrenamiento (NLL fija final de 0,72269 y tasa de truncamiento del 28,12 %) y advierte de que la calidad conversacional no se ha evaluado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 4.119.797.632 parámetros, los pesos en bf16/fp16 ocuparían aproximadamente 8,2 GB, cifra coherente con el tamaño del repositorio (8,2 GB), sin contar la caché KV ni los expertos activos adicionales.
- GPU recomendadas: no disponibles; con ~8,2 GB de pesos en bf16, tarjetas de 12-16 GB de VRAM o superiores (por ejemplo, RTX 4080/4090) serían las candidatas habituales, aunque el dato no está confirmado por el autor.
- ¿Cabe en GPU de consumo? Previsiblemente sí en GPUs de 12-16 GB o más en bf16, y en 6-8 GB con cuantización a 4 bits; no obstante, al no haber datos oficiales de cuantización, esta estimación no está verificada.
- Opciones de despliegue: no disponibles. Al usar `custom_code` (`bailing_moe`) y requerir `trust_remote_code`, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para establecer una comparativa fiable con alternativas. El modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214` es el único comparable directo mencionado, y no se han encontrado benchmarks ni especificaciones de contexto, parámetros activos o licencia de modelos similares en la información consultada.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RockTheBoat/poziomka-instruct-OPRD-Link-v05-corr-200 | ~4,12 mil millones | no disponible | no disponible | Hugging Face (repo público, sin descargas ni likes) |
| cpral/poziomka_instruct_eksperyment_bieg15_5214 | no disponible | no disponible | no disponible | Hugging Face (modelo base referenciado) |

## Limitaciones y advertencias
- El autor advierte explícitamente de que la calidad conversacional no se ha evaluado en el momento de la publicación; no debe asumirse comportamiento instructivo verificado.
- El modelo está limitado al idioma polaco; se desconoce su comportamiento en castellano u otros idiomas.
- Requiere `trust_remote_code` para cargar la arquitectura `bailing_moe`; el propio autor recomienda revisar el código del modelo antes de habilitarlo, lo que implica un riesgo de seguridad si no se audita.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto: la longitud de contexto no está disponible, por lo que no puede garantizarse ventanas largas.
- Restricciones de licencia: la licencia no está declarada en la información consultada; no se puede asumir uso comercial libre sin verificación.
- El checkpoint es experimental (Run15, paso 200, 0 descargas y 0 likes), con una tasa de truncamiento del 28,12 %, un valor elevado que conviene considerar antes de uso en producción.
- No hay documentación de compatibilidad con motores de inferencia estándar ni de esquemas de cuantización.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v05-corr-200
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Código de entrenamiento OPRD-Link: https://github.com/adamo1139/OPRD-Link
