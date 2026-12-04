# northlight-ai/owlv2-multilingual-base-patch16-onnx

## Resumen

OWLv2 Multilingual Base Patch16 es un detector de objetos de vocabulario abierto (zero-shot) desarrollado por Pankaj Garg en Northlight. Parte del modelo `google/owlv2-base-patch16-ensemble` y extiende su torre de texto de 16 a 64 tokens de contexto y de un unico idioma (ingles) a 16 idiomas repartidos en 8 sistemas de escritura, incluyendo espanol, chino, japones, arabe, hindi, ruso o tailandes.

La innovacion clave es que la torre de vision, el predictor de cajas, la cabeza de clase y los pesos de objectness permanecen congelados y son bit-exactos respecto al modelo original (91.569.928 parametros con SHA256 verificado). Solo se entrena la torre de texto (63,4M de parametros) mediante destilacion multilingue del espacio de texto sin imagenes de entrenamiento, usando datos de licencia permisiva (Tatoeba CC-BY-2.0-FR, Wikidata CC0-1.0 y sub-lexicos de OMW-1.4).

El resultado es un detector de 155M de parametros totales que mantiene el rendimiento del OWLv2 original en ingles (44,19 AP frente a 43,65 AP) y mejora sustancialmente el rendimiento en el resto de idiomas, con exportaciones ONNX en FP32 e INT8 por canal (175 MB en INT8) pensadas para despliegue en CPU y navegador mediante ONNX Runtime Web y WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (vision + texto) tipo OWLv2, vision con patch16 y ensemble |
| Parametros totales | 154.991.367 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens en la torre de texto (ampliado desde 16) |
| Tipos de cuantizacion | FP32 y INT8 por canal (q8) en ONNX |
| Idiomas soportados | en, es, fr, de, it, pt, nl, pl, ru, zh, ja, ko, ar, hi, el, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OWLv2, un detector de objetos de vocabulario abierto que combina una torre de vision (ViT con parches de 16x16 y configuracion ensemble) con una torre de texto que codifica las consultas en lenguaje natural. La similitud entre embeddings de imagen y de texto permite detectar clases no vistas durante el entrenamiento. La torre de vision, el predictor de cajas, la cabeza de clase y los pesos de objectness (91.569.928 parametros) se mantienen congelados y bit-exactos respecto a `google/owlv2-base-patch16-ensemble`, con SHA256 `a3eb59f75210035e850161ad6d09b59092b71f6c22234bf0edd0fd5693a81be6`.

Solo se entrena la torre de texto (`Owlv2TextModel` mas `text_projection`), de 63,4M de parametros, extendiendo `max_position_embeddings` de 16 a 64. El entrenamiento se realiza mediante destilacion multilingue del espacio de texto sin imagenes, usando exclusivamente datos de licencia comercial permisiva: Tatoeba CC-BY-2.0-FR, Wikidata CC0-1.0 y sub-lexicos permisivos de OMW-1.4. El conjunto de entrenamiento `train_text_align_v2.jsonl` contiene 1.439.236 filas con componentes `comp_phrase` (294.883), `en_anchor` (359.809), `omw_lex` (239.342), `tatoeba` (382.666) y `visual_noun` (162.536). Se documentan dos variantes de ajuste Ridge sobre BGE-M3 como lineas base comparativas.

## Capacidades

- Deteccion de objetos zero-shot y de vocabulario abierto: permite consultar clases mediante texto libre sin reentrenamiento.
- Soporte multilingue nativo de consultas en 16 idiomas y 8 sistemas de escritura (latino, cirilico, chino, japones, hangul, arabe, devanagari, griego y tailandes).
- Contexto de texto de 64 tokens, cuatro veces mayor que el OWLv2 original, lo que permite descripciones mas ricas ("persona con abrigo rojo junto a una bicicleta").
- Compatibilidad directa con `transformers.pipeline("zero-shot-object-detection")` y con `AutoProcessor`/`AutoModelForZeroShotObjectDetection`, sin `trust_remote_code`.
- Exportacion ONNX para inferencia en CPU y en navegador mediante ONNX Runtime Web y WASM.
- No incluye generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades de agente; es exclusivamente un detector visual.

## Casos de uso

