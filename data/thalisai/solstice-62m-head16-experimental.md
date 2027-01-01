# ThalisAI/solstice-62m-head16-experimental

## Resumen

Solstice 62M 1.0 16 px Head es una cabeza (head) experimental de 2,48 millones de parámetros que se acopla al modelo de difusión congelado Solstice 62M 1.0 (32 px) para generar sprites nativos de 16×16 píxeles directamente desde texto. Lo desarrolla ThalisAI (thalismind) y se publica bajo licencia Apache 2.0, con pesos en safetensors (fp32 y bf16) y exportación ONNX.

El problema que resuelve es específico: el modelo base dibuja a 32×32 y reducir mecánicamente esos sprites a 16×16 degrada el resultado, mientras que esta cabeza dibuja desde cero en la rejilla de 16 px, con transparencia binaria (todo o nada) y un contorno oscuro cerrado de 1 px. No redibuja el sprite de 32 px del modelo base: a partir del mismo prompt produce un sprite relacionado (mismo sujeto, colores y vista habitualmente, pero con diseño propio y a veces espejado).

Es relevante ahora porque demuestra un patrón de extensión barata de modelos de difusión pequeños: en lugar de reentrenar el modelo completo (62M de parámetros), se entrena una cabeza de 2,5M alrededor de las capas congeladas, con un procedimiento explícito de "elevación" de ruido de 16 px a 32 px. Es la primera versión estable (1.0, 2026-12-31) para el modelo d62-1224.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de difusion (stem de 16 px + 4 bloques convolucionales) acoplada a un modelo de difusion congelado de 32 px; muestreo Heun |
| Parametros totales | 2,48 M (solo la cabeza); el modelo base Solstice 62M tiene 62 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | Pesos en fp32 y bf16; exportacion ONNX; no se documentan cuantizaciones de menor precision |
| Idiomas soportados | No disponible (los prompts se escriben como para el modelo de 32 px) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16), ONNX |
| Tamano del repositorio | 1,6 GB |
| Pipeline | text-to-image |
| Resolucion de salida | 16×16 px |

## Arquitectura y entrenamiento

La cabeza envuelve al modelo base congelado Solstice 62M (release d62-1224, versión Regular/teacher). El proceso tiene dos pasos. Primero, la imagen ruidosa de 16 px se "eleva" a 32 px con ruido de bloque `z` (ruido iid menos su media de bloque 2×2, fijo por sprite) mediante la transformación `x32 = (nearest-2×(x16)/2 + t·z) · 2/(1+t)` con `t′ = 2t/(1+t)`, de modo que el modelo de 32 px ve exactamente el estado ruidoso del sprite ampliado 2× al nivel de ruido para el que fue entrenado. Segundo, una stem de 16 px y cuatro bloques convolucionales alimentan la stem de 32 px del modelo base, y las últimas características de 32 px vuelven a bajar a 16 px. La composición y el seguimiento del prompt provienen del modelo congelado.

Según la model card, la cabeza se entrenó con espejado (mirroring), lo que explica que algunos sprites salgan reflejados horizontalmente. Se desconoce el número de tokens, el dataset y si hubo fases de RLHF o DPO; no se documentan en la información disponible. El prompt se escribe igual que para el modelo de 32 px y el script antepone automáticamente el prefijo `pixel art, 32px, `.

## Capacidades

- Generación de sprites de 16×16 píxeles directamente desde texto, con píxeles alineados a la rejilla de 16 y transparencia binaria.
- Contorno oscuro cerrado de 1 px en el sprite resultante.
- Post-procesado opcional de fusión de colores (`--snap merge`): los colores a menos de 8 niveles RGB de un color más frecuente se fusionan en él; `--snap none` conserva los colores crudos.
- Opción `--save-32` para dibujar también el sprite de 32 px del modelo base desde el mismo ruido inicial, para comparar.
- Sujetos variados (objetos como pociones o cofres, y personas, según los ejemplos de la model card).
- Control por semilla (`--seed`) con guía por defecto 4,0 y 30 pasos Heun.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un generador de imagen.

## Casos de uso

