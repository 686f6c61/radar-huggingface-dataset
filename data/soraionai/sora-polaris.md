# SoraionAI/Sora-Polaris

## Resumen

Sora-Polaris es un modelo de lenguaje y vision (vision-language model) publicado por SoraionAI en el Hub de Hugging Face, distribuido en formato GGUF y preparado para su uso con llama.cpp y llama-cpp. El identificador de los archivos (`gemma-4-E4B-it`) y las etiquetas del repositorio indican que se trata de un finetune de la familia Gemma 4 en su variante E4B orientada a instrucciones, con soporte multimodal mediante un proyector mmproj separado.

El modelo cuenta con 7.518.069.290 parametros segun los metadatos del Hub y un tamano de repositorio de 6,3 GB, lo que corresponde a una unica cuantizacion Q4_K_M mas el proyector F16. El problema que aborda es el de ofrecer un asistente conversacional multimodal desplegable en hardware de consumo mediante llama.cpp, sin necesidad de infraestructura de servidor.

Es relevante ahora porque el ecosistema llama.cpp y Unsloth ha consolidado el flujo de finetune y conversion a GGUF con soporte nativo de vision a traves de `llama-mtmd-cli`, y este repositorio ejemplifica ese patron. La disponibilidad es muy reciente (creado y actualizado el 24 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta, por lo que debe considerarse un artefacto experimental sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere Gemma 4 E4B; no se detalla en la model card) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) y proyector multimodal en F16 (`gemma-4-E4B-it.F16-mmproj.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similares. Los unicos datos tecnicos explicitos son el flujo de trabajo: el modelo se afinó y se convirtio a GGUF con Unsloth, y se distribuye junto a un proyector multimodal independiente (`F16-mmproj.gguf`), lo que confirma una arquitectura de vision-language compuesta por un backbone de lenguaje y un modulo de proyeccion de imagenes al espacio de tokens del modelo.

La etiqueta `gemma4` y el nombre de los archivos (`gemma-4-E4B-it`) apuntan a un finetune de un modelo Gemma 4 E4B en version instruida, pero no se especifica si el backbone es un transformer denso o una variante con parametros eficientes. Tampoco se detalla ninguna innovacion tecnica adicional como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Comprension de imagenes: el repositorio incluye un proyector multimodal y la card indica el uso con `llama-mtmd-cli` para modelos multimodales.
- Ejecucion local mediante llama.cpp: soporte de plantillas Jinja (`--jinja`) para el formateo de prompts de chat.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere despliegue mediante la infraestructura de Inference Endpoints del Hub.
- Modo instruido: el sufijo `-it` de los archivos indica ajuste para seguir instrucciones.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues y modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede procesar imagenes junto a texto mediante `llama-mtmd-cli` y el proyector F16, lo que permite describir capturas, leer pantallazos o responder preguntas sobre fotografias sin enviar datos a la nube.
- Prototipado de aplicaciones de vision por computador asistida: con 6,3 GB de repositorio y una cuantizacion Q4_K_M, cabe en equipos de consumo y sirve para validar flujos de pregunta-respuesta sobre imagenes antes de invertir en modelos mayores.
- Automatizacion de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse sobre llama.cpp, se puede desplegar en infraestructura propia sin dependencias de API externas.
- Integracion en pipelines de documentacion tecnica: el modelo puede generar resumenes de capturas de interfaz o diagramas si se combina con una etapa OCR previa, aunque la ausencia de benchmarks impide estimar su fiabilidad.
- Evaluacion comparativa de finetunes de Gemma: investigadores que estudien el efecto del ajuste fino sobre el backbone Gemma 4 E4B pueden reutilizar el flujo Unsloth y el GGUF generado como referencia reproducible.
- Despliegue en entornos ofimaticos sin GPU dedicada: la cuantizacion Q4_K_M reduce el peso a una fraccion del BF16 original, permitiendo inferencia en CPU con llama.cpp para tareas de baja frecuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales para este finetune.

## Requisitos de hardware

- VRAM estimada para la cuantizacion Q4_K_M: aproximadamente 4-5 GB para los pesos de ~7,5 mil millones de parametros a 4 bits, mas la memoria asociada al contexto y al proyector mmproj (F16, varios cientos de MB adicionales).
- GPU recomendadas: no hay datos proporcionados por el autor. Por tamano de pesos, una GPU con 8 GB o mas de VRAM (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070 en adelante) es suficiente para la cuantizacion Q4_K_M.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M y una ventana de contexto moderada. En GPU de 6 GB puede resultar ajustado y requerir descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf SoraionAI/Sora-Polaris --jinja` para texto; `llama-mtmd-cli -hf SoraionAI/Sora-Polaris --jinja` para multimodal) y Ollama. La card advierte que Ollama no soporta archivos mmproj separados, por lo que para vision hay que crear un modelo unificado BF16 con `ollama create` a partir de un Modelfile junto al modelo fusionado bf16.
- Latencia y throughput estimados: no disponibles. La card unicamente indica que el entrenamiento se realizo un 2x mas rapido con Unsloth, dato que no informa sobre la inferencia.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa con numeros. Se indica a continuacion lo que se puede afirmar con la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SoraionAI/Sora-Polaris | 7.518.069.290 | no disponible | no disponible | GGUF (Q4_K_M + mmproj F16) | Finetune de Gemma 4 E4B via Unsloth, multimodal |
| Gemma 4 E4B-it (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Modelo origen que el identificador del artefacto sugiere |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no indica licencia, idiomas, contexto, composicion del dataset ni benchmarks, lo que impide evaluar el modelo antes de desplegarlo en produccion.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion y actualizacion del mismo dia. Es un artefacto de disponibilidad muy reciente y sin contraste externo.
- Riesgo de alucinacion: no cuantificado. Al no haber evaluaciones publicadas, no puede estimarse la fiabilidad en tareas factuales ni en la descripcion de imagenes.
- Licencia desconocida: al figurar como "no disponible", no puede asumirse que el modelo permita uso comercial. Debe verificarse contra la licencia del modelo base antes de cualquier despliegue empresarial.
- Restriccion de Ollama: la propia card advierte de que Ollama no admite archivos mmproj separados, por lo que el flujo multimodal en Ollama exige fusionar el modelo en BF16, lo que incrementa los requisitos de memoria y almacenamiento.
- Sesgos: no se documenta ningun analisis de sesgos ni de comportamiento multilingue. Al tratarse de un finetune sobre un modelo base cuya composicion de datos de ajuste no se detalla, los sesgos del backbone y de los datos de ajuste pueden verse amplificados.
- Contexto desconocido: no puede planificarse el uso en tareas de contexto largo (por ejemplo, documentos extensos o conversaciones multi-turno prolongadas).
- Estado experimental: no hay clasificacion de pipeline en el Hub, lo que indica que el repositorio no esta configurado para inferencia automatica y requiere ejecucion manual con llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SoraionAI/Sora-Polaris
- Unsloth (herramienta de afinado y conversion citada por el autor): https://github.com/unslothai/unsloth
