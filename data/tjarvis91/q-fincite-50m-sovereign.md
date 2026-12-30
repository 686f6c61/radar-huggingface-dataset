# tjarvis91/Q-FinCite-50M-Sovereign

## Resumen

Q-FinCite-50M-Sovereign es un checkpoint de investigacion de 50 millones de parametros desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia de especialistas Qovaryx. Su tarea prevista es redactar respuestas con anclas o citas hacia fragmentos de documentos financieros (filing excerpts) que se le suministran como contexto. Es un decoder-only de arquitectura propia (denominada `qovaryx_finance_decoder`), con 12 capas, anchura 512 y vocabulario de 32.000 tokens, afinado a partir del modelo base `tjarvis91/qovaryx-50m-scratch-base`.

El modelo es relevante como ejemplo de especializacion extrema en un dominio acotado con huella minima: el repositorio ocupa 0,2 GB y esta pensado para inferencia local. Sin embargo, su propio autor lo clasifica como artefacto de investigacion archivado (estado "archived exploratory research"), no integrado en ningun producto en produccion, y advierte explicitamente de que sus resultados de evaluacion provienen de un fixture interno de solo 60 filas, por lo que no debe interpretarse como evidencia de rendimiento general ni como senal de inversion.

La ficha se completa con los datos publicados en la model card y en los metadatos de Hugging Face; el resto de apartados se marca como no disponible cuando no hay informacion verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only propia (`qovaryx_finance_decoder`), 12 capas, anchura 512 |
| Parametros totales | Aproximadamente 50M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo publica `pytorch_model.pt` en precision nativa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`); no es un release `AutoModel` de Transformers |

## Arquitectura y entrenamiento

El modelo emplea un decoder-only personalizado definido en el codigo como `FinanceDecoder` con `DecoderConfig` (paquete `bleeding_edge.model.decoder`, no incluido en el repositorio). La configuracion publicada indica anchura 512, 12 capas y vocabulario de 32.000 tokens. Se trata de un afinado (finetune) del modelo base `tjarvis91/qovaryx-50m-scratch-base`, aunque el autor advierte que el vocabulario y los pesos del base publico no son intercambiables con este release y deben usarse junto con el tokenizer propio del checkpoint.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF, DPO o SFT. El autor tampoco documenta innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica metrica de evaluacion publicada es un resultado historico de 60/60 (media 1.000) en un fixture interno de 60 filas con metrica `citation`; el propio autor corrige el intervalo de confianza bootstrap degenerado (`ci_lower: 1.0`) y ofrece el intervalo binomial exacto de Clopper-Pearson al 95 %: [0,940; 1,000].

## Capacidades

- Generacion de texto orientada a la tarea de citacion de fragmentos de documentos financieros.
- Redaccion de respuestas con anclas o referencias hacia extractos de filings suministrados en el contexto.
- Salida en ingles unicamente.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking).
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio) ni de codigo o matematicas.

## Casos de uso

- Extraccion de citas en informes financieros internos: el modelo recibe extractos de filings y devuelve una respuesta redactada con referencias al fragmento concreto, lo que facilita la trazabilidad en revisiones de cumplimiento.
- Asistente de busqueda documental con evidencia: integrado en un pipeline de RAG sobre documentos regulatorios, puede servir como paso final de sintesis que cita el pasaje de origen en lugar de generar texto libre.
- Prototipado de especialistas pequenos en local: con 50M de parametros y 0,2 GB de repositorio, es util como banco de pruebas para experimentar con decoders propios y afinado en dominios acotados en equipos sin GPU de gama alta.
- Investigacion academica sobre citacion fiel: permite estudiar tecnicas de attribution y span citation en modelos pequenos sin depender de APIs externas.
- Demostraciones de inferencia offline: al no requerir servicios en la nube, encaja en entornos aislados donde se evalua la viabilidad de modelos especializados de bajo coste.
- Generacion de borradores para revision humana: como primer paso en la elaboracion de resumenes de secciones financieras, siempre con verificacion manual de las anclas contra el documento original.

## Benchmarks y rendimiento

| Metrica | Resultado | Ambito |
|---|---|---|
| Citation (exact match) | 60/60 (media 1.000) | Fixture interno de n = 60 filas |
| Intervalo de confianza 95 % (Clopper-Pearson exacto) | [0,940; 1,000] | Sobre el mismo fixture |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor subraya que el fixture interno no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 50M de parametros en precision nativa (fp32) el peso ronda los 200 MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: no es un release estandar de Transformers (`AutoModel`) ni se publican pesos GGUF; el autor indica que el loader historico importa `FinanceDecoder` y `DecoderConfig` de un paquete fuente (`bleeding_edge.model.decoder`) que no se incluye en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (especialistas de ~50M para citacion de documentos financieros). Como referencia de la misma familia, el autor enlaza otros nueve checkpoints Qovaryx de 50M (Q-RAG, Q-Triage, Q-DocCite, Q-Invoice, Q-ToolCall, Q-Meeting, Q-CmdSafe, Q-SheetExtract y Q-Coder), pero no se ofrecen datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- Estado archivado: el autor lo declara artefacto de investigacion exploratoria archivado, no integrado en ningun instalador ni producto en produccion.
- Evaluacion muy limitada: el unico resultado (60/60) proviene de un fixture interno de 60 filas; no hay evidencia de generalizacion a documentos, esquemas o flujos reales.
- Alucinacion y fidelidad de citas: el propio autor indica que la tarea descrita no garantiza salidas correctas, validas o seguras, y recomienda verificar hechos y anclas contra el filing original.
- No es un sistema validado de analisis financiero ni una recomendacion de inversion; el autor insiste en que "clasificacion no es senal de trading".
- Idioma: solo ingles.
- Dependencia de codigo no incluido: el loader requiere el paquete `bleeding_edge.model.decoder`, ausente del repositorio; el runtime compilado Q-Office-Suite no sustituye a una instalacion del paquete fuente.
- Incompatibilidad con el base publico: el vocabulario y los pesos del modelo base `qovaryx-50m-scratch-base` no son intercambiables con este release.
- Licencia: Apache-2.0 segun los metadatos, pero el autor aclara que esta declaracion no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento historico ni de dependencias downstream.
- Longitud de contexto no documentada, lo que impide planificar cargas de documentos largos sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign/tree/21290c5834cb63f5fac8d7616d6c00e3ba3fe03c
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Coleccion Qovaryx en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Otros especialistas de la suite: Q-RAG (https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign), Q-Triage (https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign), Q-DocCite (https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign), Q-Invoice (https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign), Q-ToolCall (https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign), Q-Meeting (https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign), Q-CmdSafe (https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign), Q-SheetExtract (https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign), Q-Coder (https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign)
- Articulos de investigacion de JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas publicas de investigacion: https://github.com/thron-j/qovaryx-ai-research
- Aplicacion Qovaryx: https://jehorizon.com/qovaryx/
- Metodologia de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Registro de autoridad del proyecto: https://jehorizon.com/status/
- Informacion de la empresa: https://jehorizon.com/llms.txt
