# OptimaMT/nl-en

## Resumen

OptimaMT/nl-en es un modelo de traduccion automatica neerlandes-ingles derivado de Xenova/opus-mt-nl-en, que a su vez es una exportacion a ONNX del modelo OPUS-MT de la Universidad de Helsinki. Lo desarrolla OptimaMT, un proyecto que publica versiones optimizadas de los modelos OPUS-MT en formato ONNX para su uso en el navegador y en el escritorio mediante transformers.js. El modelo resuelve la traduccion de textos del neerlandes al ingles con un consumo de memoria reducido respecto al original.

La aportacion principal no es un reentrenamiento, sino una modificacion del grafo ONNX del decodificador: la proyeccion de salida se ha sacado de sus dos ramas y se ha reconstruido el fichero `decoder_model_merged_quantized.onnx` con el modo rapido de ONNX Runtime (`disable_quant_qdq = 1`). Segun la model card, esto reduce el uso de memoria entre un 47 y un 49 por ciento en Linux y Windows respectivamente, y acelera la inferencia entre 2,3 y 2,5 veces, manteniendo exactamente los mismos tokens de salida que el modelo original.

El modelo forma parte de una coleccion de 51 pares de traduccion con la misma nomenclatura `OptimaMT/<src>-<tgt>`. Es relevante para desarrolladores que necesitan traduccion local, ligera y sin dependencia de servicios en la nube, especialmente en aplicaciones de escritorio: el traductor de pantalla OpenCircle lo incorpora desde su version 0.1.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8 en el ejemplo de uso); fichero `decoder_model_merged_quantized.onnx` |
| Idiomas soportados | neerlandes (nl) y ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (compatible con transformers.js) |
| Vocabulario | 67.028 tokens |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Xenova/opus-mt-nl-en (revision `82c42d95d150`) |

## Arquitectura y entrenamiento

El modelo es un MarianMT, la arquitectura encoder-decoder clasica de traduccion neuronal de OPUS-MT. No se ha reentrenado: los pesos son identicos a los de Xenova/opus-mt-nl-en, que a su vez procede de Helsinki-NLP/opus-mt-nl-en. La unica modificacion es de grafo: la proyeccion de salida del decodificador se ha extraido de sus dos ramas y se ha reconstruido el fichero ONNX del decodificador fusionado y cuantizado. El resto de ficheros del repositorio son copias byte a byte del original.

