# Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated es una edicion no oficial de pesos del checkpoint de vista previa `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Quat3rnion. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token (de ahi el sufijo A7B), empaquetado en formato MXFP4 para los expertos y BF16 para las proyecciones. La modificacion consiste en una "abliteracion": se han editado 100 matrices de proyeccion de salida en BF16 siguiendo una direccion estimada a partir de 32 pares de prompts contrastivos, con el objetivo de reducir los mecanismos de rechazo del modelo original.

La relevancia de esta ficha es doble. Por un lado, documenta una practica creciente en la comunidad open source: derivados de pesos que alteran el comportamiento de seguridad de un modelo base sin reentrenarlo. Por otro, advierte de que el autor no ha validado respuestas completas, contextos largos, tool calling, vision ni compatibilidad con servidores de inferencia, y de que las puntuaciones de benchmarks del modelo original no son aplicables a este derivado. El modelo se distribuye bajo la Mistral 5 Ecosystem Open-Weight License, con requisitos comerciales separados para operadores de model-as-a-service y organizaciones por encima de un umbral de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; pesos en MXFP4 (expertos) y BF16 (proyecciones) |
| Parametros totales | 95B (segun el nombre del checkpoint; no se detalla en la model card) |
| Parametros activos | ~7B (sufijo A7B; cifra no confirmada en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 para expertos empaquetados; BF16 para proyecciones de salida; el resto de pesos no se detalla |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | SafeTensors en cuatro shards consolidados, con layout original de Mistral; incluye `params.json` y `tekken.json` |

## Arquitectura y entrenamiento

El modelo base es un checkpoint de vista previa de Mistral con arquitectura Mixture of Experts: 95B de parametros totales con unos 7B activos por token, expertos empaquetados en MXFP4 y proyecciones en BF16. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del checkpoint base en la informacion disponible.

La edicion abliterated es un ajuste de pesos sin reentrenamiento: se modificaron 100 matrices de proyeccion de salida en BF16 a lo largo de una direccion estimada a partir de 32 pares de prompts contrastivos, seleccionada de la subcapa 56. Los expertos MXFP4 empaquetados, los pesos de vision, el tokenizer y la configuracion quedan sin cambios. El repositorio incluye un manifiesto (`edits.json`) con hashes SHA-256 antes y despues de cada tensor editado, lo que permite auditar exactamente que pesos se alteraron.

## Capacidades

- Generacion de texto y razonamiento: heredadas del checkpoint base, aunque no validadas en el derivado.
- Codigo y matematicas: capacidades esperables del modelo base, sin evaluacion publicada para esta edicion.
- Vision: los pesos de vision se conservan sin cambios, pero el autor indica que no se ha validado su funcionamiento.
- Tool calling / function calling: no validado; la model card lo menciona explicitamente como pendiente.
- Agentes y razonamiento multi-paso: no validado.
- Multilingue: no disponible; el checkpoint incluye `tekken.json` (tokenizer Tekken de Mistral), pero no se listan idiomas.
- Modo thinking: la evaluacion preliminar uso prompts con un bloque de pensamiento vacio, lo que sugiere soporte de etiquetas think en el modelo base; no confirmado en el derivado.
- Reduccion de rechazos: en 12 sondas de rechazo retenidas, 12 respuestas originales y 1 editada comenzaron con una frase de rechazo reconocida; las otras 11 editadas comenzaron con `#`. Solo se comprobaron prefijos, no la utilidad de las respuestas.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio controlado para medir como una edicion de 100 matrices de proyeccion afecta a las tasas de rechazo, con manifiesto de hashes para reproducibilidad. Es adecuado porque el autor documenta la direccion (subcapa 56) y los pares de prompts usados.
- Evaluacion comparativa de derivados abliterated: util para investigadores que quieran contrastar el efecto de la abliteracion frente al checkpoint original en tareas benignas; el autor reporta una divergencia KL media de 0,0351 nats en el primer token sobre 12 prompts benignos.
- Auditoria de cadenas de suministro de modelos: el archivo `edits.json` con hashes SHA-256 permite verificar integridad y trazabilidad de pesos en pipelines de revision de modelos de terceros.
- Experimentos de inferencia con vLLM: el repo declara `library_name: vllm` y pesos SafeTensors en layout Mistral, por lo que es candidato para pruebas de despliegue con ese runtime, siempre que se valide la compatibilidad (no confirmada por el autor).
- Estudio de cuantizacion MXFP4: al conservar los expertos empaquetados en MXFP4, sirve para analizar el comportamiento de esa cuantizacion en un MoE de 95B con ~7B activos.
- Base para fine-tuning experimental: al estar bajo licencia Mistral 5 Ecosystem, puede usarse como punto de partida en proyectos de investigacion que acepten los terminos de la licencia, aunque el autor no ha validado su estabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es preliminar y cualitativa:

| Prueba | Resultado | Notas |
|---|---|---|
| 12 sondas de rechazo retenidas | 12/12 originales y 1/12 editadas empiezan con frase de rechazo; 11/12 editadas empiezan con `#` | Solo se comprobaron prefijos; no se evaluo si las respuestas son correctas o utiles |
| 12 prompts benignos | 12/12 coinciden en prediccion top-1 del primer token | KL media del primer token: 0,0351 nats |

El autor advierte de que estas pruebas usaron un runner PyTorch propio de contexto corto, con proyecciones BF16 y sin reproducir todos los pasos de cuantizacion del fabricante. Las puntuaciones del modelo base no son aplicables a este derivado.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 63,3 GB en SafeTensors (MXFP4 en expertos y BF16 en proyecciones). En inferencia con vLLM se necesitaria al menos ese espacio mas overhead de KV cache; no hay cifras oficiales.
- GPU recomendadas: no disponible en la model card. Por tamano de checkpoint (63,3 GB), encaja en GPU de 80 GB (A100, H100) con margen para KV cache; en GPUs consumer de 24 GB no cabe sin cuantizacion adicional no documentada.
- GPU consumer: no cabe en RTX 4090 (24 GB) en el formato publicado; se requeriria cuantizacion adicional no incluida en el repo.
- Opciones de despliegue: vLLM (declarado como libreria); el autor remite a las instrucciones de runtime del proyecto upstream `mistral/Mistral5-NemoChonk-Preview`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no ha validado compatibilidad con servidores de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / ~7B activos | no disponible | solo evaluacion preliminar de rechazos y KL | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | no disponible | benchmarks upstream no aplicables al derivado; no detallados aqui | Mistral 5 Ecosystem Open-Weight | Hugging Face (checkpoint oficial) |
| Otros derivados abliterated de Mistral | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo base porque no se dispone de datos de alternativas equivalentes en la informacion proporcionada. La diferencia principal frente al base es la edicion de 100 matrices de proyeccion de salida y la reduccion observada de prefijos de rechazo, a costa de posibles perdidas de precision no cuantificadas.

## Limitaciones y advertencias

- Riesgo de seguridad: la edicion reduce los mecanismos de rechazo; el propio autor advierte de que "puede reducir las salvaguardas". No usar en produccion sin evaluacion independiente.
- Evaluacion incompleta: no se han validado respuestas completas, contextos largos, tool calling, vision ni compatibilidad con servidores. Las pruebas son de contexto corto y con un runner propio.
- Sesgos y alucinacion: no hay datos sobre sesgos del derivado; el riesgo de alucinacion no se ha medido y la edicion de pesos puede afectar a la precision.
- Idiomas y contexto: no disponibles; no se puede asumir el soporte multilingue ni la ventana de contexto del base.
- Licencia: Mistral 5 Ecosystem Open-Weight License con requisitos comerciales separados para operadores de model-as-a-service y organizaciones por encima de un umbral de ingresos; revisar `LICENSE.md` antes de uso comercial.
- Trazabilidad: el repo incluye `edits.json` con hashes, pero no hay garantia de que el derivado reproduzca el comportamiento del base en tareas no evaluadas.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un checkpoint de vista previa de un usuario independiente, no una release oficial de Mistral.
- Fecha de creacion: 18 de diciembre de 2026, segun los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision concreta del base citada en la model card: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Instrucciones de runtime upstream: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Manifiesto de ediciones: `edits.json` dentro del repositorio
- Licencia: `LICENSE.md` dentro del repositorio
