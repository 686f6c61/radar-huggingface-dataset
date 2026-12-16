# SZLHOLDINGS/chaski-r2-GGUF

## Resumen

chaski-r2-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/chaski-r2, publicada por SZLHOLDINGS el 2 de diciembre de 2026. El artefacto esta pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), lo que permite desplegar el modelo en entornos locales y en hardware de consumo sin necesidad de infraestructura de GPU de datacenter.

El modelo cuenta con 752.393.024 parametros (aproximadamente 752 millones) en pesos completos, lo que lo situa en la categoria de modelos pequenos optimizados para inferencia eficiente. La cuantizacion Q4_K_M reduce el tamano del repositorio a 0,5 GB, un equilibrio estandar entre calidad y huella de memoria que permite ejecutar el modelo en GPUs de consumo y en CPU.

Su relevancia practica radica en que ofrece una via de despliegue sencilla con licencia Apache 2.0, compatible con la API de OpenAI a traves de llama-server, y con un pipeline de generacion de texto conversacional. No obstante, el propio autor advierte de que no se ha publicado ninguna evaluacion especifica del artefacto cuantizado, por lo que cualquier afirmacion de calidad en produccion debe validarse contra el adaptador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de texto; arquitectura base no especificada en la informacion) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero no se confirma como contexto maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento. Se sabe que chaski-r2-GGUF es una cuantizacion Q4_K_M del adaptador fuente SZLHOLDINGS/chaski-r2, producida en la "estate acceleration campaign 1" sobre un cluster de GPUs A6000 el 2 de diciembre de 2026. El artefacto se distribuye exclusivamente en formato GGUF, orientado a inferencia con llama.cpp y runtimes compatibles.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, arquitecturas hibridas, etc.). La model card indica explicitamente que no se ha publicado ningun "receipt" de evaluacion por cuantizacion, y que la doctrina del autor prohibe fabricar resultados positivos ("manufacturing green").

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con la API de OpenAI a traves de llama-server (`/v1`), lo que facilita la integracion con clientes existentes.
- Ejecucion en llama.cpp y en runtimes GGUF compatibles: LM Studio, Ollama, text-generation-webui, mlc-llm.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible (no se listan idiomas soportados).
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con `llama-server` en una maquina local y atender peticiones de un cliente compatible con OpenAI, lo que resulta adecuado para prototipos y aplicaciones de chat privadas sin dependencia de la nube.
- Prototipado rapido de aplicaciones de texto: con un repositorio de 0,5 GB y carga directa en llama.cpp, permite iterar sobre prompts y flujos conversacionales en cuestion de minutos en un portatil o estacion de trabajo.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo y en CPU, es util para demos, entornos de desarrollo y aplicaciones embebidas donde no hay acceso a GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: el propio autor recomienda comparar este artefacto Q4_K_M frente al adaptador fuente en las "gates" propias del equipo, por lo que sirve como objeto de estudio en pipelines de evaluacion de cuantizacion.
- Integracion en herramientas de escritorio: al ser compatible con LM Studio y Ollama, puede conectarse a interfaces de chat locales y flujos de automatizacion personal.
- Base para fine-tuning o experimentacion: con licencia Apache 2.0 y pesos abiertos en GGUF, puede servir como punto de partida para experimentos de adaptacion o para validar tecnicas de inferencia (por ejemplo, ajuste de parametros de muestreo) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala explicitamente que no existe un "receipt" de evaluacion por cuantizacion para este artefacto y recomienda evaluar el modelo cuantizado contra el adaptador fuente antes de emitir cualquier afirmacion de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un artefacto Q4_K_M de 0,5 GB, la huella de pesos en memoria es de aproximadamente 0,5 GB; la VRAM total dependera del contexto configurado y del overhead del runtime (no se proporcionan cifras oficiales).
- GPU recomendadas: no se especifican en la informacion. El modelo se cuantizo en un cluster de A6000, pero el artefacto esta orientado a ejecucion en llama.cpp y runtimes GGUF, lo que incluye GPUs de consumo.
- Cabe en GPU de consumo: si, por el tamano del artefacto (0,5 GB en Q4_K_M); modelos concretos no disponibles en la informacion.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se situa en la categoria de modelos de ~752 millones de parametros en formato GGUF Q4_K_M con licencia Apache 2.0; cualquier comparacion con alternativas de la misma categoria requeriria datos de benchmarks que no se han publicado para este artefacto.

## Limitaciones y advertencias

- No hay evaluacion publicada del artefacto cuantizado: el autor advierte que no existe un "receipt" por cuantizacion y que cualquier afirmacion de calidad debe validarse contra el adaptador fuente.
- La cuantizacion Q4_K_M sacrifica un margen de precision a cambio de una reduccion de tamano de aproximadamente 4x frente a fp16; para casos criticos en precision se recomienda el adaptador fuente.
- Arquitectura, datos de entrenamiento, idiomas y contexto maximo no estan documentados en la informacion disponible, lo que dificulta evaluar sesgos y cobertura linguistica.
- Riesgo de alucinacion: no cuantificado en la informacion; al ser un modelo de ~752M de parametros, la fiabilidad factual debe validarse empiricamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones de calidad para produccion.
- La model card incluye avisos internos del autor sobre gobernanza y provenance ("measured truth doctrine"); no constituyen garantias tecnicas.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2-GGUF
- Repositorio fuente: https://github.com/szl-holdings/szl-forge
- Adaptador fuente: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Ledger de receipts (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Receipts home: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
