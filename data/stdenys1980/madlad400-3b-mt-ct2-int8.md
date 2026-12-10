# StDenys1980/madlad400-3b-mt-ct2-int8

## Resumen

MADLAD-400 3B MT en formato CTranslate2 int8 es una conversion del modelo de traduccion automatica `google/madlad400-3b-mt` publicada por el usuario StDenys1980. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los originales de Google, convertidos con `ct2-transformers-converter` y cuantizados a int8 para su uso con la libreria CTranslate2, lo que reduce el peso del repositorio a unos 3,0 GB y permite inferencia eficiente en CPU.

El modelo base, MADLAD-400 3B MT, es un transformer encoder-decoder de aproximadamente 3.000 millones de parametros entrenado por Google para traduccion multilingue masiva (mas de 400 idiomas). Esta version empaquetada resuelve el problema de desplegar ese modelo en entornos sin GPU o con recursos limitados, a cambio de una pequena perdida de precision por la cuantizacion.

Es relevante para desarrolladores que necesitan traduccion multilingue local y de codigo abierto con licencia Apache-2.0, sin depender de APIs comerciales. Al ser una conversion no oficial, conviene validar la calidad de las traducciones antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo base MADLAD-400 3B MT) |
| Parametros totales | aproximadamente 3.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | mas de 400 en el modelo base; lista concreta no disponible en esta ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (directorio de modelo convertido, incluye `sentencepiece.model`) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de traduccion, no un modelo generativo de proposito general. La conversion documentada se limita a transformar los pesos originales al formato CTranslate2 con cuantizacion int8 usando `ct2-transformers-converter --quantization int8` (CTranslate2 4.9.2, transformers 5.26.0). No hay fine-tuning ni entrenamiento adicional; el tokenizer SentencePiece original (`spiece.model`) se incluye renombrado como `sentencepiece.model`.

La innovacion practica de esta publicacion es el empaquetado: pesos int8 listos para CTranslate2, lo que habilita inferencia en CPU con menor huella de memoria. La traduccion se realiza prefijando el texto con la etiqueta del idioma destino (por ejemplo `<2uk>` para ucraniano) y traduciendo una frase cada vez, con `beam_size` y `max_decoding_length` configurables.

## Capacidades

- Traduccion automatica multilingue entre cientos de idiomas mediante etiquetas de idioma destino.
- Inferencia en CPU gracias a la cuantizacion int8 y al backend CTranslate2.
- Traduccion por lotes (`translate_batch`) con busqueda por haz configurable.
- Uso de tokenizer SentencePiece incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- No se documenta soporte de generacion de texto libre mas alla de la tarea de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica: procesar por lotes ficheros Markdown o HTML con el backend CTranslate2 en CPU, prefijando cada segmento con la etiqueta del idioma destino.
- Localizacion de interfaces de aplicacion: traducir cadenas de recursos de forma offline en el propio servidor, sin enviar texto a APIs externas.
- Traduccion de contenido web en pipelines ETL: integrar el modelo en un flujo que extraiga texto, lo traduzca por frases y almacene el resultado, aprovechando la licencia Apache-2.0.
- Procesamiento de correspondencia multilingue: traducir correos o tickets en varios idiomas en un servicio interno con CPU dedicada.
- Traduccion de subtitulos o transcripciones: traducir segmentos cortos uno a uno, controlando `max_decoding_length` para ajustar la longitud.
- Despliegue en entornos con GPU limitada o inexistente: usar CTranslate2 en CPU en contenedores pequenos, con un repositorio de 3,0 GB.
- Prototipado de sistemas de traduccion: servir como linea base local antes de evaluar modelos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al estar cuantizado a int8, el peso de los pesos ronda los 3,0 GB; se recomienda al menos 4-6 GB de RAM libre para inferencia en CPU.
- GPU recomendadas: no documentadas; el ejemplo oficial usa `device="cpu"`. CTranslate2 puede usar GPU CUDA si esta disponible, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 3B en int8, aunque no se aportan datos de VRAM ni pruebas.
- Opciones de despliegue: CTranslate2 (libreria Python `ctranslate2`) con tokenizer SentencePiece; compatible con el ecosistema OpenNMT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| StDenys1980/madlad400-3b-mt-ct2-int8 | aproximadamente 3B | no disponible | Apache-2.0 | CTranslate2 int8 | Conversion no oficial, orientada a CPU |
| google/madlad400-3b-mt | aproximadamente 3B | no disponible | Apache-2.0 | safetensors (transformers) | Modelo original de Google |
| google/madlad400-7b-mt | aproximadamente 7B | no disponible | Apache-2.0 | safetensors (transformers) | Version mayor del mismo familia, mayor coste |

## Limitaciones y advertencias

- Conversion no oficial: no procede de Google y no cuenta con validacion del autor original.
- El autor advierte de repeticiones de frases y de texto anadido no presente en el origen en pruebas cortas con avisos meteorologicos; debe revisarse la salida, especialmente en contenido de seguridad.
- La cuantizacion int8 puede degradar la calidad respecto a los pesos originales en fp32/fp16.
- Traduccion frase a frase: no se documenta manejo de contexto largo ni de documentos completos.
- Lista concreta de idiomas soportados no disponible en esta ficha.
- No se documentan sesgos especificos; al heredar el modelo base, pueden persistir los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion y de omision en textos ambiguos o muy tecnicos.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y verificar los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/StDenys1980/madlad400-3b-mt-ct2-int8
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- CTranslate2: https://github.com/OpenNMT/CTranslate2
