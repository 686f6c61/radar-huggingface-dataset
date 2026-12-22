# WaveCut/Qwen4-35B-A3B-OpenUncensored-LoRA-NInfer-all

## Resumen

El repositorio `WaveCut/Qwen4-35B-A3B-OpenUncensored-LoRA-NInfer-all` contiene un adaptador LoRA en formato GGUF de pequeño tamaño (0,86 MB) que aplica una edición de direcciones ("direction edit") sobre el modelo base `WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all`, una variante cuantizada en IQ4_XS del modelo Qwen4-35B-A3B. El adaptador elimina dos direcciones de activación en las capas 8 a 33 con una intensidad de 1,5, actuando tanto sobre la salida de DeltaNet o atención como sobre la suma de expertos compartidos y enrutados.

Su relevancia radica en que la edición se puede activar o desactivar por petición sin recargar el modelo, mediante el campo `lora` en el cuerpo de la petición HTTP. Está pensado para utilizarse con el motor de inferencia NInfer-all, que soporta la propiedad `ninfer.direction` para Qwen4-35B-A3B. El adaptador no contiene pesos base: requiere el cargador `--lora` específico de NInfer-all, y no es compatible con cargadores PEFT genéricos ni con llama.cpp estándar.

El autor es WaveCut, que convirtió el archivo `edit.safetensors` del proyecto OpenUncensored (`OpenUncensored/Qwen4-35B-A3B-Uncensored`) mediante su herramienta de conversión `openuncensored_lora.py`. El repositorio se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de direcciones (direction adapter) sobre modelo base Qwen4-35B-A3B (arquitectura híbrida con DeltaNet/atención y MoE, según referencias del autor) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35B totales, 3B activos) según el nombre, sin verificar |
| Parametros activos | No disponible (el nombre del base sugiere ~3B activos, sin verificar) |
| Longitud de contexto | No disponible en el adaptador; el ejemplo de la model card usa 2.048 tokens sobre el modelo base |
| Tipos de cuantizacion | Adaptador en GGUF con columnas de base en FP32 y factores de intensidad; el modelo base está en IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador de direcciones, 0,86 MB); requiere el cargador `--lora` de NInfer-all |

## Arquitectura y entrenamiento

El adaptador no es un LoRA clásico de pares de matrices A/B, sino un "direction adapter" en formato GGUF que almacena columnas de base en FP32 y factores de intensidad. Para una salida `y` del escritor, cada columna `b` contribuye con una resta de `scale × strength × b × (bᵀ y)` calculada sobre la `y` original. La edición elimina dos direcciones con intensidad 1,5 en las capas 8 a 33, aplicándose sobre la salida de DeltaNet o atención y sobre la suma de expertos compartidos y enrutados. El conversor verifica que ambas ramas usen la misma base e intensidad.

El adaptador se obtuvo convirtiendo el archivo `edit.safetensors` de OpenUncensored con la herramienta `openuncensored_lora.py` de NInfer-all. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. El autor advierte que el redondeo puede diferir respecto a fusionar la edición antes de la cuantización, y que el efecto puede variar entre fine-tunes compatibles, que no han sido evaluados individualmente.

## Capacidades

- Edición de comportamiento "uncensored": elimina dos direcciones de activación en las capas 8 a 33 con intensidad 1,5, orientada a reducir rechazos o censura en las respuestas del modelo base.
- Activación y desactivación por petición: el campo `lora` del cuerpo de la petición permite aplicar la edición por defecto, desactivarla (`"lora": []`) o escalarla (`"lora": [{"id": 0, "scale": 0.5}]`) sin recargar el modelo.
- Compatibilidad con múltiples fine-tunes y cuantizaciones del mismo modelo base: el motor aplica la proyección sobre las salidas del modelo actual, por lo que el adaptador no necesita conversión para otra cuantización o fine-tune con la misma geometría de capas y proyecciones.
- Inspección del estado de los adaptadores mediante `GET /lora-adapters` y la cabecera HTTP `X-NInfer-LoRA`, incluida en respuestas en streaming.
- El resto de capacidades (generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo) dependen del modelo base Qwen4-35B-A3B y no están documentadas en la información disponible para este adaptador.

## Casos de uso

