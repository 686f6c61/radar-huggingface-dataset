# wowshowman/Ranat-1.1-30B

## Resumen

Ranat-1.1-30B (ระนาด-1.1-30B) es un modelo multimodal de 27.900 millones de parametros para razonamiento, generacion de codigo y tool calling en tailandes e ingles, desarrollado por Cognitive Compute a partir de Muse-Glimmer-1.5-30B de meta-models. Esta publicado por el usuario wowshowman en Hugging Face bajo licencia Apache 2.0 y se distribuye en dos formatos: pesos completos BF16 en safetensors (59,6 GB en 12 shards) para transformers y vLLM, y un GGUF cuantizado IQ3_XXS de 11,50 GB pensado para ejecutarse integramente en una GPU de consumo de 16 GB.

El modelo incorpora vision (pipeline image-text-to-text), soporte nativo de tool calling, niveles de esfuerzo de razonamiento configurables y decodificacion especulativa DFlash-2 con un drafter companion. Su relevancia radica en que combina un tamano de 27,9B con una huella de 11,5 GB en cuantizacion agresiva manteniendo, segun el autor, mas del 99 % de la precision de la version BF16 en HumanEval y mas del 97 % en MATH-500-TH, lo que habilita despliegues locales en tarjetas de 16 GB con contexto de 32.768 tokens.

