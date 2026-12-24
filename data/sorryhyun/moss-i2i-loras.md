# sorryhyun/MOSS-I2I-LORAs

## Resumen

MOSS-I2I-LORAs es una coleccion de adaptadores LoRA de imagen a imagen (image-to-image) creados por el usuario sorryhyun para el modelo base OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion basado en arquitectura DiT (Diffusion Transformer). El paquete incluye cuatro tareas especializadas: coloreado de manga en blanco y negro o line-art, saneado (eliminacion de texto, SFX, bocadillos y marcas de agua), reemplazo de texto (re-lettering de manga japones a ingles o coreano) y decensurado (eliminacion de censuras de barra y mosaico).

El interes practico reside en que cada carpeta contiene un LoRA independiente con su flujo de trabajo de ComfyUI asociado, entrenado con la herramienta anima_lora del mismo autor. La entrada se inyecta en el DiT como un latente de referencia VAE limpio, lo que permite tareas de edicion controlada sobre la imagen original sin perder detalles finos como el tono de color o el lettering.

Con licencia Apache 2.0, un repositorio de 1,9 GB y 46 "likes" en el momento de la consulta, se trata de un proyecto nicho orientado a la comunidad de manga y edicion grafica que usa ComfyUI, no a un modelo generalista de proposito multiple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Diffusion Transformer (DiT) del modelo base OpenMOSS-Team/MOSS-Image-Base |
| Parametros totales | No disponible (adaptadores LoRA; el tamano del repo es de 1,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponibles a nivel de modelo; el LoRA swap_text maneja texto japones, ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Pipeline | image-to-image |
| Tareas incluidas | colorize, sanitize, swap_text, decensor |

## Arquitectura y entrenamiento

Los adaptadores se entrenaron con anima_lora (https://github.com/sorryhyun/anima_lora) sobre el modelo base MOSS-Image-Base, que emplea una arquitectura DiT (Diffusion Transformer). En el flujo de inferencia, la imagen de entrada se introduce en el DiT como un latente de referencia VAE "limpio" (ref_isolate activado y ref_timestep 0), de modo que el modelo conserva el contenido estructural original y aplica solo la transformacion objetivo.

Cada carpeta contiene un LoRA especifico con su propia captura de entrenamiento. En sanitize y decensor la captura es unica y fija ("no sfx, no dialogue, no watermark" y "no bar censor, no mosaic censor, uncensored", respectivamente), mientras que colorize y swap_text usan un JSON de layout con cajas delimitadoras (bbox) en formato yxyx con origen en el centro del lienzo (abs_centralized). El LoRA de colorize copia el lettering de la pagina y admite cajas por personaje con colores; swap_text lee coreano como un token por silaba Hangul y requiere que el Caption Helper codifique el prompt de esa forma. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Coloreado (colorize): convierte paginas de manga en blanco y negro o ilustraciones line-art en color, manteniendo el texto original, con colores estables entre escenas y cajas de color por personaje.
- Saneado (sanitize): elimina texto, SFX, texto de bocadillos y marcas de agua preservando el tono de color exacto de la imagen; lo que elimina varia segun la semilla.
- Reemplazo de texto (swap_text): reescribe el lettering de una pagina de manga japonesa en ingles (dialogo y SFX naturales) o coreano (dialogo legible, SFX inestable).
- Decensurado (decensor): elimina censuras de barra y de mosaico; no realiza inpainting libre.
- Integracion en ComfyUI mediante los nodos moss-image, MOSS Spectrum KSampler y MOSS Caption Helper (requiere ComfyUI-MOSS-Toolkit 0.15.0 o superior y el pack ComfyUI-Spectrum-KSampler).
- Edicion guiada por cajas delimitadoras (bbox) en las tareas colorize y swap_text.
- No se documentan capacidades de razonamiento, codigo, tool calling, agentes ni multimodalidad de texto.

## Casos de uso

- Digitalizacion y coloreado de manga clasico: usar colorize/ sobre paginas escaneadas en blanco y negro para producir versiones a color conservando el lettering y la composicion original.
- Limpieza de escaneos para reedicion: aplicar sanitize/ para retirar marcas de agua, SFX y texto de bocadillos antes de re-maquetar una pagina.
- Traduccion editorial de manga japones: emplear swap_text/ con el Caption Helper para re-letterar paginas japonesas a ingles o coreano con cajas bbox por linea.
- Restauracion de material censurado: aplicar decensor/ para eliminar barras y mosaicos en escaneos de archivo con fines de preservacion.
- Creacion de ilustraciones coloreadas: usar colorize/ sobre line-art con etiquetas de color y serie (por ejemplo, "purple eyes, purple hair") para pruebas conceptuales rapidas.
- Flujos de produccion en ComfyUI: integrar los LoRA en un pipeline de ComfyUI con el nodo moss-image y MOSS Spectrum KSampler (50 pasos, CFG 3, er_sde, uncond skip en el bloque 22) para procesar lotes de paginas.
- Prototipado de portadas o fanzines: combinar colorize/ y swap_text/ para generar variantes de portada con texto reescrito antes de la maquetacion final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image-Base y de la resolucion del lienzo (por defecto, area limitada a 1024^2).
- GPU recomendadas: no especificadas por el autor. Para modelos DiT de imagen de este tipo suele requerirse una GPU con al menos 8-16 GB de VRAM, pero no hay dato oficial.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; debera verificarse segun el modelo base.
- Opciones de despliegue: ComfyUI (con ComfyUI-MOSS-Toolkit >= 0.15.0, nodo moss-image, ComfyUI-Spectrum-KSampler y anime-tools para MOSS Caption Helper).
- Latencia y throughput: no disponibles; los flujos de ejemplo usan 50 pasos de muestreo con CFG 3 y sampler er_sde.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-I2I-LORAs (este) | LoRA sobre DiT | colorize, sanitize, swap_text, decensor | Apache 2.0 | Hugging Face (0 descargas al consultar) |
| MOSS-Image-Base | Modelo base DiT | generacion/edicion de imagen | No disponible en la informacion | Hugging Face (OpenMOSS-Team) |
| Alternativas de LoRA de manga | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Las tareas son especificas: colorize no OCRiza texto (el LoRA copia el lettering); con "comic" solo, una pagina real en blanco y negro recibe poco color y requiere JSON de layout manual.
- En sanitize, el resultado varia segun la semilla y lo que elimina no es determinista.
- swap_text en coreano produce SFX inestables; un globo sin item en el JSON permanece en japones.
- decensor elimina mosaicos borrosos pero no realiza inpainting libre.
- El uso de los LoRA exige versiones concretas de herramientas (ComfyUI-MOSS-Toolkit >= 0.15.0) y el encuadre del prompt debe seguir el formato JSON en una sola linea sin espacios (abs_centralized, yxyx).
- Riesgo de sesgos y de alucinacion visual no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base OpenMOSS-Team/MOSS-Image-Base.
- Aplicaciones de decensurado pueden tener implicaciones legales o eticas segun la jurisdiccion; el autor no documenta restricciones adicionales.
- Con 0 descargas registradas en el momento de la consulta, el soporte de la comunidad y la validacion externa son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sorryhyun/MOSS-I2I-LORAs
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Herramienta de entrenamiento anima_lora: https://github.com/sorryhyun/anima_lora
- ComfyUI-MOSS-Toolkit: https://github.com/sorryhyun/ComfyUI-MOSS-Toolkit
- ComfyUI-Spectrum-KSampler: https://github.com/sorryhyun/ComfyUI-Spectrum-KSampler
- anime-tools: https://github.com/sorryhyun/anime_tools
