# TensorForger/Steppe-KVAE3.0-to-AyVAE-2D

## Resumen
Steppe-KVAE3.0-to-AyVAE-2D es un traductor de espacios latentes desarrollado por TensorForger que convierte las medias posteriores del codificador 2D de KVAE-2D-3.0 (Kandinsky Lab) a codigos del espacio latente de AyVAE-2D. El problema que resuelve es de interoperabilidad entre dos codecs de imagen: aunque AyVAE se inicializo a partir de KVAE, sus codificadores y convenciones latentes no coinciden, por lo que un latente de KVAE no se puede decodificar directamente con AyVAE. El modelo aprende una proyeccion y genera el residuo en el espacio AyVAE, manteniendo fijas las dimensiones originales de la imagen.

Es relevante para pipelines de difusion e image-to-image donde se quiere migrar de KVAE a AyVAE sin recodificar desde RGB (con la perdida y el coste computacional que ello implica) y para flujos de ampliacion (upscaling) con Steppe-AyVAE-2D y AyVAE-2D. Se distribuye en dos variantes (1 paso y 4 pasos) en formato safetensors, con licencia MIT, e incluye soporte para ComfyUI mediante un paquete standalone. El repositorio ocupa aproximadamente 0,5 GB y el modelo trabaja sobre mapas latentes de forma [B, 32, H/8, W/8] a [B, 48, H/8, W/8].

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (traductor de latentes con proyeccion aprendida y generacion de residuo en espacio AyVAE) |
| Parametros totales | No disponible (los nombres de fichero indican la variante de 100M; no se detalla el conteo oficial) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No aplica (modelo de imagen sobre tensiones latentes; no dispone de contexto de texto) |
| Tipos de cuantizacion | BF16 (eager BF16 en las mediciones); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Adicionalmente, el mapeo de tensores es: entrada `[B, 32, H/8, W/8]` (media posterior cruda del codificador 2D de KVAE-2D-3.0, antes de normalizacion del dataset) y salida AyVAE `[B, 48, H/8, W/8]`. Los ultimos 16 canales de la salida son ceros, lo que representa una imagen opaca.

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna (numero de capas, atencion o bloques), pero si el mecanismo funcional: ambos traductores usan una proyeccion aprendida de la fuente y generan el residuo en el espacio AyVAE. La variante base aplica cuatro pasos Euler corregidos con shift 1.25; la variante de un paso se destilo a partir de la de cuatro pasos. El modelo se evalua en inferencia BF16 en modo eager sobre CUDA.

No se publican datos sobre la composicion del dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre el uso de tecnicas de alineacion. Si se documenta el protocolo de evaluacion: el codificador fuente del VAE codifico 1.000 fotografias de Axis-V1 a 1024 x 1024; las rutas nativa y traducida decodifican al mismo tamano sin upscaling, y el Patch FID se calcula sobre recortes nativos de 256 x 256. Los latentes fuente de la galeria se obtuvieron codificando imagenes RGB generadas con FLUX.2 Klein 4B y Z-Image Turbo.

## Capacidades
- Traduccion de latentes KVAE-2D-3.0 (32 canales) a latentes AyVAE-2D (48 canales) preservando anchura y altura originales con stride 1/8.
- Generacion del residuo en el espacio AyVAE sobre la proyeccion de la fuente, en 1 paso o 4 pasos.
- Compatibilidad con flujos de ampliacion encadenados a Steppe-AyVAE-2D (escala 2x y 4x) y decodificacion posterior con AyVAE-2D en esfuerzo High y Medium.
- Integracion con ComfyUI mediante el paquete ComfyUI-Steppe y uso en Python con los modulos `load_translator`, `load_ayvae` y `TranslateSettings`.
- Salida opaca garantizada: los 16 canales extra se dejan a cero.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad de lenguaje; su dominio es exclusivamente el procesado de latentes de imagen.

