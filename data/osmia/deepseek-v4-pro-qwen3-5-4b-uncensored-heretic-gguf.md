# OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es un repositorio de cuantizaciones GGUF (formato para llama.cpp y derivados) de un modelo de lenguaje de 4.326.350.848 parametros (~4,3B) publicado por el usuario OSMIA, que a su vez es un re-upload de las cuantizaciones estaticas generadas por mradermacher a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`. El nombre compuesto sugiere una destilacion de un supuesto "DeepSeek-V4-Pro" sobre una arquitectura de la familia Qwen 3.5, con ajuste fino supervisado (SFT) y un proceso de "abliteration" o "decensoring" que elimina los mecanismos de rechazo del modelo original.

El modelo se distribuye bajo licencia Apache 2.0, cubre seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y esta etiquetado para tareas de razonamiento, matematicas, STEM, generacion de texto conversacional y soporte multimodal (el repositorio incluye ficheros `mmproj` para proyeccion multimodal). Su relevancia practica reside en que ofrece un modelo de ~4B en formato GGUF con cuantizaciones desde Q2_K (2,1 GB) hasta f16 (8,8 GB), lo que permite ejecutarlo en GPU de consumo y en CPU, con la particularidad de estar explicitamente "descensurado".

Es importante senalar que la informacion disponible proviene casi exclusivamente de los metadatos del Hub y de la model card del cuantizador (mradermacher); no hay ficha tecnica del autor original, ni paper, ni resultados de benchmarks publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags `qwen3_5`; detalles de capas, atencion y configuracion no disponibles) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para multimodal; existen variantes i1 (imatrix) en otro repositorio de mradermacher |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko), japones (ja), espanol (es), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la informacion disponible. Los tags del repositorio indican `qwen3_5`, `reasoning`, `distillation`, `deepseek`, `sft` y `mtp`, lo que sugiere un transformer de la familia Qwen 3.5 de ~4,3B de parametros, destilado a partir de un modelo mayor denominado "DeepSeek-V4-Pro" y posteriormente sometido a ajuste fino supervisado (SFT). El tag `mtp` apunta a multi-token prediction, una tecnica de decodificacion especulativa integrada en el entrenamiento, aunque no se detalla su implementacion ni si esta activa en las cuantizaciones GGUF.

El proceso de "heretic"/"uncensored"/"abliterated" implica, segun la nomenclatura habitual en la comunidad, la modificacion de los pesos para suprimir direcciones de activacion asociadas al rechazo de peticiones, eliminando las capas de seguridad del modelo base. No se especifica el metodo exacto (abliteration por proyeccion ortogonal, fine-tuning sin datos de rechazo, etc.), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas adicionales mas alla de las implicitas en los tags.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas (en, zh, ko, ja, es, ru).
- Razonamiento y modo "thinking": el tag `reasoning` y la nomenclatura Qwen 3.5 sugieren soporte de etiquetas think para cadenas de razonamiento, aunque no se documenta su comportamiento en las cuantizaciones.
- Matematicas y STEM: tags `math` y `stem` indican entrenamiento orientado a tareas cuantitativas y cientificas.
- Destilacion de razonamiento: el tag `distillation` sugiere que el modelo fue entrenado para imitar trazas de razonamiento de un modelo mayor.
- Capacidades multimodales: la presencia de ficheros `mmproj-Q8_0.gguf` y `mmproj-f16.gguf` indica soporte de entrada de imagenes (vision) mediante el proyector multimodal de llama.cpp; no se detalla que tareas de vision cubre.
- Comportamiento "uncensored"/"abliterated": el modelo ha sido modificado para reducir rechazos, lo que amplia el rango de respuestas pero elimina las salvaguardas del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el tag `reasoning` y `mtp` son indicios indirectos.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en espanol: el modelo declara soporte de espanol y un tamano de ~4,3B que cabe en GPU de consumo; puede desplegarse con llama.cpp u Ollama para conversaciones multi-turno en entornos sin conexion o con requisitos de privacidad.
- Generacion de codigo y scripting en estaciones de trabajo: con cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB) puede ejecutarse en una RTX 3060/4060 y usarse como asistente de programacion integrado en editores via API local compatible con OpenAI.
- Analisis de documentos e imagenes en local: los ficheros mmproj permiten alimentar imagenes al modelo (por ejemplo, capturas de pantalla o diagramas) junto con texto, util para extraccion de informacion en flujos internos.
- Investigacion sobre alineacion y seguridad: al ser una variante "abliterated", es un objeto de estudio util para comparar el comportamiento con y sin mecanismos de rechazo, midiendo tasas de cumplimiento de peticiones daninas o sesgadas.
- Prototipado de pipelines de razonamiento en matematicas y STEM: los tags `math` y `stem` y el modo de razonamiento lo hacen adecuado para generar soluciones paso a paso en entornos educativos o de validacion de problemas, siempre con revision humana.
- Despliegue en CPU o hardware limitado: la cuantizacion Q2_K (2,1 GB) permite ejecutar el modelo en portatiles sin GPU dedicada o en servidores pequenos, util para demos y pruebas de concepto.
- Traduccion y generacion multilingue entre los seis idiomas soportados: puede usarse como motor de traduccion ligero en aplicaciones que manejen combinaciones en/zh/ko/ja/es/ru.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas, y la model card se limita a listar las cuantizaciones y enlaces de descarga.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): Q2_K ~2,1 GB; Q3_K_M ~2,4 GB; Q4_K_M ~2,9 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. El proyector multimodal anade 0,5-0,8 GB si se usa vision.
- La KV cache depende de la longitud de contexto, que no esta documentada; con contextos largos la VRAM necesaria puede crecer de forma significativa.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM para Q4_K_M (GTX 1650 4GB, RTX 3050, RTX 4060, etc.); >=6 GB para Q5_K_M/Q6_K (RTX 2060, RTX 3060); >=8 GB para Q8_0 (RTX 3070, RTX 4060 Ti, RTX 4070). En A100/H100 el modelo queda infrautilizado pero funciona sin problemas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier runtime compatible con GGUF; el tag `text-generation-inference` sugiere compatibilidad con TGI para el modelo base en formato transformers. Los ficheros `mmproj` requieren llama.cpp con soporte multimodal (llava/clip).
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas de tokens por segundo.

