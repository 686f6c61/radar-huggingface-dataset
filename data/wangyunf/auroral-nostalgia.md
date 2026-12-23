# wangyunf/AURORAL-Nostalgia

## Resumen

AURORAL Nostalgia (极光旧梦) es un LoRA de estilo para Krea 2 desarrollado por el usuario wangyunf. Su funcion es superponer una capa de iluminacion cinematografica y un grado de color de pelicula analogica sobre imagenes generadas con el modelo base Krea 2, sin alterar el sujeto ni la composicion de la imagen. El efecto se concentra en la luz: luz direccional calida, rim light dorado, bloom suave, medios tonos mas ricos y un grano analogico fino.

El modelo es de doble estilo: la etiqueta `cel shading` inclina el resultado hacia estetica anime y `photograph` hacia realismo fotografico. Se distribuye en cuatro rangos de LoRA (rank128, rank64, rank32 y rank16), con el rank128 como peso completo y los demas obtenidos mediante SVD. El repositorio de Hugging Face ocupa 3,4 GB e incluye las versiones v1.0 y v1.1; la v1.3 se publica en un repositorio separado y la v1.2 es una version de pago.

Es relevante porque demuestra el patron habitual de distribucion de LoRAs de estilo en la comunidad de generacion de imagen: pesos safetensors para ComfyUI, cuantizacion por rango para ajustar calidad y VRAM, y un esquema de licencia propio que permite uso comercial de las imagenes pero prohibe la redistribucion de los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Krea 2; no es un transformer completo ni un pipeline de diffusers |
| Parametros totales | No disponible (pesos LoRA de 872 MB en rank128; el numero de parametros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; el contexto lo define el codificador de texto del pipeline, `qwen3vl_4b_fp8_scaled`) |
| Tipos de cuantizacion | No es cuantizacion en sentido estricto: cuatro rangos LoRA (rank128, rank64, rank32, rank16) obtenidos por reduccion SVD del peso completo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / `auroral-nostalgia` (licencia propia) |
| Formato de pesos | `.safetensors` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA para el modelo base Krea 2, pensado para cargarse con `LoraLoaderModelOnly` en ComfyUI. El repositorio declara `library_name: diffusers` unicamente para que Hugging Face contabilice las descargas de los archivos `.safetensors`; la model card advierte explicitamente de que no es un pipeline de diffusers y no puede cargarse con `DiffusionPipeline`.

No se publica informacion sobre el dataset de entrenamiento, el numero de imagenes, el numero de pasos, la tasa de aprendizaje ni si se aplico algun tipo de refinamiento. Lo unico documentado es la produccion de las variantes de menor rango mediante SVD a partir del rank128, lo que permite elegir entre 872 MB (rank128), 436 MB (rank64), 218 MB (rank32) y 109 MB (rank16) por version, con hashes SHA-256 publicados para cada archivo.

El pipeline de uso documentado emplea el modelo base Krea 2 Turbo (`krea2_turbo_nvfp4`), el codificador de texto `qwen3vl_4b_fp8_scaled` con `type=krea2` y el VAE `qwen_image_vae`. La configuracion recomendada es sampler euler/simple, 10 pasos, CFG 1.0, lado corto de 1024 y prompt negativo vacio. La fuerza del LoRA se fija en 1.0, aunque la model card indica que 1.3-1.5 intensifica el efecto luminico (las imagenes de muestra oficiales usan 1.5).

## Capacidades

- Generacion de imagen texto-a-imagen con estetica cinematografica: luz direccional calida, rim light dorado, bloom suave y medios tonos enriquecidos.
- Grado de color de pelicula analogica con grano fino.
- Doble estilo seleccionable mediante la etiqueta `cel shading` (tendencia anime) o `photograph` (tendencia realista).
- Preservacion del sujeto y la composicion: el adaptador modifica la iluminacion y el color, no el contenido de la escena.
- Control de intensidad del efecto mediante `strength_model` (1.0 base, 1.3-1.5 para un efecto mas marcado).
- Compatibilidad con ComfyUI mediante `LoraLoaderModelOnly`.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision ni audio: es un adaptador de estilo para un modelo de difusion.
- Soporte multilingue no disponible: la model card solo declara ingles.

## Casos de uso

