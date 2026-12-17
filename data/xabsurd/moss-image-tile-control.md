# Xabsurd/MOSS-Image-Tile-Control

## Resumen

MOSS-Image-Tile-Control es un adaptador de control de tipo LLLite (una variante de ControlNet/adaptador de control por píxel) desarrollado por el usuario Xabsurd para la familia de modelos de difusión MOSS-Image de OpenMOSS-Team. Su función concreta es guiar la generación de detalle fino en tareas de reescalado y restauración de imagen: se le alimenta una referencia RGB (por ejemplo, un reescalado con Lanczos) y el adaptador condiciona al modelo base MOSS-Image-SFT para que reconstruya texturas, bordes y microdetalle coherentes con esa referencia.

La versión publicada, V1, es el resultado de cuatro iteraciones de diseño y se presenta como la opción recomendada por el autor para refinamiento de detalle y restauración. Se distribuye como un único archivo safetensors de aproximadamente 0,6 GB, pensado para integrarse en ComfyUI mediante los nodos personalizados ComfyUI-MOSS-LLLite, sobre un pipeline de image-to-image con MOSS-Image-SFT como modelo base.

Su relevancia práctica radica en que resuelve un problema habitual en pipelines de superresolución: los reescalados clásicos (Lanczos, bicúbico) generan imágenes grandes pero blandas, y este adaptador permite que el modelo de difusión añada detalle realista manteniendo la composición y el sujeto de la referencia. La licencia es de solo investigación no comercial, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de control LLLite (tipo ControlNet) sobre modelo de difusión MOSS-Image; librería diffusion-single-file |
| Parametros totales | No disponible (peso del adaptador: 0,6 GB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; resolución de salida alineada a rejilla de 16 píxeles) |
| Tipos de cuantizacion | No disponible para el adaptador; los ejemplos usan MOSS-Image-SFT en INT8/ConvRot y Qwen3.5-9B en BF16 |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | non-commercial-research-only (other) |
| Formato de pesos | safetensors (archivo único, `MOSS-LLLite-Tile-V1.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un módulo LLLite acoplado a MOSS-Image-SFT. LLLite es una familia de adaptadores de control que inyectan información condicional por píxel en las capas del modelo de difusión, de forma análoga a ControlNet pero con un diseño más ligero orientado a la preservación de estructura. En este caso la señal de control es la propia imagen RGB de referencia, que se reescala a las dimensiones de muestreo y se conecta a la entrada `IMAGE` del nodo de aplicación.

El pipeline de inferencia documentado combina MOSS-Image-SFT (INT8/ConvRot), el codificador de texto Qwen3.5-9B en BF16, el VAE de Flux2 y un LoRA de aceleración separado (Coffmeteor-sft-15step-cfg3, fuerza 1.0). El muestreo de referencia usa Euler con programador SGM uniform, 15 pasos, CFG 5, denoise 1 y shift 3. El adaptador se aplica con `strength` entre 0,5 y 1,0, `start_percent` 0,0 y `end_percent` 1,0; con `strength = 0` el nodo devuelve el modelo de entrada sin modificar. No se han publicado detalles sobre el dataset de entrenamiento, el número de pasos de entrenamiento ni si hubo etapas de ajuste fino específicas.

## Capacidades

- Superresolución y reescalado guiado: ampliaciones de 4× y 5× documentadas (por ejemplo, 550 × 366 → 2192 × 1456; 400 × 300 → 2000 × 1488).
- Restauración de imagen degradada: reconstrucción de detalle a partir de entradas reducidas al 10 % y reescaladas después.
- Refinamiento de texturas y bordes manteniendo composición, sujeto y color de la referencia RGB.
- Control opcional de color mediante Color Match y Color Guide (no usados en los ejemplos de referencia).
- Integración nativa en ComfyUI mediante los nodos Load MOSS-LLLite y Apply MOSS-LLLite (API de nodos V3).
- Compatibilidad con workflows de image-to-image sobre MOSS-Image-SFT con VAE de Flux2.
- Ajuste fino del grado de fidelidad a la fuente mediante el parámetro `strength` (0,0–1,0) y la ventana de activación (`start_percent`/`end_percent`).
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes: es exclusivamente un modelo de imagen.

## Casos de uso

- Superresolución de ilustraciones y renders: ampliar una imagen generada a 4× con Lanczos y pasar el resultado por el adaptador para recuperar detalle en pelo, ojos y texturas sin alterar la composición original.
- Restauración de fotografías de baja resolución: reducir una foto al 10 %, reescalarla 5× y usar el adaptador para reconstruir grano, bordes y superficies (documentado con fotos de gato y de hierba).
- Upstream de pipelines de impresión: generar versiones de alta resolución (2000 px o más) de imágenes de catálogo o producto manteniendo la referencia de color y forma.
- Limpieza de artefactos de compresión y reescalado: sustituir bordes blandos y halos de Lanczos por detalle sintetizado coherente con la estructura de la referencia.
- Flujos de trabajo en ComfyUI para artistas técnicos: encadenar el adaptador tras un nodo de upscale y antes del sampler, ajustando `strength` según cuánta estructura de la fuente se quiera conservar.
- Evaluación académica de adaptadores de control: comparar LLLite frente a LoRA (versión beta2) en tareas de preservación estructural y fidelidad de color.
- Prototipado de restauración de material de archivo: recuperar nitidez en escaneos o capturas degradadas antes de un proceso de catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparativas visuales antes/después (gato volador, gato con jetpack, foto de hierba, foto de gato) con ajustes fijos (15 pasos, Tile strength 1.0, sin Color Match ni sharpening), pero no métricas cuantitativas como PSNR, SSIM o LPIPS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador pesa 0,6 GB, pero la inferencia requiere cargar MOSS-Image-SFT (INT8/ConvRot), Qwen3.5-9B en BF16 y el VAE de Flux2, lo que domina el consumo.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del codificador de texto (9B en BF16) y el modelo de difusión, se espera necesidad de GPU de gama alta con VRAM amplia, aunque no se especifica modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Despliegue: ComfyUI con nodos ComfyUI-MOSS-LLLite (instalación vía ComfyUI Manager o clonado de `https://github.com/Xabsurd/ComfyUI-MOSS-LLLite.git`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusión.
- Latencia y throughput: no disponibles. Los ejemplos usan 15 pasos con CFG 5 y un LoRA de aceleración de 15 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOSS-Image-Tile-Control V1 (LLLite) | Adaptador de control para difusión | No disponible (0,6 GB) | No aplica | Sin métricas publicadas; comparativas visuales | No comercial, solo investigación | Hugging Face, ComfyUI |
| MOSS-Image-Tile-Control beta2 (LoRA) | LoRA | No disponible | No aplica | Preservación fuerte, ediciones mínimas según el autor | No comercial, solo investigación | Hugging Face |
| ControlNet Tile (familia SD) | Adaptador de control | No disponible | No aplica | Ampliamente usado en upscaling con SD | Varía según versión | Hugging Face, ComfyUI |

No se dispone de datos cuantitativos para establecer una comparación de rendimiento entre estas opciones; la única comparación disponible es cualitativa y procede del propio autor.

## Limitaciones y advertencias

- Licencia non-commercial-research-only: prohibido el uso comercial sin permiso; revisar `LICENSE.md` antes de integrarlo en productos.
- Dependencia estricta de MOSS-Image-SFT y de los nodos ComfyUI-MOSS-LLLite; no es un modelo autónomo.
- Requiere una versión reciente de ComfyUI con soporte nativo de MOSS-Image, Anima LLLite y la API de nodos V3.
- Riesgo de alucinación de detalle: al ser un modelo generativo, puede inventar texturas o rasgos que no estaban en la fuente, especialmente con `strength` alto.
- Sesgos y composición del dataset de entrenamiento: no documentados.
- Idioma: etiqueta `en`; no hay información sobre el comportamiento con prompts en otros idiomas.
- Las dimensiones de salida deben alinearse a la rejilla de 16 píxeles del modelo.
- Si se tenía instalado el antiguo directorio `ComfyUI-Moss-Tile-Control`, debe eliminarse para evitar IDs de nodo duplicados.
- No hay métricas objetivas publicadas que permitan validar la calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xabsurd/MOSS-Image-Tile-Control
- Pesos V1: https://huggingface.co/Xabsurd/MOSS-Image-Tile-Control/resolve/main/V1/MOSS-LLLite-Tile-V1.safetensors
- Nodos ComfyUI: https://github.com/Xabsurd/ComfyUI-MOSS-LLLite
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Licencia: https://huggingface.co/Xabsurd/MOSS-Image-Tile-Control/blob/main/LICENSE.md
- Ejemplos e instrucciones: https://huggingface.co/Xabsurd/MOSS-Image-Tile-Control/tree/main/examples/v1
- Imagen de muestra: https://huggingface.co/Xabsurd/MOSS-Image-Tile-Control/resolve/main/examples/v1/gallery/moss-tile-v1-share.jpg
