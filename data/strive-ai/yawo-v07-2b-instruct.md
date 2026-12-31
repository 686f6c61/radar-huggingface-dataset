# Strive-ai/Yawo-V07-2B-Instruct

## Resumen

Yawo V07 2B Instruct es un modelo de lenguaje para la lengua ewe (codigo `ee`), desarrollado por Strive AI (Lome, Togo) y publicado en pesos abiertos. Se obtiene mediante ajuste fino supervisado (SFT) de google/gemma-2-2b-it a traves de la version cuantizada a 4 bits de Unsloth, con una adaptacion LoRA de rango 64 que posteriormente se fusiona en los pesos base en fp16.

El modelo resuelve un problema de cobertura idiomatica escasa: pocos modelos abiertos de tamano manejable estan entrenados especificamente en ewe. Al partir de un Gemma 2 de 2,6 mil millones de parametros, conserva la arquitectura y la ventana de contexto de la familia base y anade capacidad conversacional en ewe mediante 1 887 pasos de entrenamiento SFT durante 3 epocas, alcanzando una perdida final de 0,2101 en el paso 1885.

Es relevante porque el ecosistema necesita modelos ligeros y desplegables en hardware modesto para lenguas africanas de bajos recursos, y porque el autor publica artefactos complementarios (adaptador LoRA, cuantizacion Q4_K_M y el conjunto de evaluacion EweBench). No obstante, la model card declara explicitamente que no se ha evaluado en EweBench ni sobre ningun conjunto de evaluacion incluido en el deposito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de la familia Gemma 2 (derivado de google/gemma-2-2b-it) |
| Parametros totales | 2,6 mil millones (heredado del modelo base Gemma 2 2B); el recuento del repositorio no esta verificado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card no la declara) |
| Tipos de cuantizacion | fp16 en el repositorio principal; Q4_K_M en el repositorio GGUF; base de partida en 4 bits (bnb-4bit) durante el ajuste |
| Idiomas soportados | ewe (`ee`) como idioma objetivo; idiomas adicionales no disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (fp16, 5,23 GB), GGUF (Q4_K_M), adaptador LoRA separado; tokenizer.json, tokenizer.model, tokenizer_config.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 2 de 2,6 mil millones de parametros del checkpoint google/gemma-2-2b-it, tomado a traves de unsloth/gemma-2-2b-it-bnb-4bit. Sobre esa base se aplico una adaptacion LoRA con rango 64 y alfa 128 sobre siete modulos, entrenada con Unsloth y TRL mediante SFT, y despues se fusiono en los pesos base para producir un checkpoint fp16 listo para Transformers.

El entrenamiento consta de 3 epocas y 1 887 pasos, con una perdida de entrenamiento de 0,2101 registrada en el paso 1885. La model card no documenta el numero de tokens, la composicion del dataset, la existencia de RLHF o DPO, ni hiperparametros de aprendizaje mas alla de los citados. No se incluye ningun conjunto de evaluacion en el repositorio y no se ha realizado evaluacion en EweBench hasta la fecha.

## Capacidades

