# speridlabs/mundus-dev

## Resumen
Mundus Dev es un modelo de mundo 3D (3D world model) de codigo abierto desarrollado por Speridlabs que genera escenas 3D explorables a partir de texto, fotografias (de 1 a 4 imagenes), una combinacion de fotos y texto, o una panoramica de 360 grados. El modelo produce representaciones basadas en gaussian splatting y se distribuye con pesos abiertos para ejecucion local en GPU de consumo.

El modelo se ofrece en dos variantes: `fast`, que genera en aproximadamente un minuto en una RTX 4090 de 24 GB y cubre unicamente el area visible desde el punto de vista inicial, y `dev`, que ademas genera las zonas ocultas y tarda entre 11 y 15 minutos en la misma GPU, permitiendo recorrer la escena completa. El repositorio ocupa 44,7 GB en formato safetensors y la libreria de inferencia es `mundus`.

Es relevante porque cubre la tarea image-to-3d y text-to-3d con un enfoque de world model en lugar de reconstruccion clasica, e incluye una version abierta con pesos descargables frente a Mundus Pro, que usa una arquitectura completamente distinta y solo esta disponible en la plataforma de Speridlabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de mundo 3D con gaussian splatting; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | `mundus-dev-open-weights` (etiqueta `other`, enlace a LICENSE.md) |
| Formato de pesos | Safetensors (libreria `diffusers` en metadatos; repositorio de 44,7 GB) |

## Arquitectura y entrenamiento
La model card no publica detalles sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni si se emplearon tecnicas como RLHF o DPO. Las etiquetas del repositorio indican que el modelo pertenece a la familia de 3D world models con gaussian splatting, generacion 3D, image-to-3d, text-to-3d y 360-panorama, y que la libreria de inferencia es `mundus` (Python 3.12).

La salida principal es un archivo `world.sog`, un formato de escena basado en gaussian splatting que puede abrirse en el editor SuperSplat. La variante `dev` amplia la generacion a las regiones ocultas respecto al punto de vista inicial, lo que permite una exploracion completa de la escena. No se dispone de informacion sobre el dataset de entrenamiento, la composicion de los datos ni innovaciones tecnicas concretas mas alla de la distincion entre las variantes `fast` y `dev`.

## Capacidades
- Generacion de escenas 3D explorables a partir de texto (text-to-3d).
- Generacion de escenas 3D a partir de 1 a 4 fotografias (image-to-3d), completando el entorno en todas las direcciones.
- Generacion combinada de fotos y texto, donde el prompt describe lo que las fotos no muestran.
- Reconstruccion 3D de lugares a partir de una panoramica de 360 grados.
- Salida en formato de gaussian splatting (`world.sog`), visualizable en SuperSplat.
- Variante `dev` con generacion de zonas ocultas para recorrer la escena completa.
- Soporte de semilla (`--seed`) para reproducibilidad en la generacion.
- Capacidades multilingues: solo ingles.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general fuera del pipeline image-to-3d.

## Casos de uso
- Prototipado de entornos de videojuego: generar una escena base desde un prompt de texto (por ejemplo, "a quiet alpine lake at dawn, a wooden pier") para iterar rapidamente sobre ambientaciones antes de modelar en un motor.
- Reconstruccion de espacios interiores a partir de fotos de movil: con 1 a 4 fotografias tomadas desde posiciones distintas (por ejemplo, una cocina), el modelo completa el espacio en todas las direcciones, util para documentacion de inmuebles.
- Visualizacion arquitectonica desde panoramicas: una panoramica de 360 grados de una sala se reconstruye en 3D, permitiendo explorar el espacio generado.
- Generacion de escenas estilizadas para arte conceptual: prompts con estilos concretos (por ejemplo, dibujo a tinta o estilo comic) producen escenas 3D coherentes con el estilo solicitado.
- Conversion de blockouts de Blender en variaciones: un blockout de Blender puede transformarse en distintos mundos mediante distintos prompts, util en previsualizacion de niveles.
- Revision de escenas en el editor SuperSplat: el archivo `world.sog` se abre en SuperSplat para inspeccionar y editar la escena generada antes de integrarla en un pipeline.
- Generacion en navegador para pruebas rapidas: la variante `fast` esta disponible en un Hugging Face Space, lo que permite evaluar la calidad sin infraestructura local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son tiempos de generacion en una RTX 4090 de 24 GB: aproximadamente 1 minuto para la variante `fast` y entre 11 y 15 minutos para la variante `dev`. Con 32 GB de memoria de sistema en lugar de los 64 GB recomendados para `dev`, el proceso es aproximadamente 1,5 veces mas lento.

