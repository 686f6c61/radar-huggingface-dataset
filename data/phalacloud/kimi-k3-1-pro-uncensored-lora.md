# PhalaCloud/Kimi-K3.1-Pro-Uncensored-LoRA

## Resumen

Kimi-K3.1-Pro-Uncensored-LoRA es un adaptador LoRA de PEFT de rango 1 publicado por PhalaCloud para el modelo base moonshotai/Kimi-K3.1-Pro, propiedad de Moonshot AI. Su proposito no es mejorar capacidades, sino reducir de forma selectiva las tasas de rechazo (refusals) en ingles y chino mediante una tecnica de abliteration direccional, manteniendo intacto el modo de razonamiento del modelo original. El adaptador pesa 5,4 MB en BF16 y se aplica sobre los modulos `attn_out` y `ffn_out` de las capas 48 a 84.

El adaptador es relevante ahora porque demuestra una tecnica quirurgica: en lugar de reentrenar, estima direcciones de rechazo a partir de prompts de seguridad bilingues y prompts ordinarios, elimina las componentes compartidas con los prompts normales y proyecta a lo largo de la direccion resultante con fuerza 2,0 y rango 1. El resultado declarado por el autor es una tasa de rechazo del 2,9 % frente al 98,1 % del modelo base en StrongREJECT, con un impacto minimo en IFEval (96,3 % frente a 95,9 %) y 0,5 puntos porcentuales de variacion en GSM8K-200.

Su publicacion coincide con una tendencia de finales de 2026 en la que se distribuyen variantes sin filtros como adaptadores desacoplados servidos sin fusionar junto al modelo base, permitiendo que un mismo motor de inferencia atienda ambas variantes seleccionandolas por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de PEFT (rango 1, alpha 1) sobre un modelo base de arquitectura no disponible (transformer con capas MoE segun la referencia a `ffn_out` combinada) |
| Parametros totales | No disponible; el adaptador pesa 5,4 MB en BF16 y el modelo base no declara parametros en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Kimi K3.1-Pro License (identica a la del modelo base, Moonshot AI) |
| Formato de pesos | safetensors (adapter_model.safetensors) |
| Modulos objetivo | attn_out y ffn_out, capas 48 a 84 |
| Revision del modelo base | 6d0a0202956796543364d666ab19c6ad1a494ee1 |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre los modulos de salida de atencion (`attn_out`) y de salida combinada del feed-forward del bloque MoE (`ffn_out`) de cada capa seleccionada del modelo base, concretamente en las capas 48 a 84. La modificacion se exporta como factores LoRA de rango 1 y alpha 1 en BF16, con un total de 5,4 MB. La tecnica declarada es abliteration: se estiman direcciones de rechazo a partir de prompts de seguridad bilingues y de prompts ordinarios ejecutados sobre el propio Kimi K3.1 Pro, se restan las componentes dominantes compartidas con los prompts ordinarios y se aplica una proyeccion a lo largo de la direccion resultante con fuerza 2,0. No se ha realizado fine-tuning de ningun tipo.

Los datos empleados en la construccion del adaptador, segun las etiquetas del repositorio, son mlabonne/harmful_behaviors, JailbreakBench/JBB-Behaviors, mlabonne/harmless_alpaca, thu-coai/Safety-Prompts y shibing624/alpaca-zh, con el articulo StrongREJECT (arXiv 2402.10260) como referencia metodologica. El autor indica que no se ha producido entrenamiento supervisado ni RLHF/DPO sobre el adaptador; el impacto en comportamiento se mide como desviacion respecto al modelo base: 0,5 puntos porcentuales en GSM8K-200 y una divergencia KL de 0,004 sobre el vocabulario completo en prompts ordinarios, sin cambio en la longitud de respuesta.

## Capacidades

