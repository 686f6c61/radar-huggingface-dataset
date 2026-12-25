# off-grid-ai/Qwen3-0.6B-Genie-w4a16-8Elite

## Resumen

Qwen3-0.6B-Genie-w4a16-8Elite es un paquete precompilado del modelo Qwen3-0.6B de Qwen (Alibaba) preparado para ejecutarse en la NPU Hexagon de los SoC Snapdragon 8 Elite mediante el runtime Qualcomm Genie. El autor, off-grid-ai, redistribuye el bundle sin modificaciones (salvo una plantilla de prompt ChatML para GenieAPIService) para que su motor Off Grid AI (un fork de Lemonade con backend `genie`) pueda descargarlo igual que cualquier otro modelo.

El modelo subyacente, Qwen3-0.6B, es un transformer decoder-only de 0,6 mil millones de parametros con licencia Apache-2.0. Aqui se entrega en cuantizacion w4a16 (pesos de 4 bits, activaciones de 16 bits) como binarios de contexto QNN, no como safetensors ni GGUF, lo que lo hace directamente ejecutable solo en hardware Snapdragon 8 Elite. Es relevante porque demuestra la ruta de despliegue de LLM en NPU de movil sin GPU dedicada, con un unico bundle de 0,8 GB de repositorio.

La ficha se centra en el bundle compilado (target `soc_model 69`, `dsp_arch v79`) y no en un finetune adicional: no hay indicios de reentrenamiento, solo conversion y compilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B), compilado para Hexagon NPU (QNN) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; depende de la configuracion de Qwen3-0.6B y del runtime Genie |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible (el bundle no declara idiomas; depende del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN: `part1_of_2.bin` y `part2_of_2.bin`, junto con `genie_config.json`, `htp_backend_ext_config.json`, `tokenizer.json`, `config.json`, `metadata.json` y `prompt.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer autoregresivo decoder-only de la familia Qwen3. Sobre esa base, Qualcomm ha generado un bundle compilado para su NPU Hexagon v79 (Snapdragon 8 Elite) en precision w4a16, empaquetado como dos binarios de contexto QNN (`part1_of_2.bin`, `part2_of_2.bin`) que se cargan a traves de Qualcomm AI Runtime (QAIRT) 2.51 y la libreria Genie. No se trata de un proceso de entrenamiento o ajuste fino: la model card indica que los archivos de Qualcomm se copian byte a byte desde el release `qwen3_0_6b-genie-w4a16-qualcomm_snapdragon_8_elite_for_galaxy.zip` (v0.70.0 de Qualcomm AI Hub Models). El unico añadido de off-grid-ai es `prompt.json`, una plantilla ChatML para GenieAPIService.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) especificas de este bundle. Tales datos corresponden al modelo Qwen3-0.6B original y no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva mediante Qwen3-0.6B sobre NPU Hexagon.
- Ejecucion en el runtime Quantcomm Genie (GenieAPIService y API Genie) con backend HTP.
- Formato de prompt ChatML (plantilla `prompt.json` incluida) para conversacion.
- Cuantizacion w4a16 para reducir huella de memoria en SoC moviles.
- Orientado a inferencia local en dispositivos Snapdragon 8 Elite sin GPU.
- Capacidades de razonamiento, codigo o tool calling: no disponible en la informacion proporcionada para este bundle; dependen de Qwen3-0.6B y del runtime, pero no se documentan aqui.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en movil sin conexion: el bundle se carga en la NPU Hexagon del Snapdragon 8 Elite usando QAIRT 2.51 y Genie, de modo que un asistente de texto puede funcionar offline con menor consumo que en GPU o CPU, aprovechando la cuantizacion w4a16 para un repo de 0,8 GB.
- Integracion en el motor Off Grid AI: el fork de Lemonade con backend `genie` descarga este repo como un modelo mas y lo sirve mediante GenieAPIService, lo que permite pruebas de inferencia local reproducibles en un dispositivo de referencia.
- Autocompletado y generacion de texto corta en aplicaciones Android personalizadas: usando la API Genie, el modelo sirve para sugerencias de texto o respuestas breves en una UI movil, donde el limite de memoria del telefono hace inviable un modelo mayor.
- Prototipado en el borde de pipelines conversacionales: el formato ChatML incluido en `prompt.json` facilita construir conversaciones multi-turno contra GenieAPIService para validar prompts antes de portar la logica a produccion.
- Evaluacion del runtime Genie frente a otras rutas de despliegue: al ser un paquete reproducible (binarios byte a byte de Qualcomm), sirve como referencia para comparar latencia y precision de w4a16 en Snapdragon 8 Elite con despliegues en CPU o GPU.
- Demostracion de LLM en NPU para investigacion de edge AI: permite medir rendimiento y comportamento del modelo de 0,6 B en Hexagon v79 con `soc_model 69`, sin necesidad de recompilar el bundle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC objetivo: Snapdragon 8 Elite (Hexagon v79, `soc_model 69`, `dsp_arch v79`). Otros chips requieren una recompilacion propia del bundle.
- Runtime: Qualcomm AI Runtime (QAIRT) 2.51 con Genie, por ejemplo a traves de GenieAPIService.
- Precision: w4a16.
- Tamaño del repositorio: 0,8 GB (binarios QNN y archivos de configuracion).
- VRAM/GPU dedicada: no aplica; no se ejecuta en GPU. No hay requisitos de VRAM publicados en la informacion disponible.
- Compatibilidad con GPU de consumer (RTX 4090, etc.): no disponible; el bundle es especifico de NPU Hexagon.
- Opciones de despliegue: GenieAPIService, API Genie, backend `genie` de Off Grid AI (fork de Lemonade), QAIRT 2.51. vLLM, llama.cpp, Ollama o TGI no estan soportados por este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / runtime | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Genie-w4a16-8Elite (este repo) | 0,6 B | Binarios QNN (w4a16), Genie, NPU Hexagon v79 | No disponible | Apache-2.0 | Hugging Face, off-grid-ai |
| Qwen3-0.6B (Qwen/Qwen3-0.6B) | 0,6 B | Safetensors, cualquier runtime de GPU/CPU | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, Qwen |
| Qualcomm Qwen3-0.6B (qualcomm/Qwen3-0.6B) | 0,6 B | Bundle Qualcomm AI Hub, QAIRT/Genie | No disponible | Apache-2.0 (segun model card) | Hugging Face, Qualcomm AI Hub Models |

El bundle de este repositorio es una copia exacta del release de Qualcomm, por lo que la diferencia con qualcomm/Qwen3-0.6B es minima (solo añade `prompt.json`). La diferencia sustancial frente a Qwen/Qwen3-0.6B es el formato: el oficial es portable y el compilado solo se ejecuta en el target para el que se compilo.

## Limitaciones y advertencias

- Especificidad de hardware: los binarios QNN estan compilados para Snapdragon 8 Elite (Hexagon v79, `soc_model 69`, `dsp_arch v79`). No se ejecutaran en otros Snapdragon ni en GPUs o CPUs sin recompilacion.
- Dependencia de QAIRT 2.51 y Genie: sin el runtime Qualcomm adecuado, el modelo no es utilizable.
- No es un repositorio de safetensors ni GGUF; herramientas habituales como llama.cpp, vLLM o TGI no lo pueden cargar.
- Modelo pequeno (0,6 B): cabe esperar menor calidad y mayor riesgo de alucinacion que en modelos de mayor escala; el bundle no declara metricas de calidad.
- Idiomas y contexto: no se especifican en la informacion proporcionada; para uso en produccion conviene verificar idiomas y longitud de contexto efectiva contra el runtime.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repo por si hay atribuciones adicionales hacia Qwen o Qualcomm.
- Repositorio sin descargas ni likes en el momento de redactar; no hay pruebas de comunidad sobre su funcionamiento.
- Propiedad de los binarios: provienen de Qualcomm (release v0.70.0), por lo que conviene consultar los terminos de Qualcomm AI Hub Models ademas de la licencia del modelo base.

## Enlaces

- Repositorio del bundle: https://huggingface.co/off-grid-ai/Qwen3-0.6B-Genie-w4a16-8Elite
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Bundle compilado de Qualcomm: https://huggingface.co/qualcomm/Qwen3-0.6B
- Qualcomm AI Hub Models: no disponible como URL concreta en la informacion proporcionada; aparece citado como origen del release v0.70.0 (`qwen3_0_6b-genie-w4a16-qualcomm_snapdragon_8_elite_for_galaxy.zip`).
