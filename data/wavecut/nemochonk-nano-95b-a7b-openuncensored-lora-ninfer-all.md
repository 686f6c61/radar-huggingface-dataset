# WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all es un adaptador LoRA de tipo "direction" de 1,85 MB publicado por WaveCut sobre el modelo base WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all, una variante de Mistral 5 Nano (NemoChonk 95B-A7B Preview). Su funcion es aplicar una edicion de "abliteration" (eliminacion de direcciones de rechazo) que puede activarse o desactivarse por peticion sin recargar el modelo, gracias al soporte de `ninfer.direction` del motor NInfer-all.

El adaptador no contiene pesos base: almacena columnas de base FP32 y factores de fuerza que el motor aplica como una resta proyectada sobre las salidas de los mixers y las FFN. La edicion v2 elimina tres direcciones con fuerza 1,15 en los bloques 8 a 35, cubriendo 28 mixers y las 22 salidas FFN de ese rango, incluida la rama enrutada. Es relevante porque permite alternar el comportamiento "uncensored" en tiempo de inferencia con una sola GGUF compatible, sin reconvertir ni duplicar el modelo.

El modelo esta orientado a despliegues con NInfer-all, un runtime especializado que mantiene los expertos enrutados en memoria de host (unos 45 GiB en la configuracion de ejemplo con contexto de 2.048 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de direccion (direction GGUF) sobre un modelo base tipo MoE; la arquitectura exacta del base no esta disponible |
| Parametros totales | No disponible (el adaptador pesa 1,85 MB; el nombre del base indica 95B, dato sin verificar) |
| Parametros activos | No disponible (el nombre del base indica A7B, dato sin verificar) |
| Longitud de contexto | No disponible para el adaptador; el ejemplo de la model card usa 2.048 tokens |
| Tipos de cuantizacion | El adaptador almacena columnas de base FP32 y factores de fuerza; el base de referencia usa MXFP4 |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (adaptador de direccion NInfer-all) |

## Arquitectura y entrenamiento

El adaptador es una edicion de abliteration extraida de `abliteration_edit.safetensors` de OpenUncensored y convertida con el conversor `openuncensored_lora.py` de NInfer-all. En lugar de pares de tensores LoRA convencionales, la GGUF almacena columnas de base en FP32 y factores de fuerza: para una salida `y` del escritor, cada columna `b` contribuye con una resta `scale × strength × b × (bᵀ y)` calculada sobre la `y` original. La edicion v2 aplica fuerza 1,15 sobre tres direcciones en los bloques 8 a 35, abarcando 28 mixers y las 22 salidas FFN del rango, incluida la rama enrutada.

El adaptador esta disenado especificamente para el motor NInfer-all y su cargador `--lora`; no es compatible con cargadores PEFT genericos ni con llama.cpp, que esperan otros pares de tensores. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Edicion de comportamiento "uncensored" aplicable o desactivable por peticion mediante el campo `lora` del cuerpo de la peticion.
- Escalado parcial de la edicion: por ejemplo, `{"id": 0, "scale": 0.5}` aplica la mitad de las fuerzas originales.
- Compatibilidad con cualquier fine-tune del modelo base que comparta geometria de capas y proyecciones y que NInfer-all pueda cargar, sin reconversion por cuantizacion o fine-tune distinto.
- Introspeccion del estado de los adaptadores mediante `GET /lora-adapters` y la cabecera HTTP `X-NInfer-LoRA`, tambien en respuestas en streaming.
- Capacidades de generacion, razonamiento, codigo o multilingues: no disponibles (dependen del modelo base, no documentadas en la informacion proporcionada).

## Casos de uso

- Alternar el comportamiento del modelo por peticion en produccion: con un unico servidor NInfer-all, enviar `"lora": []` para desactivar la edicion en consultas sensibles y omitir el campo para aplicar la edicion completa en el resto, sin recargar pesos.
- Ajuste fino del grado de edicion: usar escalas intermedias como `0.5` para reducir la intensidad de la abliteration en dominios donde se quiere un equilibrio entre permisividad y adherencia a politicas.
- Evaluacion comparativa de la edicion: servir el mismo modelo base con y sin adaptador para medir diferencias de comportamiento, util en investigacion sobre abliteration y seguridad de modelos.
- Despliegue de un unico artefacto GGUF para varios fine-tunes: al aplicar la proyeccion sobre las salidas del modelo actual, el adaptador sirve para distintas cuantizaciones o fine-tunes compatibles sin conversion adicional.
- Servicios de generacion creativa o roleplay sin filtros: la edicion elimina direcciones de rechazo en los bloques 8 a 35, lo que reduce las negativas del modelo en ese tipo de tareas.
- Integracion en pipelines con auditoria: la cabecera `X-NInfer-LoRA` permite registrar en logs que adaptadores y escalas estuvieron activos en cada respuesta, incluidos streams.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte que el efecto de la edicion puede variar y que los fine-tunes individuales no han sido evaluados.

## Requisitos de hardware

- VRAM: no disponible para el adaptador (1,85 MB); el modelo base de referencia mantiene los expertos enrutados en memoria de host, unos 45 GiB en la configuracion de ejemplo con contexto de 2.048 tokens y drafting desactivado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no disponible.
- Despliegue: exclusivamente con NInfer-all (binario `ninfer-serve` con soporte de `ninfer.direction` y cargador `--lora`); no es compatible con PEFT generico ni con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Motor |
|---|---|---|---|---|---|
| WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all | Adaptador de direccion (abliteration) | 1,85 MB | No disponible | mistral-5-ecosystem-open-weight-license | NInfer-all |
| WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all | Modelo base | No disponible (nombre indica 95B-A7B) | No disponible | No disponible | NInfer-all |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | Edicion de abliteration en safetensors | No disponible | No disponible | No disponible | PEFT/generico |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador requiere NInfer-all con soporte de `ninfer.direction`; los cargadores PEFT y llama.cpp no son compatibles porque esperan otros pares de tensores.
- El redondeo puede diferir respecto a fusionar la edicion antes de cuantizar.
- La edicion esta dirigida solo a "Nano" y su efecto puede variar segun el fine-tune; los fine-tunes individuales no han sido evaluados.
- Se recomienda partir de un modelo base sin una edicion existente para evitar aplicar la edicion dos veces.
- La licencia es `mistral-5-ecosystem-open-weight-license` (license: other); las restricciones concretas de uso comercial no estan detalladas en la informacion proporcionada.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado; la eliminacion de direcciones de rechazo puede aumentar respuestas no deseadas en produccion.
- El alcance del recuento de parametros del nombre del base no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Conversor `openuncensored_lora.py`: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openuncensored_lora.py
- Guia de adaptadores: https://iamwavecut.github.io/ninfer-all/docs/adapters.html#openuncensored-direction-adapters
- Licencia: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all/blob/main/LICENSE.md
- Edicion original OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/blob/a9a8737274d631c15ac299a433ce5ef3253b661c/abliteration_edit.safetensors
