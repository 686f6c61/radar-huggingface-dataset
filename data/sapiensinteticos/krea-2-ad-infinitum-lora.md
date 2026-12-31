# Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA

## Resumen

Krea 2 Ad Infinitum es un LoRA de estilo (adaptador de bajo rango) para generacion de imagenes de texto, desarrollado por el usuario Sapiensinteticos y disenado para producir ilustraciones publicitarias de estetica vintage y retrofuturista. Se monta sobre el modelo base Krea-2-Turbo (y tambien sobre MOSS Image en dos de sus variantes) y reproduce el lenguaje visual de anuncios impresos de finales del siglo XIX y principios del XX: cromos comerciales, carteles y anuncios de revista, trasladado tambien a productos contemporaneos como aspiradoras robot o altavoces inteligentes.

El modelo se distribuye en cuatro ficheros safetensors de dos versiones (Classic y Future Vintage) y dos bases (Krea 2 y MOSS Image), con pesos de entre 138 MB y 218 MB. La activacion del estilo se controla mediante dos palabras disparadoras, `adnclsk` para la variante Classic y `adincsint` para Future Vintage, con fuerzas recomendadas de 0,7 a 1,0.

Su relevancia actual radica en que permite generar piezas graficas coherentes con tipografia de epoca, composicion de cartel y paletas propias de la publicidad historica sin entrenar un modelo completo, integrándose en flujos ComfyUI o via API en navegador. La licencia es propia del autor (sint-fyi-model-license) y no se han publicado datos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image (Krea-2-Turbo / MOSS Image) |
| Parametros totales | No disponible (pesos del adaptador: 138 MB en MOSS, 218 MB en Krea 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors) |
| Idiomas soportados | No disponibles (prompts en texto; el renderizado de tipografia se limita al texto incluido en el prompt) |
| Licencia | sint-fyi-model-license (licencia propia del autor, `license: other`) |
| Formato de pesos | safetensors (4 ficheros) |

Ficheros publicados:

| Fichero | Base | Version | Tamano |
|---|---|---|---|
| `krea-2-ad-infinitum_moss-1-0-future-vintage.safetensors` | MOSS Image | MOSS 1.0 Future Vintage | 138 MB |
| `krea-2-ad-infinitum_moss-1-0-classic.safetensors` | MOSS Image | MOSS 1.0 Classic | 138 MB |
| `krea-2-ad-infinitum_krea-1-0-future-vintage.safetensors` | Krea 2 | Krea 1.0 Future Vintage | 218 MB |
| `krea-2-ad-infinitum_krea-1-0-classic.safetensors` | Krea 2 | Krea 1.0 Classic | 218 MB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo autonomo: modula las capas de un modelo de difusion text-to-image subyacente (Krea-2-Turbo, y MOSS Image en las dos variantes correspondientes). El autor no especifica detalles de arquitectura interna del LoRA, dimension de rango, capas objetivo ni hiperparametros de entrenamiento.

La informacion disponible no detalla el dataset de entrenamiento, el numero de imagenes ni si se aplicaron tecnicas de regularizacion como DreamBooth o LoRA con captions estructurados. Si se describe el comportamiento esperado mediante dos palabras disparadoras (`adnclsk` y `adincsint`) y fuerzas recomendadas: 0,7 para Classic en Krea 2, 0,7 a 1,0 para Classic en MOSS Image y 1,0 para Future Vintage en ambas bases.

## Capacidades