## Comparativa con modelos similares

No hay datos de benchmarks que permitan una comparativa de rendimiento fiable. A continuacion se comparan solo caracteristicas estructurales con alternativas de tamano similar (~4B) ampliamente conocidas; los datos de los modelos comparados son de conocimiento general y pueden variar segun la version.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | ~4,3B | No disponible | Apache 2.0 | Si (Q2_K a f16, mmproj) | Variante abliterated, 6 idiomas, multimodal via mmproj |
| Qwen2.5-3B / Qwen3-4B | ~3-4B | 32K-128K segun version | Apache 2.0 | Si | Modelos oficiales de Alibaba, sin modificacion de seguridad |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | Si | Licencia con restricciones de uso comercial para >700M MAU |
| Phi-3.5-mini / Phi-4-mini | 3,8B | 128K | MIT | Si | Enfoque en razonamiento y matematicas |

La ventaja diferencial de este repositorio es la disponibilidad de cuantizaciones GGUF con proyector multimodal y la ausencia de filtros de rechazo; la desventaja es la falta de documentacion tecnica y de evaluaciones publicadas, frente a los modelos oficiales que si publican benchmarks y fichas detalladas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Modelo "abliterated"/"uncensored": se han eliminado o reducido los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o sesgado sin las salvaguardas habituales. No es apto para aplicaciones orientadas al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: como todo modelo de ~4B, la tasa de alucinacion es previsiblemente alta, especialmente en tareas de conocimiento factual y razonamiento largo; no hay mediciones que lo confirmen.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar la configuracion real del modelo base.
- Trazabilidad limitada: el modelo es un re-upload de un re-upload (OSMIA sobre mradermacher sobre xtools-at), sin ficha tecnica del autor original ni paper; el nombre "DeepSeek-V4-Pro" no corresponde a ningun modelo oficial publicado por DeepSeek, por lo que la procedencia real de los datos de destilacion es incierta.
- Licencia Apache 2.0 declarada, pero la cadena de derivaciones (destilacion de un supuesto modelo propietario, abliteration) puede plantear dudas sobre la validez de la licencia en uso comercial; conviene revisar las condiciones del modelo base `xtools-at/...` antes de desplegar en produccion.
- Idiomas: aunque declara seis idiomas, no hay evaluaciones de calidad por idioma; el espanol podria tener un rendimiento inferior al ingles.
- Multimodalidad: el soporte de vision depende de los ficheros mmproj y de la version de llama.cpp; no se documenta que tareas de vision estan soportadas ni su calidad.
- Sin garantias de mantenimiento: el repositorio fue creado y actualizado el mismo dia (18 de diciembre de 2026) y no hay indicios de soporte continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Repositorio original de cuantizaciones (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Vista de descargas de cuantizaciones: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Discord del uploader: https://discord.gg/hKrYsatX9X
