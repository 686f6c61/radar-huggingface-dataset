# Sapiensinteticos/Friends-POV-H3-LoRA

## Resumen

Friends-POV-H3-LoRA es un adaptador LoRA de estilo para el modelo de generación de vídeo MiniMax-H3, desarrollado por Sapiensinteticos (Sint.fyi) y publicado originalmente en Civitai. Su función es reproducir la estética de un vídeo grabado por un amigo con un teléfono móvil: encuadre amplio y descuidado, luz plana de móvil, sujeto desplazado hacia el borde del cuadro y cámara al hombro que tiembla cuando quien graba se ríe o corre.

El adaptador no es un modelo autónomo: se carga sobre MiniMaxAI/MiniMax-H3 y se activa mediante la palabra disparadora `celsint`, que debe colocarse en la primera frase del prompt de vídeo. Está pensado para escenas cercanas con personas (fiestas en casa, calles de noche, pasillos de supermercado) y funciona en modo text-to-video.

Con 67 descargas y un tamaño de repositorio de 0,6 GB (el fichero de pesos `friends-pov-h3_h3-v1.safetensors` ocupa 591 MB), se trata de un LoRA de nicho orientado a creadores que buscan un look de metraje amateur realista en lugar de la estética pulida habitual de los modelos de vídeo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el LoRA; probado sobre MiniMax H3 FL2VA pruned int8 ConvRot |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (591 MB) |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Pipeline | text-to-video |
| Palabra disparadora | `celsint` |
| Version | H3 V1 |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base MiniMax-H3 para modificar su comportamiento sin reentrenar los pesos completos. El adaptador se entrenó sobre la variante FL2VA pruned del modelo base, según indica la model card, y el fichero resultante pesa 591 MB, coherente con un adaptador de rango moderado sobre un modelo de vídeo de gran tamaño.

La información disponible no detalla el número de pasos de entrenamiento, el volumen del dataset de imágenes o vídeos utilizado, ni si se aplicaron técnicas de regularización o aumentación concretas. El objetivo declarado del entrenamiento es capturar un estilo de captura concreto (cámara de móvil en mano, encuadre amplio, luz plana, movimiento errático) y asociarlo a la palabra disparadora `celsint`, de forma que el modelo base reproduzca esa estética cuando se invoca el token en el prompt.

## Capacidades

- Generación de vídeo text-to-video con estética de metraje amateur grabado con smartphone.
- Reproducción de encuadres amplios y descentrados, con el sujeto desplazado hacia un tercio del cuadro.
- Simulación de cámara al hombro con temblor, sacudidas y reencuadres provocados por la acción de quien graba.
- Estilo de iluminación plana característica de la cámara de un teléfono.
- Integración con prompts multimodales de MiniMax-H3, incluyendo descripción visual, paisaje sonoro (`overall_soundscape`) y música no diegética.
- Control de intensidad del estilo mediante el peso del LoRA (0,65 recomendado con rostros cercanos; hasta 0,8 con sujetos lejanos o de espaldas).
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un adaptador de estilo para generación de vídeo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Contenido para redes sociales con estética de vídeo casero: se genera un clip con el look de "grabado por un amigo" para publicaciones que buscan autenticidad frente al vídeo producido, usando el trigger `celsint` al inicio del prompt.
- Ficción y cortometrajes en formato found footage: el LoRA permite construir escenas de fiesta, calle o supermercado con la cámara temblando y el sujeto descentrado, coherente con el género de metraje encontrado.
- Prototipado rápido de storyboards: directores y guionistas pueden visualizar una escena con un lenguaje de cámara concreto (POV de amigo, cámara al hombro) antes de rodarla con medios reales.
- Publicidad con tono cercano y no producido: marcas que quieren un anuncio con apariencia de vídeo espontáneo grabado por un cliente o un amigo pueden generar variaciones con este estilo sin rodaje.
- Simulación de contenido generado por usuarios (UGC): plataformas que necesitan ejemplos sintéticos de vídeo amateur para entrenar detectores, moderadores o sistemas de recomendación.
- Pruebas de concepto para estudios de VFX y postproducción: evaluar cómo se integra un look de cámara de móvil en una secuencia antes de invertir en rodaje y etalonaje.
- Creación de datasets sintéticos de vídeo con cámara inestable para investigación en estabilización, detección de movimiento o análisis de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la configuración de inferencia probada: MiniMax H3 FL2VA pruned int8 ConvRot en ComfyUI, text-to-video, 20 pasos, sampler `res_multistep`, scheduler `simple`, resolución 768x1344 y 5 segundos de duración.

## Requisitos de hardware

- El LoRA en sí ocupa 591 MB en disco y debe cargarse junto con el modelo base MiniMax-H3, por lo que los requisitos reales de VRAM vienen determinados por el modelo base, no por el adaptador.
- La model card indica que se probó con la variante FL2VA pruned int8 ConvRot, una cuantización que reduce los requisitos del modelo base; no se especifica la VRAM exacta utilizada.
- GPU recomendadas: no disponible de forma explícita. La cuantización int8 y el uso de ComfyUI sugieren viabilidad en GPU de consumo de gama alta, pero no se confirma en la información proporcionada.
- Opciones de despliegue documentadas: ComfyUI (colocando el fichero en `models/loras` y cargándolo sobre MiniMax H3) y generación online en la página de Civitai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Friends-POV-H3-LoRA | LoRA de estilo de cámara amateur | MiniMax-H3 | no disponible | minimax-h3-community-license-agreement | Hugging Face, Civitai |
| LoRAs de anatomía o acción para MiniMax-H3 | LoRA de corrección/control | MiniMax-H3 | no disponible | depende del autor | no disponible en la información |
| Modelos text-to-video base (por ejemplo, MiniMax-H3 sin adaptador) | Modelo completo | no aplica | no disponible | minimax-h3-community-license-agreement | Hugging Face |

La información disponible no permite establecer una comparativa cuantitativa con otros LoRAs de estilo para generación de vídeo, ya que no se aportan datos de benchmarks ni de modelos alternativos concretos.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere MiniMax-H3 y no funciona por sí solo.
- El estilo se degrada con pesos altos: por encima de 0,8 los rostros cercanos empiezan a desviarse, según advierte el autor.
- No debe combinarse con otros LoRAs de anatomía o acción; el autor recomienda ejecutarlo solo.
- No hay que describir la captura (teléfono, cámara en mano, temblor, grano) en el prompt: el trigger `celsint` ya la aporta y describirla puede interferir.
- Rendimiento óptimo limitado a escenas cercanas con personas; en planos lejanos o sin sujetos el look se debilita y requiere subir el peso.
- Riesgo de alucinación visual y artefactos propio de los modelos de vídeo generativo; no se documentan sesgos específicos.
- Idiomas soportados no disponibles; los prompts de ejemplo están en inglés.
- Licencia MiniMax H3 Community License: incluye términos de territorio y uso aceptable que deben revisarse antes de un uso comercial. El autor permite uso comercial de lo generado con el LoRA siempre que se acredite el estilo, pero la licencia del modelo base prevalece.
- No se documentan métricas de calidad objetivas ni comparativas con otros adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Friends-POV-H3-LoRA
- Civitai (publicación original): https://civitai.com/models/3040960
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Sitio del autor (Sint.fyi): https://www.sapiensinteticos.com/
- Telegram del autor: https://t.me/ariamaiven
- Perfil del autor en Civitai: https://civitai.com/user/AriaMaiven
- Comisiones (Fiverr): https://www.fiverr.com/s/qb5k0X5
