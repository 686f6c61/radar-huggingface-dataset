# Xeiron/qwen3-4b-vl-krea-2-turbo-textencoder-xeiron

## Resumen

Este repositorio distribuye el modelo Qwen3-VL-4B, originalmente desarrollado por Alibaba Qwen, cuantizado mediante el esquema XEIRON (cuantizacion polar sobre el toro de Clifford) y almacenado en el formato binario propio `.xeiron`. El modelo base se emplea como codificador de texto (text encoder) dentro del pipeline del modelo de generacion de imagenes Krea 2 Turbo, por lo que la cuantizacion de este componente es critica para reducir el consumo de VRAM en GPUs de consumo.

El autor, Xeiron (Axel Rocholl Gullon), publica dos conjuntos de variantes: una version solo de texto (4.020 millones de parametros) suficiente para la generacion de imagenes de Krea 2 Turbo, y una version completa con la torre de vision (4.440 millones de parametros) que constituye el modelo Qwen3-VL completo, capaz tambien de describir imagenes. Las variantes se nombran por bits por peso efectivos (de 3,44 a 8,26 bits/peso), con tamanos de archivo de entre 1,75 GB y 4,60 GB.

El proyecto es una publicacion experimental de primera version, acompanada de un articulo tecnico en Zenodo (DOI 10.5281/zenodo.24864289) y licenciado bajo Apache 2.0. Es relevante ahora porque propone una tecnica de cuantizacion alternativa a los formatos convencionales (GGUF, AWQ, bitsandbytes) orientada al despliegue de codificadores de texto de modelos generativos multimodales en hardware domestic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-VL-4B (transformer denso con torre de vision en la variante VL), cuantizado en formato `.xeiron` |
| Parametros totales | 4.020 millones (solo texto) / 4.440 millones (variante completa con torre de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion polar sobre el toro de Clifford (XEIRON), en variantes de 3,44; 3,77; 3,81; 4,35; 4,66; 4,69; 6,25; 6,26; 8,25 y 8,26 bits por peso |
| Idiomas soportados | Ingles y espanol (declarados en la model card y en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (formato binario propio de XEIRON); requiere el codigo de XEIRON y una GPU NVIDIA |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero en este repositorio: se parte de Qwen3-VL-4B (en su variante Instruct) y se aplica un proceso de cuantizacion denominado XEIRON, descrito en el articulo *XEIRON: AI Tensor Quantization in Transformed Space. Polar Geometry with Clifford-Torus Angles and the .xeiron Binary Format on Consumer GPUs* (version 2.0.0, preprint). La cuantizacion transforma los tensores al espacio polar, representando los angulos sobre el toro de Clifford, y almacena los pesos en un formato binario propio con cabecera que indica el promedio de bits por peso del fichero.

No se dispone en la informacion proporcionada de datos sobre el entrenamiento original de Qwen3-VL-4B (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el proceso exacto de calibracion de la cuantizacion. El repositorio incluye una carpeta `evaluation/` con resultados (imagenes, mapas de diferencia, graficos e `index.html`) y una carpeta `report/` con un informe en castellano, pero no se detallan en la model card los metodos ni metricas concretas.

La innovacion tecnica destacable es el propio esquema de cuantizacion polar y el formato `.xeiron`, que no es compatible directamente con `transformers` sin el codigo de XEIRON y requiere GPU NVIDIA. Existe una indicacion de version: usar `transformers==5.25.0`, ya que con otras versiones el conmutador de fusion de Qwen3 se desactiva con un aviso y la decodificacion se ralentiza.

## Capacidades

- Codificacion de texto para el pipeline de generacion de imagenes Krea 2 Turbo (sustituye al text encoder original).
- Generacion de texto como modelo de lenguaje (funcionalidad de comprobacion, no optimizada: 1-4 tokens/s).
- Descripcion de imagenes en la variante completa con torre de vision (`Krea-2-Turbo-TextEncoder-VL-*`), que corresponde al Qwen3-VL completo.
- Soporte multilingue limitado a ingles y espanol segun la model card.
- Capacidad de respuesta a instrucciones (variante Instruct del modelo base).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de imagenes con Krea 2 Turbo en GPU de consumo: sustituir el text encoder original por una variante `.xeiron` de 3,44-4,35 bits/peso reduce el uso de VRAM a 1,75-2,60 GB, permitiendo ejecutar el pipeline completo en GPUs domesticas.
- Despliegue en entornos con VRAM limitada: la escalera de variantes (de 3,44 a 8,26 bits/peso) permite ajustar el compromiso entre calidad y memoria segun la GPU disponible.
- Evaluacion comparativa de tecnicas de cuantizacion: la carpeta `evaluation/` y el informe permiten reproducir comparativas entre variantes y frente al modelo original.
- Descripcion de imagenes y respuesta a prompts en la variante VL completa: util como comprobacion funcional de que el modelo cuantizado conserva capacidades multimodales, aunque a 1-4 tokens/s no es apta para produccion interactiva.
- Investigacion sobre cuantizacion polar y geometria de Clifford: el articulo y el codigo asociados permiten reproducir y extender el metodo.
- Integracion como componente de pipelines de generacion condicionada por texto en flujos de trabajo locales (por ejemplo, mediante scripts de linea de comandos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existe una evaluacion visual y un informe en castellano en las carpetas `evaluation/` y `report/`, pero no se incluyen tablas de metricas (MMLU, HumanEval, GSM8K ni similares) en la informacion proporcionada.

Dato de rendimiento documentado: la inferencia como modelo de lenguaje se ejecuta a aproximadamente 1-4 tokens/s en la configuracion indicada.

## Requisitos de hardware

- VRAM estimada: entre 1,75 GB (variante texto A3-S, 3,44 bits/peso) y 4,60 GB (variante VL A8-S, 8,26 bits/peso) solo en pesos; hay que anadir la memoria de activaciones, el resto del pipeline de Krea 2 Turbo (transformer, tokenizer y VAE) y la sobrecarga del runtime.
- GPU recomendadas: no se indican modelos concretos en la informacion proporcionada; se requiere GPU NVIDIA por usar el codigo XEIRON.
- GPU de consumo: las variantes de menor tamano (3,44-4,35 bits/peso) estan disenadas para caber en GPU de consumo, segun el propio titulo del articulo (*on Consumer GPUs*).
- Opciones de despliegue: el modelo requiere el codigo de XEIRON ([GitHub](https://github.com/Aishor/xeiron)); no es compatible con `transformers` directamente ni con el servidor local de XEIRON ni con ComfyUI como modelo de lenguaje. Para el pipeline de imagenes se usa como text encoder junto con el transformer, tokenizer y VAE de Krea 2 Turbo o de `krea2-turbo-xeiron`.
- Latencia: la decodificacion como LM se situa en torno a 1-4 tokens/s; para la generacion de imagenes no se proporcionan datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B (original) | 4.440 M | no disponible | safetensors | no indicada en la informacion | Hugging Face (Qwen/Qwen3-VL-4B-Instruct) |
| Este modelo (XEIRON, solo texto) | 4.020 M | no disponible | `.xeiron` | Apache 2.0 | Hugging Face (requiere codigo XEIRON) |
| Este modelo (XEIRON, completo VL) | 4.440 M | no disponible | `.xeiron` | Apache 2.0 | Hugging Face (requiere codigo XEIRON) |

No se dispone de datos de rendimiento ni de otros modelos cuantizados comparables en la informacion proporcionada. La alternativa directa es el modelo base sin cuantizar con su text encoder original; el repositorio tambien publica la variante cuantizada del transformer en `Xeiron/krea2-turbo-xeiron`.

## Limitaciones y advertencias

- Es una primera version experimental; el formato `.xeiron` no funciona con `transformers` sin el codigo de XEIRON y exige GPU NVIDIA.
- No es un producto oficial de Qwen ni de Krea y no cuenta con su respaldo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero inherentes al modelo base; se recomienda evaluacion propia.
- Idiomas: solo ingles y espanol declarados; no hay datos sobre el comportamiento en otras lenguas.
- Uso como modelo de lenguaje en produccion desaconsejado: 1-4 tokens/s y sin soporte en el servidor local de XEIRON ni en ComfyUI.
- Las variantes de texto solo no incluyen la torre de vision y no pueden describir imagenes.
- Licencia Apache 2.0: uso comercial permitido segun la licencia, con las obligaciones habituales (incluir aviso de licencia y cambios); el articulo asociado tiene licencia CC BY 4.0, distinta de la de los pesos.
- Version de `transformers` fijada a 5.25.0: con otras versiones se pierde la fusion de Qwen3 y la decodificacion se ralentiza.
- Hay que cerrar otros servidores XEIRON que esten usando la GPU antes de ejecutar la verificacion como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/qwen3-4b-vl-krea-2-turbo-textencoder-xeiron
- Organizacion en Hugging Face: https://huggingface.co/Xeiron
- Codigo XEIRON en GitHub: https://github.com/Aishor/xeiron
- Articulo (DOI): https://doi.org/10.5281/zenodo.24864289
- Articulo en ingles (PDF): https://zenodo.org/records/25768310/files/xeiron-paper-v2-en.pdf
- Articulo en espanol (PDF): https://zenodo.org/records/25768310/files/xeiron-paper-v2-es.pdf
- Web del proyecto: https://xeiron.dev
- Evaluacion del text encoder: https://llm.xeiron.dev/krea/
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Transformer cuantizado: https://huggingface.co/Xeiron/krea2-turbo-xeiron
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