- Generacion de ilustraciones publicitarias de estilo vintage: cromos comerciales, carteles y anuncios de revista de 1885 a 1948 en la variante Classic.
- Variante Future Vintage: aplica la misma estetica de epoca a productos contemporaneos (aspiradoras robot, drones de reparto, gafas inteligentes, altavoces inteligentes) y ocasionalmente introduce insignias de marca y sellos de fecha futura.
- Composicion de cartel con titular en mayusculas de displa y tipografia de epoca, cuando el prompt indica el texto exacto que debe aparecer.
- Ilustracion figurativa con personajes, escenas de interior y bodegones propios del anuncio impreso.
- Control de fuerza del adaptador para graduar la intensidad del estilo.
- Compatible con flujos ComfyUI (carpeta `models/loras`) y con ejecucion online mediante AItag Connect o Civitai.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Direccion de arte para marcas con estetica retro: generar anuncios completos con titular, disposicion de epoca y producto, usando `adnclsk` con fuerza 0,7 sobre Krea 2 para piezas inspiradas en carteles de 1885 a 1948.
- Prototipado de carteles promocionales de estilo retrofuturista: emplear `adincsint` con fuerza 1,0 para ilustrar productos actuales (drones, robots, dispositivos smart) con el lenguaje visual de la publicidad antigua.
- Creacion de contenido editorial o narrativo ambientado en epoca: ilustrar portadas de revistas, articulos divulgativos o relatos con imagenes coherentes con el periodo.
- Composicion de fichas y catalogos creativos: generar una serie de imagenes con el mismo estilo y personajes para presentaciones o moodboards de un proyecto.
- Materiales para juegos de rol o proyectos transmedia con estetica vintage: producir ilustraciones de anuncios o carteles ficticios dentro del universo narrativo.
- Experimentacion artistica y de investigacion sobre control de estilo: usar el LoRA como caso de estudio para medir la transferencia de estilo mediante palabras disparadoras y distintos valores de fuerza.
- Generacion rapida en navegador sin GPU local: ejecutar el adaptador a traves de AItag Connect (coste indicado de 0,05 dolares por imagen) o de la pagina de Civitai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos del adaptador son ligeros (138 MB en MOSS, 218 MB en Krea 2), pero el requisito real de VRAM lo impone el modelo base Krea-2-Turbo o MOSS Image; no se ha publicado la VRAM exacta necesaria.
- No hay lista de GPU recomendadas en la informacion disponible; en funcion del modelo base se asume ejecucion en GPU con suficiente VRAM para un modelo text-to-image, sin datos concretos del autor.
- No se puede confirmar si cabe en GPU de consumo (RTX 4090 y similares) con los datos disponibles.
- Opciones de despliegue documentadas: ComfyUI (carpeta `models/loras`), AItag Connect (ejecucion en navegador, 0,05 dolares por imagen) y la pagina de Civitai.
- No se indican latencia ni throughput estimados.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables (otros LoRA de estilo vintage, LoRA de publicidad retro o adaptadores para Krea-2-Turbo). No disponible.

## Limitaciones y advertencias

- Licencia sint-fyi-model-license propia del autor: las condiciones de uso comercial deben consultarse en el fichero LICENSE.md antes de emplear el modelo en produccion.
- El adaptador depende del modelo base (Krea-2-Turbo o MOSS Image); el rendimiento y los resultados cambian segun la base y la fuerza aplicada.
- Los prompts requieren describir con precision el texto exacto que debe aparecer en la imagen; el renderizado tipografico puede fallar o contener errores.
- El estilo esta entrenado para publicidad de 1885 a 1948 y productos contemporaneos en clave retrofuturista; fuera de esos ambitos no hay garantias de calidad estilistica.
- Riesgo de alucinacion tipografica y de marcas: en la variante Future Vintage pueden aparecer insignias o sellos inventados.
- No se documentan sesgos conocidos ni capacidad multilingue (la informacion de idiomas no esta disponible).
- Uso en produccion: recomendable validar legalmente la licencia y revisar cada generacion por contenido tipografico incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Ad-Infinitum-LoRA
- AItag Connect (demo en navegador): https://www.aitag.app/connect/krea-2-ad-infinitum
- Civitai: https://civitai.com/models/3039759
- Banner de Civitai: https://image.civitai.com/xG1nkqKTMzGDvpLrqFT7WA/576202ae-b301-4e82-b9ac-31512b46be78/original=true/banner-adinfinitum.png
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
