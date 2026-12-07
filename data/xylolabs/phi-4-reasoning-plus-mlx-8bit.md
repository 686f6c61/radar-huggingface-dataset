# Xylolabs/Phi-4-reasoning-plus-MLX-8bit

## Resumen

Phi-4-reasoning-plus-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs. El modelo original es un transformer denso de aproximadamente 14.700 millones de parametros orientado a tareas de razonamiento complejo, y esta version lo adapta para su ejecucion eficiente en hardware Apple Silicon mediante la libreria MLX. El resultado es un artefacto de 15,58 GB que conserva una fidelidad muy alta respecto a la referencia en BF16, con una divergencia KL media de 0,000669 y un 98,35 % de coincidencia top-1 en WikiText-2.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 15B parametros en equipos de consumo con memoria unificada, algo que el modelo original en BF16 (unos 29 GB de pesos) dificulta en configuraciones de 24 o 36 GB. La cuantizacion emplea cuantizacion afin de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16, lo que explica la baja perdida de calidad observada.

Se distribuye bajo licencia MIT, lo que facilita su uso comercial, y se apoya en el ecosistema MLX (mlx_lm) para generacion de texto y conversacion. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks de tareas en la model card, por lo que estos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4), segun tag `phi3` |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K segun tabla de hardware del autor; 8K en configuracion de 24 GB de memoria unificada |
| Tipos de cuantizacion | 8 bits afin (grupo de 64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning-plus es un transformer denso de la familia Phi-4, con aproximadamente 14.700 millones de parametros, especializado en razonamiento mediante cadenas de pensamiento extendidas. Esta publicacion no entrena el modelo: aplica una cuantizacion post-entrenamiento de 8 bits en formato MLX sobre el checkpoint base (commit `69baf852`), conservando la arquitectura y los pesos originales en precision reducida.

La innovacion tecnica de esta version es el esquema de cuantizacion: cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor evalua la fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada, obteniendo valores de 0,000669/98,35 % y 0,000452/98,73 % respectivamente. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo RLHF/DPO; estos datos corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en el ecosistema MLX.
- Razonamiento complejo y cadenas de pensamiento extendidas, heredadas del modelo base Phi-4-reasoning-plus (que emplea etiquetas think).
- Razonamiento matematico y resolucion de problemas, segun las capacidades del modelo base.
- Generacion y comprension de codigo, segun el modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la model card.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento (thinking): heredado del modelo base; la model card no lo detalla.

## Casos de uso

- Razonamiento matematico asistido en portatiles Apple Silicon: con 24 GB de memoria unificada se puede cargar la cuantizacion 8 bits con contexto de 8K, permitiendo resolver problemas paso a paso en local sin depender de la nube.
- Prototipado de agentes de razonamiento en Mac Studio: con 64-128 GB de memoria se dispone de contexto de 32K, adecuado para tareas de planificacion y descomposicion multi-paso.
- Analisis de documentos largos en local: el contexto de 32K en configuraciones de 36 GB o mas permite procesar informes extensos manteniendo la privacidad de los datos.
- Generacion de codigo en entornos de desarrollo sobre macOS: integracion via mlx_lm para autocompletado y explicacion de fragmentos, aprovechando la fidelidad del 8 bits frente a BF16.
- Evaluacion comparativa de cuantizaciones: el par 4 bits/8 bits del mismo autor permite medir el impacto de la precision en tareas de razonamiento con una referencia BF16 documentada.
- Educacion e investigacion: ejecucion de un modelo de razonamiento de 14,7B en hardware de consumo para experimentos reproducibles con licencia MIT.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente con MLX, es util en escenarios de campo o con requisitos de soberania de datos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Tamano |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, BF16 normas/escalas/sesgos) | 0,000669 | 98,35 % | 0,000452 | 98,73 % | 15,58 GB |
| MLX 4-bit (OBS) | 0,019656 | 93,26 % | 0,011268 | 95,0 % | 8,57 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 15,58 GB de pesos; con contexto de 8K cabe en 24 GB de memoria unificada; con 32K requiere 36 GB o mas.
- Equipos recomendados por el autor: MacBook Pro / Mac mini con 24 GB (contexto 8K); MacBook Pro con 36 GB, Mac mini/Pro con 48 GB, MacBook Pro/Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB (contexto 32K).
- GPU consumer: orientado a Apple Silicon (MLX); no esta pensado para GPU NVIDIA/AMD en este formato.
- Despliegue: `mlx_lm.generate` (libreria MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-MLX-8bit | 14,66B | 32K (8K en 24 GB) | 8 bits MLX | MIT | Hugging Face |
| Xylolabs/Phi-4-reasoning-plus-MLX-4bit | 14,66B | no disponible | 4 bits OBS MLX | MIT | Hugging Face |
| microsoft/Phi-4-reasoning-plus (BF16) | ~14,7B | no disponible | BF16 | MIT (segun model card del autor) | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, cuantizacion y licencia.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce una pequena degradacion respecto a BF16 (KL 0,000669 en WikiText-2), aceptable pero no nula.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion especifica en esta publicacion.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue uniforme.
- El contexto maximo practico depende de la memoria unificada del equipo (8K en 24 GB, 32K en 36 GB o mas).
- Formato MLX: no es directamente portable a ecosistemas CUDA/ROCm sin conversion.
- No se confirma soporte de tool calling ni de agentes en esta cuantizacion.
- La licencia MIT se declara en la model card; conviene verificar los terminos del modelo base antes de uso comercial.
- Modelo con pocas descargas (64) y sin likes en el momento de la consulta; menor validacion comunitaria que el original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, relativo al repo del modelo): no disponible como URL absoluta en la informacion proporcionada.
