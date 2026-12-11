# parseh/opus-mt-deu_eng_fra_por_spa-itc

## Resumen

Este repositorio contiene una conversión a ONNX del modelo de traducción automática neuronal `Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-itc`, desarrollado por el Grupo de Investigación en Lingüística y Traducción Automática de la Universidad de Helsinki (Helsinki-NLP). El modelo original forma parte de la familia OPUS-MT y del Tatoeba Translation Challenge, y traduce entre un bloque de lenguas de origen (alemán, inglés, francés, portugués y español, código `deu_eng_fra_por_spa`) y un bloque de destino de lenguas iberorrománicas (código `itc`), del que este derivado expone las direcciones inglés→italiano e inglés→catalán.

La conversión la ha realizado el usuario `parseh` para la aplicación Parseh (traductor en Android sobre ONNX Runtime). No hay reentrenamiento ni ajuste fino: los pesos son los de Helsinki-NLP y solo se han modificado mediante la exportación a ONNX (opset 17, con decodificador fusionado) y una cuantización dinámica a int8. El resultado es un paquete de unos 0,3 GB que reduce el tamaño y permite ejecución en CPU sin GPU.

La relevancia de este derivado es práctica: empaqueta un modelo Marian de traducción multilingüe en un formato portable y cuantizado, con los ficheros de tokenización SentencePiece originales y metadatos de procedencia, lo que facilita su integración en aplicaciones móviles o entornos sin aceleración hardware. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX con decodificador fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length del modelo fuente) |
| Tipos de cuantizacion | int8 dinámica (pesos QUInt8, por canal, subgrafos incluidos) sobre ONNX Runtime |
| Idiomas soportados | ca, en, it (direcciones expuestas: en→it, en→ca); el modelo base cubre además deu, fra, por, spa como lenguas de origen |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx) |

Otros datos: 6 capas de decodificador, 16 cabezas de 64 dimensiones; tokenizador SentencePiece (`source.spm`, `target.spm`) y `vocab.json`; tamaño del repo 0,3 GB; ficheros de red de aproximadamente 123,9 MB (encoder) y 196,8 MB (decoder).

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia Marian, entrenado por Helsinki-NLP dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El identificador `tc-bible-big` indica que se entrenó con datos del reto Tatoeba, con un componente bíblico de gran tamaño, y el sufijo `bt+jhubc` sugiere uso de back-translation y de datos de JHU-HC en la construcción del corpus del modelo original. Se trata de un modelo multilingüe de muchos-a-uno/muchos-a-muchos en el que la lengua destino se selecciona mediante un token especial de idioma (por ejemplo `>>ita<<` o `>>cat<<`) colocado al inicio de la frase fuente.

Este repositorio no aporta información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; esos detalles corresponden a la model card del modelo base de Helsinki-NLP. La innovación técnica de este derivado es exclusivamente de despliegue: exportación con `optimum` en modo `text2text-generation-with-past` (decodificador fusionado, un solo grafo para todos los pasos), opset 17 y cuantización dinámica int8 de ONNX Runtime. El decodificador arranca con el token pad (id 45447), que debe vetarse en cada paso, y la generación se detiene en `</s>` (id 458) o en el límite de longitud.

## Capacidades