## Casos de uso
- Migracion de pipelines difusion de KVAE a AyVAE: si un proyecto genera imagenes con modelos que producen latentes KVAE-2D-3.0, el traductor permite decodificar con AyVAE-2D sin volver a codificar desde RGB, evitando la perdida de reconstruccion del paso de recodificacion.
- Ampliacion (upscaling) encadenada: para obtener 2x o 4x, se traduce el latente KVAE a AyVAE en una o cuatro pasos y se pasa el resultado por Steppe-AyVAE-2D antes de decodificar con AyVAE-2D High; el pipeline completo mantiene la resolucion base y escala en el espacio latente.
- Restauracion o retoque image-to-image en ComfyUI: mediante el nodo del paquete ComfyUI-Steppe, se introducen latentes KVAE en un flujo de edicion basado en AyVAE para aplicar modificaciones y decodificar con el codec objetivo.
- Generacion de comparativas de calidad entre codecs: el protocolo de evaluacion (1.000 imagenes Axis-V1 a 1024 x 1024, Patch FID en recortes 256 x 256, FID y PSNR) permite reproducir mediciones para decidir que codec usar en produccion.
- Prototipado rapido con la variante de 1 paso: 32,7 ms por traduccion a 1024 x 1024 en una RTX 5090 (mediana de 60 ejecuciones en caliente, batch 1, BF16 eager) la hacen adecuada para iteracion interactiva en entornos de diseno.
- Investigacion sobre espacios latentes: el modelo sirve como sonda para estudiar la relacion geometrica entre dos codecs emparentados (AyVAE inicializado desde KVAE), comparando medias posteriores crudas y convenciones de normalizacion.
- Evaluacion de galerias y demos interactivas: los Spaces de galeria y de upscale del autor ilustran el flujo completo y sirven de referencia para integraciones propias.

## Benchmarks y rendimiento

Los datos publicados comparan rutas de decodificacion sobre 1.000 fotografias Axis-V1 codificadas a 1024 x 1024, sin upscaling:

| Ruta de decodificacion | Patch FID (menor es mejor) | FID (menor es mejor) | PSNR en dB (mayor es mejor) |
|---|---:|---:|---:|
| Nativa | 1.698 | 0.929 | 37.33 |
| 1 paso -> High | 0.524 | 1.229 | 36.41 |
| 4 pasos -> High | 0.517 | 1.196 | 36.43 |
| 1 paso -> Medium | 0.727 | No disponible | No disponible |

Rendimiento temporal (mediana de 60 traducciones en caliente, RTX 5090, batch 1, BF16 eager, incluyendo transferencias CPU-GPU y de vuelta para un latente sintetico con semilla de 1024 x 1024):

| Fichero del traductor | Pasos | Tiempo a 1024² |
|---|---:|---:|
| `steppe_kvae_3_0_to_ayvae_2d_100M_1step.safetensors` | 1 | 32.7 ms |
| `steppe_kvae_3_0_to_ayvae_2d_100M_base.safetensors` | 4 | 125.4 ms |

No se han publicado resultados de benchmarks de otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no se publica una cifra explicita; el repositorio ocupa 0,5 GB e incluye dos ficheros de traductor con un codigo de variante "100M", por lo que la huella de pesos es pequena y cabe con holgura en tarjetas consumer. Las mediciones se realizaron con BF16 y batch 1.
- GPU recomendadas: el autor reporta mediciones en RTX 5090; por tamano, el modelo puede ejecutarse en cualquier GPU CUDA moderna, incluidas RTX 4090 y tarjetas de gama media, aunque no se documentan tiempos para estas.
- Cabe en GPU consumer: si, segun el tamano del repositorio y las cifras de 100M en los nombres de fichero, aunque no se detalla la VRAM minima de la decodificacion AyVAE asociada.
- Opciones de despliegue: paquete standalone de Python (`steppe`, con `TranslateSettings`, `load_translator`, `load_ayvae`) y nodos ComfyUI del repositorio ComfyUI-Steppe. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 32,7 ms (1 paso) y 125,4 ms (4 pasos) por latente de 1024 x 1024 en RTX 5090, batch 1, BF16 eager, incluyendo transferencias. La generacion, el upscaling y la decodificacion del VAE son etapas separadas y no estan incluidas en esas cifras.

