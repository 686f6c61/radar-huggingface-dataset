# younghuo/ko-en-ja-mt-webgpu

## Resumen

Repositorio publicado por el usuario younghuo que empaqueta dos modelos de traduccion automatica (coreano, ingles y japones) en formato ONNX Runtime Web para ejecutarse en WebGPU dentro de una vista web movil. El paquete reune dos variantes derivadas de modelos Apache-2.0 existentes: una basada en zhiyi-ime/zhiyi-ime-translator-0.5B (243 MB, pesos de 4 bits) y otra basada en AngelSlim/Hy-MT3-1.8B-1.25bit, a su vez derivado de tencent/Hy-MT3-1.8B (508 MB, pesos ternarios almacenados sin perdida como 2 bits y embeddings de 4 bits).

El objetivo es la traduccion en el dispositivo con un vocabulario recortado a los tres idiomas soportados (ko, en, ja), de modo que el grafo ONNX quepa en el repositorio (0,8 GB) y pueda cargarse en un navegador movil. Es un trabajo experimental, no oficial y no respaldado por los autores originales, con 0 descargas y 0 likes en el momento de la consulta. Su interes practico reside en demostrar que modelos de traduccion de sub-2B pueden cuantizarse de forma agresiva y ejecutarse con WebGPU sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los modelos base son transformers de traduccion; el paquete contiene grafos ONNX) |
| Parametros totales | No disponible de forma agregada. Variante `zy/`: basada en un modelo de 0,5B; variante `hy/`: basada en un modelo de 1,8B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (variante `zy/`, pesos); 2 bits para capas ternarias y 4 bits para embeddings (variante `hy/`) |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime: onnxruntime / ONNX Runtime Web con WebGPU) |

## Arquitectura y entrenamiento

No se describe en la informacion disponible la arquitectura interna de los modelos base ni el proceso de entrenamiento (datos, tokens, RLHF/DPO). Lo que si se documenta es el proceso de conversion: ambos modelos originales Apache-2.0 se han reducido para caber en una vista web de movil con ONNX Runtime Web. En la variante `zy/` se aplico cuantizacion a 4 bits de los pesos y se recorto el vocabulario a coreano, ingles y japones, dando como resultado 243 MB. En la variante `hy/` se almacenaron las capas ternarias del modelo de 1,8B de forma sin perdida como 2 bits, los embeddings a 4 bits, y se aplico el mismo recorte de vocabulario, resultando en 508 MB; el grafo se deriva de konstbet/Hy-MT3-1.8B-ONNX.

Un detalle tecnico relevante es el uso de ficheros `*-keep.json`, que listan el id original de cada fila superviviente del vocabulario: las entradas se mapean a su posicion en esa lista y las salidas se traducen de vuelta. Los ficheros del tokenizer son los originales y deben usarse los formatos de prompt de las model cards de los modelos base. El autor advierte que el paquete es experimental y no esta fabricado ni respaldado por los autores originales.

## Capacidades

- Traduccion automatica entre coreano, ingles y japones, tarea declarada en el pipeline (`translation`).
- Ejecucion en el dispositivo (on-device) mediante ONNX Runtime Web y WebGPU, pensada para vistas web en telefono.
- Vocabulario reducido a ko/en/ja, con mapeo de ids mediante `*-keep.json`.
- Dos variantes con distinta relacion calidad/tamano: 243 MB (`zy/`) y 508 MB (`hy/`).
- No se documentan capacidades adicionales (tool calling, agentes, razonamiento multi-paso, vision, audio, modo thinking) en la informacion disponible.

## Casos de uso

- Traduccion en el navegador movil sin servidor: la variante `zy/` (243 MB) puede cargarse en una vista web con ONNX Runtime Web y WebGPU para traducir texto ko/en/ja sin enviar datos a la nube, usando el grafo ONNX y el tokenizer original con mapeo `*-keep.json`.
- Traduccion local con mayor capacidad: la variante `hy/` (508 MB) ofrece pesos ternarios de 2 bits y embeddings de 4 bits, adecuada para aplicaciones donde la calidad importa mas que el tamano y el dispositivo soporta WebGPU con memoria suficiente.
- Extension o complemento de navegador para lectura de paginas en coreano o japones: el modelo permite traducir fragmentos seleccionados en cliente, evitando latencia de red y problemas de privacidad.
- Prototipado de funciones de traduccion en aplicaciones web progresivas (PWA): el formato ONNX y la licencia Apache 2.0 simplifican la integracion y la redistribucion en el paquete de la aplicacion.
- Evaluacion comparativa de cuantizacion: utilidad para investigadores que quieran medir la degradacion de un modelo de traduccion al pasar de pesos de 4 bits a pesos ternarios de 2 bits.
- Traduccion offline en escenarios con conectividad intermitente o restricciones de privacidad (por ejemplo, dispositivos compartidos), con la advertencia de que no debe usarse para decisiones medicas, legales o de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; como referencia, los ficheros de pesos ocupan 243 MB (`zy/`) y 508 MB (`hy/`), a los que se suman las activaciones y el grafo en memoria.
- GPU recomendadas: no disponibles; el caso de uso declarado es WebGPU en moviles.
- Cabe en GPU de consumo: no hay confirmacion en la informacion disponible; ambos tamanos de fichero son compatibles con GPUs integradas y dedicadas modernas, en principio.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (caso declarado); ONNX Runtime en otros entornos no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| younghuo/ko-en-ja-mt-webgpu (`zy/`) | Base 0,5B, pesos de 4 bits | No disponible | ko, en, ja | Apache 2.0 | Experimental, 0 descargas |
| younghuo/ko-en-ja-mt-webgpu (`hy/`) | Base 1,8B, pesos ternarios de 2 bits + embeddings de 4 bits | No disponible | ko, en, ja | Apache 2.0 | Experimental, 0 descargas |
| zhiyi-ime/zhiyi-ime-translator-0.5B | 0,5B | No disponible | No disponible | Apache 2.0 | Modelo original |
| AngelSlim/Hy-MT3-1.8B-1.25bit | 1,8B | No disponible | No disponible | No disponible | Version cuantizada original |
| tencent/Hy-MT3-1.8B | 1,8B | No disponible | No disponible | No disponible | Modelo original |

## Limitaciones y advertencias

- El propio autor advierte de que las traducciones pueden ser incorrectas y que no deben usarse para decisiones medicas, legales o de seguridad.
- Paquete experimental, no fabricado ni respaldado por los autores originales.
- El recorte de vocabulario a ko/en/ja implica que cualquier texto en otro idioma no se traducira correctamente.
- Requiere aplicar el mapeo de `*-keep.json` entre ids originales y posiciones del vocabulario recortado; un uso incorrecto del tokenizer produce salidas invalidas.
- Depende de WebGPU, por lo que el dispositivo y el navegador deben soportarlo; en caso contrario, el modelo no se ejecutara.
- No hay datos de contexto maximo, rendimiento en benchmarks ni evaluacion de sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero deben conservarse los ficheros de licencia y aviso incluidos en cada carpeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/younghuo/ko-en-ja-mt-webgpu
- Modelo base 1: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-0.5B
- Modelo base 2: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit
- Modelo original de la variante `hy/`: https://huggingface.co/tencent/Hy-MT3-1.8B
- Grafo ONNX de referencia: https://huggingface.co/konstbet/Hy-MT3-1.8B-ONNX