- Traducción automática de texto entre inglés e italiano y entre inglés y catalán.
- Soporte del tokenizador SentencePiece original y del vocabulario de Helsinki-NLP, con mapeo de piezas desconocidas a `<unk>` (id 716).
- Selección de lengua destino mediante token de idioma al inicio de la frase fuente.
- Ejecución en ONNX Runtime sobre CPU, sin necesidad de GPU.
- Generación con beam search (por defecto beam 4 en el modelo fuente) o decodificación greedy.
- Capacidad multilingüe heredada del modelo base en el lado de origen (alemán, inglés, francés, portugués, español), aunque este derivado solo documenta y verifica las direcciones en→it y en→ca.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción integrada en aplicaciones Android: el paquete ONNX int8 y el uso de ONNX Runtime permiten incorporar traducción en→it y en→ca en una app móvil sin conexión ni GPU, con un peso de repositorio de 0,3 GB.
- Traducción de documentación técnica y de producto: frases de hasta 512 tokens, adecuado para párrafos, descripciones y textos de interfaz que deben pasar de inglés a italiano o catalán en pipelines de localización.
- Localización de contenidos web y blogs: integración en un servicio backend que reciba texto en inglés y devuelva la versión en catalán o italiano, aprovechando el formato ONNX para desplegar en contenedores sin dependencias de PyTorch.
- Preprocesado multilingüe en investigación: generación de traducciones de referencia o de datos aumentados en catalán e italiano a partir de corpus en inglés, con la ventaja de que el modelo es ligero y reproducible en CPU.
- Atención al cliente en catalán e italiano: traducción de mensajes entrantes o de respuestas base en inglés hacia la lengua del usuario, en entornos con recursos limitados donde no se justifica un modelo mayor.
- Prototipado y evaluación de pipelines de traducción: al ser un derivado cuantizado y con metadatos de procedencia y hashes, resulta útil para comparar el impacto de la cuantización int8 frente al modelo original en tareas de traducción.
- Traducción por lotes en entornos sin GPU: al ejecutarse en ONNX Runtime sobre CPU, puede procesar colas de frases cortas en servidores estándar o en dispositivos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la verificación realizada con ONNX Runtime 1.32.0 (Python, CPU, greedy, una frase corta por dirección) comprobó únicamente que la salida está en el alfabeto destino, es idéntica en dos ejecuciones, no contiene el token pad y ocupa una línea no vacía. El autor señala que esto no constituye una medición de calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso documentado, ya que la verificación se hizo en CPU con ONNX Runtime; el modelo está pensado para ejecución sin GPU.
- Tamaño en disco: aproximadamente 320 MB para los dos grafos ONNX int8 más los ficheros de tokenizador y configuración.
- GPU recomendadas: no disponibles; el formato y la cuantización están orientados a CPU. Cualquier GPU compatible con ONNX Runtime (por ejemplo, series RTX o A100/H100 mediante el proveedor CUDA) podría ejecutarlo, pero no se documentan requisitos ni rendimiento.
- ¿Cabe en GPU de consumo? No se especifica; por tamaño (menos de 0,5 GB en int8) cabría en cualquier GPU de consumo, pero no hay datos de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime (Python, Android, etc.); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-deu_eng_fra_por_spa-itc (este) | no disponible | 512 | ca, en, it (derivado); base multilingüe | Apache 2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-itc (base) | no disponible | 512 | deu, eng, fra, por, spa → itc | Apache 2.0 | safetensors / PyTorch |
| Otros modelos OPUS-MT de Helsinki-NLP para en→it o en→ca | no disponible | 512 | pares específicos | Apache 2.0 | safetensors / PyTorch |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La diferencia principal frente al modelo base es el formato (ONNX int8 frente a pesos PyTorch) y el tamaño reducido, no la calidad, que no se ha medido.

## Limitaciones y advertencias

- No se ha realizado ninguna medición de calidad de traducción; la verificación se limita a comprobar el formato y la estabilidad de la salida.
- El modelo solo documenta y verifica las direcciones en→it y en→ca; otras direcciones del modelo base (por ejemplo, desde alemán, francés, portugués o español) no están cubiertas por esta conversión.
- La cuantización dinámica int8 puede introducir degradación respecto al modelo original en frases largas o ambiguas; no se ha cuantificado esa posible pérdida.
- Riesgo de alucinación y de traducciones incorrectas inherente a los modelos Marian, especialmente en terminología especializada, nombres propios y frases fuera de dominio.
- Límite de 512 tokens por segmento; textos más largos deben dividirse.
- Sesgos heredados de los datos de entrenamiento del modelo base (corpus OPUS, Tatoeba, componente bíblico), no evaluados en este derivado.
- La conversión no está avalada por Helsinki-NLP; la atribución y los cambios se recogen en el fichero `NOTICE`.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución a Helsinki-NLP y el aviso de licencia.
- El decodificador requiere vetar el token pad (id 45447) en cada paso y detenerse en `</s>` (id 458); una implementación incorrecta puede producir salidas corruptas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/parseh/opus-mt-deu_eng_fra_por_spa-itc
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-itc
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Artículo OPUS-MT (Tiedemann et al., 2023): https://doi.org/10.1007/s10579-023-09704-w
- Artículo OPUS-MT EAMT 2020: https://aclanthology.org/2020.eamt-1.61
- ONNX Runtime: https://onnxruntime.ai/
- Optimum (exportador ONNX): https://github.com/huggingface/optimum
