# nuvoid/radiance-qwen-image-edit-2511

## Resumen

`nuvoid/radiance-qwen-image-edit-2511` es una colección de cuatro contenedores en formato RAD2 del modelo de edición de imagen Qwen-Image-Edit-2511, convertidos por el usuario nuvoid con la herramienta `rad-convert` para el motor de inferencia Radiance 2.9.0. El modelo subyacente es un sistema multimodal de edición de imagen a imagen que combina un codificador de texto Qwen2.5-VL-7B, un transformer de difusión MMDiT de doble flujo con 60 capas y un VAE heredado de Wan 2.1, todo bajo la arquitectura interna denominada `qwenimageeditplus`.

El repositorio no aporta pesos nuevos: su valor está en ofrecer versiones cuantizadas (BF16, IQ8R, IQ8R derivada de GGUF e IQ4R asimétrica) listas para servir en Radiance, un motor orientado a GPUs AMD Radeon (gfx1201), cuando no existía ningún contenedor `.rad` de la comunidad para este modelo. La conversión incluye recetas de cuantización round-to-nearest sin datos de calibración, un parche para ejecución en dos tarjetas (tp 2) y mediciones de fidelidad (PSNR frente a BF16) sobre una única edición de prueba.

Es relevante para desarrolladores que despliegan edición de imagen guiada por instrucciones en hardware AMD con memoria limitada: la variante IQ4R cabe en una sola GPU de 32 GiB (11,82 GiB de VRAM declarada) y la IQ8R reproduce BF16 con 48,6 dB de PSNR a la mitad de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwenimageeditplus`: Qwen2.5-VL-7B (codificador de texto/vision), MMDiT de doble flujo de 60 capas, VAE de Wan 2.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configuracion de ejemplo: `max-model-len: 16384`) |
| Tipos de cuantizacion | BF16 (sin cuantizar), IQ8R (int8 rotado, RTN), IQ8R desde GGUF Q8_0, IQ4R (u4 asimetrica rotada, RTN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores RAD2 (`.rad`) con sidecar `.rad.sha256` y receta de conversion; modelo base en safetensors y GGUF |
| Tamano del repositorio | 132,5 GB |
| Tamano por variante | BF16: 52,58 GiB; IQ8R: 27,63 GiB; IQ8R-GGUF: 27,63 GiB; IQ4R: 15,57 GiB |
| Pipeline | image-to-image (edicion de imagen con imagenes de referencia) |
| Modelo base | Qwen/Qwen-Image-Edit-2511 y unsloth/Qwen-Image-Edit-2511-GGUF |

## Arquitectura y entrenamiento

La arquitectura `qwenimageeditplus` integra tres componentes: un codificador multimodal Qwen2.5-VL-7B que procesa la instruccion textual y las imagenes de referencia, un transformer de difusion MMDiT (Multi-Modal Diffusion Transformer) de doble flujo con 60 capas que genera el latente editado, y el VAE de Wan 2.1 para codificar y decodificar imagenes. El pipeline es de tipo image-to-image: recibe una o varias imagenes de referencia y una instruccion en lenguaje natural, y produce una imagen editada respetando el contenido no modificado.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Las innovaciones tecnicas documentadas en este repositorio son de despliegue, no de entrenamiento: cuantizacion round-to-nearest con transformada FWHT-128 y agrupacion de escalas (grupo 256 en IQ8R, grupo 128 en IQ4R), conversion desde GGUF mediante `tools/gguf_bridge.py` (que de-cuantiza 773 tensores Q8_0, 1087 F32 y 73 BF16 a bf16 round-to-nearest-even) y un parche (`qwenimageeditplus-tp2-all_reduce.patch`) que elimina un parametro `row` no declarado en el esquema de `all_reduce` para permitir la ejecucion en dos tarjetas. El error maximo de cuantizacion medido es 1,15e-02 en IQ8R y 1,25e-01 en IQ4R, ambos en `dit.blk.59.img_mlp_out`.

## Capacidades

- Edicion de imagen guiada por instrucciones en lenguaje natural: cambio de color, textura o atributos concretos preservando el resto de la escena (handle, pico, tapa, reflejos, iluminacion, encuadre y fondo en el ejemplo de prueba).
- Edicion con imagenes de referencia: el pipeline acepta imagenes de referencia (`image-gen-max-refs: 1` en la configuracion de ejemplo).
- Comprension multimodal de la instruccion mediante el codificador Qwen2.5-VL-7B.
- Generacion y edicion a resoluciones de hasta 1024x1024 en las pruebas documentadas (`image-gen-max-pixels: 1048576`).
- No hay informacion sobre soporte de tool calling, agentes, modo thinking, audio o capacidades multilingues especificas.

## Casos de uso

- Retoque de producto en comercio electronico: sustituir el color de un articulo (por ejemplo, esmalte rojo a azul cobalto) manteniendo reflejos, iluminacion y fondo intactos, usando la variante IQ8R que es visualmente indistinguible de BF16.
- Prototipado de variantes de diseno: generar variaciones controladas de un diseno base (color, material, textura) a partir de una imagen de referencia y una instruccion textual, con la IQ4R en una sola GPU de 32 GiB para iteracion rapida.
- Edicion localizada en flujos de marketing: modificar un elemento concreto de una fotografia publicitaria sin reencuadrar ni regenerar la escena completa, gracias al modo image-to-image con preservacion de contexto.
- Despliegue en infraestructura AMD: servir el modelo en GPUs Radeon AI PRO R9700 (gfx1201) mediante Radiance 2.9.0, usando IQ8R en tp 2 con el parche de `all_reduce` o IQ4R en tp 1 con el plugin estandar.
- Evaluacion de cuantizaciones en pipelines de investigacion: comparar fidelidad frente a BF16 (48,6 dB en IQ8R, 27,6 dB en IQ4R) para decidir el compromiso entre VRAM y calidad en un caso de edicion concreto.
- Integracion en herramientas de edicion asistida: conectar el pipeline image-to-image a una interfaz donde el usuario seleccione una region o describa un cambio, aprovechando la ventana de contexto configurable de hasta 16384 tokens para instrucciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor documenta una medicion propia sobre una unica edicion de 1024x1024 con una imagen de referencia, semilla 1797387404 y pasos y guia por defecto, en una maquina con 2x AMD Radeon AI PRO R9700 (32 GiB cada una) y Radiance 2.9.0:

| Contenedor | Tarjetas | Carga | VRAM declarada | PSNR frente a BF16 |
|---|---|---|---|---|
| BF16 | tp 2 (plugin parcheado) | 29,5 s | 26,70 GiB por tarjeta | referencia |
| IQ8R | tp 2 (plugin parcheado) | 16,9 s | no disponible | 48,6 dB |
| IQ8R desde GGUF | tp 2 (plugin parcheado) | 16,6 s | no disponible | 48,0 dB |
| IQ4R | tp 1 (plugin estandar) | 12,1 s | 11,82 GiB | 27,6 dB |

La edicion con IQ4R se renderizo en 134 s en una sola tarjeta. El autor advierte que estos numeros provienen de un unico prompt y semilla y no constituyen un benchmark.

## Requisitos de hardware

- VRAM estimada: 26,70 GiB por tarjeta para BF16 en tp 2; 11,82 GiB para IQ4R en tp 1. Las variantes IQ8R (27,63 GiB de fichero) requieren tp 2 segun la configuracion documentada.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GiB cada una) para BF16 e IQ8R; 1x Radeon AI PRO R9700 para IQ4R. No hay datos de compatibilidad con GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: no hay datos; el modelo base completo (52,58 GiB en BF16) y las variantes IQ8R (27,63 GiB) superan la VRAM de GPUs de consumo habituales, y la IQ4R (15,57 GiB) queda por encima de 16 GB en el fichero, aunque la VRAM declarada en ejecucion es de 11,82 GiB.
- Opciones de despliegue: motor Radiance 2.9.0 con contenedores `.rad`; para tp 2 es obligatorio compilar el plugin `qwenimageeditplus.so` con el parche `qwenimageeditplus-tp2-all_reduce.patch` y montarlo sobre `/opt/radiance/share/radiance/architectures/qwenimageeditplus.so`. En tp 1 el plugin estandar funciona. La variante IQ4R asimetrica sirve en el kernel `w4a8i8_asym`; la simetrica falla en gfx1201 por falta de kernel para M > 64.
- Latencia y throughput: carga de 29,5 s (BF16), 16,9 s (IQ8R), 16,6 s (IQ8R-GGUF) y 12,1 s (IQ4R); una edicion IQ4R en una tarjeta tardo 134 s. No hay datos de throughput para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nuvoid/radiance-qwen-image-edit-2511 (este) | no disponible | no disponible (config: 16384) | RAD2 | Apache 2.0 | Cuantizaciones BF16/IQ8R/IQ4R para Radiance en AMD |
| Qwen/Qwen-Image-Edit-2511 | no disponible | no disponible | safetensors | Apache 2.0 | Modelo base original; requiere el motor de Qwen |
| unsloth/Qwen-Image-Edit-2511-GGUF | no disponible | no disponible | GGUF (Q8_0) | Apache 2.0 | Version GGUF del transformer para llama.cpp y similares |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Las mediciones de calidad (PSNR y tiempos) provienen de un unico prompt y semilla; el autor indica explicitamente que no son un benchmark.
- La variante IQ4R degrada la fidelidad: el color resultante es mas oscuro y apagado y el esmalte muestra textura con ruido (27,6 dB de PSNR frente a BF16).
- Stock Radiance 2.9.0 no puede cargar esta arquitectura en dos tarjetas sin el parche de `all_reduce`; en tp 2 es imprescindible compilar y montar el plugin parcheado.
- La receta IQ4R simetrica convierte pero falla al servir en gfx1201 (`unsupported` en `gemm_nt_q i8a8h` para M > 64); solo la asimetrica es utilizable.
- La receta stock `qwen-image-edit-2511-iq4r-v4.recipe` es GPTQ y requiere Hessianos de calibracion RADGRAM2 no publicados; todas las recetas de este repositorio son RTN sin calibracion.
- La conversion desde GGUF requiere el puente `gguf_bridge.py`, ya que `rad-convert` 2.9.0 no tiene lector `qwenimageeditplus` para `gguf_ftype_7`; solo los pesos del MMDiT provienen del GGUF.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de idioma ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-16; no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-qwen-image-edit-2511
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Version GGUF del modelo base: https://huggingface.co/unsloth/Qwen-Image-Edit-2511-GGUF
- Resultados de busqueda web (no relacionados con el modelo): https://github.com/nidhinjs/prompt-master y https://github.com/AgriciDaniel/banana-claude
