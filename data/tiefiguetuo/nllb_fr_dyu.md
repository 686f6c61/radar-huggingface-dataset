# tiefiguetuo/NLLB_fr_dyu

## Resumen

El repositorio `tiefiguetuo/NLLB_fr_dyu` contiene un modelo de traduccion automatica basado en la arquitectura M2M-100 (familia NLLB, No Language Left Behind) y publicado por el usuario `tiefiguetuo`. El identificador sugiere un ajuste fino orientado a la traduccion entre frances (`fr`) y dyu, codigo ISO 639-3 del idioma diula (jula), hablado en Burkina Faso, Costa de Marfil y Mali. El modelo se distribuye en formato `safetensors` dentro de la libreria `transformers`, con la tarea `text2text-generation`.

Los metadatos del Hub indican 615.073.792 parametros y un tamano de repositorio de 2,5 GB, lo que corresponde a un checkpoint de la serie NLLB-600M (arquitectura transformer encoder-decoder con atencion). El modelo no tiene descargas ni likes registrados, y la model card es la plantilla autogenerada de Hugging Face sin completar, por lo que la mayor parte de la informacion tecnica, de entrenamiento y de evaluacion no esta disponible.

Su relevancia es limitada pero concreta: los modelos NLLB son una de las referencias open source para traduccion de baja disponibilidad de recursos, y un ajuste fr-dyu puede resultar util en proyectos de localizacion para lenguas africanas minoritarias, siempre que el usuario valide la calidad por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M-100 / NLLB) |
| Parametros totales | 615.073.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en metadatos; el identificador sugiere frances (`fr`) y diula/dyu |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tarea | text2text-generation |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

La etiqueta `m2m_100` en los metadatos del Hub indica que el modelo emplea la arquitectura M2M-100 de Facebook AI: un transformer encoder-decoder con atencion, disenado originalmente para traduccion multilingue many-to-many. El numero de parametros (615 millones) coincide con el checkpoint NLLB-600M de la familia No Language Left Behind, que en su version original se entreno sobre datos paralelos filtrados con tecnicas de mineria web y destilacion.

No hay informacion disponible sobre el proceso de ajuste fino: no se indica el conjunto de datos, el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales. La model card no incluye detalles de hiperparametros, regimen de entrenamiento ni infraestructura de computo.

## Capacidades

- Traduccion automatica de texto entre frances y diula (inferido del identificador del modelo, no confirmado en la model card).
- Generacion de texto condicionada a una secuencia de entrada (`text2text-generation`).
- Compatible con la API de `transformers` y con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues adicionales mas alla de las implicadas por el identificador.
- No se documenta modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion de documentos administrativos franceses a diula: el modelo puede generar versiones en diula de formularios o avisos oficiales, util en contextos de Burkina Faso, Costa de Marfil y Mali donde el frances es lengua oficial pero el diula es lengua vehicular.
- Localizacion de interfaces y contenidos digitales: traduccion de cadenas de texto de aplicaciones moviles o sitios web del frances al diula, aprovechando el formato `safetensors` y la compatibilidad con `transformers`.
- Subtitulado y transcripcion traducida: integracion en pipelines de procesamiento de audio donde un sistema ASR en frances alimenta al modelo para producir subtitulos en diula.
- Apoyo a la ensenanza de lenguas: generacion de material bilingue frances-diula para escuelas y programas de alfabetizacion en lenguas nacionales.
- Investigacion en traduccion de bajos recursos: el modelo puede servir como punto de partida para experimentos de ajuste fino o evaluacion comparativa en pares de lenguas africanas poco representadas.
- Atencion ciudadana multilingue: integracion en chatbots o sistemas de consulta publica que necesiten responder en diula a partir de fuentes en frances, aunque requiere validacion humana por la falta de evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y memoria del tokenizador; en la practica se recomienda al menos 4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,3 GB para pesos, con un minimo practico de 2-3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060) puede ejecutar el modelo en fp16; para mayor throughput, A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers` (pipeline de traduccion), `vLLM` (si se convierte a un formato compatible), `TGI` (Text Generation Inference) y `Optimum` para exportacion a ONNX. No se dispone de version GGUF publicada, aunque podria generarse con `llama.cpp` o `ctranslate2` para traduccion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `tiefiguetuo/NLLB_fr_dyu` | 615 M | no disponible | no disponible | Hugging Face, sin descargas |
| `facebook/nllb-200-distilled-600M` | 615 M | 1024 tokens (aprox.) | CC-BY-NC 4.0 | Hugging Face, ampliamente usado |
| `facebook/m2m100_418M` | 418 M | 1024 tokens (aprox.) | MIT | Hugging Face, muy extendido |
| `Helsinki-NLP/opus-mt-fr-...` | variable | 512 tokens (aprox.) | CC-BY 4.0 (segun modelo) | Hugging Face |

El modelo aqui descrito comparte arquitectura y tamano con `facebook/nllb-200-distilled-600M`, pero se desconoce si el ajuste fino mejora la traduccion fr-dyu respecto al modelo base y bajo que licencia se distribuye. Los modelos de Helsinki-NLP suelen tener licencias mas permisivas y estan entrenados con OPUS, aunque la cobertura de dyu es limitada.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no contiene informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- No se ha publicado ninguna metrica de calidad (BLEU, chrF, COMET) para el par fr-dyu, por lo que la fidelidad de la traduccion es desconocida y debe validarse con hablantes nativos.
- La licencia no esta declarada; no se puede asumir uso comercial sin consultar al autor.
- El modelo tiene cero descargas y cero likes, lo que sugiere que no ha sido validado por la comunidad.
- El contexto maximo no esta documentado; los modelos NLLB suelen limitarse a 1024 tokens, pero no se confirma aqui.
- Riesgo de alucinacion y de traducciones incorrectas en terminologia tecnica o juridica, especialmente en una lengua de bajos recursos como el diula.
- No hay garantia de que el ajuste fino haya cubierto ambas direcciones (fr→dyu y dyu→fr).
- El identificador del modelo y la fecha de creacion (2026) no permiten verificar la procedencia de los datos de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/tiefiguetuo/NLLB_fr_dyu
- Paper M2M-100 (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Paper NLLB (No Language Left Behind): https://arxiv.org/abs/2207.04672
- Modelo base de referencia: https://huggingface.co/facebook/nllb-200-distilled-600M
- Documentacion de transformers para M2M-100: https://huggingface.co/docs/transformers/model_doc/m2m_100