## Requisitos de hardware
- VRAM: 24 GB de memoria de GPU para ambas variantes (`fast` y `dev`).
- GPU recomendada: NVIDIA RTX 4090 de 24 GB (referencia usada por el autor); se requiere controlador NVIDIA 580 o superior.
- Sistema operativo: Linux x86-64.
- Memoria de sistema: 64 GB recomendados para `dev`; 32 GB funciona con una ralentizacion de aproximadamente 1,5 veces.
- Dependencias: `uv` y un compilador de C (`gcc`); Python 3.12.
- Despliegue: ejecucion local mediante el repositorio de GitHub (`uv sync` y `uv run python -m mundus.sample`), con opciones `--variant`, `--out`, `--prompt`, `--seed`, `--image` (hasta cuatro) y `--panorama`. La variante `fast` tambien esta disponible en un Hugging Face Space.
- No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: aproximadamente 1 minuto por escena en `fast` y 11-15 minutos en `dev` sobre RTX 4090.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna al propio producto: Mundus Pro, disponible en la plataforma de Speridlabs, se describe como un modelo mas capaz con una arquitectura completamente diferente, pero no se publican parametros, contexto ni resultados que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mundus Dev (`fast`/`dev`) | No disponible | No disponible | Sin benchmarks publicados; 1 min (`fast`) y 11-15 min (`dev`) en RTX 4090 | `mundus-dev-open-weights` | Pesos abiertos en Hugging Face y GitHub; `fast` en HF Spaces |
| Mundus Pro | No disponible | No disponible | No disponible | No disponible | Solo en la plataforma de Speridlabs |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos; al ser un modelo generativo entrenado solo en ingles, los prompts en otros idiomas no estan soportados oficialmente.
- Riesgo de alucinacion visual: en generacion desde texto o al completar zonas no visibles en las fotos, el contenido generado no corresponde a ningun lugar real.
- La variante `fast` solo genera lo visible desde el punto de partida; para recorrer la escena es necesario usar `dev`, con un coste de tiempo mucho mayor (11-15 minutos frente a 1 minuto).
- Requisitos estrictos de plataforma: Linux x86-64, GPU NVIDIA de 24 GB y controlador 580 o superior; no se menciona soporte para macOS, Windows ni GPU de menos memoria.
- La licencia es `mundus-dev-open-weights` (etiqueta `other`); no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el archivo LICENSE.md antes de un uso en produccion.
- El repositorio ocupa 44,7 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- No hay informacion sobre cuantizacion ni sobre reduccion de requisitos de VRAM.
- El modelo no es un modelo de lenguaje: no ofrece generacion de texto, codigo, razonamiento ni tool calling.

## Enlaces
- Hugging Face: https://huggingface.co/speridlabs/mundus-dev
- Repositorio GitHub: https://github.com/speridlabs/mundus-dev
- Pagina del proyecto: https://speridlabs.com/research/mundus
- Plataforma Speridlabs (Mundus Pro): https://app.speridlabs.com/
- Hugging Face Space (variante `fast`): https://huggingface.co/spaces/speridlabs/mundus-dev
- Editor SuperSplat: https://superspl.at/editor
- Licencia: https://huggingface.co/speridlabs/mundus-dev/blob/main/LICENSE.md
