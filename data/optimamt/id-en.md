# OptimaMT/id-en

## Resumen

OptimaMT/id-en es un modelo de traduccion automatica neuronal indonesio-ingles derivado de Xenova/opus-mt-id-en, que a su vez es una exportacion a ONNX del modelo OPUS-MT de la Universidad de Helsinki. Lo desarrolla OptimaMT, un proyecto que publica versiones optimizadas de los modelos OPUS-MT en formato ONNX para su uso con transformers.js y ONNX Runtime. El modelo resuelve la traduccion de texto de indonesio a ingles con un consumo de memoria reducido respecto al original, manteniendo exactamente las mismas traducciones.

Tecnicamente es un transformer encoder-decoder de tipo Marian, con 54.796 tokens de vocabulario y un unico fichero reconstruido: el decoder fusionado cuantizado (`onnx/decoder_model_merged_quantized.onnx`). El resto de ficheros son identicos byte a byte al modelo base. La innovacion consiste en aplicar el modo rapido de ONNX Runtime (`disable_quant_qdq = 1`), que segun el autor acelera la inferencia entre 2,3 y 2,5 veces y reduce el uso de memoria hasta un 48 % en Windows y un 45 % en Linux tras la carga.

Es relevante para desarrolladores que necesitan traduccion indonesio-ingles ligera en el navegador o en aplicaciones de escritorio: el modelo se usa en produccion en OpenCircle, un traductor de pantalla para Windows y Linux. Su licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8); decoder fusionado cuantizado |
| Idiomas soportados | indonesio (id) como origen, ingles (en) como destino |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por OPUS-MT de la Universidad de Helsinki. No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento ni el numero de tokens utilizados, ya que la model card solo documenta el proceso de exportacion y optimizacion, no el entrenamiento original. Tampoco se indica si hubo RLHF o DPO; en la familia OPUS-MT el entrenamiento es supervisado sobre corpus paralelos.

La innovacion tecnica de esta version es puramente de despliegue: se reconstruye el decoder fusionado cuantizado moviendo la proyeccion de salida fuera de sus dos ramas (cambio solo de grafo) y se activa el modo rapido de ONNX Runtime mediante `disable_quant_qdq = 1`. Segun el autor, esto produce un modelo entre 2,3 y 2,5 veces mas rapido con la mitad de memoria, sin alterar los tokens generados. El vocabulario tiene 54.796 tokens.

## Capacidades

- Traduccion de texto de indonesio a ingles, unica tarea del modelo.
- Generacion determinista con decodificacion greedy (los resultados publicados usan greedy).
- Ejecucion en navegador y en aplicaciones de escritorio mediante transformers.js y ONNX Runtime.
- Inferencia en CPU con 4 hilos; no requiere GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento.
- Multilinguee solo en el par id-en; no cubre otros pares.

## Casos de uso

- Traduccion de pantalla en tiempo real: integrado en OpenCircle, traduce texto capturado de la pantalla de indonesio a ingles con bajo consumo de memoria (235-258 MiB tras la carga), adecuado para aplicaciones de escritorio en Windows y Linux.
- Traduccion en el navegador sin backend: al ejecutarse con transformers.js y ONNX Runtime en WebAssembly, permite traducir contenido indonesio del lado del cliente sin enviar datos a un servidor.
- Localizacion de documentacion tecnica: traduccion de manuales y guias de indonesio a ingles en pipelines por lotes, con la ventaja de que el modelo es pequeno (repo de 0,1 GB) y facil de desplegar.
- Preprocesado de datos para NLP: convertir corpus indonesios a ingles antes de alimentar modelos de analisis o busqueda que solo operan en ingles.
- Atencion al cliente en mercados indonesios: traduccion de mensajes entrantes de usuarios indonesios a ingles para que agentes o sistemas angloparlantes los procesen.
- Subtitulado y transcripcion: traduccion de transcripciones en indonesio a ingles como paso previo a la generacion de subtitulos.
- Aplicaciones con recursos limitados: despliegue en dispositivos con poca RAM o en entornos sin GPU, donde el ahorro del 45-48 % de memoria respecto al original es determinante.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases), BLEU | 32,89 |
| FLORES-200 devtest, chrF | 60,75 |
| Memoria tras carga (Linux, `disable_quant_qdq = 1`) | 472 → 258 MiB (-45 %) |
| Memoria tras carga (Windows, `disable_quant_qdq = 1`) | 449 → 235 MiB (-48 %) |
| Memoria tras carga (Linux, valores por defecto) | 254 → 201 MiB (-21 %) |
| Memoria tras carga (Windows, valores por defecto) | 181 → 155 MiB (-15 %) |
| Velocidad | 2,3-2,5 veces mas rapido que el original (segun autor) |

Los resultados se obtuvieron con ONNX Runtime 1.31.1, en CPU y con 4 hilos (Linux nativo, Windows en maquina virtual). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. Memoria RAM tras la carga: aproximadamente 235-258 MiB con `disable_quant_qdq = 1` y 155-201 MiB con los valores por defecto.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y navegadores.
- Opciones de despliegue: transformers.js (JavaScript), ONNX Runtime con Python (script `translate.py` basado en onnxruntime, sentencepiece y numpy).
- Latencia y throughput: no se publican cifras absolutas; solo la mejora relativa de 2,3-2,5 veces respecto al modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OptimaMT/id-en | no disponible | no disponible | CC BY 4.0 | ONNX | Version optimizada en memoria y velocidad |
| Xenova/opus-mt-id-en | no disponible | no disponible | CC BY 4.0 | ONNX | Modelo base; mismas traducciones, mas memoria y mas lento |
| Helsinki-NLP/opus-mt-id-en | no disponible | no disponible | CC BY 4.0 | safetensors | Modelo original OPUS-MT en formato PyTorch |

Los tres modelos comparten pesos y producen las mismas traducciones; la diferencia esta en el formato y en las optimizaciones de despliegue. No se dispone de datos de benchmarks comparativos con otras familias de traduccion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce de indonesio a ingles; no funciona en la direccion inversa ni en otros pares de idiomas.
- No se dispone de informacion sobre sesgos del modelo; al provenir de corpus paralelos de OPUS-MT, puede heredar sesgos presentes en dichos datos.
- Riesgo de alucinacion y de traducciones incorrectas en textos especializados, dominios tecnicos o lenguaje coloquial no representados en el entrenamiento.
- La longitud de contexto no esta documentada; textos largos pueden truncarse o degradar la calidad.
- Licencia CC BY 4.0: permite uso comercial con atribucion a OPUS-MT (Universidad de Helsinki) y a Xenova por la exportacion ONNX; es necesario mantener los creditos.
- El rendimiento publicado (BLEU 32,89, chrF 60,75) corresponde a decodificacion greedy sobre FLORES-200; otros dominios pueden obtener resultados inferiores.
- La optimizacion depende de la opcion `disable_quant_qdq` de ONNX Runtime; sin ella, las mejoras de memoria se reducen al 15-21 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/id-en
- Repositorio OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Coleccion de los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicacion OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Metodologia (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traduccion en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Modelo base ONNX: https://huggingface.co/Xenova/opus-mt-id-en
- Modelo original OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-id-en
