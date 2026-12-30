# Xylolabs/gemma-4-E4B-it-DEEPX

## Resumen

`Xylolabs/gemma-4-E4B-it-DEEPX` es una version cuantizada y empaquetada del modelo multimodal `google/gemma-4-E4B-it`, preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime` (libreria `dxrt`). El paquete incluye un decodificador de texto cuantizado a 6 bits (esquema propietario W6 de Xylolabs) y codificadores de vision y audio a 8 bits, con pesos en formato DXNN (graficos compilados para la NPU) y un `tokenizer.json` en `pack/`.

El modelo base resuelve tareas de generacion multimodal imagen-texto (y audio, segun la model card) en entornos de borde: la cuantizacion y el empaquetado permiten inferencia local sobre aceleradores de baja potencia con un consumo de memoria NPU de unos 3,34 GiB para el decodificador de texto en configuracion de tres nucleos. La relevancia practica esta en que lleva un modelo Gemma 4 de clase E4B a hardware de borde con latencias medidas publicadas (915 ms al primer token con prefill de 128 tokens y 103,39 ms por token en DX-M1).

Segun la informacion disponible, el repositorio ocupa 12,9 GB (12,94 GB de descarga, 12,31 GB del componente de texto), tiene 0 descargas y 1 like en Hugging Face, y se publico el 18 de diciembre de 2026 con licencia Apache 2.0. No se dispone de datos sobre el numero total de parametros del modelo base ni sobre sus parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer multimodal con codificadores de vision y audio (detalle de capas y atencion no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Configurable en tiempo de ejecucion; el ejemplo de la model card usa `--ctx 512` (soporte maximo del base no disponible) |
| Tipos de cuantizacion | W6 propietaria de Xylolabs a 6 bits para el decodificador de texto; 8 bits para los codificadores de vision y audio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN y graficos compilados para DEEPX DX-M1 (`pack/`, `graphs/`, `vision-shared/`), mas `tokenizer.json`; no se distribuyen en safetensors ni GGUF |
| Libreria / runtime | `dxrt` / `dx-open-runtime` v0.7.4 |
| Hardware objetivo | DEEPX DX-M1 (NPU de borde) |
| Pipeline | `image-text-to-text` |
| Tamano del repo | 12,9 GB (12,94 GB de descarga; 12,31 GB de texto) |

## Arquitectura y entrenamiento

El paquete parte de `google/gemma-4-E4B-it`, un modelo multimodal de Google que acepta instrucciones en texto y genera texto, con codificadores de vision y audio. La contribucion de Xylolabs es de cuantizacion y compilacion: el decodificador de texto se convierte a un esquema W6 de 6 bits y los codificadores de vision y audio a 8 bits, compilados a graficos DXNN ejecutables en la NPU DX-M1. La model card no describe el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion no esta disponible en los datos proporcionados.

Entre las optimizaciones tecnicas documentadas destaca el uso de graficos de prompt de 16 filas (`--prefill`), graficos feed-forward de tres nucleos para el decodificador y un codificador de vision acelerado en `vision-shared/`. Para vision se emplean imagenes cuadradas con `max_soft_tokens=280` y la insercion de embeddings en la secuencia se hace mediante los tokens sinteticos `258880` y `258881` con las opciones `--embeds` y `--splice-token`. La model card indica que ambos conjuntos de graficos (tres nucleos con prefill y token a token) producen los mismos logits.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Soporte de embeddings de audio mediante `--embeds` y tokens de insercion dedicados, segun la model card.
- Generacion de texto autoregresiva con prefill (`--prefill`) y decodificacion token a token.
- Formato de conversacion con etiquetas de plantilla (`<bos>`, `<|turn>user`, `<turn|>`, `<|turn>model`).
- Admitida como modelo de razonamiento multimodal en borde, con el limite practico de la ventana de contexto configurable.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o reasoning multi-paso.

## Casos de uso

- Clasificacion y descripcion de imagenes en dispositivos de borde sin conexion a la nube: la NPU DX-M1 ejecuta el modelo con 3,34 GiB de memoria, adecuado para aplicaciones industriales o de campo con intake de camara.
- Asistentes locales por voz: la model card permite pasar embeddings de audio con `--embeds` y `--splice-token 258881`, util para interacciones de dominio en entornos con privacidad de datos.
- Procesamiento de documentos escaneados y formularios: acepta imagen y texto y genera resúmenes o extraccion estructurada, todo en local.
- Prototipado de aplicaciones de vision en robos y sistemas embebidos con Ubuntu 26.04 x86-64 y aceleradores DX-M1.
- Evaluacion de cuantizacion para investigacion: el repositorio incluye metricas KL sobre WikiText-2 (0,0173), Top-1 (93,8 %) y Top-5 (100 %), lo que permite comparar el deterioro de calidad frente al modelo FP32.
- Escenarios con restricciones de latencia: la opcion `--prefill` reduce el tiempo al primer token a 915 ms frente a 12,1 s en ejecucion token a token, util en interfaces conversacionales donde la respuesta inicial es critica.
- Demostraciones academicas de despliegue de modelos multimodales en hardware NPU, dado que la guia de instalacion es reproducible y de un solo script.

## Benchmarks y rendimiento

La model card reporta metricas de aproximacion al modelo en PyTorch FP32 (KL de WikiText-2 y coincidencia Top-K), no benchmarks de tarea como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| KL WikiText-2 (W6, menor es mejor) | 0,0173 |
| Top-1 (coincidencia con FP32) | 93,8 % |
| Top-5 (coincidencia con FP32) | 100,0 % |

Rendimiento en DX-M1, medianas de cuatro ejecuciones con 128 tokens de entrada y 128 de salida:

| Configuracion | Primer token | Por token | Memoria NPU |
|---|---:|---:|---:|
| Tres nucleos, `--prefill` | 915,1 ms | 103,39 ms | 3,34 GiB |
| Configuracion anterior, `--prefill` | 1.027,4 ms | 107,48 ms | 3,28 GiB |
| Configuracion anterior, token a token | 12.139,1 ms | 107,5-108,2 ms | 3,27 GiB |

La model card indica que DEEPX publica 1.093 ms para el primer token. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 como hardware objetivo; memoria NPU requerida de 3,27 a 3,34 GiB para el decodificador de texto segun configuracion.
- Host: Ubuntu 26.04 x86-64 con soporte AVX2/FMA, controlador `dxm1-open`, 4 hilos de CPU recomendados en el ejemplo y `curl` para la instalacion.
- GPU convencionales (NVIDIA, AMD): no disponible; el paquete no publica pesos compatibles con CUDA.
- No cabe en GPU de consumo en formato actual, porque los graficos DXNN estan compilados para la NPU DX-M1.
- Opciones de despliegue: `dx-open-runtime` v0.7.4 con el binario `dx_open_vlm`; no se ofrecen variantes para vLLM, llama.cpp, Ollama o TGI.
- Descarga completa de 12,94 GB (12,31 GB de texto), realizada con `hf download`.
- Latencia y throughput: primer token de 915,1 ms con prefill de 128 tokens; 103,39 ms por token en decodificacion; sin datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia | Disponibilidad de benchmarks |
|---|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-it-DEEPX` | No disponible (base E4B) | Configurable en runtime (ejemplo 512) | DXNN / graficos NPU | DEEPX DX-M1 | Apache 2.0 | KL WikiText-2 0,0173; Top-1 93,8 %; latencias NPU |
| `google/gemma-4-E4B-it` (base) | No disponible | No disponible | Pesos originales de Google | GPU / CPU | Licencia del modelo base (no disponible en la informacion) | No disponible |
| Alternativas GGUF de la misma clase (E4B) | No disponible | No disponible | GGUF | CPU / GPU de consumo | No disponible | No disponible |