- Retrato editorial y fotografia de moda: aplicando `photograph` con `strength_model` en 1.0-1.5 se obtiene un look de pelicula con rim light dorado y grano analogico, adecuado para moodboards y propuestas de direccion de arte antes de un rodaje real.
- Ilustracion estilo anime: con la etiqueta `cel shading` el LoRA anade iluminacion calida y bloom a personajes y escenas, util para portadas, key art y material promocional de proyectos de animacion.
- Ambientacion cinematografica para storyboards: el cambio de temperatura de color y el grano permiten previsualizar la atmosfera de una escena (interior nocturno, exterior al atardecer) sin retocar la composicion del encuadre.
- Generacion de fondos y bodegones con luz de estudio: la luz direccional calida y el bloom suave funcionan bien en producto, gastronomia y naturaleza muerta, donde el grano aporta una textura menos plastica.
- Creacion de packs de texturas y assets para videojuegos: las variantes rank16 y rank32 (109 y 218 MB) permiten integrar el estilo en flujos con VRAM limitada y generar variaciones de iluminacion sobre un mismo asset.
- Produccion por encargo (commissions): la licencia permite el uso comercial de las imagenes generadas y el trabajo por encargo, por lo que el LoRA puede emplearse en entregables de cliente siempre que no se redistribuyan los archivos del modelo.
- Experimentacion con fusion de modelos (merging): la licencia autoriza la fusion y el remezclado, lo que habilita combinar este adaptador con otros LoRAs de Krea 2 para construir estilos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye imagenes de muestra generadas con la configuracion recomendada y no aporta metricas objetivas (FID, CLIP score, evaluaciones humanas ni comparativas cuantitativas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador en si ocupa entre 109 MB (rank16) y 872 MB (rank128); el requisito dominante es el del modelo base Krea 2 Turbo y el codificador de texto `qwen3vl_4b_fp8_scaled`, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. La model card no menciona modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible; la informacion no permite confirmarlo. La existencia de variantes de rango bajo (rank16/rank32) sugiere que estan pensadas para entornos con menos memoria, pero no se especifica.
- Opciones de despliegue: ComfyUI con `LoraLoaderModelOnly` (flujo documentado). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponible. Solo se documenta el coste de muestreo del modelo base: 10 pasos con sampler euler/simple y CFG 1.0 a 1024 px de lado corto.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRAs de estilo para Krea 2). La model card no cita alternativas ni realiza comparaciones. Como referencia estructural, el propio autor publica una version posterior en otro repositorio:

| Modelo | Base | Rango / tamano | Licencia | Estado |
|---|---|---|---|---|
| AURORAL Nostalgia v1.0 / v1.1 (este repo) | Krea 2 | rank16 a rank128 (109 MB - 872 MB) | auroral-nostalgia (propia) | Gratuito |
| AURORAL Nostalgia v1.2 | Krea 2 | No disponible | auroral-nostalgia (propia) | De pago (1000 Buzz en Civitai) |
| AURORAL Nostalgia v1.3 | Krea 2 | Cuatro rangos (no detallados) | auroral-nostalgia (propia) | Gratuito desde 2026-12-23 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser un adaptador de estilo de iluminacion y color, el sesgo relevante seria el del modelo base Krea 2, no el del LoRA.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en imagen, el riesgo es la deriva de estilo o la aparicion de artefactos cuando se sube `strength_model` por encima de 1.0.
- Limitaciones de contexto e idioma: la model card solo declara ingles. No se especifica si los prompts en otros idiomas funcionan correctamente, ya que el codificador de texto es el del pipeline base.
- Restricciones de licencia: licencia propia `auroral-nostalgia`. Se permite el uso comercial de las imagenes, la creacion derivada, la fusion de modelos y el trabajo por encargo; se prohibe la reventa y la redistribucion no autorizada de los archivos del modelo. Los canales oficiales son unicamente Civitai, GitHub y este repositorio de Hugging Face.
- Caveat de compatibilidad: el repositorio lleva la etiqueta `library_name: diffusers` solo por el recuento de descargas. No es un pipeline de diffusers y no se puede cargar con `DiffusionPipeline`; hay que usarlo como LoRA en ComfyUI o en un flujo compatible con Krea 2.
- Caveat de nombres de archivo: los nombres incluyen caracteres chinos y parentesis; en GitHub Release aparecen como nombres ASCII equivalentes, con el mismo SHA-256.
- Caveat de versiones: el repositorio mantiene v1.0 y v1.1. La v1.2 es de pago y la v1.3 (que corrige problemas de vestuario y "cara dividida" y mejora la textura) esta en otro repositorio. Conviene verificar que version se esta usando antes de reproducir resultados.
- Advertencia practica: cargar solo un archivo de rango a la vez. Cargar varios rangos a la vez no esta documentado y previsiblemente degrada el resultado.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/wangyunf/AURORAL-Nostalgia
- Version v1.3 (gratuita): https://huggingface.co/wangyunf/AURORAL-Nostalgia-v1.3
- GitHub (documentacion, codigo y verificacion): https://github.com/AURORAL793/AURORAL-Nostalgia
- Licencia: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
- Pagina en Civitai: https://civitai.com/models/3001800
- Tienda independiente: https://auroral.wsells.com/
- Perfil del autor en Civitai: https://civitai.com/user/qingjiubenqing
- Tutorial en video (Bilibili, en chino): https://www.bilibili.com/video/BV15zk9zeEpU/
- Enlace de compra en Taobao: https://item.taobao.com/item.htm?ft=t&id=1107022692561
- Enlace de Xiaohongshu: https://xhslink.com/o/4DNdcv0H70L
