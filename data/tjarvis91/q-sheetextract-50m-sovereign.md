# tjarvis91/Q-SheetExtract-50M-Sovereign

## Resumen

Q-SheetExtract-50M-Sovereign es un checkpoint de investigacion de 50 millones de parametros desarrollado por Thomas D. Jarvis (JE Horizon LLC) como parte de la familia de especialistas Qovaryx. Su tarea declarada es la extraccion de campos estructurados a partir de una representacion textual de datos de hoja de calculo. Se trata de un decoder-only de arquitectura propia con anchura 512, 12 capas y vocabulario de 32.000 tokens, afinado a partir del modelo base `tjarvis91/qovaryx-50m-scratch-base`.

El modelo es relevante principalmente como artefacto de investigacion archivado: la propia model card lo describe como "archived exploratory research artifact" que no se ejecuta dentro de ningun instalador de escritorio en produccion. No es un release estandar de Transformers (`AutoModel`), sino que requiere un paquete de codigo fuente especifico (`bleeding_edge.model.decoder`) que no se incluye en el repositorio, lo que limita seriamente su reproducibilidad fuera del entorno original del autor.

Su interes practico es acotado: sirve como referencia de un enfoque de modelo pequeno y especializado para extraccion de texto tabular, y como ejemplo de documentacion cuidadosa de limitaciones estadisticas (intervalo de confianza de Clopper-Pearson sobre una muestra de solo 37 filas). No debe confundirse con el producto comercial Qovaryx, que es un rebalanceador de carteras ETF determinista y sin IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only custom (`FinanceDecoder`), anchura 512, 12 capas |
| Parametros totales | ~50M (aproximado, segun nombre y tamano del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en checkpoint PyTorch `.pt`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un decoder-only de arquitectura personalizada denominada `FinanceDecoder`, definida en el paquete `bleeding_edge.model.decoder` junto con `DecoderConfig`. La configuracion publicada describe una anchura de 512, 12 capas y un vocabulario de 32.000 tokens. No se trata de un transformer estandar compatible con `AutoModel` de Transformers, sino de una implementacion propia cuyo codigo fuente no se distribuye en el repositorio, lo que impide cargarlo sin el paquete original.

El checkpoint es un fine-tune del modelo base `tjarvis91/qovaryx-50m-scratch-base`, un artefacto separado con inicializacion aleatoria cuyo vocabulario y pesos no son intercambiables con este release. La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a extraccion de campos estructurados a partir de texto que representa datos de hoja de calculo.
- Produccion de salida en formato JSON (la metrica de evaluacion interna es `json_content`).
- Especializacion en una unica tarea estrecha; no se documentan capacidades generales de razonamiento, codigo o matematicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- No parsea ficheros Excel arbitrarios por si mismo; opera sobre una representacion textual suministrada.

## Casos de uso

- Extraccion de campos de tablas en texto plano: dado un volcado textual de una hoja de calculo, el modelo puede intentar devolver un JSON con los campos identificados, siempre que se valide la salida con un parser determinista.
- Prototipado de pipelines de ingestion de datos financieros: util como componente experimental para convertir texto tabular en estructuras, en un entorno de investigacion controlado.
- Referencia academica para modelos pequenos especializados: sirve para estudiar el rendimiento de un decoder de 50M en una tarea de extraccion estructurada con vocabulario de 32.000 tokens.
- Evaluacion de tecnicas de validacion estadistica: la documentacion del intervalo de Clopper-Pearson sobre 37 filas es un ejemplo didactico de como reportar resultados con muestras pequenas.
- Base para experimentos de fine-tuning posteriores: al ser Apache-2.0 y de tamano reducido, puede servir como punto de partida para investigadores que quieran reproducir o extender el enfoque (siempre que recuperen el codigo del decoder).
- Pruebas de integracion en entornos locales de bajos recursos: por su tamano (~0,2 GB de repo), es viable en maquinas sin GPU dedicada, aunque la dependencia del paquete fuente limita su uso real.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| `json_content` (fixture interno) | 37 / 37 (media = 1.000) | Holdout interno de n = 37 filas |
| Intervalo de confianza 95% (Clopper-Pearson) | [0.905, 1.000] | Calculo exacto bilateral sobre 37/37 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion es un fixture interno de 37 filas, insuficiente para establecer rendimiento general. La model card advierte explicitamente de que el valor 1.0 no debe citarse como cota de confianza y que el bootstrap original era degenerado (varianza cero).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para un modelo de ~50M de parametros; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por capacidad; no se documentan requisitos especificos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no disponibles de forma estandar. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un `AutoModel` de Transformers; requiere el paquete `bleeding_edge.model.decoder`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (decoders especializados de ~50M para extraccion de texto de hojas de calculo) con los que establecer una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Artefacto archivado: la model card lo declara explicitamente como "archived exploratory research artifact" sin uso en produccion.
- No es un release estandar de Transformers: requiere un paquete de codigo fuente (`bleeding_edge.model.decoder`) no incluido en el repositorio, lo que impide cargarlo sin acceso a dicho paquete.
- El modelo base con nombre similar (`qovaryx-50m-scratch-base`) es un artefacto separado con inicializacion aleatoria; sus pesos y vocabulario no son intercambiables.
- Evaluacion insuficiente: el unico resultado (37/37) procede de un fixture interno de 37 filas, sin validez sobre entradas arbitrarias, esquemas distintos o documentos no vistos.
- No parsea Excel por si mismo: requiere una representacion textual previa y validacion determinista de las celdas extraidas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a un decoder generativo de este tamano.
- Idiomas: solo ingles declarado; sin soporte multilingue documentado.
- Sesgos: no documentados.
- Licencia: Apache-2.0 segun los metadatos, pero la model card advierte de que esta declaracion no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento historico ni de dependencias posteriores.
- Advertencia financiera: la model card insiste en que la clasificacion o extraccion de texto estructurado no constituye una senal de trading ni una recomendacion de inversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign/tree/b049f1d2b438b812e8d61cdb4ee5748885e58aaf
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Papers de investigacion JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Coleccion en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigacion publicas: https://github.com/thron-j/qovaryx-ai-research
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
