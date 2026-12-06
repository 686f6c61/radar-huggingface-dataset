# xpchu/UniHDR

## Resumen

UniHDR es un adaptador (LoRA más un decodificador VAE afinado) que convierte una única imagen de 8 bits en radiancia HDR lineal, es decir, reconstruye la informacion de luminancia que la camara recorto por saturacion. Lo desarrollan Xiaopan Chu, Guanzhou Ji y Zheng Zheng (Northeastern University) y se publica bajo licencia Apache 2.0. El modelo parte de Qwen/Qwen-Image-Edit-2511 como base y se distribuye como pesos de adaptador, no como un modelo completo.

La relevancia practica esta en que un solo modelo cubre dos dominios habitualmente tratados por separado: fotografias en perspectiva y panoramas equirectangulares de 360 grados, a la resolucion de entrada y en una sola pasada. En lugar de estimar una curva de respuesta de camara con un modulo aparte, UniHDR la obtiene del propio generador en dos pasos de muestreo, y ancla la region no recortada del input para conservar lo que el sensor midio mientras genera las zonas quemadas.

El repositorio ocupa 1,5 GB y contiene dos ficheros: un LoRA de rango 64 en bf16 para el transformer y un decodificador VAE afinado en fp32. La inferencia produce un OpenEXR RGB lineal en unidades del punto de recorte del input (1.0 equivale al valor mas brillante almacenable en 8 bits). Segun el autor, una imagen tarda unos diez segundos en una GPU NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre el transformer de Qwen-Image-Edit-2511, mas decodificador VAE afinado |
| Parametros totales | no disponible (el repo pesa 1,5 GB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | no disponible (pesos en bf16 para el LoRA y fp32 para el decodificador) |
| Idiomas soportados | no disponible (modelo de imagen; los captions de entrada se pasan en JSON) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`unihdr_lora.safetensors`, `unihdr_decoder.safetensors`) |

## Arquitectura y entrenamiento

UniHDR se construye sobre un transformer de difusion para edicion de imagen (Qwen-Image-Edit-2511). El adaptador es un LoRA de rango 64 en bf16 aplicado al transformer, acompanado de un decodificador VAE afinado en fp32 que sustituye al del modelo base; el encoder VAE permanece sin cambios. El decodificador se ha ajustado sobre una codificacion de tone mapping que abarca seis decadas por encima del punto de recorte, lo que permite representar fuentes de luz muy por encima del rango del input de 8 bits.

El metodo introduce dos innovaciones descritas en la model card. Primero, un anclaje adaptado al ruido: la region no recortada se mantiene fija en el valor del input durante todos los pasos de muestreo salvo los ultimos K, y es el ruido del sensor del input el que fija K, de modo que una entrada limpia se conserva tal cual y una ruidosa se denoisa. Segundo, la curva de respuesta inversa de la camara se obtiene del propio generador con dos pasos de muestreo, sin estimador separado ni curva asumida; esa curva linealiza el input para construir el latente de anclaje. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Reconstruccion HDR a partir de una sola imagen de 8 bits, generando un OpenEXR RGB lineal.
- Inverse tone mapping: recupera fuentes de luz recortadas (el ejemplo de la model card muestra un sol que alcanza 15,8 stops por encima del punto de recorte del input, frente a 15,7 en el ground truth).
- Soporte conjunto de fotografias en perspectiva y panoramas equirectangulares de 360 grados (bandera `--panorama` para entradas 2:1).
- Funcionamiento a la resolucion de entrada y en una sola pasada.
- Estimacion implicita de la curva de respuesta de camara y de pelicula a partir del generador.
- Anclaje adaptado al ruido del sensor para preservar la region no recortada.
- Entrada condicionada por captions (fichero `captions.json` en el ejemplo de uso).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Postproduccion fotografica: convertir un RAW o JPEG de 8 bits en un EXR lineal para trabajar con rango dinamico completo en composicion y etalonaje, aprovechando que el modelo conserva la region medida y solo sintetiza la recortada.
- Creacion de contenido VR y 360: reconstruir la luminancia de panoramas equirectangulares capturados con camaras de un solo disparo, donde el sol y las luces especulares suelen quedar quemados, usando la bandera de panorama del script de inferencia.
- Archivo y restauracion de material filmico: el modelo cubre respuestas de camara y de pelicula, lo que permite linealizar escaneos de negativo o positivado con luces recortadas antes de un proceso de restauracion.
- Generacion de assets para iluminacion en motores 3D: producir mapas de entorno HDR a partir de fotografias o panoramas LDR para usarlos como environment maps en renderizado basado en fisica.
- Aumento de datos para vision por computador: generar pares LDR/HDR lineales a partir de imagenes existentes para entrenar modelos de tone mapping, deteccion en condiciones de alto contraste o estimacion de iluminacion.
- Investigacion en inverse tone mapping: servir como linea base reproducible (pesos Apache 2.0 y codigo en GitHub) para comparar metodos de reconstruccion HDR desde una sola exposicion.
- Previsualizacion en pipelines de VFX: obtener rapidamente (unos diez segundos por imagen en una B200) una version HDR provisional de placas de fondo antes del trabajo manual de recuperacion de luces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una comparacion cualitativa y numerica puntual: en el ejemplo del panorama, el sol alcanza 15,8 stops por encima del punto de recorte del input en UniHDR, frente a 15,7 en el ground truth.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; requiere cargar el modelo base Qwen/Qwen-Image-Edit-2511 completo mas el LoRA y el decodificador afinado, por lo que la VRAM vendra dominada por el transformer base y no por el adaptador (1,5 GB en disco).
- GPU recomendadas: el autor reporta unos diez segundos por imagen en una NVIDIA B200; no se documentan tiempos en otras GPU.
- GPU de consumo: no disponible; no se confirma que quepa en tarjetas consumer como la RTX 4090.
- Opciones de despliegue: el codigo de inferencia del repositorio de GitHub (`scripts/infer.py`), que carga el modelo base, el LoRA y el decodificador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a texto y no aplican a este pipeline).
- Latencia y throughput: aproximadamente diez segundos por imagen en una B200 segun el autor; sin datos de throughput por lotes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros metodos de reconstruccion HDR o inverse tone mapping, ni sus especificaciones.

## Limitaciones y advertencias

- Solo se dispone de una comparacion cualitativa en la model card; no hay benchmarks publicados que permitan validar el rendimiento frente a metodos alternativos.
- El modelo genera la informacion recortada de forma plausible pero sintetica: las luces reconstruidas no son una medida real del sensor y pueden no corresponder a la escena fisica.
- Depende del modelo base Qwen/Qwen-Image-Edit-2511 y de su licencia; el adaptador se declara Apache 2.0 "como el modelo base", pero conviene verificar los terminos del modelo base para uso comercial.
- El anclaje adaptado al ruido depende de la estimacion de ruido del input; entradas muy ruidosas o con artefactos de compresion pueden degradar la region no recortada.
- No se documentan sesgos conocidos ni comportamiento multilingue; al ser un modelo de imagen, los riesgos de sesgo se refieren a la generacion visual, no evaluados en la informacion disponible.
- La salida esta en unidades del punto de recorte del input (1.0 = valor maximo de 8 bits), lo que exige un paso de escalado en el pipeline de produccion.
- El uso requiere clonar el repositorio de GitHub y ejecutar el script de inferencia; no hay integracion documentada con frameworks de difusion estandar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xpchu/UniHDR
- Paper (arXiv): https://arxiv.org/abs/2611.40149
- Repositorio GitHub: https://github.com/xpchu/UniHDR
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
