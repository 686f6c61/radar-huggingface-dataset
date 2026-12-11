# theunlikely/ForceEdit-ComfyUI

## Resumen

ForceEdit-ComfyUI es un repositorio de LoRAs de edición de imagen del proyecto ForceEdit, redistribuidos por el usuario theunlikely en formato compatible con ComfyUI. No se trata de un modelo nuevo, sino de una conversión de los LoRAs Debiased Self-Forcing (DSF) originales de ming0531/ForceEdit, recodificados con los nombres de capa propios de ComfyUI para que el nodo LoraLoaderModelOnly pueda cargarlos. Los originales se entrenaron con nombres de capa de diffusers, que el cargador de ComfyUI no mapea correctamente en backbones como flux-3, Fibo 2.0, JoyAI o SenseNova.

El paquete cubre diez LoRAs, uno por cada backbone de edición de imagen soportado: FLUX.2-klein-4B, FLUX.2-klein-9B, flux-3-image-klein, FLUX.1-Kontext-dev, Fibo-2.0-edit-turbo, Qwen-Image-Edit-2511, Qwen-Image-2.1-Turbo, JoyAI-Image-Edit, SenseNova-U1.5-8B-MoT y SenseNova-U1.6-8B-MoT. La técnica ForceEdit está orientada a edición multi-turno de imágenes, es decir, aplicar instrucciones encadenadas sobre una imagen sin degradar la fidelidad en cada paso.