- Assets de videojuegos pixel art: generar sprites de ítems (pociones, cofres, armas) a 16×16 con un comando (`sample16.py --prompt ... --seed ...`), listos para integrar en una hoja de sprites sin reescalado posterior.
- Prototipado rápido de personajes: los ejemplos de la model card incluyen personas a 16 px; sirve para iterar diseños con semillas y prompts antes de un encargo de arte definitivo.
- Generación por lotes en pipelines de contenido: el modelo base tiene 62M de parámetros y la cabeza 2,48M, por lo que tras cargar los modelos cada sprite tarda "unos segundos en una GPU CUDA", lo que permite producir catálogos completos de sprites con un script.
- Integración en ComfyUI: el nodo "Pixel Art 16 px Head Sampler" del paquete Pixel Art Nodes dibuja con esta cabeza; útil en flujos de trabajo de arte donde se encadenan nodos de prompt y posprocesado.
- Despliegue en entornos ONNX: el repositorio incluye ONNX (`onnx/d62-1224/head16/`) y un script de exportación, pensado para inferencia fuera de PyTorch en servicios de generación de assets.
- Comparación y selección de variantes: con `--save-32` se obtiene en la misma ejecución el sprite de 32 px y el de 16 px desde el mismo ruido, útil para decidir qué cabeza usar (16 px, 32 px del modelo base o la cabeza de 64 px) según el proyecto.
- Uso como referencia de investigación: el método de elevación de ruido de 16 a 32 px es replicable para otras cabezas de resolución sobre difusión congelada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única medida de rendimiento documentada es cualitativa: "unos segundos" por sprite en GPU CUDA después de cargar los modelos; no se indican latencias ni throughput numéricos.

## Requisitos de hardware

- VRAM: no disponible de forma explícita. El repositorio ocupa 1,6 GB e incluye pesos fp32 y bf16 de la cabeza y archivos ONNX; el modelo base de 62M se descarga aparte.
- GPU: la model card indica que en CUDA cada sprite tarda unos segundos; no especifica modelos de GPU concretos.
- ¿Cabe en GPU de consumo? Dado el tamaño del modelo base (62M), es esperable que sí, pero no está confirmado en la información disponible.
- Despliegue: PyTorch (`sample16.py` con `head16.py`, `head16.safetensors` y los archivos del modelo base) y ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión.
- Codificador de texto: por defecto el mismo que en `generate.py`; la opción `--text-encoder prism-60m` evita la descarga con gating de T5Gemma, pero según la model card no está probada todavía con la cabeza.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice 62M 1.0 16 px Head | Cabeza sobre difusion congelada | 2,48 M (cabeza) + 62 M (base) | 16×16 px | Apache 2.0 | Genera 16 px desde texto; no reduce el sprite de 32 px |
| Solstice 62M 1.0 (modelo base) | Modelo de difusion texto-a-imagen | 62 M | 32×32 px | No disponible en la informacion | Es el modelo congelado sobre el que se apoya la cabeza |
| Solstice 64 px head | Cabeza sobre el modelo base | No disponible | 64 px (32 px → 64 px detalle) | No disponible en la informacion | Añade detalle a partir de 32 px, tarea distinta a esta |
| Cabeza beta d62-1211 | Cabeza previa | No disponible | 16×16 px | Apache 2.0 (mismo repo) | Para el modelo beta d62-1211, con sampler y ONNX propios |

No se dispone de datos de rendimiento de ninguno de ellos para comparar numéricamente.

## Limitaciones y advertencias

- No es una herramienta de reducción: no redibuja el sprite de 32 px; del mismo prompt produce un sprite relacionado pero con diseño propio. Para reducir un sprite existente, la model card recomienda una reducción mecánica.
- Algunos sprites salen espejados horizontalmente porque la cabeza se entrenó con espejado.
- La transparencia es binaria (todo o nada) y el contorno oscuro de 1 px es fijo; no se puede desactivar según la documentación.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el sprite generado puede no corresponder exactamente al prompt ni al diseño del modelo base.
- El resultado depende de la semilla y de la fusión de colores (`--snap merge` por defecto); desactivarla cambia el color final.
- La model card advierte de un fallo de empaquetado: el nodo de ComfyUI descarga experimental-2 en la versión 0.7.0 y anteriores del paquete; hay que fijar `hub_revision` a `c14cfc088acf090a55c8e6d2a2c740857e0dbede` para obtener la versión 1.0.
- La opción `--text-encoder prism-60m` no está probada con la cabeza.
- Licencia Apache 2.0, permisiva para uso comercial; aun así, el modelo base debe descargarse por separado y su licencia no figura en la información disponible.
- Repositorio con 0 descargas y fecha de creación 2026-12-18: es un lanzamiento muy reciente y poco validado por la comunidad, con 1 "like".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-head16-experimental
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Cabeza de 64 px: https://huggingface.co/ThalisAI/solstice-62m-head64-experimental
- Diagrama de arquitectura del modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/docs/how-it-works.md
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-62m-head16-experimental/blob/main/LICENSE