La innovacion tecnica es el uso del modo rapido de ONNX Runtime mediante la opcion `disable_quant_qdq = 1`, que evita las operaciones de cuantizacion/descuantizacion intermedias en el grafo. Segun la model card, con esta opcion la memoria tras la carga pasa de 558 a 297 MiB en Linux (un 47 por ciento menos) y de 533 a 271 MiB en Windows (un 49 por ciento menos). Con los valores por defecto de ONNX Runtime la reduccion es del 15 por ciento en ambas plataformas. No se documentan datos sobre el corpus de entrenamiento original, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Traduccion de texto de neerlandes a ingles, unidireccional.
- Generacion de tokens identica a la del modelo original (mismos pesos, misma salida).
- Inferencia local en CPU mediante ONNX Runtime, sin GPU.
- Ejecucion en el navegador a traves de transformers.js con `dtype: "q8"`.
- Ejecucion en Python mediante onnxruntime, sentencepiece y numpy (script `translate.py`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, vision ni audio.

## Casos de uso

- Traduccion de pantalla en tiempo real: el modelo es la base del traductor de escritorio OpenCircle para Windows y Linux, donde la baja huella de memoria (271-297 MiB con el modo rapido) permite mantenerlo cargado en segundo plano mientras se capturan y traducen fragmentos de pantalla.
- Traduccion en el navegador sin servidor: con transformers.js y `dtype: "q8"` se puede integrar en una extension o aplicacion web que traduzca contenido neerlandes al ingles en el propio cliente, sin enviar texto a terceros.
- Procesamiento por lotes de documentacion: el script `translate.py` basado en onnxruntime permite traducir ficheros de texto o subtitulos en pipelines locales de CPU, adecuado para volumenes moderados sin infraestructura GPU.
- Localizacion de contenido editorial: traduccion de articulos, notas de prensa o documentacion tecnica escrita en neerlandes al ingles como paso previo a una revision humana, con la ventaja de que la calidad es identica a la del OPUS-MT original (BLEU 29,11 en FLORES-200 devtest).
- Traduccion de correspondencia y atencion al cliente: integracion en herramientas internas que reciben mensajes en neerlandes y necesitan una version en ingles para agentes que no dominan el idioma, con inferencia en CPU y latencia baja.
- Prototipado de sistemas de traduccion multilingue: al formar parte de una coleccion de 51 pares con la misma interfaz y nomenclatura, sirve para construir un enrutador de traduccion que seleccione el par de idiomas adecuado y cargue solo el modelo necesario.
- Aplicaciones de escritorio con recursos limitados: el modelo cabe en equipos sin GPU dedicada y con poca RAM disponible, lo que lo hace util para utilidades de escritorio que no pueden asumir el coste de un modelo mayor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases) | BLEU 29,11 · chrF 57,99 (greedy) |
| Memoria tras carga, Linux, `disable_quant_qdq = 1` | 297 MiB (frente a 558 MiB del original, -47 %) |
| Memoria tras carga, Windows, `disable_quant_qdq = 1` | 271 MiB (frente a 533 MiB del original, -49 %) |
| Memoria tras carga, Linux, valores por defecto | 199 MiB (frente a 233 MiB, -15 %) |
| Memoria tras carga, Windows, valores por defecto | 173 MiB (frente a 204 MiB, -15 %) |
| Aceleracion | 2,3-2,5 veces mas rapido |
| Entorno de medida | ONNX Runtime 1.31.1, CPU, 4 hilos (Windows en maquina virtual) |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de traduccion (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. Con ONNX Runtime en CPU ocupa entre 173 y 297 MiB de memoria tras la carga segun plataforma y configuracion.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en cualquier CPU moderna; no se documentan requisitos minimos de CPU.
- Cabe en cualquier equipo de consumo, incluidos portatiles modestos y entornos de escritorio sin acelerador.
- Opciones de despliegue: transformers.js (navegador y Node), onnxruntime en Python mediante el script `translate.py`, y cualquier runtime compatible con ONNX. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este formato.
- Latencia y throughput: la model card indica una aceleracion de 2,3-2,5 veces respecto al original, pero no publica valores absolutos de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| OptimaMT/nl-en | no disponible | no disponible | BLEU 29,11 en FLORES-200 devtest | CC BY 4.0 | ONNX |
| Xenova/opus-mt-nl-en | no disponible | no disponible | Misma salida que OptimaMT/nl-en | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-nl-en | no disponible | no disponible | Base del anterior | CC BY 4.0 | safetensors / PyTorch |

La diferencia practica entre los tres es el consumo de memoria y la velocidad: OptimaMT/nl-en reduce la memoria entre un 47 y un 49 por ciento y es 2,3-2,5 veces mas rapido que Xenova/opus-mt-nl-en con el modo rapido de ONNX Runtime, sin cambiar la salida. Frente al modelo original de Helsinki-NLP, la ventaja es el formato ONNX listo para transformers.js y la optimizacion del decodificador.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de neerlandes a ingles; no soporta el sentido inverso.
- Solo cubre dos idiomas; no es un modelo multilingue general.
- No se documentan sesgos especificos, pero al heredar los pesos de OPUS-MT arrastra los sesgos del corpus original de traduccion, no descritos en la model card.
- Riesgo de alucinacion y de traducciones erroneas en dominios especializados (terminologia juridica, medica o tecnica muy especifica), habitual en modelos de traduccion de este tamano.
- No se especifica la longitud maxima de contexto; conviene dividir textos largos en segmentos.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar a OPUS-MT (Universidad de Helsinki), a Xenova y a OptimaMT.
- El rendimiento optimo depende de activar `disable_quant_qdq = 1`; con los valores por defecto de ONNX Runtime la ganancia de memoria se reduce al 15 por ciento.
- El modelo esta pensado para CPU; no se documenta comportamiento en GPU ni soporte para runtimes de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/nl-en
- Modelo base: https://huggingface.co/Xenova/opus-mt-nl-en
- Modelo original OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-nl-en
- Repositorio del proyecto: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodologico: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traduccion en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Coleccion de los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicacion OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
