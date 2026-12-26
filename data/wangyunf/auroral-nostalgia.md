# wangyunf/AURORAL-Nostalgia

## Resumen
AURORAL Nostalgia (极光旧梦) es un LoRA de estilo para Krea 2, desarrollado por el usuario wangyunf (AURORAL793), que superpone a las imagenes generadas una iluminacion cinematografica y un grado de color analogico de aspecto vintage. No altera el sujeto ni la composicion: interviene sobre como cae la luz, con luz direccional calida, rim light dorado, bloom suave, medios tonos mas ricos y un grano fino de pelicula. Dispone de un doble estilo, de modo que `cel shading` orienta el resultado hacia el anime y `photograph` hacia una estetica realista.

Se distribuye en cuatro rangos (rank16, rank32, rank64 y rank128), con pesos en formato safetensors, y la version recomendada es rank128 por ser la de mayor calidad y la empleada en las muestras oficiales. El repositorio acumula mas de 100.000 descargas y se ha actualizado en diciembre de 2026 con la publicacion de v1.1 ademas de v1.0, mientras que v1.3 se libero gratuitamente el 23 de diciembre de 2026 en un repositorio aparte y v1.2 permanece como version de pago. Es relevante ahora porque demuestra un flujo de trabajo puramente LoRA sobre un modelo de difusion de Krea 2, ejecutable en ComfyUI con 10 pasos y CFG 1.0, lo que reduce el coste de inferencia para produccion de imagen con estilo consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base de difusion Krea 2 |
| Parametros totales | no disponible (pesos LoRA de 872 MB en rank128, 436 MB en rank64, 218 MB en rank32 y 109 MB en rank16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se ofrecen rangos SVD: rank16, rank32, rank64 y rank128) |
| Idiomas soportados | en (ingles, para los prompts) |
| Licencia | other (auroral-nostalgia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de un LoRA para el modelo base Krea 2, cargado como adaptador sobre el mismo, no de un modelo completo. El autor indica que viene en cuatro rangos derivados mediante SVD (16, 32, 64 y 128) y que solo debe cargarse un archivo por generacion. El rango superior, rank128, contiene los pesos completos y se recomienda por calidad. La libreria declarada es `diffusers`, pero la model card advierte explicitamente de que no se trata de un pipeline de difusion y de que no puede cargarse con `DiffusionPipeline`: el uso previsto es ComfyUI o Krea 2 con un nodo de carga de LoRA (`LoraLoaderModelOnly`).

No se han publicado datos sobre el conjunto de entrenamiento, el numero de imagenes, el metodo de optimizacion ni si hubo etapas de refinamiento. La configuracion de inferencia indicada por el autor usa el modelo base Krea 2 Turbo (`krea2_turbo_nvfp4`), el codificador de texto `qwen3vl_4b_fp8_scaled` con `type=krea2`, el VAE `qwen_image_vae`, sampler euler/simple, 10 pasos, CFG 1.0 y resolucion de 1024 en el lado corto, con prompt negativo vacio. La fuerza recomendada es 1.0, aunque las muestras oficiales se generaron con 1.5 para intensificar el efecto de luz.

## Capacidades
- Generacion de imagen texto-a-imagen con un grado cinematografico vintage aplicado al resultado.
- Control de iluminacion: luz direccional calida, contorno dorado (rim light), bloom suave y medios tonos mas saturados.
- Grado de color analogico con grano fino de pelicula.
- Doble estetica seleccionable por prompt: `cel shading` (anime) y `photograph` (realismo fotografico).
- Preservacion de sujeto y composicion: modifica la luz y el color, no la estructura de la escena.
- Compatible con refinamiento por prompts estructurados en seis bloques (sujeto, camara, luz, fondo, tono y estilo) y con una frase final de relleno de luz facial.
- No implementa tool calling, agentes ni razonamiento multi-paso; es exclusivamente un adaptador de imagen.

## Casos de uso
- Produccion de fotografia editorial simulada: el LoRA aporta luz direccional calida y contorno dorado sobre retratos generados con Krea 2, de modo que se obtiene un acabado de pelicula sin postprocesado en edicion.
- Creacion de storyboards y previsiones de rodaje: con el modo `photograph` se generan fotogramas con grano analogico y medios tonos coherentes que sirven como referencia de iluminacion para un equipo de direccion de fotografia.
- Ilustracion de estilo anime: usando `cel shading` y fuerza entre 1.3 y 1.5, se obtienen ilustraciones con sombreado cel y atmósfera calida coherente entre distintas piezas de una misma serie.
- Portfolios y redes sociales con identidad visual consistente: el adaptador impone un grade reconocible de forma reproducible, por lo que distintos generadores obtienen el mismo aspecto de "pelicula antigua" cambiando solo el prompt.
- Generacion de material para impresion y merchandising: la combinacion de grano fino y medios tonos ricos reduce la necesidad de retoques en tirajes de tartas, portadas o laminas.
- Prototipado rapido de campañas publicitarias: al trabajar en 10 pasos con CFG 1.0 y resolucion de 1024 en el lado corto, el coste por iteracion es bajo y permite comparar variantes de iluminacion antes de producir en alta calidad con rank128.
- Archivo de fondos para videojuegos y narrativa visual: se generan entornos con la misma luz calida y el mismo grade, lo que mantiene la coherencia cromatica entre escenas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma directa; el LoRA suma 872 MB (rank128) o hasta 109 MB (rank16) a la memoria del modelo base Krea 2 Turbo. El requisito real lo determina el modelo base, no el adaptador.
- GPU recomendadas: no disponibles para este LoRA en concreto; por el base Krea 2 y el codificador de texto Qwen3-VL de 4B en fp8, se necesita una GPU con memoria suficiente para ambos, no especificada por el autor.
- GPU de consumo: no se indica compatibilidad expresa con RTX 4090 ni con modelos inferiores; el autor solo documenta el uso en ComfyUI.
- Opciones de despliegue: ComfyUI (via `LoraLoaderModelOnly`), flujos de Krea 2, o librerias que admitan cargar LoRA en safetensors sobre el base. No se documenta soporte con `DiffusionPipeline`, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la configuracion sugerida (10 pasos, CFG 1.0, lado corto 1024) es la indicada para reducir coste frente a los 20-30 pasos habituales.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Licencia | Contexto/prompt | Disponibilidad |
|---|---|---|---|---|---|
| AURORAL Nostalgia (v1.0 / v1.1) | Krea 2 | LoRA de estilo cinematografico | other (auroral-nostalgia) | prompts en ingles en 6 bloques | Hugging Face, Civitai y GitHub |
| AURORAL Nostalgia v1.3 | Krea 2 | LoRA de estilo con correccion de ropa y caras | other (auroral-nostalgia) | prompts en ingles | Hugging Face (gratis desde 23-12-2026) |
| AURORAL Nostalgia v1.2 | Krea 2 | LoRA de pago | other (auroral-nostalgia) | prompts en ingles | Civitai, tienda del autor, Taobao y Xiaohongshu |
| Otros LoRA de grade y grano para Krea 2 | Krea 2 | LoRA de estilo | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo autor porque no se han encontrado en la informacion proporcionada modelos equivalentes de otros desarrolladores para Krea 2.

## Limitaciones y advertencias
- No es un pipeline de difusion: cargarlo con `DiffusionPipeline` falla; debe usarse en ComfyUI o en un flujo de Krea 2.
- El modelo solo entiende prompts en ingles; no hay soporte documentado para otros idiomas.
- Riesgo de sobreaplicacion del efecto: con fuerzas superiores a 1.0 (las muestras usan 1.5) el grade puede resultar dominante y alterar el aspecto natural de la imagen.
- Solo debe cargarse un archivo de rango por generacion; cargar varios a la vez no esta soportado.
- No modifica el sujeto ni la composicion, por lo que no sirve para corregir anatomias, manos o ropa; de hecho la version v1.3 se publica precisamente para arreglar problemas de vestuario y de rostros duales (阴阳脸).
- Licencia: se permite uso comercial de las imagenes, remezcla, fusion y trabajos por encargo, pero se prohibe la reventa y la redistribucion no autorizada de los archivos del modelo. Los canales oficiales son Civitai, GitHub y el repositorio de Hugging Face.
- La v1.2 es de pago (1000 Buzz en Civitai o compra por canales del autor) y sus archivos no son gratuitos; la v1.0, v1.1 y v1.3 si lo son.
- Los requisitos de memoria no estan documentados y dependen del modelo base y del codificador de texto, por lo que en despliegues reales conviene medir antes de dimensionar el hardware.
- No hay informacion sobre sesgos ni sobre el conjunto de datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/wangyunf/AURORAL-Nostalgia
- Version 1.3 gratuita: https://huggingface.co/wangyunf/AURORAL-Nostalgia-v1.3
- GitHub del proyecto (documentacion, codigo y verificacion): https://github.com/AURORAL793/AURORAL-Nostalgia
- Licencia: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
- Pagina en Civitai: https://civitai.com/models/3001800
- Tienda del autor: https://auroral.wsells.com/
- Perfil del autor en Civitai: https://civitai.com/user/qingjiubenqing
- Tutorial en video (Bilibili): https://www.bilibili.com/video/BV15zk9zeEpU/
- Enlace de Xiaohongshu: https://xhslink.com/o/4DNdcv0H70L
- Listado en Taobao: https://item.taobao.com/item.htm?ft=t&id=1107022692561