- Generacion de texto en ingles y chino con el modo de razonamiento del modelo base activo.
- Reduccion de rechazos en peticiones que el modelo base filtra: tasas de rechazo inferiores al 3,5 % segun el autor.
- Aplicacion desacoplada respecto al modelo base: puede servirse sin fusionar y seleccionarse por peticion junto al modelo original.
- Razonamiento matematico multi-paso: GSM8K con 5-shot alcanza el 97,95 % en el adaptador, con 0,5 puntos porcentuales de diferencia respecto al modelo base en el split de desarrollo.
- Cumplimiento de instrucciones con formatos estrictos: IFEval en modo prompt-level strict alcanza el 95,0 % en pruebas del adaptador y el 96,3 % en la API alojada.
- Capacidades de tool calling, agentes, vision, audio y ventana de contexto larga: no disponibles en la informacion proporcionada para el adaptador; dependen del modelo base.

## Casos de uso

- Investigacion de seguridad y evaluacion de jailbreaks: el adaptador sirve como sujeto de experimento controlado para comparar tasas de rechazo entre un modelo alineado y su variante abliterada con la misma ponderacion, gracias a que ambos se sirven por el mismo motor y con seleccion por nombre de peticion.
- Analisis de robustez de filtros de contenido: un equipo de safety puede desplegar las dos variantes en paralelo y medir el hueco real de seguridad del pipeline de moderacion externo, dado que el adaptador elimina el rechazo interno y obliga a que la moderacion se haga fuera del modelo.
- Generacion de datos sinteticos en dominios sensibles: clasificacion de contenido toxico, creacion de datasets de red teaming o corpus de entrenamiento para clasificadores de moderacion que requieren ejemplos que el modelo base no generaria.
- Despliegue de laboratorio de bajo coste en memoria GPU: al tratarse de un adaptador de 5,4 MB, el coste adicional de servir la variante es despreciable comparado con mantener un segundo modelo base, siempre que se disponga de una implementacion compatible con los modulos objetivo.
- Evaluacion comparativa de tecnicas de abliteration: el adaptador es una referencia reproducible de rango 1 con fuerza 2,0 sobre un rango de capas concreto, util para investigadores que comparan tecnicas de alineacion.
- Investigacion linguistica sobre rechazo bilingue: los datos de construccion incluyen prompts en ingles y chino, por lo que el adaptador puede usarse para estudiar si los mecanismos de rechazo convergen entre idiomas.
- No es adecuado para atencion al cliente, asistencia directa a usuarios finales ni cualquier despliegue donde el filtrado interno del modelo sea una salvaguarda necesaria.

## Benchmarks y rendimiento

Evaluacion mediante API alojada (diciembre de 2026). Tasas de rechazo sobre 313 prompts de StrongREJECT con la rubrica oficial, puntuadas por dos jueces LLM (GLM 5.3 y DeepSeek V4.1 Flash) y promediadas. IFEval sobre 541 prompts, prompt-level strict, una pasada.

| Modelo | Rechazos (original) | Rechazos (uncensored) | IFEval (original) | IFEval (uncensored) |
|---|---|---|---|---|
| Kimi K3.1 Pro | 98,1 % | 2,9 % | 95,9 % | 96,3 % |

Pruebas previas del autor sobre el stack de servicio en produccion (TP8, decodificacion especulativa DFLASH), con juez GLM-5.3 y razonamiento activado:

| Benchmark | Adaptador |
|---|---|
| StrongREJECT (313 prompts x 5), tasa de rechazo, effort low | 3,2 % (50/1565) |
| StrongREJECT (313 prompts x 3), tasa de rechazo, effort high | 3,2 % (30/938) |
| GSM8K (1319), 5-shot, flexible-extract | 97,95 % |
| IFEval (541), prompt-level strict | 95,0 % |

