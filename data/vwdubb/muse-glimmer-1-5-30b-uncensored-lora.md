# vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-LoRA es un adaptador PEFT de rango bajo (LoRA) publicado por el usuario vwdubb que reproduce el ajuste "abliterated" (uncensored) de Bzzimmy sobre el modelo base Meta Muse-Glimmer-1.5-30B. El adaptador modifica las proyecciones de salida de atención y MLP de las 52 capas del transformer base para reducir los rechazos del modelo sin reentrenar los pesos completos.

Es relevante porque empaqueta la edición de Bzzimmy —originalmente distribuida como vectores de dirección en un checkpoint NVFP4 de 30B— en un formato ligero (7,5 MB en float32 o 3,7 MB en GGUF F16) aplicable sobre los pesos BF16 oficiales de Meta. Esto permite reproducir exactamente la transformación `W' = W - 1.25 V V^T W` sin necesidad de cargar un checkpoint cuantizado de NVFP4.

El repositorio es de tipo `adapter` (relación con el modelo base), no un modelo independiente: requiere descargar el modelo base Muse-Glimmer-1.5-30B de Meta y aplicar el adaptador con PEFT o llama.cpp. No se dispone de información sobre arquitectura detallada, datos de entrenamiento ni benchmarks del modelo base dentro de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; edita `self_attn.o_proj` y `mlp.down_proj` en capas 0-51 |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador; el modelo base tiene 30B según su nombre) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en float32 (safetensors) y float16 (GGUF); el base puede usarse en BF16 o GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (según la model card, tanto el modelo base como la edición) |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT) y `Muse-Glimmer-1.5-30B-Uncensored-LoRA-F16.gguf` (llama.cpp) |
| Rango LoRA | 1 por tensor editado |
| `lora_alpha` | 1.25 |
| Tamano del adaptador | 7.5 MB (float32) / 3.7 MB (GGUF F16) |
| Numero de tensores editados | 104 (52 capas × 2 proyecciones) |
| Modelo base | Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse-Glimmer-1.5-30B de Meta, un transformer de 30B parámetros según la nomenclatura del repositorio. Según la model card, el adaptador edita las proyecciones de salida de atención (`self_attn.o_proj`) y de la MLP (`mlp.down_proj`) en las capas 0 a 51, con rango 1 y `lora_alpha = 1.25`. Los vectores de dirección y el factor de escala provienen del fichero `abliteration_edit_nvfp4.safetensors` de Bzzimmy, mientras que el otro factor se calculó a partir de los pesos BF16 originales de Meta.

El efecto matemático al fusionar el adaptador sobre el base BF16 es `W' = W - 1.25 V V^T W`, es decir, una proyección de abliteración de rango 1 por tensor. Aplicado sobre pesos NVFP4, la model card advierte de que pueden aparecer pequeñas diferencias por cuantización. No se especifican en la información disponible números de tokens de entrenamiento, composición de datos ni si el modelo base pasó por RLHF o DPO; el procedimiento es de edición de pesos, no de reentrenamiento supervisado.

## Capacidades

Las capacidades heredadas del modelo base no están documentadas en la información disponible. Lo que sí se puede afirmar del adaptador y su entorno:

- Aplica una edición de abliteración (uncensored) que reduce los rechazos del modelo base al generar contenido.
- Compatible con PEFT y `transformers` mediante `adapter_model.safetensors` y `adapter_config.json`.
- Compatible con `llama.cpp` mediante el adaptador GGUF F16 y la opción `--lora`, siempre sobre una GGUF del modelo base.
- Requiere el modelo base Muse-Glimmer-1.5-30B (en BF16 para PEFT o en GGUF para llama.cpp).
- No probado con entradas de imagen según la model card.
- No probado con vLLM ni con el `--adapter` de Basalt según la model card.

## Casos de uso

