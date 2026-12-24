# ThalisAI/solstice-van-gogh-lora

## Resumen

Solstice Van Gogh LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generación de imágenes text-to-image Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es repintar sprites de pixel art con pinceladas en espiral azules y amarillas al estilo de las últimas obras de Van Gogh, manteniendo la forma, el contorno y el fondo transparente del sprite original.

El adaptador se activa anteponiendo la expresión `van gogh painting` a cualquier caption. Está entrenado sobre el modelo base Solstice 62M (release d62-1211) mediante 267 pares de sprites (original y repintado), con rango 16 y 2,5 millones de parámetros en fp32. Es relevante porque demuestra un caso de uso muy específico: transferencia de estilo artístico sobre un modelo generativo pequeño (62M parámetros) sin necesidad de reentrenar el modelo base, y con un coste computacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango sobre un transformer text-to-image) |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (en el repo se ofrecen ambas variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`van-gogh.safetensors`, `van-gogh.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atención y MLP del modelo base, además de las capas de píxel. Se entrenó con AdamW a 2e-4, batch de 16, 1.500 pasos y mirroring activado. Cada lote incluye al 50% el "prior set" (los 267 sprites originales sin trigger), lo que preserva el comportamiento del modelo base cuando no se usa la expresión de activación.

Los datos de entrenamiento consisten en 267 pares de sprites generados con Krea 2, el LoRA de pixel art de ThalisAI y un LoRA de estilo de terceros para Krea 2. Cada sprite original del modelo base (239 sujetos ordinarios y 28 figuras adultas vestidas) se repintó mediante image-to-image con un prompt de estilo Van Gogh, conservando sujeto y composición. El LoRA se entrenó sobre el sprite pintado con el caption original precedido del trigger. Se reservaron 27 pares para validación. La pérdida de validación bajó de 0,1795 (modelo base) a 0,1577 en el paso 750 y 0,1570 en el paso 1.500; se eligió el checkpoint de 750 pasos por criterio visual para conservar los colores propios de los sujetos bajo las pinceladas.

## Capacidades

- Transferencia de estilo Van Gogh sobre sprites de pixel art: pinceladas en espiral azules y amarillas con estética de las últimas obras del pintor.
- Preservación de forma, silueta y contorno del sujeto original.
- Mantenimiento del fondo transparente en los sprites generados.
- Control de intensidad mediante el parámetro de fuerza del LoRA (recomendado entre 0,75 y 1,0).
- Compatibilidad con el modelo base Solstice 62M (releases Regular y Turbo; en Turbo el efecto puede ser más fuerte y conviene bajar la fuerza).
- Funciona con captions en inglés (los ejemplos del autor están en inglés).
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generación de sprites con estilo pictórico para videojuegos 2D: anteponer `van gogh painting` a un caption descriptivo produce sprites estilizados listos para integrarse en un juego con fondo transparente.
- Prototipado rápido de assets visuales: con un modelo base de 62M parámetros, la generación cabe en GPU de consumo y permite iterar estilos en segundos.
- Experimentación académica con LoRA de estilo: caso de estudio reproducible de entrenamiento de adaptadores de bajo rango con dataset pequeño (267 pares) y receta documentada.
- Creación de packs temáticos coordinados: un mismo seed y captions variados generan un conjunto coherente de sprites bajo la misma estética.
- Demostración de transferencia de estilo sin reentrenar el modelo base: útil para evaluar la eficacia de LoRAs sobre modelos generativos pequeños.
- Integración en pipelines de ComfyUI para arte generativo: el LoRA se carga con un nodo estándar y se combina con el resto del grafo de generación.
- Aplicaciones educativas sobre arte: generar reinterpretaciones de objetos cotidianos con la estética de Van Gogh.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí documenta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de validacion, modelo base | 0,1795 |
| Loss de validacion, checkpoint 750 pasos | 0,1577 |
| Loss de validacion, checkpoint 1.500 pasos | 0,1570 |
| Loss en 256 sprites fuera de dominio sin trigger (750 pasos) | +2,7% sobre el modelo base |
| Loss en 256 sprites fuera de dominio sin trigger (1.500 pasos) | +4,5% sobre el modelo base |

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA añade 2,5M parámetros en fp32 (o la mitad en bf16), un coste despreciable sobre el modelo base.
- Con el codificador de texto restringido (gated) por defecto, el requisito de memoria es mayor; el autor indica que sustituyendo por Solstice Prism 60M (`--text-encoder prism-60m`) la inferencia se ejecuta en 1,0 a 1,4 GB de VRAM.
- Cabe en GPU de consumo (cualquier GPU con al menos 1,4 GB de VRAM disponible en el flujo con Prism 60M).
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M y nodo LoRA de ComfyUI (Pixel Art Nodes).
- Latencia y throughput: no disponible.
- Parámetros de muestreo recomendados por el autor: 30 pasos Heun, guidance 4,0.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de transferencia de estilo LoRA sobre modelos text-to-image pequeños que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Van Gogh LoRA | 2,5M (adaptador) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos del release d62-1211 de Solstice 62M; no funciona con otras versiones.
- A fuerza 1,5 o superior el efecto no mejora de forma útil; se recomienda mantenerse en 1,0 o por debajo.
- La paleta tiende a colores de la obra (azul profundo y amarillo cálido): los sujetos grises, marrones o verdes se desplazan hacia azul y amarillo, mientras que rojos y naranjas conservan mejor su color.
- En el checkpoint de 1.500 pasos la estética empuja más sujetos a azul; el checkpoint elegido (750 pasos) prioriza conservar los colores propios.
- Pueden aparecer píxeles sueltos aislados fuera del sprite.
- En los modelos Turbo el efecto puede ser más fuerte y requerir bajar la fuerza del LoRA.
- El codificador de texto por defecto está restringido (gated); el quickstart documenta la alternativa con Solstice Prism 60M.
- El entrenamiento se realizó con captions en inglés; no hay dato sobre rendimiento en otros idiomas.
- No se documentan sesgos ni riesgos de alucinación específicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-van-gogh-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=van-gogh
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
