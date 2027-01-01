# Xylolabs/NVIDIA-Nemotron-3.5-Bolt-E2B-NPU40

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-NPU40 es un artefacto derivado del modelo de texto NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (revision a72c56a64fbff24246ca8ffb44e7e445c1d08631), publicado por Xylolabs Inc. No contiene pesos en formato estandar de Hugging Face, sino el decodificador de texto compilado para una tarjeta NPU PCIe mediante el compilador propietario xylo-npu-compiler.

El repositorio incluye un unico fichero de pesos, `nemotron35_bolt_e2b_w8a16o16_global8.n40pack` (5,15 GB), cuantizado a 8 bits en pesos y 16 bits en activaciones y salidas, con el formato de empaquetado propio `npu40`/`n40pack`. La carga corre a cargo de xylo-npu-runtime v0.16.0 o superior, por lo que no es un modelo portable a frameworks habituales como llama.cpp, vLLM o transformers.

Su relevancia es acotada pero especifica: permite ejecutar un modelo de la familia Nemotron 3.5 en hardware NPU de Xylolabs con un perfil de cuantizacion fijo. El modelo base, segun las etiquetas y la model card, deriva de Gemma 4 y cubre 33 idiomas, entre ellos el espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (solo se indica que es el decodificador de texto del modelo base; la etiqueta `gemma4` sugiere origen Gemma 4) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere aproximadamente 2.000 millones, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16O16 (pesos 8 bits, activaciones y salidas 16 bits), empaquetado `n40pack` |
| Idiomas soportados | 33: en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | Xylolabs Proprietary License 1.0 (modelo original bajo OpenMDW-1.1; upstream Gemma bajo Apache 2.0) |
| Formato de pesos | `n40pack` (fichero unico de 5,15 GB), no safetensors ni GGUF |

Datos adicionales: tamano del repositorio 5,1 GB; pipeline `text-generation`; creado el 29 de diciembre de 2026 y actualizado el 1 de enero de 2027; 0 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (transformer denso, MoE, hibrido u otra), el numero de capas, las dimensiones de atencion ni la formula del bloque decodificador. La model card solo indica que los ficheros contienen el decodificador de texto del modelo NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 y que se ha compilado con xylo-npu-compiler para una tarjeta NPU PCIe.

Tampoco se publican datos de entrenamiento: no hay cifras de tokens, composicion del dataset, ni confirmacion de fases de RLHF, DPO o post-entrenamiento distinto del que herede del modelo base. La unica cadena de ascendencia documentada es: Nemotron 3.5 Bolt E2B como base (OpenMDW-1.1), post-entrenado desde Gemma 4 (Apache 2.0), empaquetado por Jiyong Youn (hletrd) en Xylolabs Inc. La innovacion tecnica destacable es exclusivamente de despliegue: el formato `n40pack` y la cuantizacion W8A16O16 con granularidad "global8", orientados a la compilacion estatica para NPU en lugar de a la carga dinamica en GPU.

## Capacidades

- Generacion de texto en la tarea `text-generation` para el decodificador de texto del modelo base.
- Cobertura multilingue en 33 idiomas, incluido el espanol.
- Carga y ejecucion en NPU PCIe mediante xylo-npu-runtime v0.16.0 o superior.
- Razonamiento, generacion de codigo, matematicas, vision, tool calling, uso de agentes y modo de razonamiento: no disponibles en la informacion proporcionada (no se documentan capacidades por encima de la generacion de texto).

## Casos de uso

