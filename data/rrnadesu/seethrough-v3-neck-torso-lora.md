# rrnadesu/seethrough-v3-neck-torso-lora

## Resumen

See-through V3 Neck–Torso LoRA (V4) es un adaptador LoRA ligero desarrollado por el usuario rrnadesu para el modelo de descomposición de imágenes en capas See-through V3 (`layerdifforg/seethroughv0.0.2_layerdiff3d`). Su función concreta es forzar que el modelo base genere la piel del cuello y la parte superior del torso (`topwear`) fusionadas en una única capa continua, en lugar de dejar un hueco bajo la barbilla o un cuello separado. Es una herramienta de nicho orientada al pipeline de rigging de personajes anime para Live2D, donde la continuidad anatómica entre cuello y torso es un requisito de producción.

El adaptador tiene rango 32, alpha 32 y un peso de 116 MB, y se aplica exclusivamente sobre el UNet de Grupo 0 del modelo base, manteniendo congelado el modelo de cabeza de Grupo 1. La motivación documentada es que la fusión de `neck` y `topwear` mediante prompt conjunto en inferencia resulta inestable (solo 4 de 16 personajes no vistos conservaban el cuello), mientras que el LoRA logra 16 de 16 fusiones correctas en la ablación publicada.

Es relevante ahora porque permite pasar de un esquema de 13 capas a uno de 11 capas en el Grupo 0 sin sacrificar la integridad anatómica, lo que simplifica el rigging posterior y reduce el número de capas a gestionar en herramientas como Live2D. El modelo es muy reciente (diciembre de 2026) y de adopción aún muy baja (19 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de difusión del modelo base See-through V3 (`UNetFrameConditionModel`) |
| Parametros totales | no disponible (peso del adaptador: 116 MB, `rank=32`, `alpha=32`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual propio) |
| Licencia | apache-2.0-and-creativeml-openrail-plus-plus-m (declarada como `openrail++` en la model card) |
| Formato de pesos | safetensors (`seethrough_v4_neck_body_final.safetensors`) |
| Modelo base | `layerdifforg/seethroughv0.0.2_layerdiff3d` (relación: adapter) |
| Librería | diffusers |
| Tamaño del repo | 0.1 GB |
| Resolución de inferencia documentada | 1024×1024, 30 pasos, seed fijo en la ablación |
| Escala de LoRA recomendada | 1.0 en Grupo 0; 0.0 en Grupo 1 (cabeza congelada) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre el UNet de Grupo 0 del modelo See-through V3, un modelo de difusión orientado a descomponer una ilustración anime en capas anatómicas y de vestuario (13 slots fijos en el esquema original). El LoRA no modifica el modelo de cabeza de Grupo 1, que permanece completamente congelado durante su uso (`lora_scale = 0.0` en esa fase). El peso final se distribuye como `seethrough_v4_neck_body_final.safetensors` con hash SHA-256 `15c12bb00b15f0c06665799d43cb36cb57df91ead01a45f9fd8990638dcd9754`.

El entrenamiento se realizó sobre 199 muestras de personajes anime, según la model card. La innovación técnica documentada no está en la arquitectura sino en la estrategia de fusión de slots: el autor demuestra que la fusión `legwear` + `footwear` se resuelve limpiamente solo con prompt conjunto (sin pesos extra), mientras que `neck` + `topwear` requiere el LoRA para ser estable. El resultado es un pase de Grupo 0 de 11 frames (frente a 13) con un 100 % de fusión cuello-torso en 16 personajes no vistos, y una opción de 12 frames (`--keep-separate-footwear`) si se desean capas de calzado separadas. No se documentan datos sobre número de tokens, composición del dataset más allá del recuento de muestras, ni uso de RLHF/DPO (no aplica a un adaptador de difusión de este tipo).

## Capacidades

- Descomposición de imágenes anime en capas con fusión anatómica de cuello y torso superior en una sola capa (`topwear`).
- Generación de capas de Grupo 0 con esquema reducido de 11 frames (o 12 con calzado separado).
- Mantenimiento intacto de la descomposición de cabeza de Grupo 1.
- Fusión por prompt de `legwear` + `footwear` sin pesos adicionales.
- Integración con el pipeline de See-through V3 vía diffusers y mediante un loader independiente.
- Salida orientada a rigging para Live2D (capas continuas y alineadas para articulación).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un adaptador de imagen, no un modelo de lenguaje.

## Casos de uso

- **Rigging de personajes Live2D**: el LoRA entrega cuello y torso como una capa continua, lo que evita huecos bajo la barbilla al articular la cabeza y simplifica el esqueleto de la malla en Live2D.
- **Producción de VTubers y avatares**: permite generar avatares anime descompuestos en capas listas para animación facial y corporal, con continuidad anatómica garantizada en el cuello.
- **Pipelines de descomposición por lotes**: al reducir el Grupo 0 de 13 a 11 frames, disminuye el número de capas a procesar y validar por personaje en flujos automatizados.
- **Generación de assets para juegos con personajes 2D**: las capas fusionadas de cuello-torso sirven como base para sprites articulados o modelos de papel (paper doll) con menos piezas que gestionar.
- **Prototipado en Space público**: el Space `rrnadesu/live2d-seethrough-zerogpu` permite probar el adaptador sin infraestructura propia, útil para evaluar si encaja en un flujo de producción antes de integrarlo.
- **Investigación en descomposición de imágenes**: la ablación controlada de 16 personajes con seed fijo sirve como referencia metodológica para estudiar la estabilidad de fusiones de slots en modelos de difusión condicionados por capas.
- **Integración vía loader standalone**: el script `tools/seethrough_merge_lora.py` (Apache-2.0) permite incorporar la fusión de LoRA en un pipeline propio sin depender del Space.

## Benchmarks y rendimiento

La model card no presenta benchmarks estándar (MMLU, HumanEval, etc., no aplican a un adaptador de imagen), pero sí una ablación controlada sobre 16 personajes anime no vistos, a 1024×1024, 30 pasos y seed 42, comparando tres configuraciones:

| Configuración | Grupo 0 | Cuello fusionado con torso | Observaciones |
|---|---|---|---|
| See-through V3 original | 13 frames | 0 / 16 | Cuello separado (hueco) |
| Solo prompt conjunto (sin LoRA) | 11 frames | 4 / 16 | Inestable; 12 / 16 con cuello ausente |
| + Neck–Torso LoRA V4 | 11 frames | 16 / 16 | Fusión estable; escala 1.0 |

La cobertura estática del cuello en la configuración con LoRA oscila entre 0.652 y 0.994 según el personaje, con desviaciones de alineación (`dx`) entre -1.5 px y +5.3 px. La fusión `legwear` + `footwear` por prompt se logra en 16 / 16 casos sin pesos adicionales. No se han publicado métricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; el adaptador pesa 116 MB, pero requiere cargar el modelo base See-through V3 completo para inferencia.
- GPU recomendadas: no disponible en la información proporcionada; el Space público funciona sobre ZeroGPU de Hugging Face.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base y de la resolución (la ablación usa 1024×1024, que suele requerir VRAM considerable en difusión).
- Opciones de despliegue: diffusers (librería declarada), Space de Hugging Face con ZeroGPU, y loader standalone `tools/seethrough_merge_lora.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables para el mismo modelo base ni para pipelines equivalentes de descomposición de imágenes anime. La comparación directa más cercana es el propio modelo base sin adaptador y la variante solo-prompt, ya recogidas en la tabla de benchmarks:

| Configuración | Pesos extra | Grupo 0 | Fusión cuello-torso | Licencia |
|---|---|---|---|---|
| See-through V3 original | 0 | 13 frames | 0 / 16 | la del modelo base |
| Prompt conjunto sin LoRA | 0 | 11 frames | 4 / 16 | la del modelo base |
| Neck–Torso LoRA V4 | 116 MB | 11 frames | 16 / 16 | apache-2.0-and-creativeml-openrail-plus-plus-m |

Para alternativas de otros autores: no disponible.

## Limitaciones y advertencias

- **Alcance muy restringido**: solo está entrenado para la fusión `neck` + `topwear`; no debe esperarse mejora en otras fusiones de slots.
- **Dependencia estricta del modelo base**: requiere `layerdifforg/seethroughv0.0.2_layerdiff3d`; no es portable a otros modelos de difusión.
- **Dataset pequeño**: 199 muestras de entrenamiento, lo que limita la generalización a estilos de personaje muy alejados del anime convencional.
- **Sesgos**: no documentados, pero hereda los del modelo base y del dataset anime empleado (estilización, proporciones y estética acotadas).
- **Riesgo de artefactos**: la ablación muestra desalineaciones de hasta +5.3 px y coberturas de cuello de 0.652 en algunos personajes, por lo que conviene revisar cada salida.
- **Licencia**: la cadena declarada (`apache-2.0-and-creativeml-openrail-plus-plus-m`) mezcla Apache-2.0 con CreativeML OpenRAIL++-M; es necesario revisar el archivo `LICENSE` antes de uso comercial y respetar las restricciones de uso del modelo base.
- **Madurez**: 19 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción a escala.
- **Sin soporte de texto ni multilingüe**: no es un modelo de lenguaje; no aplican contextos largos, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrnadesu/seethrough-v3-neck-torso-lora
- Modelo base: https://huggingface.co/layerdifforg/seethroughv0.0.2_layerdiff3d
- Repositorio See-through: https://github.com/shitagaki-lab/see-through
- Space interactivo: https://huggingface.co/spaces/rrnadesu/live2d-seethrough-zerogpu
- Loader standalone: https://github.com/rRNAdesuwa/live2d-generator/blob/main/tools/seethrough_merge_lora.py
