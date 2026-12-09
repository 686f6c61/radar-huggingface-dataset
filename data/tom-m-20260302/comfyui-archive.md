# tom-m-20260302/comfyui-archive

## Resumen

`comfyui-archive` es un repositorio de pesos alojado en Hugging Face por el usuario `tom-m-20260302`, etiquetado como `not-for-all-audiences` y `nsfw`. No se trata de un modelo único con una model card técnica, sino de un archivo de modelos antiguos orientados a ComfyUI, con pesos en safetensors, ONNX, GGUF y compatibilidad con diffusers, stable-diffusion, IP-Adapter, image-to-image, Nunchaku, SDNQ y Flux. El pipeline declarado es image-to-image.

El repositorio contiene 3.875.544.576 parametros segun el safetensors real, lo que sugiere un conjunto de pesos de difusion de escala media (compatible con arquitecturas tipo SDXL o Flux reducido), aunque el autor no documenta que modelo concreto corresponde a cada archivo. El tamano del repo es de 296,9 GB, lo que indica que agrupa multiples variantes y cuantizaciones en un mismo espacio.

La relevancia de este repositorio es limitada como modelo evaluable: no hay model card tecnica, no hay licencia declarada, no hay idiomas declarados y la unica descripcion es "Mostly older models". Debe tratarse como un archivo de pesos para uso en ComfyUI, no como un modelo con garantias de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: stable-diffusion, flux, diffusers) |
| Parametros totales | 3.875.544.576 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF, safetensors, ONNX (segun tags y formatos del repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura concreta en la model card. Las etiquetas del repositorio apuntan a modelos de difusion para generacion de imagen (`stable-diffusion`, `flux`, `diffusers`), con soporte para `ip-adapter` (inyeccion de referencias visuales), `image-to-image`, `nunchaku` (cuantizacion de bajo bit para difusion) y `sdnq`. El pipeline declarado es image-to-image.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de RLHF/DPO. Tampoco se especifica si los pesos son fine-tunes, merges o conversiones de modelos previos. El autor solo indica que son "mostly older models", lo que sugiere un archivo de versiones antiguas mas que un modelo entrenado de nuevo.

## Capacidades

- Generacion de imagen a partir de imagen (pipeline image-to-image).
- Compatibilidad con flujos de ComfyUI, segun las etiquetas del repositorio.
- Soporte declarado para IP-Adapter, lo que permite condicionar la generacion con imagenes de referencia.
- Compatibilidad con cuantizacion GGUF y con el formato Nunchaku para despliegue de bajo bit.
- Soporte de pesos en safetensors y ONNX para distintos runtimes.
- No hay evidencia de capacidades de texto, razonamiento, codigo, matematicas, tool calling, agentes ni audio.
- No se documentan capacidades multilingues.

## Casos de uso

- Archivo historico de pesos para ComfyUI: util para recuperar versiones antiguas de modelos de difusion que ya no estan disponibles en sus repos originales, cargandolas directamente en flujos de ComfyUI.
- Pruebas de image-to-image con IP-Adapter: permite experimentar con condicionamiento por imagen de referencia en pipelines de difusion, usando los pesos compatibles del repositorio.
- Evaluacion de cuantizaciones GGUF y Nunchaku: sirve para comparar calidad y velocidad entre variantes de bajo bit de un mismo modelo base en entornos con VRAM limitada.
- Conversion a ONNX para despliegue en runtimes no PyTorch: los pesos ONNX permiten probar inferencia en entornos con ONNX Runtime.
- Reproduccion de resultados antiguos: investigadores que necesiten replicar experimentos con versiones concretas de modelos de difusion pueden localizarlas aqui.
- Base para merges o fine-tunes propios: al estar en safetensors, los pesos pueden cargarse en scripts de diffusers para experimentacion, siempre que se respete la licencia (no declarada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 3.875.544.576 parametros, en fp16 serian aproximadamente 7,8 GB solo de pesos, mas overhead de activaciones y VAE. En cuantizacion GGUF de 4-8 bits podria reducirse a rangos de 2-4 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible. Por tamano, una RTX 3090 o RTX 4090 (24 GB) seria suficiente para fp16, y GPUs de 8-12 GB podrian funcionar con cuantizacion.
- Cabe en GPU de consumo: probablemente si, en GPUs de 8 GB o mas con cuantizacion, pero no hay confirmacion del autor.
- Opciones de despliegue: ComfyUI (principal), diffusers, ONNX Runtime, llama.cpp no aplica (no es LLM); Nunchaku para cuantizacion de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| comfyui-archive (este repo) | 3.875.544.576 | no aplica (imagen) | no disponible | Hugging Face, 603 descargas |
| SDXL base 1.0 | ~3.500 millones (UNet) | no aplica | CreativeML Open RAIL++-M | Hugging Face, ampliamente disponible |
| FLUX.1 dev | ~12.000 millones | no aplica | no comercial | Hugging Face, muy extendido |
| Stable Diffusion 1.5 | ~860 millones (UNet) | no aplica | CreativeML Open RAIL-M | Hugging Face, muy extendido |

La comparativa es aproximada: el repositorio no identifica que modelo contiene cada archivo, por lo que la equivalencia con SDXL o Flux es solo por tamano y etiquetas. No hay datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Contenido marcado como `not-for-all-audiences` y `nsfw`: no apto para entornos sin filtrado ni para usuarios menores.
- Licencia no declarada: no hay garantia de uso comercial; debe contactarse con el autor o asumirse riesgo legal.
- Model card practicamente vacia: sin informacion de arquitectura, entrenamiento ni evaluacion.
- Repositorio de 296,9 GB: descarga muy pesada y almacenamiento considerable.
- Sin idiomas declarados ni capacidades de texto: no es un modelo de lenguaje.
- Riesgo de pesos corruptos o incompletos al ser un archivo de versiones antiguas sin verificacion documentada.
- Sin benchmarks ni evaluaciones de calidad: no apto para produccion sin validacion propia.
- Solo 603 descargas y 0 likes: baja validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tom-m-20260302/comfyui-archive
