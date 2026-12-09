# solintellegence/SolPix

## Resumen

SolPix es un modelo de generacion de imagenes texto-a-imagen de 512x512 desarrollado por solintellegence (Sol Labs). Se trata de un transformer de flujo de aproximadamente 49 millones de parametros que predice latentes de imagen, combinado con dos componentes externos congelados: el codificador de texto Flan-T5 Base (768 caracteristicas, hasta 96 tokens) y el decodificador SANA 1.1 DC-AE F32C32. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a la generacion de imagenes fotorrealistas y editoriales a partir de descripciones textuales.

La arquitectura es un transformer conjunto texto/imagen en forma de U con 15 bloques, anchura oculta de 512, 8 cabezas de atencion de dimension 64, FFN SwiGLU de anchura 1.152, 7 conexiones de salto largas y mezcla local mediante convolucion depthwise 3x3. El objetivo de entrenamiento es rectified flow matching con muestreo temporal logit-normal. Los latentes de imagen tienen 32 canales con compresion espacial 32x, lo que da una rejilla latente de 16x16 para 512x512.

El checkpoint liberado corresponde al paso de optimizador 210.000 de un calendario configurado de 5.000.000 de pasos, entrenado sobre el dataset MONET v1.2.0 (174.603 ejemplos de entrenamiento y 9.300 de validacion). Es relevante por su tamano reducido (49M parametros en el generador) y su enfoque de flow matching con componentes congelados, lo que facilita el despliegue en hardware modesto, aunque el autor no ha publicado benchmarks formales de calidad o seguimiento de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conjunto texto/imagen en forma de U, 15 bloques, flow matching |
| Parametros totales | Aproximadamente 49M (solo el generador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens de texto (Flan-T5 Base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el codificador Flan-T5 Base soporta multiples idiomas, pero el modelo no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (.pt), repo de 0,8 GB |

## Arquitectura y entrenamiento

SolPixTransformer2D predice la velocidad del latente dentro de un esquema de rectified flow matching. La ruta de flujo se define como `x_t = (1 - t) x_clean + t noise`, con muestreo de t=1 a t=0. El transformer tiene anchura 512, 8 cabezas de atencion de dimension 64, FFN SwiGLU de anchura 1.152, condicionamiento mediante adaptive layer normalization compartida, mezcla local con convolucion depthwise 3x3 y 7 conexiones de salto largas en la estructura en U. Los latentes de imagen son de 32 canales con compresion espacial 32x, resultando en una rejilla de 16x16 para imagenes de 512x512. El codificador de texto es Flan-T5 Base congelado (768 caracteristicas, hasta 96 tokens) y el decodificador es el SANA 1.1 DC-AE F32C32 congelado; ambos se descargan como dependencias separadas.

El entrenamiento uso MONET v1.2.0 con semilla de curacion 20260924, compuesto por 174.603 ejemplos de entrenamiento y 9.300 de validacion. MONET se nutre de CC12M, CommonCatalog-CC-BY, COYO, Diffusion-Aesthetic-4K y LAION, con subtitulos sinteticos de Flux Klein, Flux Schnell y Z-Image. La curacion verifica resolucion, estetica, contenido NSFW, marcas de agua y duplicados cercanos. Los latentes SANA F32C32 y los estados de Flan-T5 Base se precalcularon antes del entrenamiento. La continuacion v1.0 en Windows uso BF16 en una unica RTX 3080 Ti con batch size 4 y acumulacion de gradiente 16. El checkpoint liberado es el paso 210.000; la continuacion documentada 1.1 mantiene el mismo split y apunta al paso 300.000.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 512x512.
- Generacion fotorrealista orientada a fotografia documental, editorial, de producto, paisaje y vida salvaje (segun los ejemplos de la model card).
- Composicion de escenas con multiples sujetos y elementos (por ejemplo, varias personas compartiendo comida, reflejos en pavimento mojado).
- Control de semilla para reproducibilidad de resultados.
- Ajuste de pasos de muestreo y escala de guia (classifier-free guidance) en inferencia.
- Integracion con Euler como integrador por defecto.
- Soporte de inferencia en CUDA y CPU (esta ultima lenta).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision, audio ni comprension de imagenes.

## Casos de uso

- Generacion de ilustraciones editoriales: el modelo produce imagenes de estilo fotografico editorial (libros, cafes, interiores) adecuadas para acompanar articulos o blogs, gracias a su entrenamiento con datos esteticos filtrados de Diffusion-Aesthetic-4K.
- Prototipado rapido de conceptos visuales: con 49M parametros y un checkpoint de 0,8 GB, permite iterar rapidamente sobre ideas de diseno en hardware de consumo, usando semillas y escalas de guia para explorar variaciones.
- Generacion de imagenes de producto: los ejemplos de la model card incluyen fotografias de estudio de producto (por ejemplo, una tetera de cobalto sobre mesa de piedra), lo que lo hace util para maquetas de catalogo.
- Contenido para redes sociales y marketing: imagenes de 512x512 listas para publicacion, con control de estilo mediante prompt y semilla fija para mantener coherencia entre lotes.
- Educacion y demostraciones tecnicas: su arquitectura compacta de flow matching con componentes congelados lo convierte en un caso de estudio para ensenar generacion latente y rectified flow en cursos o talleres.
- Investigacion en generacion de imagenes de bajo coste: al requerir un solo checkpoint pequeno y usar Flan-T5 Base y SANA DC-AE congelados, es adecuado para experimentos academicos de ajuste fino o analisis de sesgos con recursos limitados.
- Generacion de fondos y escenas de paisaje: los ejemplos de paisajes (lago brumoso, bahia al atardecer, nieve al amanecer) permiten crear fondos para presentaciones o videojuegos con prompts descriptivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha ejecutado una evaluacion formal de calidad de imagen o seguimiento de prompt sobre este checkpoint, y que la galeria muestra ejemplos generados sin estimacion de calidad sobre un conjunto retenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un generador de 49M parametros y un checkpoint de 0,8 GB, la huella del generador es muy reducida, pero hay que sumar Flan-T5 Base y el autoencoder SANA DC-AE, que se descargan por separado.
- GPU recomendadas: el autor entreno en una RTX 3080 Ti (BF16), lo que sugiere que una GPU de consumo de gama alta es suficiente para inferencia; tambien cabe en GPUs con menos VRAM al ser el generador pequeno.
- Cabe en GPU de consumo: si, segun el entrenamiento documentado en una unica RTX 3080 Ti.
- Opciones de despliegue: script `generate.py` incluido en el repositorio, con PyTorch y CUDA; el autor no menciona integracion con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles; el autor solo indica que la inferencia en CPU es posible pero lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolPix | ~49M (generador) | 96 tokens | 512x512 | Apache 2.0 | Hugging Face (solintellegence/SolPix) |
| SANA 1.1 (referencia del decodificador) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| Flan-T5 Base (codificador) | No disponible en la informacion | 96 tokens | No aplica | No disponible | Hugging Face (google/flan-t5-base) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- No hay benchmark formal de calidad de imagen ni de seguimiento de prompt; el autor advierte de errores de composicion, artefactos y renderizado debil de texto y detalles finos.
- No incorpora clasificador de seguridad; el filtrado del dataset no elimina todos los sesgos ni asociaciones no deseadas.
- El modelo no declara idiomas soportados; el codificador Flan-T5 Base es multilingue, pero el comportamiento del generador con prompts en idiomas distintos del ingles no esta documentado.
- La ventana de texto esta limitada a 96 tokens, lo que restringe prompts largos o muy detallados.
- La licencia Apache 2.0 cubre el repositorio de SolPix, pero Flan-T5 y SANA DC-AE tienen licencias y terminos de uso propios que deben revisarse por separado.
- Las etiquetas de licencia de los registros del dataset (CC BY 4.0, Apache 2.0, Google permisiva, MIT) no otorgan una nueva licencia a sus contenidos; las imagenes y fragmentos del dataset no se redistribuyen en el repositorio.
- El checkpoint corresponde al paso 210.000 de un calendario de 5.000.000, por lo que el modelo no esta completamente entrenado segun el plan del autor.
- Riesgo de alucinacion visual y de asociaciones sesgadas derivadas de los datos de entrenamiento (LAION, CC12M, COYO, entre otros).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solintellegence/SolPix
- Dataset MONET v1.2.0: https://huggingface.co/datasets/jasperai/monet
- Codificador de texto Flan-T5 Base: https://huggingface.co/google/flan-t5-base
- Repositorio del modelo (incluye `generate.py`, `config.json` y `samples/`): https://huggingface.co/solintellegence/SolPix/tree/main