- Moderacion de contenido visual multilingue: el modelo puede filtrar imagenes por categorias descritas en el idioma del moderador (por ejemplo, arabe o hindi) sin necesidad de traducir previamente las etiquetas, gracias a su espacio de texto multilingue alineado.
- Etiquetado automatico de catalogos de e-commerce: permite generar bounding boxes y etiquetas para productos descritos en espanol, portugues o italiano, con un unico modelo y sin reentrenamiento por idioma.
- Analisis de imagenes de satelite o drones en paises con idiomas no ingleses: deteccion de vehiculos, infraestructuras o vegetacion consultando en el idioma local, con contexto de 64 tokens para descripciones compuestas.
- Accesibilidad en navegador: al disponer de exportacion ONNX INT8 de 175 MB, puede ejecutarse en el cliente mediante WASM para describir o localizar objetos en imagenes sin enviar datos a un servidor.
- Investigacion en vision-lenguaje multilingue: sirve como linea base reproducible para estudiar la alineacion texto-imagen en 16 idiomas con pesos de vision congelados y verificables por hash.
- Sistemas de inventario o control de calidad industrial: deteccion de piezas o defectos descritos mediante frases en el idioma de la planta (por ejemplo, aleman o polaco) con umbral de confianza ajustable.
- Anotacion asistida de datasets: preetiquetado de imagenes con consultas en varios idiomas para acelerar el trabajo de anotadores humanos en proyectos internacionales.

## Benchmarks y rendimiento

Resultados sobre COCO 2017 val con 4.752 imagenes reservadas, 80 clases y 16 idiomas, sin solapamiento con el conjunto de entrenamiento (AP, 101 puntos, intervalos de confianza bootstrap al 95%):

| Idioma | OWLv2 original AP | Ours AP (63M) | Ours AP50 | Delta vs original |
|---|---:|---:|---:|---:|
| Ingles (en) | 43,65 | 44,19 | 64,16 | +0,54 |
| Espanol (es) | 23,77 | 30,54 | 44,02 | +6,76 |
| Frances (fr) | 26,29 | 32,62 | 47,17 | +6,33 |
| Aleman (de) | 25,65 | 31,25 | 45,11 | +5,60 |
| Italiano (it) | 22,75 | 30,98 | 44,48 | +8,22 |
| Portugues (pt) | 17,63 | 32,28 | 46,59 | +14,66 |

Las lineas base BGE-M3 Ridge (ajuste completo de 1,44M de filas y ajuste reweighted de etapa 2) obtienen valores muy inferiores en todos los idiomas (por ejemplo, 10,07 y 9,64 AP en ingles, 6,89 y 6,62 en espanol), por lo que el modelo supera ampliamente esas alternativas. El resto de idiomas (nl, pl, ru, zh, ja, ko, ar, hi, el, th) no aparecen completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB para los pesos (155M de parametros) mas memoria para activaciones de imagen; en la practica, menos de 2 GB con lotes pequenos.
- VRAM estimada en INT8: alrededor de 175 MB para los pesos ONNX, adecuado para entornos con recursos muy limitados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4) para FP32; A100 o H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU y GPU), ONNX Runtime Web con WASM para navegador, y servidores de inferencia compatibles con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Idiomas | Licencia | Formato |
|---|---:|---:|---|---|---|
| northlight-ai/owlv2-multilingual-base-patch16-onnx | 155M | 64 tokens | 16 | Apache-2.0 | safetensors, ONNX |
| google/owlv2-base-patch16-ensemble | 155M (aprox.) | 16 tokens | 1 (ingles) | Apache-2.0 | safetensors |
| BGE-M3 Ridge (linea base del autor) | 568M | no aplica | multilingue | no disponible | no disponible |

Frente al OWLv2 original, la version multilingue mantiene el rendimiento en ingles y mejora entre 0,54 y 14,66 puntos de AP en los idiomas evaluados. Frente a las lineas base BGE-M3 Ridge, la mejora es de mas de 23 puntos de AP en todos los idiomas comparados. No se dispone de comparacion con otros detectores zero-shot multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- El pipeline por defecto de `transformers` no aplica `truncation=True` automaticamente; las consultas de mas de 64 tokens fallan si no se usa `AutoProcessor` con truncacion explicita.
- La torre de texto esta limitada a 64 tokens, por lo que descripciones muy largas se truncan y pueden perder precision.
- El modelo solo detecta objetos; no genera texto, no razona y no soporta tool calling ni agentes.
- Los benchmarks publicados solo cubren seis idiomas (en, es, fr, de, it, pt); el rendimiento en los otros diez idiomas declarados no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion visual: como todo detector zero-shot, puede producir cajas con alta confianza para clases ausentes en la imagen, especialmente con umbrales bajos.
- No se documentan sesgos especificos del modelo; al heredar la torre de vision de OWLv2, puede arrastrar los sesgos del dataset de entrenamiento original.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe la procedencia de los datos de entrenamiento a fuentes permisivas; conviene verificar la cadena de licencias en despliegues regulados.
- El repositorio tiene muy pocas descargas (15) y ninguna valoracion, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northlight-ai/owlv2-multilingual-base-patch16-onnx
- Modelo base: https://huggingface.co/google/owlv2-base-patch16-ensemble
- Perfil del autor: https://huggingface.co/pankajmlai
- Organizacion Northlight: https://huggingface.co/northlight-ai
- Tatoeba: https://tatoeba.org
- Wikidata: https://www.wikidata.org
- OMW (Open Multilingual Wordnet): https://omwn.org
