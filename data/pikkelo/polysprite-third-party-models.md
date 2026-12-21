# pikkelo/polysprite-third-party-models

## Resumen

`pikkelo/polysprite-third-party-models` no es un modelo entrenado por su autor, sino un repositorio de distribucion que agrupa cuantizaciones GGUF Q8_0, conversiones a fp16 y ONNX, y un LoRA de terceros, empaquetados para su uso con Polysprite, una herramienta de generacion de activos graficos y animaciones 3D/2D. El autor (`pikkelo`) actua como agregador: todos los derechos permanecen en los titulares originales de cada modelo upstream y cada archivo conserva su licencia de origen.

El repositorio cubre tres pipelines diferenciados: generacion de imagen con Anima Turbo v1.1 (junto con su text encoder Qwen3 0.6B Base y un ControlNet VACE de profundidad), generacion de malla 3D con Hunyuan3D-2 Paint v2.0 Turbo y Hunyuan3D-2mini Turbo Shape, y generacion de movimiento con UniMate v3 en formato ONNX. El tamano total del repositorio es de 8,6 GB.

Su relevancia es de infraestructura mas que de investigacion: permite ejecutar modelos de terceros de imagen, 3D y movimiento en formatos cuantizados (Q8_0 GGUF) y ONNX listos para consumir, con checksums SHA-256 publicados, lo que facilita la reproducibilidad y la integracion en pipelines locales. No hay parametros propios, ni model card de rendimiento, ni benchmarks: es un contenedor de artefactos con avisos legales detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio agregador de artefactos de terceros: UNet/DiT de difusion, transformer de texto, DINOv2, VAE, flow-matching de movimiento) |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (capas lineales a 8 bits), fp16 safetensors, ONNX fp16 (opset 17) |
| Idiomas soportados | No disponible |
| Licencia | `other` en el repo; por archivo: CircleStone NCL v1.2, NVIDIA Open Model License, Apache-2.0, Tencent Hunyuan 3D 2.0 Community License, CC BY-NC 4.0, permisos de listado de Civitai |
| Formato de pesos | GGUF, safetensors (fp16), ONNX (fp16) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los artefactos proceden de modelos upstream de distinta naturaleza. Anima Turbo v1.1 y su ControlNet VACE Depth son modelos de difusion para imagen construidos sobre NVIDIA Cosmos; el text encoder asociado es Qwen3 0.6B Base, un transformer de texto de Alibaba Cloud bajo Apache-2.0. Hunyuan3D-2 Paint v2.0 Turbo aporta un UNet de difusion para texturizado y un VAE en fp16; Hunyuan3D-2mini Turbo Shape aporta un pipeline de forma compuesto por un acondicionador de imagen DINOv2-giant a 1022 px, un DiT turbo y un ShapeVAE decoder, convertidos desde el export ONNX `creador/hunyuan3d-2mini-turbo-onnx` a GGUF con capas lineales Q8_0 mediante el script `scripts/squeeze_models.py` de Polysprite. UniMate v3 es un paso de flow-matching para movimiento, exportado a ONNX opset 17 en fp16 con batch y numero de joints dinamicos, acompanado de un `stats.json` con estadisticas de normalizacion del dataset.

La innovacion tecnica del repositorio es la conversion y cuantizacion: pasar modelos de difusion y de forma a GGUF Q8_0 y a ONNX fp16 para reducir huella en disco y memoria, manteniendo integridad verificable mediante `SHA256SUMS.txt`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, porque corresponden a los modelos upstream y no se reproducen aqui.

## Capacidades

- Generacion de imagen a partir de texto mediante Anima Turbo v1.1 (Q8_0 GGUF, 2,09 GiB).
- Control de profundidad sobre la generacion de imagen con Anima VACE Depth ControlNet (Q8_0 GGUF, 302,1 MiB).
- Ajuste de iluminacion y oscuridad mediante el LoRA `Dark_Slider_Anima` (12,3 MiB, safetensors), sin modificar respecto al listado original.
- Codificacion de texto para el pipeline de Anima mediante Qwen3 0.6B Base en Q8_0 GGUF (604,2 MiB).
- Texturizado de mallas 3D con Hunyuan3D-2 Paint v2.0 Turbo: UNet de difusion en Q8_0 GGUF y VAE en fp16 safetensors.
- Generacion de forma 3D desde imagen con Hunyuan3D-2mini Turbo: acondicionador DINOv2-giant (1,16 GiB), DiT turbo (582,8 MiB) y ShapeVAE decoder (207,9 MiB), todos en Q8_0 GGUF.
- Generacion de movimiento con UniMate v3 en ONNX fp16 con batch y joints dinamicos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue, ya que no son modelos de proposito general.

## Casos de uso