La relevancia de este repositorio es práctica: elimina la fricción de integrar los LoRAs de ForceEdit en flujos de ComfyUI, verificando capa por capa que las actualizaciones de pesos coinciden con el original. El repositorio pesa 0,8 GB y se distribuye bajo licencia Apache-2.0, aunque cada backbone conserva su licencia propia, algunas de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre backbones de difusion para edicion de imagen |
| Parametros totales | no disponible (depende del backbone; los LoRAs son adaptadores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | pesos almacenados en bfloat16 (originales SenseNova en float32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (LoRAs); cada backbone mantiene su licencia propia |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los archivos son LoRAs de rango 16 en su mayoria. Durante la conversion se fusionan proyecciones que ComfyUI almacena juntas (por ejemplo query, key y value como un unico peso `qkv`): en esas capas las matrices A se concatenan y B se construye en bloque diagonal, de modo que B·A reproduce cada actualizacion original en sus propias filas. Eso eleva el rango de esas capas de 16 a 48 (o 32 cuando se fusionan dos proyecciones), mientras el resto conserva el rango 16 original.

Los LoRAs originales provienen del metodo Debiased Self-Forcing (DSF) de ForceEdit, orientado a edicion multi-turno. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La conversion lee el layout de capas de cada backbone desde la cabecera del checkpoint de ComfyUI (sin necesidad de los pesos) y verifica que las actualizaciones calculadas por ComfyUI coincidan con las del original. La unica excepcion es SenseNova, cuyos originales en float32 se almacenan en bfloat16, con una diferencia de como maximo el 0,4 % de la actualizacion mas grande.

## Capacidades

- Edicion de imagen guiada por instrucciones (image-to-image) sobre el backbone correspondiente.
- Edicion multi-turno: aplicacion encadenada de instrucciones sin reentrenar el backbone.
- Compatibilidad con el nodo LoraLoaderModelOnly de ComfyUI.
- Integracion con el flujo Progressive Anchor Blending mediante el node pack ComfyUI-ForceEdit.
- Soporte para diez backbones distintos de edicion de imagen (FLUX, Qwen, Fibo, JoyAI, SenseNova).
- Metadatos embebidos en cada safetensors: fuerza recomendada (`forceedit.recommended_strength`), archivo origen y revision.
- No incluye capacidades de texto, codigo, vision general ni tool calling: es exclusivamente un adaptador de edicion de imagen.

## Casos de uso

- Edicion iterativa de imagenes en ComfyUI: cargar el backbone adecuado, aplicar el LoRA con la fuerza recomendada y encadenar varias instrucciones de edicion sobre una misma imagen, aprovechando la naturaleza multi-turno de ForceEdit.
- Migracion de flujos existentes de ForceEdit a ComfyUI: sustituir los LoRAs originales de diffusers por estos archivos sin reescribir los grafos, ya que usan los nombres de capa nativos de ComfyUI.
- Prototipado rapido de pipelines de edicion: usar FLUX.2-klein-4B o Qwen-Image-Edit-2511 (licencia Apache-2.0) para experimentar con edicion multi-turno en entornos de investigacion.
- Produccion con backbones comerciales: desplegar sobre FLUX.2-klein-9B o flux-3-image-klein cuando el caso de uso encaje con sus licencias (no comercial o Kommunity), verificando previamente los terminos.
- Evaluacion comparativa de backbones: al existir un LoRA equivalente por backbone, se puede medir el mismo metodo de edicion sobre distintas bases y comparar fidelidad y coste.
- Integracion en herramientas de diseno asistido: usar el node pack ComfyUI-ForceEdit con Progressive Anchor Blending para mantener anclas visuales entre pasos de edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende enteramente del backbone cargado (por ejemplo, un backbone de 4B o 9B de parametros condiciona el consumo, no el LoRA).
- Los LoRAs son adaptadores ligeros; el repositorio completo pesa 0,8 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del backbone y su cuantizacion.
- Despliegue: ComfyUI con UNETLoader (o CheckpointLoaderSimple para SenseNova) mas LoraLoaderModelOnly; el node pack ComfyUI-ForceEdit (tambien en Comfy Registry como `comfyui-forceedit`) aporta flujos de ejemplo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbones cubiertos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit-ComfyUI (este repo) | LoRAs convertidos para ComfyUI | 10 backbones (FLUX, Qwen, Fibo, JoyAI, SenseNova) | safetensors (nombres de capa ComfyUI) | Apache-2.0 (LoRAs) | Hugging Face, 0 descargas, 0 likes |
| ming0531/ForceEdit | LoRAs originales | Backbones con nombres de capa diffusers | safetensors (diffusers) | Apache-2.0 | Hugging Face |
| LoRAs nativos de cada backbone | Adaptadores especificos | Un solo backbone | variable | segun backbone | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el backbone correspondiente; sin el, los LoRAs no hacen nada.
- Licencias heterogeneas: FLUX.2-klein-9B (FLUX Non-Commercial), flux-3-image-klein (FLUX Kommunity), FLUX.1-Kontext-dev (dev Non-Commercial) y Fibo-2.0-edit-turbo (CC BY-NC 4.0) restringen el uso comercial. Revisar cada licencia antes de desplegar.
- Qwen-Image-2.1-Turbo usa Qwen Research License, con posibles restricciones adicionales.
- La conversion de SenseNova introduce una perdida de precision (float32 a bfloat16, hasta 0,4 % de la actualizacion mayor).
- SenseNova requiere ademas su propio LoRA de 8 pasos (`sensenova_u1.6_8b_mot_8step_lora_bf16.safetensors`) aplicado antes que este.
- El LoRA de GLM-Image de ForceEdit no esta incluido porque ComfyUI no puede cargar GLM-Image.
- Riesgo de sesgos y alucinacion visual: no documentado en la informacion disponible; aplican los del backbone subyacente.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.
- Se debe citar el paper de ForceEdit si se usan estos LoRAs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theunlikely/ForceEdit-ComfyUI
- LoRAs originales de ForceEdit: https://huggingface.co/ming0531/ForceEdit
- Node pack ComfyUI-ForceEdit: https://github.com/drphero/ComfyUI-ForceEdit
- Script de conversion: https://github.com/drphero/ComfyUI-ForceEdit/blob/main/scripts/convert_loras.py
- Citacion del paper ForceEdit: https://github.com/ming053l/ForceEdit#citation
- LoRA de 8 pasos de SenseNova: https://huggingface.co/Comfy-Org/SenseNova-U1/blob/main/loras/sensenova_u1.6_8b_mot_8step_lora_bf16.safetensors