- Inferencia de texto en servidores con tarjeta NPU PCIe de Xylolabs: el paquete `n40pack` se carga directamente con xylo-npu-runtime y evita la conversion manual de pesos, ideal cuando el objetivo es desplegar en ese hardware concreto.
- Generacion de texto multilingue en producto interno: el modelo declara 33 idiomas, de modo que puede servir como motor de resumenes, respuestas o clasificacion textual en varios mercados sin cambiar de modelo, siempre que la contexturacion necesaria no exceda el contexto (no documentado) del decodificador.
- Prototipado local sobre NPU: con un unico fichero de 5,15 GB, el despliegue en un entorno de desarrollo con NPU se reduce a instalar el runtime y apuntar a la ruta del paquete.
- Evaluacion comparativa de cuantizacion: comparar la calidad de salida del `n40pack` W8A16O16 frente al modelo base en BF16 permite medir la perdida introducida por la cuantizacion en tareas de generacion reales.
- Procesamiento por lotes de texto en entornos cerrados: publicaciones institucionales o entornos air-gapped con NPU y sin acceso a frameworks de inferencia GPU pueden usar este artefacto como unica via de ejecucion del modelo.
- Base para pipelines de generacion con el modelo Nemotron 3.5 Bolt E2B cuando el hardware objetivo es NPU y se aceptan los terminos propietarios de la licencia Xylolabs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe compatible con el compilador xylo-npu-compiler y con el empaquetado `npu40`.
- Software: xylo-npu-runtime v0.16.0 o superior, imprescindible para cargar el fichero `n40pack`.
- Almacenamiento: 5,15 GB para el fichero de pesos (repositorio de 5,1 GB).
- VRAM o memoria requerida en inferencia: no disponible.
- GPUs recomendadas (A100, H100, RTX 4090, etc.): no disponible; el artefacto no esta compilado para GPU.
- Opciones de despliegue: unicamente xylo-npu-runtime; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Bolt-E2B-NPU40 | no disponible (~2B segun nomenclatura) | no disponible | n40pack (W8A16O16, 5,15 GB) | Xylolabs Proprietary 1.0 | Hugging Face, requiere NPU PCIe y xylo-npu-runtime >= 0.16.0 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | no disponible (~2B segun nomenclatura) | no disponible | BF16, formato estandar de Hugging Face | OpenMDW-1.1 | Hugging Face, ejecutable en GPU con frameworks convencionales |
| Gemma 4 (upstream) | no disponible | no disponible | safetensors (estandar) | Apache 2.0 | Google / Hugging Face |

Ambos alternativas del mismo linaje ofrecen formatos estandar y licencias mas permisivas; el artefacto de Xylolabs aporta exclusivamente la compilacion para NPU, a cambio de una licencia propietaria y de una dependencia de runtime cerrado.

## Limitaciones y advertencias

- Licencia propietaria: los ficheros compilados y los textos asociados se rigen por Xylolabs Proprietary License 1.0, que restringe el uso comercial segun sus terminos; el modelo original conserva OpenMDW-1.1 y el upstream Gemma Apache 2.0, pero esos terminos no se extienden a los archivos compilados.
- Dependencia de hardware y software: sin una NPU PCIe compatible y xylo-npu-runtime v0.16.0 o superior el artefacto no es utilizable; no hay ruta de ejecucion en GPU documentada.
- Cuantizacion W8A16O16: la reduccion de pesos a 8 bits puede introducir degradacion de calidad frente al modelo base en BF16; no se publican mediciones que la cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el post-entrenamiento de Gemma 4 y del modelo Nemotron, los sesgos del linaje pueden persistir.
- Riesgo de alucinacion: no evaluado en la documentacion; aplica el riesgo habitual de los modelos generativos de texto.
- Ambito limitado al decodificador de texto: no se documentan capacidades multimodales, de audio ni de vision, ni soporte de tool calling o agentes.
- Ventana de contexto no documentada: no se puede planificar el uso en tareas que requieran contexto largo.
- Sin traccion publica: 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento ni incidencias conocidas.
- Fecha de creacion muy reciente (29 de diciembre de 2026): el runtime puede cambiar y la API de carga no esta estabilizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-E2B-NPU40
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Revision base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16/tree/a72c56a64fbff24246ca8ffb44e7e445c1d08631
- Repositorio del compilador y paquete tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio del compilador de NPU: https://github.com/XylolabsInc/xylo-npu-compiler