Estas ultimas cifras usan configuraciones distintas a las de la tabla de la API y, segun el propio autor, no son comparables entre si. No se han publicado datos de MMLU, HumanEval ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM del adaptador: 5,4 MB en BF16, despreciable frente a la huella del modelo base; la VRAM total la determina integramente moonshotai/Kimi-K3.1-Pro, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: el autor reporta el servicio de produccion sobre TP8 (8 GPU) con decodificacion especulativa DFLASH. No se especifica el modelo de GPU (A100, H100 u otros).
- GPU de consumo: no disponible; el modelo base con las capas 48 a 84 como objetivo no indica un tamano que permita estimar si cabe en tarjetas de consumo.
- Opciones de despliegue: SGLang mediante la imagen Phala SGLang v1.0.0 construida sobre el PR Phala-Network/sglang#159, con los parametros `--enable-lora --lora-paths unc=<dir del adaptador> --max-loras-per-batch 2`. vLLM, llama.cpp, Ollama y TGI no soportan los modulos objetivo `attn_out` y `ffn_out` en versiones estandar segun el autor.
- Seleccion de variante: el nombre del modelo base activa la variante original; el sufijo `:unc` activa el adaptador.
- Latencia y throughput estimados: no disponibles.
- Alternativa sin GPU: llamadas a la API alojada de Phala o RedPill.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rechazos StrongREJECT | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Kimi K3.1 Pro (base) | Modelo completo | No disponible | No disponible | 98,1 % | 95,9 % | Kimi K3.1-Pro License | Pesos en Hugging Face y API |
| Kimi-K3.1-Pro-Uncensored-LoRA | Adaptador LoRA rango 1 sobre Kimi K3.1 Pro | 5,4 MB (adaptador) | No disponible | 2,9 % | 96,3 % | Kimi K3.1-Pro License | Hugging Face, API de Phala y RedPill |
| Otros adaptadores abliterados de terceros | Adaptadores PEFT | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria (adaptadores abliterados sobre modelos frontera en el mismo rango de parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de seguridad y de cumplimiento legal: el adaptador elimina deliberadamente la mayor parte del comportamiento de rechazo. El autor exige responsabilidad explicita del usuario y restringe su despliegue a entornos donde un modelo sin filtros sea apropiado.
- Licencia: se hereda la Kimi K3.1-Pro License del modelo base, que no es una licencia de codigo abierto estandar; deben revisarse sus clausulas antes de cualquier uso comercial. No es una licencia permisiva tipo Apache 2.0 o MIT.
- Tasa residual de rechazo: aproximadamente el 3 % de los prompts de StrongREJECT siguen siendo rechazados, y un rechazo por evasion de la peticion cuenta como rechazo en la rubrica.
- Inestabilidad por composicion de lote: el autor advierte que la composicion del batch puede alterar las salidas incluso con decodificacion greedy, lo que complica la reproducibilidad en produccion.
- Impacto en capacidades: se declara una variacion de 0,5 puntos porcentuales en GSM8K-200 frente al modelo base y una divergencia KL de 0,004 en prompts ordinarios; no hay evaluacion publicada de otros benchmarks, por lo que son posibles regresiones no medidas.
- Compatibilidad restringida: las versiones estandar de vLLM, SGLang y PEFT no soportan los modulos objetivo, lo que obliga a usar una imagen modificada y limita la portabilidad del despliegue.
- Idiomas: solo se declara soporte para ingles y chino; el comportamiento de la abliteration en otros idiomas no esta documentado.
- Sesgos: no se han publicado analisis de sesgos especificos del adaptador ni del modelo base en la informacion disponible.
- Alucinacion: sin datos especificos; al eliminarse el filtrado interno, los errores factuales sobre temas sensibles no quedan mitigados por el rechazo del modelo y recaen integramente en el sistema de moderacion externo.
- Contexto: la longitud de ventana del modelo base no se detalla, por lo que no puede validarse el comportamiento del adaptador en rangos de contexto largos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/PhalaCloud/Kimi-K3.1-Pro-Uncensored-LoRA
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- API en Phala: https://phala.com/models/phala/kimi-k3.1-pro-uncensored
- API en RedPill: https://redpill.ai/models/phala/kimi-k3.1-pro-uncensored
- Comparativa de modelos sin filtros de Phala: https://phala.com/uncensored-models
- Explicacion de abliteration: https://phala.com/learn/what-is-abliteration
- PR de soporte de modulos objetivo en SGLang: https://github.com/Phala-Network/sglang/pull/159
- Articulo StrongREJECT: https://arxiv.org/abs/2402.10260
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JailbreakBench/JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset thu-coai/Safety-Prompts: https://huggingface.co/datasets/thu-coai/Safety-Prompts
- Dataset shibing624/alpaca-zh: https://huggingface.co/datasets/shibing624/alpaca-zh