- Generacion de sprites y activos 2D para videojuegos: Anima Turbo v1.1 en Q8_0 permite producir imagenes en local con un peso de 2,09 GiB, adecuado para iterar variaciones de personajes y objetos dentro de un pipeline de assets.
- Control de composicion por profundidad: el ControlNet VACE Depth (302,1 MiB) se usa junto a Anima para fijar la estructura espacial de una escena antes de generar el render final, util en fondos y escenarios con perspectiva controlada.
- Ajuste de ambiente sin reentrenar: el LoRA `Dark_Slider_Anima` aplica un deslizador de iluminacion/oscuridad sobre Anima, lo que permite generar variantes dia/noche de un mismo asset sin cambiar el prompt base.
- Texturizado de modelos 3D: Hunyuan3D-2 Paint v2.0 Turbo recibe una malla y genera su textura; el UNet en Q8_0 (2,80 GiB) y el VAE en fp16 (159,7 MiB) reducen el coste de memoria frente a los pesos originales.
- Generacion de malla 3D desde una imagen de referencia: el pipeline Hunyuan3D-2mini Turbo Shape (DINOv2 + DiT + ShapeVAE, ~1,95 GiB en Q8_0) produce geometria a partir de una imagen, util para prototipado rapido de props.
- Animacion de personajes: UniMate v3 en ONNX fp16 (142,2 MiB) con batch y joints dinamicos se integra en runtimes ONNX para generar secuencias de movimiento en tiempo de ejecucion, con `stats.json` para desnormalizar las salidas.
- Empaquetado reproducible para despliegue: los checksums SHA-256 permiten verificar cada artefacto en un pipeline de CI antes de cargarlo en Polysprite, evitando pesos corruptos o sustituidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El autor advierte explicitamente de que no debe inferirse tamano de pesos ni VRAM a partir del recuento de parametros sin verificar. Como referencia de disco, los artefactos Q8_0 van de 207,9 MiB (ShapeVAE) a 2,80 GiB (UNet de Paint), y el repositorio completo ocupa 8,6 GB.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no hay datos publicados de memoria pico por pipeline.
- Opciones de despliegue: Polysprite (herramienta de destino declarada), runtimes GGUF compatibles con los artefactos Q8_0, y runtime ONNX para UniMate v3 (opset 17, fp16). No se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje de proposito general.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Anima Turbo v1.1 original | Hunyuan3D-2mini original |
|---|---|---|---|
| Naturaleza | Agregador de artefactos cuantizados | Modelo de difusion de imagen | Pipeline de forma 3D |
| Parametros | No verificado | No disponible | No disponible |
| Contexto | No aplica | No aplica | No aplica |
| Formato | GGUF Q8_0, fp16, ONNX | Pesos originales del upstream | Pesos originales / ONNX |
| Licencia | `other` (agregada por archivo) | CircleStone NCL v1.2 / NVIDIA Open Model License | Tencent Hunyuan 3D 2.0 Community License |
| Disponibilidad | Hugging Face, 6 descargas | Hugging Face (circlestone-labs/Anima) | Hugging Face (tencent/Hunyuan3D-2mini) |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier evaluacion de calidad debe hacerse sobre los modelos upstream, no sobre este repositorio.
- Restriccion territorial grave: la Tencent Hunyuan 3D 2.0 Community License no se aplica en la Union Europea, el Reino Unido ni Corea del Sur (seccion 5.c cubre las obras, sus salidas y resultados). Los pesos y las salidas no pueden usarse para mejorar otro modelo de IA.
- Anima Turbo v1.1 y su ControlNet estan bajo CircleStone NCL v1.2 y NVIDIA Open Model License: uso no comercial y no productivo salvo licencia separada de CircleStone Labs LLC.
- El LoRA `Dark_Slider_Anima` hereda la licencia no comercial de Anima; los permisos del listado de Civitai permiten uso sin credito, merges, venta de imagenes generadas y uso en servicios de generacion, pero no la venta del modelo.
- UniMate v3 esta bajo CC BY-NC 4.0, tambien no comercial.
- Solo Qwen3 0.6B Base es Apache-2.0 y, por tanto, plenamente permisivo.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en este repositorio.
- Idiomas soportados: no disponibles.
- El recuento de parametros no esta verificado; no deben derivarse estimaciones de VRAM de el.
- La licencia global del repo es `other`, lo que obliga a revisar la licencia de cada archivo antes de cualquier uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pikkelo/polysprite-third-party-models
- Proyecto Polysprite: https://github.com/pikkelo/polysprite
- Anima (CircleStone Labs): https://huggingface.co/circlestone-labs/Anima
- Qwen3 0.6B Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Anima ControlNet VACE Depth: https://huggingface.co/TaihoC/Anima-ControlNet-VACE-Depth
- LoRA Dark Slider Anima (Civitai): https://civitai.com/models/1280702?modelVersionId=3078972
- Hunyuan3D-2: https://huggingface.co/tencent/Hunyuan3D-2
- Hunyuan3D-2mini: https://huggingface.co/tencent/Hunyuan3D-2mini
- Export ONNX de Hunyuan3D-2mini Turbo: https://huggingface.co/creador/hunyuan3d-2mini-turbo-onnx
- Checksums: https://huggingface.co/pikkelo/polysprite-third-party-models/blob/main/SHA256SUMS.txt