El repositorio acumula 1 me gusta y 0 descargas en el momento de la consulta, y fue creado el 28 de diciembre de 2026. La informacion disponible sobre arquitectura interna, datos de entrenamiento y licencias de terceros es limitada; los datos que no aparecen en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de tipo transformer con proyector de vision; la model card no detalla la arquitectura interna) |
| Parametros totales | 27.900 millones (27.9B, segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en llama-server con `--ctx-size 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | BF16 (pesos completos), GGUF IQ3_XXS; drafter companion en Q4_K; cache KV q8_0 en la configuracion recomendada |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 12 shards, 59,58 GB), GGUF (IQ3_XXS, 11,50 GB) y mmproj BF16 para el proyector de vision |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni de Ranat-1.1-30B: solo indica que es un modelo multimodal de 27,9B parametros con entrada de imagen y texto, y que el encoder de vision se mantiene intacto en la version BF16. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

Las etiquetas del modelo indican fases de SFT y DPO sobre el modelo base. El autor menciona ademas etiquetas think para el modo de razonamiento, con niveles seleccionables (`false`, `low`, `medium`, `high`, `max`) mediante `--reasoning-effort` en llama.cpp y `reasoning_effort` en el chat template de transformers. La innovacion tecnica destacada es la decodificacion especulativa DFlash-2 con el drafter `dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf` de ISTA-DASLab, que el autor califica de sin perdida y que permite ejecutar el modelo en una GPU de 16 GB con un pico de ~13,7 GiB de VRAM a 32k de contexto usando `--no-mmproj-offload`. No se especifican detalles del mecanismo de atencion ni si se emplea atencion lineal o hibrida.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles, con soporte de plantillas de chat (`apply_chat_template`).
- Razonamiento con niveles de esfuerzo configurables (desde `low` hasta `max`), pensado para alternar entre respuestas rapidas y cadenas de razonamiento profundas.
- Generacion y resolucion de codigo: evaluado en HumanEval (98,78 % Pass@1 en BF16) y HumanEval-TH (97,56 % Pass@1).
- Matematicas: evaluado en MATH-500-TH con 95,20 % de precision en BF16.
- Capacidad multimodal de imagen y texto: pipeline `image-text-to-text`, con proyector `mmproj-Ranat-v1.1-BF16.gguf` para llama.cpp.
- Tool calling y function calling, tanto en la configuracion de vLLM (`--enable-auto-tool-choice --tool-c...`, texto truncado en la fuente) como en el `Modelfile` de Ollama mediante el renderer y parser nativos `glimmer`.
- Despliegue local con Ollama (`ollama create ranat-1.1 -f Modelfile`), llama.cpp (`b13729` o superior) y transformers/vLLM.
- Seguimiento de instrucciones en tailandes, medido con IFEval-TH (91,51 % de Instruction Strict Accuracy en BF16).
- No se documentan capacidades de audio, vision avanzada mas alla de entrada de imagen, ni agentes multi-paso mas alla del tool calling.

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno en tailandes con un contexto de 32.768 tokens y seguimiento estricto de instrucciones elevado (91,51 % en IFEval-TH), lo que permite mantener politicas de negocio y respuestas consistentes en produccion.
- Planificacion de viajes y recomendaciones con restricciones: la propia model card incluye un ejemplo de itinerario en Chiang Mai con restricciones de presupuesto y edad de los acompanantes, un escenario de razonamiento con restricciones numericas y contextuales.
- Asistentes de programacion en tailandes e ingles: con 98,78 % Pass@1 en HumanEval y 97,56 % en HumanEval-TH, el modelo es adecuado para autocompletado, generacion de tests y explicacion de codigo en entornos bilingues.
- Resolucion de problemas matematicos en tailandes: el 95,20 % en MATH-500-TH lo hace viable como tutor o verificador de ejercicios escolares y universitarios en tailandes.
- Agentes con tool calling en local: el soporte de function calling en vLLM y Ollama permite construir agentes que consulten APIs, bases de datos o calendarios desde una estacion de trabajo con GPU de 16 GB.
- Procesamiento de documentos con imagen: la entrada de imagen permite extraer informacion de capturas, formularios y recibos en flujos de digitalizacion, combinando el proyector de vision con el razonamiento de texto.
- Despliegue en portatiles o estaciones de trabajo con 16 GB de VRAM: el GGUF IQ3_XXS de 11,50 GB y el drafter Q4_K permiten servir el modelo completamente en local sin depender de la nube, con un pico de ~13,7 GiB a 32k de contexto.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index de la model card (no verificados):

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| OpenThaiEval (1.150) | BF16 | Accuracy | 83,91 |
| OpenThaiEval (1.150) | IQ3_XXS | Accuracy | 82,87 |
| IFEval-TH | BF16 | Prompt Strict Accuracy | 88,83 |
| IFEval-TH | BF16 | Instruction Strict Accuracy | 91,51 |
| IFEval-TH | IQ3_XXS | Prompt Strict Accuracy | 79,10 |
| IFEval-TH | IQ3_XXS | Instruction Strict Accuracy | 81,43 |
| MATH-500-TH (500) | BF16 | Accuracy | 95,20 |
| MATH-500-TH (500) | IQ3_XXS | Accuracy | 92,80 |
| HumanEval (164) | BF16 | Pass@1 | 98,78 |
| HumanEval (164) | IQ3_XXS | Pass@1 | 98,17 |
| HumanEval-TH (164) | BF16 e IQ3_XXS | Pass@1 | 97,56 |

No se han publicado resultados de MMLU, GSM8K ni de benchmarks de vision en la informacion disponible. Tampoco se incluyen comparaciones con modelos competidores en la model card.

## Requisitos de hardware

- Pesos completos BF16: 59,58 GB en 12 shards; el repo completo ocupa 75,4 GB. Para inferencia en BF16 se necesita, como minimo, una GPU de 80 GB (A100/H100) o repartir el modelo entre varias GPU con `device_map="auto"`.
- GGUF IQ3_XXS: 11,50 GB de pesos; la configuracion recomendada en llama-server con `--ctx-size 32768`, `-ctk q8_0`, `-ctv q8_0`, `--no-mmproj-offload` y DFlash-2 alcanza ~13,7 GiB de pico de VRAM.
- Cabe en GPU de consumo de 16 GB (por ejemplo RTX 4080, RTX 4070 Ti SUPER); en tarjetas de 24 GB o mas se puede retirar `--no-mmproj-offload` para descargar el proyector de vision en GPU.
- Opciones de despliegue: llama.cpp (build `b13729` o superior) con `llama-server` y DFlash-2, Ollama con el `Modelfile` incluido (sin soporte de drafter externo en NVIDIA/CUDA segun el autor), transformers con AutoModelForCausalLM/AutoProcessor y vLLM con tool calling automatico.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo ni de latencia; solo indica que DFlash-2 acelera la decodificacion en 16 GB y recomienda `--reasoning-effort low` para chat rapido y `medium` para matematicas o razonamiento profundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ranat-1.1-30B | 27,9B | 32.768 (config. de referencia) | th, en | Apache 2.0 | Hugging Face (0 descargas, 1 me gusta) |
| Muse-Glimmer-1.5-30B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (meta-models/Muse-Glimmer-1.5-30B) |
| DFlash-2 drafter de ISTA-DASLab | no disponible | no disponible | no disponible | no disponible | Hugging Face (ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF) |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para comparar parametros, contexto, rendimiento y licencia. La comparativa principal es contra el propio modelo base y el drafter companion, que no son alternativas sino componentes del despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; el modelo se evalua principalmente en tailandes e ingles, por lo que su comportamiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de tasas de alucinacion; los benchmarks disponibles son de seguimiento de instrucciones, matematicas y codigo.
- Limitaciones de idioma: el soporte declarado se restringe a tailandes e ingles; no hay evidencia de calidad en castellano ni en otras lenguas.
- Cuantizacion: el salto de BF16 a IQ3_XXS reduce la precision declarada en IFEval-TH de 91,51 % a 81,43 % en Instruction Strict Accuracy, una caida de mas de 10 puntos que debe tenerse en cuenta en aplicaciones sensibles al seguimiento de instrucciones.
- Restricciones de licencia: la licencia del repositorio es Apache 2.0, pero la model card no detalla las condiciones del modelo base Muse-Glimmer-1.5-30B ni del drafter de ISTA-DASLab; conviene verificar sus licencias antes de uso comercial.
- Caveat de despliegue: Ollama en NVIDIA/CUDA no expone actualmente los archivos drafter externos de DFlash, por lo que la aceleracion especulativa solo esta disponible en `llama-server`.
- Caveat de vision en 16 GB: la configuracion recomendada usa `--no-mmproj-offload`, de modo que el proyector de vision se ejecuta en RAM del sistema y la latencia multimodal puede ser mayor.
- Madurez: el repositorio tiene 0 descargas y 1 me gusta en el momento de la consulta, y los propios benchmarks están marcados como no verificados en el model-index; no hay evidencia externa independiente de su rendimiento.
- El recuento de parametros del repositorio esta marcado como no verificado, por lo que las cifras de tamano proceden de la declaracion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wowshowman/Ranat-1.1-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Dataset IFEval-TH: https://huggingface.co/datasets/typhoon-ai/ifeval-th