- Despliegue de un modelo base con edición de comportamiento conmutable: un operador puede servir un único GGUF de Qwen4-35B-A3B y decidir por petición si aplica la edición "uncensored", útil para entornos donde ciertas rutas requieren el modelo sin editar y otras la versión editada.
- Evaluación A/B de la edición: comparar respuestas con `"lora": []` frente a la configuración por defecto permite medir el efecto de la edición sobre la calidad y el comportamiento sin cambiar de modelo ni reiniciar el servidor.
- Ajuste fino de la intensidad por caso de uso: escalar la edición a 0,5 con `"lora": [{"id": 0, "scale": 0.5}]` permite aplicar una versión atenuada cuando la intensidad completa (1,5) produce respuestas no deseadas.
- Integración en pipelines con NInfer-all: el adaptador se carga mediante la línea `lora = models/Qwen4-35B-A3B-OpenUncensored.gguf` en el INI o la opción `--lora`, encajando en despliegues existentes del motor NInfer-all con soporte de `ninfer.direction`.
- Reutilización sobre fine-tunes compatibles: al no requerir conversión para otra cuantización o fine-tune con la misma geometría, permite aplicar la edición sobre variantes del mismo Qwen4-35B-A3B sin generar adaptadores nuevos.
- Monitorización y trazabilidad en producción: la cabecera `X-NInfer-LoRA` y el endpoint `GET /lora-adapters` permiten registrar en logs qué adaptadores y escalas estuvieron activos en cada petición, incluido en streaming.
- Investigación sobre edición de direcciones en modelos MoE híbridos: el adaptador sirve como caso práctico para estudiar cómo la eliminación de direcciones en capas concretas (8 a 33) afecta a ramas de atención/DeltaNet y a la suma de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,86 MB en disco y no añade requisitos de VRAM significativos por sí mismo; los requisitos vienen determinados por el modelo base Qwen4-35B-A3B.
- No se dispone de datos verificados de VRAM para el modelo base en la información proporcionada; el nombre del base indica cuantización IQ4_XS, pero no se debe inferir el tamaño de pesos a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: exclusivamente NInfer-all con soporte de `ninfer.direction` para Qwen4-35B-A3B y cargador `--lora`; no es compatible con cargadores PEFT genéricos ni con llama.cpp estándar.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa contexto de 2.048 tokens y drafting desactivado, pero no se reportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-OpenUncensored-LoRA-NInfer-all | Adaptador de direcciones GGUF (0,86 MB) | No disponible (base 35B-A3B sin verificar) | No disponible (ejemplo con 2.048 tokens) | Apache 2.0 | Hugging Face, requiere NInfer-all |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | Edición en safetensors (`edit.safetensors`) | No disponible | No disponible | No disponible | Hugging Face |
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | Modelo base cuantizado IQ4_XS | No disponible (nombre 35B-A3B sin verificar) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con NInfer-all y su cargador `--lora`; los cargadores PEFT genéricos y llama.cpp esperan pares de tensores distintos y no son compatibles.
- No contiene pesos base: requiere cargar el modelo base `WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all` (o un fine-tune compatible con la misma geometría de capas y proyecciones).
- El efecto de la edición puede variar entre fine-tunes compatibles, que no han sido evaluados individualmente según el autor.
- El redondeo puede diferir respecto a fusionar la edición antes de la cuantización.
- Se recomienda partir de un modelo base sin una edición existente para evitar aplicar la edición dos veces.
- La naturaleza "uncensored" de la edición implica que el modelo puede producir contenido que el modelo base rechazaría; no se documentan salvaguardas ni evaluaciones de seguridad.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto específicas del adaptador.
- La licencia Apache 2.0 se declara en el repositorio, pero no se detallan restricciones adicionales de uso comercial más allá de las de dicha licencia.
- El repositorio tiene un tamaño de 0,0 GB y 67 descargas en el momento de la consulta; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OpenUncensored-LoRA-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla n-gram del ejemplo: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Edición original de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/blob/0b86787a3396095bc19ab2746ac58040ee53cc01/edit.safetensors
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Conversor utilizado: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openuncensored_lora.py
- Guía de adaptadores de NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/adapters.html#openuncensored-direction-adapters
- Licencia: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OpenUncensored-LoRA-NInfer-all/blob/main/LICENSE