- Generacion de texto conversacional en ewe, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y generacion de codigo y matematicas heredados de Gemma 2 2B, aunque sin evaluacion especifica publicada para este ajuste.
- Soporte de tool calling y function calling: no disponible (la model card no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ewe segun la metadata del modelo; el comportamiento en otros idiomas no se documenta.
- Capacidad especial: ninguna declarada (sin modo de pensamiento, vision ni audio documentados).

## Casos de uso

- Traduccion ewe a lenguas vehiculares: el modelo puede usarse como primer eslabon de una cadena de traduccion asistida (ewe a frances o ingles mediante modelos complementarios), aprovechando que es uno de los pocos ajustes abiertos entrenados en ewe.
- Generacion de contenido educativo en ewe: redaccion de textos escolares, ejercicios y explicaciones para materiales didacticos locales, con verificacion humana de las salidas.
- Asistencia conversacional para ONG y administraciones en Togo y Ghana: interfaz de chat multi-turno para consultas basicas en ewe sobre servicios, salud o tramites.
- Etiquetado y aumento de datos para entrenamiento: generacion de respuestas candidatas y variaciones de texto en ewe para construir datasets de instructivos, con un modelo de 2B que cabe en GPU de consumo.
- Prototipado de asistentes de voz integrados: al ser un modelo ligero, puede conectarse a un pipeline STT-TTS para demos de asistente en ewe en dispositivos locales.
- Investigacion academica en PNL para lenguas africanas de bajos recursos: servira como punto de partida para experimentos de SFT, comparaciones con EweBench y busesqueda de mejoras en tokenizacion y datos.
- Despliegue en entornos con conectividad limitada: el artefacto GGUF Q4_K_M permite ejecucion en CPU o GPU modesta en escuelas y centros comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el deposito no contiene juego de evaluacion y que el modelo no se ha evaluado en EweBench.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 5,2 GB de pesos mas activaciones y cache KV; el modelo base es de 2,6 mil millones de parametros.
- VRAM estimada en Q4_K_M: alrededor de 1,5 a 2 GB de pesos, con margen adicional para contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100); con Q4_K_M puede ejecutarse en GPUs de 4 GB o en CPU.
- Cabe en GPU de consumo: si, en la mayoria de modelos con 6 GB o mas en fp16 y con 4 GB o mas en cuantizacion Q4.
- Opciones de despliegue: Transformers (pipeline de text-generation), llama.cpp u Ollama con el GGUF Q4_K_M; el tag `endpoints_compatible` indica compatibilidad con Hugging Face Endpoints y text-generation-inference. vLLM no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yawo V07 2B Instruct | 2,6 B | no disponible | sin benchmarks publicados; no evaluado en EweBench | Gemma Terms of Use | Hugging Face (fp16, GGUF, LoRA) |
| google/gemma-2-2b-it | 2,6 B | no disponible en la informacion | evaluaciones publicadas por Google en la model card original | Gemma Terms of Use | Hugging Face |
| unsloth/gemma-2-2b-it-bnb-4bit | 2,6 B (4 bits) | heredada de Gemma 2 | equivalente al base en cuantizacion 4 bits | Gemma Terms of Use | Hugging Face |
| Otros modelos abiertos en ewe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que el modelo puede producir errores, repeticiones y respuestas incompletas; las salidas deben verificarse antes de cualquier uso relevante.
- No dispone de guardarrailes especificos ni de evaluacion con EweBench, por lo que no existe evidencia cuantitativa de calidad en ewe.
- Sesgos conocidos: no disponibles; al heredar de Gemma 2, arrastra los sesgos del modelo base, no evaluados para ewe en este ajuste.
- Riesgo de alucinacion: sin evaluacion publicada, debe asumirse como elevado en conocimiento factual sobre ewe y culturas asociadas.
- Limitaciones de idioma y contexto: la metadata solo declara ewe; el comportamiento en frances, ingles u otras lenguas no esta documentado y la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: los pesos se distribuyen bajo Gemma Terms of Use, no bajo Apache 2.0 ni CC BY-NC 4.0. Se aplican las restricciones de la seccion 3.2 y la politica de usos prohibidos de Google (https://ai.google.dev/gemma/prohibited_use_policy), lo que condiciona el uso comercial.
- Caveat para produccion: el deposito se actualizo por ultima vez el 30 de diciembre de 2026, no tiene descargas registradas y el recuento de parametros no esta verificado; conviene validar el modelo con datos propios antes de integrarlo en un sistema en produccion.
- Los pesos fp16 ocupan 5,23 GB, por lo que no son adecuados para entornos con almacenamiento o memoria muy restringidos sin usar la version GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Strive-ai/Yawo-V07-2B-Instruct
- Adaptador LoRA y checkpoints: https://huggingface.co/Strive-ai/Yawo-V07-2B-Instruct-LoRA
- Cuantizacion GGUF Q4_K_M: https://huggingface.co/Strive-ai/Yawo-V07-2B-Instruct-GGUF
- Organizacion Strive AI: https://huggingface.co/Strive-ai
- Sitio de Yawo: https://yawo.ai.strivenew.com
- EweBench (dataset de evaluacion): https://huggingface.co/datasets/Strive-ai/EweBench
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo base en Hugging Face: unsloth/gemma-2-2b-it-bnb-4bit (https://huggingface.co/unsloth/gemma-2-2b-it-bnb-4bit)
- Referencia del modelo original: google/gemma-2-2b-it (https://huggingface.co/google/gemma-2-2b-it)