## Comparativa con modelos similares

| Aspecto | Steppe-KVAE3.0-to-AyVAE-2D | Steppe-AyVAE-2D | AyVAE-2D |
|---|---|---|---|
| Funcion | Traduccion de latentes KVAE a AyVAE | Ampliacion de latentes AyVAE | Decodificacion de latentes AyVAE a RGB |
| Tamano | Variantes con etiqueta 100M | Variante Recursive 500M | No disponible |
| Entrada/salida | [B, 32, H/8, W/8] -> [B, 48, H/8, W/8] | Latentes AyVAE ampliados | Latentes -> RGB |
| Licencia | MIT | No disponible en la informacion | No disponible en la informacion |
| Disponibilidad | Hugging Face y ComfyUI-Steppe | Hugging Face | Hugging Face |

El codec fuente, Kandinsky Lab KVAE-2D-3.0, es el modelo con el que se define la compatibilidad de entrada; no se dispone de sus especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere la media posterior cruda del codificador 2D de KVAE-2D-3.0, antes de normalizacion del dataset; un fichero que cargue como un VAE no relacionado puede producir un stride distinto y resultados invalidos. Se debe verificar que una imagen de 1024 x 1024 da una rejilla latente de 128 x 128.
- El cargador VAE estandar de ComfyUI no dispone de codificador nativo para el formato KVAE; los ejemplos de la model card son comparativas de imagen y requieren el codificador de referencia o el paquete standalone.
- La salida es siempre opaca (ultimos 16 canales a cero), por lo que no admite imagenes con canal alfa.
- Riesgo de alucinacion en la reconstruccion de detalle fino: en el ejemplo documentado de una hoja a contraluz, las nerviaciones mayores mantienen su forma, pero las mas pequenas pueden reconectarse de forma distinta tras la ampliacion.
- La traduccion degrada ligeramente la fidelidad respecto a la decodificacion nativa: PSNR baja de 37,33 dB a 36,41-36,43 dB y FID sube de 0,929 a 1,196-1,229, si bien el Patch FID mejora de 1,698 a 0,517-0,524.
- No se documentan sesgos, idiomas, ni comportamiento fuera del dominio de fotografias naturales e ilustraciones evaluadas.
- No se especifican restricciones de uso comercial; la licencia MIT las permite de forma general, pero el encadenamiento con AyVAE-2D y KVAE-2D-3.0 puede estar sujeto a las condiciones de esos modelos, no detalladas aqui.
- No se documenta soporte de cuantizacion a 8 o 4 bits ni de aceleradores no CUDA (CPU, ROCm); el pie de ejemplo asume CUDA.

## Enlaces
- [TensorForger/Steppe-KVAE3.0-to-AyVAE-2D](https://huggingface.co/TensorForger/Steppe-KVAE3.0-to-AyVAE-2D)
- [Kandinsky Lab KVAE-2D-3.0](https://huggingface.co/kandinskylab/KVAE-2D-3.0)
- [TensorForger/AyVAE-2D](https://huggingface.co/TensorForger/AyVAE-2D)
- [TensorForger/Steppe-AyVAE-2D](https://huggingface.co/TensorForger/Steppe-AyVAE-2D)
- [Steppe 2 collection](https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2)
- [Steppe-2-Gallery](https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery)
- [Steppe (Space de upscale)](https://huggingface.co/spaces/TensorForger/Steppe)
- [ComfyUI-Steppe (repositorio)](https://github.com/TensorForger/ComfyUI-Steppe)
- [Dataset Axis-V1](https://huggingface.co/datasets/refine-axis/axis-v1_1k)
