# vwdubb/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA

## Resumen

Muse-Glimmer-1.5-30B-OpenUncensored-LoRA es un adaptador PEFT de tipo LoRA de rango 1 que reproduce el ajuste de abliteración de OpenUncensored sobre el modelo base Muse-Glimmer-1.5-30B de Meta. Lo publica el usuario vwdubb en Hugging Face y su función es permitir aplicar la edición de direcciones de OpenUncensored como adaptador ligero (7,5 MB en float32, 3,7 MB en float16 GGUF) en lugar de distribuir pesos completos modificados.

El modelo resuelve un problema de distribución y composición: la edición original de OpenUncensored se empaqueta aquí como LoRA para poder superponerla al modelo base sin reescribir sus pesos, y así usarla tanto desde PEFT/transformers como desde llama.cpp. Por su naturaleza, su relevancia no está en la arquitectura sino en la portabilidad de una modificación de comportamiento (eliminación de rechazos) sobre un modelo de 30B.

Toda la información disponible proviene de la model card del repositorio; no hay pipeline, licencia ni idiomas declarados en los metadatos de Hugging Face, y el repositorio no presenta descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de 52 capas (capas 0-51); el modelo base no se especifica en la información disponible |
| Parametros totales | No disponible (el recuento de parámetros del adaptador está marcado como no verificado; no se infiere a partir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en float32 (safetensors) y float16 (GGUF); la card advierte de diferencias de nivel de cuantización si se aplica a una base NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | No declarada en los metadatos; la card indica que el modelo base y la edición son Apache 2.0 |
| Formato de pesos | adapter_model.safetensors + adapter_config.json (PEFT/transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es una edición de rango 1 por tensor, con `lora_alpha = 1.0`, aplicada sobre las 104 proyecciones de salida de atención y MLP de las capas 0-51: `self_attn.o_proj` y `mlp.down_proj`. No es un LoRA entrenado con datos: uno de los factores proviene de los vectores de dirección por escritor de `abliteration_edit.safetensors` de OpenUncensored y el otro se calcula a partir de los pesos BF16 del modelo base de Meta.

La construcción garantiza que, fusionado sobre la base BF16, el resultado reproduce exactamente la expresión `W' = W - V V^T W`, es decir, la sustracción de la dirección de abliteración del peso original. Por tanto, el comportamiento del adaptador equivale al de la edición original de OpenUncensored y no se ha realizado ningún entrenamiento adicional, RLHF ni DPO por parte del empaquetador. La card no documenta los datos de entrenamiento del modelo base ni la composición de su dataset.

## Capacidades

- Reproduce el comportamiento del modelo editado OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored al aplicarse sobre el modelo base.
- Compatible con PEFT y transformers (pesos en float32) y con llama.cpp (GGUF float16 cargado con `--lora` sobre un GGUF de la base).
- Preserva las capacidades heredadas del base Muse-Glimmer-1.5-30B, que no se detallan en la información disponible.
- No se ha probado con entradas de imagen, vLLM ni la opción `--adapter` de Basalt, según la propia card.
- No hay información disponible sobre tool calling, razonamiento multi-paso, modo thinking o capacidades multilingües.

## Casos de uso

- Aplicación de la edición sin redistribuir pesos completos: en pipelines de transformers se carga el base Muse-Glimmer-1.5-30B y se añade el adaptador de 7,5 MB con PEFT, reduciendo el almacenamiento y el ancho de banda de artefactos.
- Despliegue con llama.cpp: se carga un GGUF del base (por ejemplo el de bartowski) y se superpone el GGUF de 3,7 MB con `--lora`, lo que permite obtener el comportamiento editado en entornos de inferencia en local.
- Investigación sobre abliteración: el adaptador permite reproducir exactamente la sustracción `W - V V^T W` en BF16, lo que resulta útil para validar o comparar que la LoRA reconstruye la edición original.
- Comparación de comportamiento con y sin edición: al ser un adaptador desacoplable, se puede conmutar entre el base y la versión editada sobre la misma instalación para evaluar cambios en los índices de rechazo.
- Control de versiones y trazabilidad: el adaptador es un artefacto pequeño y separable, lo que facilita auditorías sobre qué dirección de edición se aplicó y con qué factor se construyó.
- Integración en entornos con cuantización mixta: la card advierte que en bases NVFP4 aparecen diferencias de nivel de cuantización, por lo que es aplicable en esas configuraciones con verificación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 7,5 MB (float32) o 3,7 MB (GGUF float16); el requisito real lo determina el modelo base Muse-Glimmer-1.5-30B.
- La información disponible no incluye datos de VRAM, GPU recomendadas, latencia ni throughput para la inferencia del base.
- No se indica si el conjunto cabe en GPU de consumo; el tamaño nominal del base (30B) sugiere que requeriría cuantización para GPU de consumo, pero no se dispone de cifras verificadas.
- Opciones de despliegue indicadas: PEFT/transformers, llama.cpp con `--lora`. vLLM y `--adapter` de Basalt se indican como no probados.
- No hay información disponible sobre decodificación especulativa ni aceleración adicional.

## Comparativa con modelos similares

No disponemos de datos suficientes para comparar con alternativas de la misma categoría (adaptadores LoRA de abliteración sobre modelos de ~30B), ya que no se han aportado especificaciones de modelos comparables.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OpenUncensored-LoRA | LoRA rango 1 | No disponible (sin verificar) | No disponible | No declarada (base y edición Apache 2.0) | Reproduce la edición de OpenUncensored |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Pesos completos editados | No disponible | No disponible | Apache 2.0 (según la card) | Modelo original editado |
| Muse-Glimmer-1.5-30B (base) | Modelo base | 30B (por denominación) | No disponible | No disponible | Base de Meta |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos |

## Limitaciones y advertencias

- Los metadatos de Hugging Face no declaran licencia ni idiomas; la card atribuye Apache 2.0 a la base y a la edición, pero no se ha verificado en el repositorio.
- El adaptador depende por completo del modelo base Muse-Glimmer-1.5-30B y de la compatibilidad de versiones; no es un modelo autónomo.
- La edición elimina los rechazos del base; el uso indebido del modelo recae en el usuario y debe evaluarse según la normativa aplicable.
- No hay tests documentados con imágenes, vLLM ni Basalt `--adapter`; integrar en esos entornos requiere validación previa.
- Aplicado sobre bases cuantizadas NVFP4 se esperan diferencias de nivel de cuantización respecto al resultado en BF16.
- El repositorio no presenta descargas ni interacciones, por lo que el nivel de mantenimiento y soporte es desconocido.
- No hay información sobre sesgos, alucinaciones ni limitaciones de contexto del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA
- Modelo editado original: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Adapter safetensors: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA/resolve/main/adapter_model.safetensors
- Configuración del adaptador: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA/resolve/main/adapter_config.json
- Adaptador GGUF: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA/resolve/main/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-F16.gguf
