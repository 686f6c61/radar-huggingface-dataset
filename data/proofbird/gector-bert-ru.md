# proofbird/gector-bert-ru

## Resumen

`proofbird/gector-bert-ru` es un etiquetador de secuencias de tipo GECToR para correccion gramatical en ruso, desarrollado por proofbird y publicado bajo licencia Apache-2.0. Se basa en el encoder `ai-forever/ruBert-base` (ruBERT-base de SberDevices) y se distribuye en formato ONNX (fp32) para ejecutarse en CPU, pensado como modelo de correccion gramatical on-device dentro de la aplicacion Proofbird, un asistente de escritura.

El modelo no reescribe texto: para cada token predice una etiqueta de edicion (mantener, borrar, anadir coma, sustituir palabra, cambiar mayusculas, cambiar terminacion, cambiar forma verbal, alternar `-тся`/`-ться`, anadir guion, unir dos palabras) y aplica las ediciones re-etiquetando la frase hasta cinco veces. El repo ocupa 1,4 GB y la version referenciada es la 1.1.1 (run `2026-12-24-1805`).

Su relevancia actual radica en que ofrece correccion gramatical rusa local, sin API ni GPU, con salida de sugerencias alineadas por posicion de caracter sobre el texto del usuario, lo que permite integrarla en editores y asistentes de escritura con privacidad total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (ruBERT-base) con cabeza de etiquetado de ediciones (776 etiquetas) y cabeza de deteccion de errores |
| Parametros totales | no disponible (base ruBERT-base; el dato exacto no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica en ONNX fp32) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT (`ai-forever/ruBert-base`, de SberDevices, Apache-2.0) que se lee respetando mayusculas, `й` y `ё`, sobre el que se montan dos cabezas, una de etiquetado con 776 etiquetas de edicion y otra de deteccion de errores. En inferencia, cada token recibe una etiqueta de edicion, las ediciones se aplican y la frase se re-etiqueta hasta cinco iteraciones; el modelo solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintetico, con 3,0 millones de frases (2 964 082 tras limpieza) procedentes de tres fuentes; una de ellas son 1,5 millones de frases de Wikipedia en ruso (`wikimedia/wikipedia`). La informacion disponible no detalla el resto de fuentes ni si se aplico RLHF o DPO.

## Capacidades

- Correccion gramatical en ruso de concordancia verbal (presente, futuro, pasado en genero y numero), incluyendo sujetos pospuestos o con genitivo.
- Alternancia `-тся`/`-ться` y formas verbales como `Вы пишите` → `пишете`.
- Concordancia de adjetivos y participios, `который`, `этот`/`эта`/`это`, `два`/`две`, `оба`/`обе` y `свой`.
- Correccion de casos nominales tras numerales, `нет` y preposiciones, incluidas formas como `По приезду` → `приезде`.
- Puntuacion: comas faltantes antes de nexos e introductores, y comas sobrantes tras `однако` y `поэтому`.
- Ortografia: palabras juntas o separadas, guiones, `в`/`во`, `о`/`об`, `не`/`ни`, `одеть`/`надеть`, mayusculas en toponimos e inicio de frase, palabras duplicadas.
- Devuelve sugerencias con `start`, `length`, `original` y `replacement` sobre el texto original del usuario.
- Funciona con texto sin punto final.
- Ejecucion on-device en CPU mediante ONNX Runtime.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Asistente de escritura integrado en editor: el modelo devuelve posiciones de caracter sobre el texto del usuario, lo que permite subrayar el error y ofrecer la correccion sin reescribir el documento.
- Correccion en el navegador o en escritorio sin conexion: al ejecutarse en ONNX Runtime sobre CPU, puede empaquetarse en aplicaciones locales y procesar texto sin enviar datos a servidores.
- Revision de textos academicos o administrativos en ruso: detecta comas faltantes antes de `что`, `который` o `где`, y errores de concordancia frecuentes en redaccion formal.
- Herramienta de control de calidad previa a publicacion: como paso de preprocesado en pipelines de contenido, marca errores gramaticales en articulos o entradas de Wikipedia en ruso.
- Integracion en extensiones de navegador o editores de codigo con soporte de texto: el formato ONNX y la licencia Apache-2.0 permiten su redistribucion dentro de la extension.
- Sistema de sugerencias en aplicaciones de mensajeria: sus ediciones locales (sin parafrasis) encajan con correcciones discretas en campos de texto y formularios.
- Investigacion en GEC ruso: sirve como linea base reproducible de GECToR sobre ruBERT-base para comparar recetas de datos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 para ejecutarse en CPU; el repo ocupa 1,4 GB.
- VRAM estimada: no disponible de forma explicita; el modelo esta pensado para CPU.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en hardware consumer: si, al ejecutarse en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (via `pip install onnxruntime tokenizers huggingface_hub`), con `quickstart.py` oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-ru | no disponible (base ruBERT-base) | no disponible | GECToR sequence tagging, ONNX CPU | Apache-2.0 | Hugging Face |
| ai-forever/ruBert-base | no disponible | no disponible | Encoder BERT ruso (modelo base) | Apache-2.0 | Hugging Face |
| Otros correctores GEC rusos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo propone ediciones locales; no reescribe ni parafrasea, por lo que no corrige problemas de estilo o estructura que requieran reformulacion.
- Entrenado exclusivamente con datos sinteticos, lo que puede dejar sin cubrir errores reales poco representados en los datos generados.
- Solo ruso; no hay soporte multilingue.
- No se han publicado benchmarks, por lo que el rendimiento en produccion no esta cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribucion.
- El repositorio es grande (1,4 GB) para un modelo que se ejecuta en CPU, lo que afecta al tamano de la aplicacion que lo empaquete.
- La version activa es la 1.1.1 (run `2026-12-24-1805`); el autor recomienda fijar la revision (`revision="v1.1.1"`) para evitar cambios de receta o parametros.
- Al ser un modelo de correccion, puede generar sugerencias incorrectas en casos ambiguos; conviene presentarlas como sugerencias revisables por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-ru
- Version v1.1.1: https://huggingface.co/proofbird/gector-bert-ru/tree/v1.1.1
- Modelo base: https://huggingface.co/ai-forever/ruBert-base
- Aplicacion Proofbird: https://proofbird.app
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-ru/blob/main/quickstart.ipynb
- DatasetWikipedia ruso: https://huggingface.co/datasets/wiki
