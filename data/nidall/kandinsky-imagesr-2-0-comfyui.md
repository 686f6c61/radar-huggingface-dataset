# NidAll/Kandinsky-ImageSR-2.0-ComfyUI

## Resumen

Kandinsky-ImageSR-2.0-ComfyUI es un repositorio de checkpoints nativos de ComfyUI derivados del modelo de superresolucion de imagen `kandinskylab/Kandinsky-ImageSR-2.0`. Lo publica el usuario NidAll y su proposito es ofrecer variantes cuantizadas y empaquetadas en un unico fichero `.safetensors` listo para cargar con el nodo personalizado ComfyUI-Kandinsky-ImageSR2 y `comfy-kitchen >= 0.2.36`.

El modelo resuelve tareas de superresolucion y mejora de imagen en modo image-to-image, con factores de escala x1 (mejora a resolucion nativa), x2 y x4, usando 26 pasos temporales precalculados. Se distribuyen tres variantes: BF16 sin perdida (7,41 GB), INT8 ConvRot-256 recomendada (3,76 GB) y W4A8 para VRAM muy baja (2,15 GB). La licencia del transformer es MIT y el VAE compatible (FLUX.1 AutoencoderKL) es Apache-2.0 y no viene incluido.

Es relevante para desarrolladores que trabajan con pipelines de generacion de imagen en ComfyUI y necesitan ejecutar superresolucion de alta calidad en GPUs de consumo, ya que la variante W4A8 cabe completamente en 4 GB de VRAM y la INT8 ofrece un equilibrio calidad/velocidad sobre Turing, Ampere, Ada, Hopper, Blackwell y ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para superresolucion de imagen (image-to-image); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a modelo de imagen) |
| Tipos de cuantizacion | BF16, INT8 ConvRot-256, W4A8 (grupo G=16, ConvRot-256) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (transformer); VAE compatible Apache-2.0 |
| Formato de pesos | safetensors (fichero unico nativo de ComfyUI) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del transformer ni los datos de entrenamiento del modelo original. Lo que si se detalla es el proceso de conversion y optimizacion aplicado sobre el checkpoint base `kandinskylab/Kandinsky-ImageSR-2.0` (revision `3dd0e6aefb1e86b2af95f01f0599195d68e610cd`).

Las optimizaciones tecnicas documentadas son: tablas de modulacion en FP32 exactas para los 26 pasos temporales (reconstruidas desde las proyecciones `visual_modulation` en FP32 de la primera release, ya que el lanzamiento upstream las entrega en BF16); fusion sin perdida de `to_qkv` (2560 -> 7680), que reduce la rotacion de activaciones ConvRot-256 y la cuantizacion dinamica INT8 de 3x a 1x por bloque con escalas FP32 por fila (y por fila mas grupo de 16 para W4A8); y preservacion intacta de capas protegidas (`visual_embeddings`, `out_layer`, `modulation_table` en FP32, `xattn_bias_table` en FP32, RMSNorm de QK y todos los sesgos). La variante BF16 es sin perdida (Rel-L2 = 0.0) y 2,31 GB mas pequena que los shards originales de Hugging Face.

## Capacidades

- Superresolucion de imagen con factores x1 (mejora a resolucion nativa), x2 y x4.
- 26 pasos temporales precalculados (requiere una version de ComfyUI-Kandinsky-ImageSR2 con soporte x1; versiones antiguas solo leen ficheros de 19 pasos).
- Pipeline image-to-image integrado en ComfyUI mediante el nodo Kandinsky ImageSR 2.0 Model + Upscale.
- Tres niveles de cuantizacion para adaptar calidad y consumo de VRAM.
- Compatibilidad con backends de atencion de ComfyUI (INT8, Sage, Flash attention).
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues (es un modelo de imagen).

## Casos de uso