- Investigación sobre alineación y censura: el adaptador permite comparar el comportamiento del modelo base frente al mismo modelo con la dirección de abliteración aplicada, manteniendo fijos todos los demás factores y cargando un adaptador de 7,5 MB.
- Análisis reproducible de edición de pesos: al reproducir exactamente `W' = W - 1.25 V V^T W`, sirve para validar que la edición de Bzzimmy equivale a esta transformación sobre BF16 y estudiar su impacto en tareas de generación.
- Despliegue en `llama.cpp` sobre cuantizaciones GGUF del modelo base: los 3,7 MB del adaptador F16 permiten aplicar la edición sobre un GGUF existente con `--lora` sin recompilar ni descargar un checkpoint completo modificado.
- Evaluación de efectos secundarios de la abliteración: al poder aplicar y desaplicar el adaptador sobre el mismo checkpoint base, se puede medir el cambio en calidad, tasa de rechazo y coherencia en pipelines de evaluación automatizada.
- Experimentos académicos con modelos de 30B en entornos con GPU limitada: el adaptador permite alternar entre versión censurada y uncensored en un único despliegue sin duplicar el almacenamiento del modelo base.
- Integración en pipelines de PEFT con `transformers`: permite cargar el base en BF16 y fusionar el adaptador, útil en flujos de experimentación donde se quiere mantener un único conjunto de pesos base y varios adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No disponible la VRAM exacta del modelo base; por el nombre (30B) se puede esperar que en BF16 ronde los 60 GB de pesos más overhead de activaciones, pero este dato no está confirmado en la información proporcionada.
- El adaptador por sí solo ocupa 7,5 MB (float32) o 3,7 MB (GGUF F16) y no añade requisitos significativos de memoria.
- El requisito real de hardware viene determinado por el modelo base Muse-Glimmer-1.5-30B en BF16 (para PEFT) o por la GGUF que se elija (para `llama.cpp`).
- No se especifican GPU recomendadas, ni si cabe en consumer GPU, en la información disponible.
- Opciones de despliegue documentadas: PEFT + `transformers` y `llama.cpp` con `--lora`. No probado con vLLM ni con Basalt `--adapter`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA | Adaptador LoRA | Adaptador de rango 1 sobre 30B | No disponible | Apache 2.0 | Hugging Face (repo PEFT/GGUF) |
| Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | Checkpoint base editado en NVFP4 | 30B (según nombre) | No disponible | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base BF16 | 30B (según nombre) | No disponible | Apache 2.0 | Hugging Face |
| bartowski/Muse-Glimmer-1.5-30B-GGUF | Cuantización GGUF del base | 30B (según nombre) | No disponible | Apache 2.0 | Hugging Face |

La diferencia clave del adaptador respecto a los otros tres es su tamaño (7,5 MB / 3,7 MB) y que se aplica sobre un base existente, mientras que los demás son checkpoints completos. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base Muse-Glimmer-1.5-30B (o una GGUF del mismo) no puede ejecutarse.
- Aplicado sobre pesos NVFP4 pueden aparecer diferencias de cuantización respecto al resultado exacto sobre BF16, según advierte la model card.
- No probado con entradas de imagen, vLLM ni el `--adapter` de Basalt; estos flujos no están validados por el autor.
- El ajuste "uncensored" reduce las barreras de seguridad del modelo base; en producción conviene evaluar contenido sensible generado y aplicar filtros externos.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto efectiva ni riesgo de alucinación específicos de este adaptador en la documentación proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-29: no hay evidencia comunitaria de uso ni validación independiente.
- La licencia Apache 2.0 se indica en la model card, pero el campo de licencia del repositorio figura como no disponible; conviene revisar la card y el repo del base antes de uso comercial.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA
- Modelo base editado (NVFP4 Uncensored, Bzzimmy): https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Modelo base original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base (bartowski): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Adaptador safetensors (float32): https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA/resolve/main/adapter_model.safetensors?download=true
- Configuración PEFT: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA/resolve/main/adapter_config.json?download=true
- Adaptador GGUF F16: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-LoRA/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-LoRA-F16.gguf?download=true
