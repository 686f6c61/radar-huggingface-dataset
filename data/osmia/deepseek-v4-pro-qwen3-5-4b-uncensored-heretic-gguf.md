# OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es un reempaquetado en formato GGUF de un modelo de lenguaje de 4.326.350.848 parametros (~4,3B) construido sobre la base Qwen3.5, destilado a partir de DeepSeek-V4-Pro y sometido a un proceso de "abliteration" o decensurado (etiquetado como heretic/uncensored). El autor del reempaquetado es OSMIA, que a su vez redistribuye las cuantizaciones estaticas generadas por mradermacher a partir del modelo original xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.

El modelo esta orientado a generacion de texto conversacional con capacidades de razonamiento, matematicas y STEM, y se distribuye en una amplia gama de cuantizaciones GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB) que permiten su despliegue en hardware de consumo. Incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte multimodal en el modelo base.

Su relevancia radica en ofrecer una variante sin filtros de seguridad y con cuantizaciones listas para llama.cpp/Ollama, lo que facilita la experimentacion local con modelos de razonamiento de 4B en seis idiomas (en, zh, ko, ja, es, ru) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, destilado de DeepSeek-V4-Pro); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers no se incluye en este repo |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de una base Qwen3.5 (etiqueta `qwen3_5`) y que ha sido destilado a partir de DeepSeek-V4-Pro, con etapas de SFT y entrenamiento orientado a razonamiento, matematicas y STEM segun las etiquetas de la model card (`reasoning`, `distillation`, `sft`, `mtp`, `math`, `stem`). La etiqueta `mtp` sugiere el uso de multi-token prediction durante el entrenamiento, aunque no se aportan detalles tecnicos sobre su implementacion.

El proceso de "heretic"/"abliterated" implica la modificacion de las direcciones de rechazo en los pesos para eliminar los mecanismos de negativa del modelo, produciendo una variante decensurada. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna mas alla de la referencia a Qwen3.5 y a la presencia de ficheros mmproj que apuntan a un componente multimodal (vision).

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas (ingles, chino, coreano, japones, espanol y ruso).
- Razonamiento y modo de pensamiento (etiquetas think), segun las etiquetas `reasoning` del modelo.
- Matematicas y tareas STEM, reforzadas por el entrenamiento de destilacion desde DeepSeek-V4-Pro.
- Capacidades multimodales (vision) inferidas de la presencia de ficheros mmproj en el repo, aunque no se detallan en la model card.
- Generacion de codigo y asistencia tecnica, coherente con el perfil STEM del modelo.
- Comportamiento sin filtros de seguridad (variante uncensored/abliterated).
- Compatibilidad con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local sin restricciones tematicas: el modelo puede desplegarse en un portatil con GPU consumer usando Q4_K_M (2,9 GB) para mantener conversaciones multi-turno sin dependencia de la nube, aprovechando su naturaleza decensurada para dominios donde los filtros estandar resultan limitantes.
- Tutoria de matematicas y STEM en espanol: gracias a su entrenamiento orientado a math/stem y su soporte de espanol, puede resolver problemas paso a paso con modo de razonamiento, util en plataformas educativas que requieren ejecucion local por privacidad.
- Generacion de codigo en entornos aislados: su tamano de 4,3B y las cuantizaciones Q4/Q5 permiten integrarlo en IDE locales o pipelines de CI/CD sin conexion externa, con latencia baja en GPUs de gama media.
- Procesamiento multilingue de documentos: con soporte para en, zh, ko, ja, es y ru, puede usarse para resumir o traducir contenido en estas seis lenguas en un unico modelo, simplificando despliegues multilingues.
- Experimentacion en investigacion de seguridad y alineacion: al ser una variante abliterated, sirve como caso de estudio para analizar como la eliminacion de direcciones de rechazo afecta al comportamiento, util en laboratorios que estudian jailbreaks y robustez.
- Prototipado de asistentes con vision: los ficheros mmproj permiten, en teoria, procesar imagenes junto a texto en llama.cpp, adecuado para demos de descripcion de imagenes o extraccion de informacion de capturas en local.
- Chat de soporte tecnico en infraestructuras air-gapped: su licencia Apache 2.0 y formato GGUF facilitan el despliegue en entornos sin acceso a internet donde no se pueden usar APIs comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,1 GB; Q3_K_M ~2,4 GB; Q4_K_S/Q4_K_M ~2,7-2,9 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. Anadir aproximadamente 0,5-0,8 GB si se usa el componente mmproj multimodal.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4-Q5 (RTX 3060, RTX 4060, RTX 2070); 8-12 GB para Q6/Q8 (RTX 4070, RTX 3080); f16 requiere 12 GB o mas (RTX 4080, RTX 4090, A10). En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en memoria pero ofrece throughput alto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas en cuantizaciones Q4; tambien es viable en CPU con llama.cpp (Q4_K_M ocupa ~3 GB de RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (segun etiquetas), y servidores compatibles con GGUF como llama-cpp-python o KoboldCpp. No se menciona vLLM en la informacion disponible (vLLM requiere pesos en safetensors, no GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | ~4,3B | No disponible | Apache 2.0 | GGUF | Variante uncensored, 6 idiomas, multimodal (mmproj) |
| Qwen2.5-3B-Instruct (referencia) | ~3,1B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors/GGUF | Modelo base de la familia, con filtros de seguridad |
| Llama-3.2-3B-Instruct (referencia) | ~3,2B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | safetensors/GGUF | Multilingue limitado, con filtros |
| Phi-3.5-mini-instruct (referencia) | ~3,8B | 128K (segun documentacion de Microsoft) | MIT | safetensors/GGUF | Fuerte en razonamiento, con filtros |

Nota: los datos de contexto y licencia de los modelos de referencia provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen solo como orientacion comparativa. No se dispone de comparativas de rendimiento porque el modelo no publica benchmarks.

## Limitaciones y advertencias

- Al ser una variante "abliterated"/uncensored, el modelo puede generar contenido sensible, ofensivo o inseguro que los modelos alineados rechazarian; no es adecuado para aplicaciones de cara al publico sin capas adicionales de moderacion.
- El proceso de abliteration suele degradar capacidades de instruccion y coherencia en comparacion con el modelo original; no hay benchmarks que cuantifiquen esta perdida.
- Riesgo de alucinacion propio de modelos de 4B, agravado por la destilacion y la modificacion de pesos; no se debe confiar en sus salidas para datos facticos sin verificacion.
- No se especifica la longitud de contexto soportada; en despliegues con llama.cpp habra que configurar manualmente el valor segun la arquitectura Qwen3.5 subyacente.
- El soporte multilingue se limita a en, zh, ko, ja, es y ru; otros idiomas pueden degradarse.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento etico del modelo ni sobre posibles sesgos introducidos por el decensurado.
- El repo ocupa 41,0 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- La model card es en gran parte una plantilla de mradermacher; no hay documentacion tecnica detallada del modelo base ni del proceso de abliteration.
- Las etiquetas del Hub indican compatibilidad con text-generation-inference, pero al tratarse de GGUF el despliegue real con TGI no es directo; se recomienda llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Repo original de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
