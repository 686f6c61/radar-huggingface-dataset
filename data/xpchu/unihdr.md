# xpchu/UniHDR

## Resumen

UniHDR es un adaptador de reconstruccion HDR (high dynamic range) a partir de una sola imagen de 8 bits, desarrollado por Xiaopan Chu, Guanzhou Ji y Zheng Zheng (Northeastern University). El modelo toma una fotografia convencional o una panoramica equirectangular de 360 grados y genera radiancia HDR lineal: conserva lo que la camara midio y sintetiza la luz que la camara recorto por saturacion. Resuelve el problema clasico del inverse tone mapping sin necesidad de multiples exposiciones ni de una curva de respuesta conocida a priori.

Tecnicamente no es un modelo completo, sino un adaptador sobre Qwen/Qwen-Image-Edit-2511: un LoRA de rango 64 en bf16 aplicado al transformer y un decoder VAE reentrenado en fp32 que sustituye al del modelo base manteniendo el encoder intacto. El repositorio ocupa 1,5 GB y la inferencia se ejecuta mediante el codigo del repositorio de GitHub asociado, no directamente con `diffusers` pese a la etiqueta de libreria.

Es relevante porque unifica dos dominios (fotos en perspectiva y panoramas 360) en un unico modelo, a resolucion de entrada y en una sola pasada, y porque deriva la curva de respuesta inversa de la propia generacion en dos pasos de muestreo, sin estimador separado. La salida es un EXR RGB lineal en unidades del punto de recorte de la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (LoRA + decoder VAE) sobre el diffusion transformer de Qwen-Image-Edit-2511 |
| Parametros totales | no disponible (el adaptador es un LoRA de rango 64; el modelo base no se detalla en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | LoRA en bf16; decoder VAE en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`unihdr_lora.safetensors`, `unihdr_decoder.safetensors`) |
| Tamano del repositorio | 1,5 GB |
| Resolucion de salida | Resolucion de la entrada, en una sola pasada |
| Formato de salida | OpenEXR RGB lineal (1.0 = punto de recorte de la entrada de 8 bits) |

## Arquitectura y entrenamiento

UniHDR se apoya en el pipeline de edicion de imagen de Qwen-Image-Edit-2511. Sobre el transformer se aplica un LoRA de rango 64 en bf16, y el decoder VAE se afina en fp32 sobre una codificacion de tone mapping que abarca seis decadas por encima del punto de recorte. El encoder VAE del modelo base no se modifica. La entrada 8-bit condiciona el diffusion transformer y un pase de dos pasos de muestreo produce la curva de respuesta inversa de la camara, que linealiza la entrada para construir el latente de anclaje.

La innovacion principal es el anclaje adaptativo al ruido (noise-adaptive anchoring): la region no recortada se mantiene fijada a la entrada durante todos los pasos de muestreo salvo los ultimos K, y el ruido de sensor de la entrada determina K, de modo que una entrada limpia se conserva tal cual y una ruidosa se denoisa. El muestreo anclado preserva las celdas no recortadas y genera solo las recortadas. No se detallan en la informacion el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconstruccion HDR de una sola imagen de 8 bits a radiancia lineal, en una sola pasada.
- Manejo conjunto de fotos en perspectiva y panoramas equirectangulares de 360 grados (modo `--panorama`).
- Generalizacion a distintas respuestas de camara y de pelicula.
- Estimacion implicita de la curva de respuesta inversa de la camara en dos pasos de muestreo.
- Denoising adaptativo segun el nivel de ruido de sensor de la entrada.
- Salida en formato OpenEXR lineal, con 1.0 igual al punto de recorte de la entrada.
- Capacidad de generar fuentes de luz muy por encima del recorte: en el ejemplo de la model card, un sol que en la panoramica alcanza 15,8 stops por encima del punto de recorte (15,7 en el ground truth).
- No se documentan tool calling, agentes, ni capacidades de texto, audio o vision general.

## Casos de uso

- Restauracion de fotografias saturadas: recuperar detalle y color en cielos, ventanas o reflejos quemados de imagenes de camara movil, generando un EXR lineal apto para etalonaje posterior.
- Produccion de panoramas 360 para VR: convertir capturas equirectangulares de 8 bits en HDR para iluminacion de escenas y entornos inmersivos, gracias al modo panorama dedicado.
- Iluminacion basada en imagen (IBL) en pipelines 3D: obtener mapas de entorno HDR a partir de una sola foto para usarlos como fuentes de luz en renderizado, aprovechando la salida EXR en unidades fisicas relativas.
- Postproduccion VFX: reconstruir placas HDR de referencia rapida desde stills de 8 bits cuando no se dispone de bracketing, reduciendo la dependencia de capturas multi-exposicion.
- Archivo y patrimonio digital: realzar fotografias historicas o digitalizaciones con rango dinamico limitado a un espacio HDR para conservacion y reetiquetado.
- Previsualizacion de contenido HDR en flujos de streaming: generar versiones HDR de material SDR para pruebas de color y validacion de displays antes de la masterizacion definitiva.
- Investigacion en vision por computador: disponer de pares SDR-HDR sinteticos para entrenar o evaluar modelos de inverse tone mapping, dado el caracter universal del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta un dato cualitativo de la figura 1: en una panoramica, el sol generado alcanza 15,8 stops por encima del punto de recorte de la entrada, frente a 15,7 en el ground truth. Se indica ademas un tiempo de inferencia de aproximadamente diez segundos por imagen en una GPU NVIDIA B200.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa 1,5 GB, pero requiere cargar el modelo base Qwen-Image-Edit-2511 completo, cuyo consumo de VRAM no se detalla en la informacion.
- GPU de referencia: NVIDIA B200, con unos diez segundos por imagen segun la model card.
- GPU consumer: no confirmado; la viabilidad en RTX 4090 u otras consumer depende del modelo base y no se especifica.
- Despliegue: mediante el repositorio de GitHub (`scripts/infer.py`) con el modelo base, el LoRA y el decoder descargados por `hf download`. La etiqueta indica `diffusers`, pero la carga documentada se hace a traves del codigo del repositorio.
- Latencia y throughput: aproximadamente 10 s por imagen en una B200; no se aportan cifras de throughput por lotes.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos de reconstruccion HDR de una sola imagen, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, UniHDR se distingue por ser un adaptador sobre un modelo de edicion de imagen generativo (Qwen-Image-Edit-2511) en lugar de una red dedicada de inverse tone mapping, y por cubrir tanto perspectiva como panoramica 360 en un unico checkpoint bajo licencia Apache 2.0.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen-Image-Edit-2511 y el codigo del repositorio de GitHub para la inferencia.
- No se documentan sesgos, tasas de alucinacion ni evaluacion cuantitativa; al ser un modelo generativo, la reconstruccion de regiones recortadas es plausible pero no verificable contra la escena real.
- La salida esta en unidades del punto de recorte de la entrada, no en valores radiometricos absolutos calibrados.
- El rendimiento depende del ruido de sensor de la entrada (el anclaje adaptativo ajusta K en consecuencia); entradas muy ruidosas pueden alterar la fidelidad de la region no recortada.
- No se especifican idiomas soportados ni capacidades de texto; el uso esta acotado a imagen.
- Licencia Apache 2.0, igual que el modelo base, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen-Image-Edit-2511 de forma independiente.
- No se documentan cuantizaciones alternativas ni soporte nativo en `diffusers`, lo que puede limitar el despliegue en entornos estandarizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xpchu/UniHDR
- Paper (arXiv): https://arxiv.org/abs/2611.40149
- Repositorio GitHub: https://github.com/xpchu/UniHDR
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
