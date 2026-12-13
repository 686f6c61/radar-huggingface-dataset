# tjarvis91/Q-Invoice-50M-Sovereign

## Resumen

Q-Invoice-50M-Sovereign es un checkpoint de investigacion de 50 millones de parametros desarrollado por Thomas D. Jarvis (JE Horizon LLC) para la extraccion de campos estructurados a partir de texto de facturas. Forma parte de la familia de especialistas Qovaryx y se presenta como un artefacto exploratorio archivado, no como un modelo de produccion. Su proposito declarado es convertir texto de facturas en campos estructurados, una tarea de extraccion de informacion acotada y de dominio especifico.

Arquitectonicamente es un decoder-only de tipo transformer con anchura 512, 12 capas y un vocabulario de 32.000 tokens. El modelo base es `tjarvis91/qovaryx-50m-scratch-base`, sobre el que se ha realizado un fine-tuning. No es un modelo de la libreria Transformers estandar: requiere un paquete de codigo fuente propio (`bleeding_edge.model.decoder`) que no se incluye en el repositorio, lo que limita seriamente su reutilizacion directa.

Su relevancia es principalmente documental e investigadora: ilustra un caso de especialista de muy bajo coste computacional orientado a inferencia local, pero el propio autor advierte que es un artefacto archivado, que no se ejecuta en ningun instalador de escritorio en produccion y que su evaluacion se apoya en una muestra interna muy reducida (n = 60). La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom, clase `FinanceDecoder`) |
| Parametros totales | 50M (aproximado, segun nombre y descripcion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un decoder-only con anchura de 512, 12 capas y vocabulario de 32.000 tokens. La model card indica que la configuracion describe un decoder personalizado y que debe usarse junto con el tokenizer de este checkpoint. Avisa explicitamente de que el modelo base "scratch" de nombre similar es un artefacto separado con inicializacion aleatoria y que su vocabulario y pesos no son intercambiables con esta release.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El autor senala que la licencia Apache-2.0 no certifica la procedencia ni la licencia de cada ejemplo historico de entrenamiento ni de componentes de runtime o dependencias downstream. La carga historica requiere importar `FinanceDecoder` y `DecoderConfig` desde `bleeding_edge.model.decoder`, un paquete fuente compatible que no esta incluido en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a una instalacion del paquete fuente.

## Capacidades

- Extraccion de campos estructurados a partir de texto de facturas (tarea objetivo declarada).
- Generacion de texto (pipeline `text-generation`).
- Salida orientada a contenido JSON para los campos extraidos (metrica interna `json_content`).
- Inferencia local, dado su tamano reducido (50M).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Extraccion de campos de facturas en un pipeline de digitalizacion: dado el texto plano de una factura, el modelo devolveria campos estructurados en JSON; adecuado por su tamano reducido y su especializacion en esta tarea, siempre validando contra la factura original.
- Prototipado de investigacion sobre especialistas de bajo coste: util como referencia para estudiar fine-tuning de modelos de 50M en tareas de extraccion, dado su caracter de artefacto exploratorio.
- Inferencia local en entornos con recursos muy limitados: al tratarse de un modelo de 50M, puede ejecutarse en CPU o GPUs de gama baja, lo que lo hace apto para pruebas de concepto sobre hardware modesto.
- Banco de pruebas de evaluacion de extraccion estructurada: sirve para montar comparativas internas de metricas de coincidencia de contenido JSON, teniendo en cuenta las advertencias sobre el tamano de la muestra.
- Educacion y divulgacion: como ejemplo documentado de decoder personalizado con configuracion y tokenizer propios, util en material didactico sobre arquitecturas decoder-only pequenas.
- Componente de referencia para validar la integracion del paquete `bleeding_edge.model.decoder`: permite verificar la carga de un checkpoint con una configuracion concreta en entornos de desarrollo.
- No se recomienda su uso en produccion de facturacion real sin capas adicionales de OCR, renderizado de PDF y validacion contable, que la model card identifica como componentes separados.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| `json_content` (holdout interno) | 60 / 60 (mean = 1.000) | Fixture interno de n = 60 filas |
| Intervalo de confianza (Clopper-Pearson, 95%, dos colas) | [0.940, 1.000] | Para 60/60; el autor advierte de no citar 1.0 como cota de confianza |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor subraya que una muestra interna de n = 60 no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos o flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano de 50M de parametros; en precision FP32 el peso ronda los 0,2 GB, coherente con el tamano del repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo requiere el paquete fuente `bleeding_edge.model.decoder` y no es un `AutoModel` de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia de orden de magnitud, se trata de un especialista de 50M de parametros, muy por debajo de los modelos genericos de proposito general, y su uso esta acotado a extraccion de campos de facturas en ingles.

## Limitaciones y advertencias

- Artefacto archivado: el autor lo describe como checkpoint de investigacion exploratoria que no se ejecuta en ningun instalador de escritorio en produccion.
- No es un modelo estandar de Transformers: requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio, lo que dificulta su carga directa.
- Evaluacion muy limitada: los resultados provienen de un fixture interno de n = 60, sin garantia de generalizacion a entradas arbitrarias, documentos desconocidos o esquemas distintos.
- El intervalo de confianza real para 60/60 es [0.940, 1.000]; no debe citarse 1.0 como cota de confianza.
- Riesgo de alucinacion y de campos incorrectos: la model card exige validar los campos contra la factura original.
- Componentes separados: OCR, renderizado de PDF y validacion contable no forman parte del modelo.
- Idioma: solo ingles segun los metadatos.
- Licencia: Apache-2.0 declarada, pero el autor no certifica la procedencia ni la licencia de cada ejemplo historico de entrenamiento ni de dependencias downstream.
- Advertencia explicita: la clasificacion no constituye senal de trading ni recomendacion de inversion; las salidas de clasificacion o texto estructurado no establecen ninguna senal financiera.
- No hay declaracion de aptitud para produccion ni de precision general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign/tree/af0126e50515313bf5b7ff854aa6fcdc75dfb8ef
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Papers de investigacion JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Coleccion en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Aplicacion Qovaryx (rebalanceador ETF): https://jehorizon.com/qovaryx/
- Metodologia Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Notas de investigacion publicas: https://github.com/thron-j/qovaryx-ai-research
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