- Restauracion y ampliacion de fotografias en ComfyUI: cargar la variante INT8 ConvRot-256 y aplicar x2 o x4 sobre imagenes de baja resolucion para obtener salidas de mayor calidad con un equilibrio razonable de velocidad y VRAM.
- Upscaling en equipos con 4 GB de VRAM: usar la variante W4A8 (2,15 GB) para ejecutar superresolucion completamente residente en GPUs de gama baja.
- Flujos de trabajo de produccion grafica: integrar el nodo Kandinsky ImageSR 2.0 Upscale en pipelines de ComfyUI que ya generan imagenes y necesitan un paso final de mejora a resolucion nativa (x1) sin reescalado.
- Referencia de maxima calidad: emplear la variante BF16 sin perdida cuando el objetivo es validar resultados o comparar contra las cuantizadas en entornos con VRAM suficiente.
- Procesado por lotes de imagenes: automatizar la mejora de lotes de imagenes mediante scripts que invocan ComfyUI con el modelo cargado y los pasos temporales precalculados.
- Evaluacion de cuantizacion: comparar las tres variantes (BF16, INT8, W4A8) con las metricas Rel-L2 documentadas (0.0, 0.00862 y 0.07304) para decidir el compromiso calidad/VRAM en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de pesos frente al modelo original (Weight Rel-L2):

| Variante | Tamano | Rel-L2 medio | Rel-L2 maximo |
|---|---:|---:|---:|
| BF16 (Folded + Fused-QKV) | 7,41 GB | 0.0 (sin perdida) | 0.0 |
| INT8 ConvRot-256 | 3,76 GB | 0.00862 | 0.00956 |
| W4A8 (G=16, ConvRot-256) | 2,15 GB | 0.07304 | 0.07315 |

## Requisitos de hardware

- VRAM estimada: W4A8 cabe 100% residente en GPUs de 4 GB; INT8 ConvRot-256 es la opcion recomendada para equilibrio calidad/velocidad; BF16 requiere mas VRAM (tamano de fichero 7,41 GB).
- GPUs recomendadas: la variante INT8 se indica como valida en Turing, Ampere, Ada, Hopper, Blackwell y ROCm.
- GPU de consumo: la W4A8 esta disenada para GPUs de 4 GB de VRAM; la INT8 es adecuada para GPUs de consumo con mas memoria.
- Despliegue: ComfyUI con el nodo personalizado ComfyUI-Kandinsky-ImageSR2 y `comfy-kitchen >= 0.2.36`; los ficheros van en `ComfyUI/models/diffusion_models/` y el VAE FLUX.1 (`ae.safetensors` / `ae-bf16.safetensors`) en `ComfyUI/models/vae/`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, las tres variantes del propio repositorio se diferencian asi:

| Variante | Tamano | Rel-L2 medio | Hardware recomendado |
|---|---:|---:|---|
| BF16 | 7,41 GB | 0.0 | Referencia sin perdida |
| INT8 ConvRot-256 | 3,76 GB | 0.00862 | Mejor equilibrio calidad/velocidad |
| W4A8 | 2,15 GB | 0.07304 | VRAM muy baja (4 GB) |

## Limitaciones y advertencias

- El repositorio no documenta sesgos del modelo original; al ser un modelo de imagen, los sesgos dependen del dataset de entrenamiento upstream, no detallado aqui.
- La cuantizacion W4A8 introduce una desviacion de pesos notable (Rel-L2 medio 0.07304) frente a BF16; puede afectar a la fidelidad de la salida en casos exigentes.
- Requiere una version de ComfyUI-Kandinsky-ImageSR2 con soporte x1; versiones antiguas solo leen ficheros de 19 pasos y no cargaran correctamente los de 26 pasos.
- El VAE FLUX.1 compatible no esta incluido en estos ficheros y debe descargarse por separado (licencia Apache-2.0 de Black Forest Labs).
- La licencia MIT cubre los pesos del transformer; el codigo de cuantizacion (`comfyui-native-quantizer`) es Apache-2.0 y el VAE es Apache-2.0, por lo que hay que respetar cada licencia por separado.
- El repositorio tiene 0 descargas y 27 likes en el momento de la consulta; es una conversion de terceros, no una release oficial de Kandinsky Lab.
- No hay informacion sobre idiomas, contexto ni benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NidAll/Kandinsky-ImageSR-2.0-ComfyUI
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Codigo de cuantizacion: https://github.com/NidAll/comfyui-native-quantizer