No se dispone de datos suficientes sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Deterioro de calidad por cuantizacion: KL de 0,0173 sobre WikiText-2 y Top-1 del 93,8 % frente al FP32; un 6,2 % de discrepancias en la primera posicion puede afectar a tareas sensibles.
- Riesgo de alucinacion inherente a decodificadores generativos de la clase E4B; no se documentan mecanismos de razonamiento adicionales.
- Idiomas soportados no documentados; el ejemplo de la model card esta en ingles.
- Dependencia de hardware y sistema concretos: solo DX-M1 y Ubuntu 26.04 x86-64 con AVX2/FMA y runtime v0.7.4; sin esas condiciones no es ejecutable.
- Licencia Apache 2.0, pero con aviso de marcas: proyecto comunitario independiente no afiliado, avalado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Versionado de graficos y runtime acoplado: la model card indica que la configuracion de tres nucleos requiere v0.7.3 y una carpeta vacia, lo que impide usar artefactos de versiones anteriores.
- En inferencia de imagen se requieren imagenes cuadradas y `max_soft_tokens=280`, lo que limita la resolucion y el aspecto para vision.
- Ventana de contexto limitada en el ejemplo a 512 tokens; el soporte maximo del modelo base no esta disponible.
- Cero descargas y 1 like en el momento de la consulta: ausencia de validacion comunitaria o de informes independientes de produccion.
- No se documentan soporte de tool calling ni integracion con frameworks de agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-DEEPX
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-deepx/
- Script de instalacion de `dx-open-runtime` v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Script de instalacion de `uv` 0.14.0: https://astral.sh/uv/0.14.0/install.sh
- Activos de marca del repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq/main/assets/
- Benchmarks y condiciones de prueba: `BENCHMARKS.md` en el propio repositorio (no se proporciona URL directa)
- Licencia: `LICENSE` en el propio repositorio (no se proporciona URL directa)
- Aviso de marcas: `NOTICE` en el propio repositorio (no se proporciona URL directa)
- Modelo base: `google/gemma-4-E4B-it` (sin URL proporcionada en la informacion disponible)
