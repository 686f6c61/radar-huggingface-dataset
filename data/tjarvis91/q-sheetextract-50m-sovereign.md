# tjarvis91/Q-SheetExtract-50M-Sovereign

## Resumen

Q-SheetExtract-50M-Sovereign es un checkpoint de investigacion de unos 50 millones de parametros, publicado por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador `tjarvis91/Q-SheetExtract-50M-Sovereign`. Se trata de un modelo decoder-only especializado en una unica tarea: extraer campos estructurados (en formato JSON) a partir de una representacion textual de datos de hoja de calculo. Forma parte de la suite "Q-50M Sovereign Specialist", un conjunto de diez checkpoints estrechos de investigacion del mismo autor.

Su relevancia es acotada y de caracter archivistico: la propia model card lo declara un artefacto exploratorio archivado que no se ejecuta en ningun instalador distribuido. No es un modelo de proposito general ni un `AutoModel` de Transformers; requiere importar `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio. Su interes practico se limita a estudiar modelos diminutos de dominio muy restringido y a ilustrar el debate sobre evaluacion con conjuntos de validacion minusimos.

El modelo usa una arquitectura decodificadora personalizada de 512 de ancho, 12 capas y vocabulario de 32.000 tokens, afinada sobre la base aleatoria `tjarvis91/qovaryx-50m-scratch-base`. El repositorio ocupa 0,2 GB y las descargas registradas son 115, con 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer personalizado (`FinanceDecoder`, configuracion en `config.json`) |
| Parametros totales | ~50M (ancho 512, 12 capas, vocabulario 32.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publica `pytorch_model.pt` en PyTorch) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), no safetensors; no hay GGUF |

## Arquitectura y entrenamiento

El checkpoint corresponde a un decodificador personalizado definido por `FinanceDecoder` y `DecoderConfig` en `bleeding_edge.model.decoder`, con anchura de 512, 12 capas y un vocabulario de 32.000 tokens. Es un ajuste fino (finetune) del modelo base de inicializacion aleatoria `tjarvis91/qovaryx-50m-scratch-base`, aunque la model card advierte expresamente que el vocabulario y los pesos de ambos artefactos no son intercambiables. El cargador historico importa clases de un paquete fuente que no esta incluido en el repositorio, y el runtime compilado de Q-Office-Suite no sustituye a esa instalacion del paquete fuente.

No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento. La unica evaluacion registrada es un fixture interno de retencion de `n = 37` filas con metrica `json_content`, donde el modelo obtiene `37/37` (media 1,000) y un intervalo de confianza exacto de Clopper-Pearson al 95% de `[0,905, 1,000]`; la model card advierte que el `ci_lower = 1.0` del bootstrap es degenerado por varianza cero y no debe citarse como cota.

## Capacidades

- Extraccion de campos estructurados (JSON) a partir de texto que representa datos de hoja de calculo.
- Generacion de texto en formato JSON sobre esquemas tabulares, segun la tarea prevista.
- Uso en inferencia local, por su tamano reducido (~50M de parametros).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades documentadas de vision, audio ni modo de razonamiento con etiquetas think.
- Multilingue no disponible: unicamente ingles en los metadatos.

## Casos de uso

- Normalizacion de exportaciones CSV o TSV a JSON con esquema fijo: se alimenta el modelo con el texto serializado de la hoja y se solicita la extraccion de campos concretos (fecha, importe, concepto); el resultado debe validarse con un parser determinista antes de persistirlo.
- Prototipado de pipelines de ingesta documental en entornos de investigacion: permite experimentar con un modelo de 50M en maquina local sin coste de GPU, como paso previo a evaluar modelos mayores.
- Estudio academico de evaluacion en regimen de baja muestra: el fixture de `n = 37` y su intervalo de Clopper-Pearson `[0,905, 1,000]` sirven como caso practico de por que los conjuntos de validacion diminutos no establecen generalizacion.
- Generacion de datos sinteticos etiquetados para entrenar parsers deterministas: el modelo puede proponer pares entrada JSON y luego filtrarse con validacion de esquema.
- Comparacion de arquitecturas decodificadoras personalizadas frente a transformers estandar en tareas de extraccion de entidades estructuradas.
- Base para experimentos de destilacion o ajuste posterior en dominio financiero tabular, siempre que se disponga del paquete fuente `bleeding_edge.model.decoder`.

No se recomienda su uso en produccion ni como componente de decisiones financieras: la model card indica explicitamente que la clasificacion no equivale a senal de trading.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado | Tamano de muestra | Intervalo 95% (Clopper-Pearson) |
|---|---|---|---|---|
| Fixture interno de retencion | `json_content` (exactitud) | 37/37, media 1,000 | n = 37 | [0,905, 1,000] |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks publicos en la informacion disponible. No hay comparacion con modelos similares en la documentacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 200 MB de pesos, mas overhead de activaciones y contexto; no disponible la cifra oficial.
- GPU recomendadas: no disponible; el modelo cabe en cualquier GPU consumer, incluida una CPU sin GPU dedicada para inferencia por lotes pequenos.
- Cabe en consumer GPU: si, dado su tamano de ~50M de parametros.
- Opciones de despliegue: vLLM y TGI no son compatibles al no ser un `AutoModel` estandar; llama.cpp y Ollama no aplican porque no se publican pesos GGUF. Requiere el paquete fuente `bleeding_edge.model.decoder` y cargar `pytorch_model.pt` con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-SheetExtract-50M-Sovereign | ~50M | no disponible | Extraccion JSON de texto tabular | Apache-2.0 | Checkpoint archivado, requiere paquete fuente externo |
| Resto de la suite Q-50M Sovereign (Q-Invoice, Q-DocCite, Q-Meeting, etc.) | ~50M | no disponible | Tareas estrechas del mismo autor | Apache-2.0 | Mismo esquema de publicacion |
| `tjarvis91/qovaryx-50m-scratch-base` | ~50M | no disponible | Modelo base aleatorio | no disponible | Vocabulario y pesos no intercambiables |

No hay modelos comparables de terceros documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion archivado: no forma parte de ningun instalador distribuido ni tiene declaracion de disponibilidad para produccion.
- No es un `AutoModel` de Transformers; requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio, y el runtime compilado de Q-Office-Suite no sirve como sustituto.
- El modelo no parsea archivos Excel arbitrarios; solo procesa una representacion textual de la hoja y el autor recomienda validar celdas y valores con un parser determinista.
- Evaluacion extremadamente limitada: `n = 37` filas en un fixture interno; no establece rendimiento en esquemas, documentos o dominios desconocidos.
- El `ci_lower = 1.0` del bootstrap historico es degenerado por varianza cero y no debe citarse como cota; la cota correcta es `[0,905, 1,000]`.
- Riesgo de alucinacion no cuantificado; sin datos sobre sesgos.
- Idiomas: solo ingles; sin soporte multilingue documentado.
- Restricciones de licencia: Apache-2.0 segun metadatos, pero la model card advierte que no certifica la procedencia ni la licencia de cada ejemplo historico de entrenamiento ni de los componentes y dependencias derivadas.
- La model card insiste en que los resultados de clasificacion no constituyen senal de trading ni recomendacion de inversion.
- Vocabulario y pesos no intercambiables con el modelo base homonimo; usar siempre `config.json` y `tokenizer.json` de este checkpoint juntos.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign/tree/b049f1d2b438b812e8d61cdb4ee5748885e58aaf
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Suite Q-50M Sovereign: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign · https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign · https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign · https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign · https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign · https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- Coleccion de investigacion: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Papers de investigacion: https://jehorizon.com/research/
- Notas de investigacion en GitHub: https://github.com/thron-j/qovaryx-ai-research
- Sumarios y citas en GitHub: https://github.com/jarvist0254/research
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Aplicacion Qovaryx en Microsoft Store (9PM4GV91FGFC): https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador ETF: https://jehorizon.com/qovaryx/methodology/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Contacto: support@jehorizon.com
