# yyuanuw/PEAR-LIBERO-objrel-L48-S-s1234r-epoch3

## Resumen

PEAR-LIBERO-objrel-L48-S-s1234r-epoch3 es un checkpoint de investigacion publicado en Hugging Face por el usuario `yyuanuw`. Segun la model card, corresponde a la exportacion del run `objrelsuccL48_s1234r` en su tercera epoca (`epoch3`) de una politica PEAR para el benchmark LIBERO, ajustada con perdidas de prediccion de observacion y rejection sampling. Se trata, por tanto, de un modelo orientado a tareas de manipulacion robotica y no de un modelo conversacional generalista, aunque sus pesos declaran la arquitectura `qwen3_5` en los metadatos del Hub.

El repositorio contiene unicamente pesos (sin estado del optimizador), con un total de 27.356.728.560 parametros reportados en los metadatos y un tamano de 54,7 GB en safetensors. La model card recomienda evaluarlo con el arnes PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus y LIBERO-PRO, concretamente con la configuracion `ext3500_p3k`.

Su relevancia radica en que expone publicamente un checkpoint intermedio de una linea de investigacion sobre politicas de robot aprendidas por imitacion con objetivos auxiliares de prediccion de observaciones, lo que permite reproducir o comparar resultados frente a otros checkpoints del mismo run. No hay descargas ni likes registrados y no se dispone de licencia, idiomas ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (segun tags del Hub); politica PEAR basada en transformer segun la model card |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,7 GB |
| Version / checkpoint | `epoch3` del run `objrelsuccL48_s1234r` |
| Contenido | solo pesos (sin estado del optimizador) |
| Fecha de creacion | 2026-12-31 |
| Fecha de actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

La model card indica que el modelo es una politica PEAR para LIBERO, ajustada con perdidas de prediccion de observacion junto con rejection sampling. El nombre del run (`objrelsuccL48_s1234r`) sugiere una variante `objrel` con 48 capas (`L48`) y una inicializacion o semilla `s1234r`, pero estos extremos no se explicitan en la documentacion disponible y deben tratarse como inferencia a partir del identificador.

Los metadatos del Hub etiquetan los pesos como `qwen3_5`, lo que apunta a un backbone de la familia Qwen3.5 adaptado como politica de control. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla del propio esquema de PEAR y el rejection sampling. El proceso de evaluacion recomendado es ejecutar el arnes PEAR con bajo esfuerzo de razonamiento sobre las variantes LIBERO-Plus y LIBERO-PRO (`ext3500_p3k`).

## Capacidades

- Generacion de acciones de manipulacion robotica en tareas LIBERO, conforme al objetivo de la politica PEAR.
- Prediccion de observaciones como objetivo auxiliar de entrenamiento (perdidas de observation-prediction).
- Rejection sampling aplicado durante el ajuste, segun la model card.
- Evaluacion sobre LIBERO-Plus y LIBERO-PRO con configuracion `ext3500_p3k`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la model card menciona "low reasoning effort", sin detallarlo).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en manipulacion robotica: el checkpoint esta pensado para ser evaluado con el arnes PEAR sobre LIBERO-Plus y LIBERO-PRO (`ext3500_p3k`), de modo que un investigador puede comparar la tercera epoca frente a otros checkpoints del mismo run `objrelsuccL48_s1234r`.
- Reproduccion de experimentos: al ser un export de solo pesos, permite cargar el estado exacto de `epoch3` sin el estado del optimizador, lo que facilita verificacion de resultados publicados.
- Ablaciones sobre perdidas auxiliares: al combinar observation-prediction y rejection sampling, sirve como punto de comparacion frente a variantes sin estas tecnicas.
- Analisis de convergencia por epocas: disponer de `epoch3` permite estudiar la progresion de desempeno dentro del entrenamiento del run `objrelsuccL48_s1234r`.
- Estudio de politicas derivadas de backbones Qwen3.5: los pesos etiquetados como `qwen3_5` permiten analizar como un backbone LLM se adapta como politica de robot.
- Punto de partida para ajuste posterior: tecnicamente podria reutilizarse como inicializacion para continuar el entrenamiento o aplicar rejection sampling adicional, aunque no existe documentacion que describa un protocolo de reanudacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion externa con el arnes PEAR sobre LIBERO-Plus y LIBERO-PRO (`ext3500_p3k`) con bajo esfuerzo de razonamiento, pero no incluye cifras de exito ni comparativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia exclusiva de los pesos en safetensors, el repositorio ocupa 54,7 GB, coherente con ~27,4 mil millones de parametros en precision alta (16 bits). No se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por el volumen de pesos, la inferencia en precision alta supera la capacidad de GPUs de consumo como la RTX 4090 (24 GB) y requiere aceleradores de centro de datos con al menos 80 GB (A100/H100) o reparto multi-GPU, siempre como estimacion razonada y no como dato oficial.
- Si cabe en GPU de consumo: no es viable en precision alta segun el tamano del repositorio; una cuantizacion a 4 bits entraria en el rango de ~14-16 GB, pero no se proporciona ninguna version cuantizada ni validada.
- Opciones de despliegue: el autor indica reutilizar el arnes PEAR; no se documenta integracion con vLLM, llama.cpp, Ollama o TGI, y el modelo no es un chat model estandar sino una politica de control.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-objrel-L48-S-s1234r-epoch3 | 27.356.728.560 | no disponible | no disponible | Politica PEAR para LIBERO, `epoch3` |
| Otros checkpoints del run `objrelsuccL48_s1234r` | no disponible | no disponible | no disponible | Mismo esquema, distintas epocas, no presentes en la informacion |
| Politicas LIBERO de referencia | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No hay datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es un checkpoint de investigacion publicado por un autor individual, sin licencia declarada; no debe asumirse permiso de uso comercial hasta que el autor lo especifique.
- No se documentan idiomas, pipeline ni dominio de entrada, por lo que su uso fuera de las tareas LIBERO para las que fue concebido no esta respaldado.
- No se han publicado benchmarks ni cifras de tasa de exito; cualquier afirmacion de rendimiento seria especulativa.
- La model card exige evaluarlo con el arnes PEAR a bajo esfuerzo de razonamiento; otros protocolos podrian dar resultados distintos y no comparables.
- Solo contiene pesos, sin estado del optimizador, por lo que no permite reanudar entrenamiento tal cual.
- El repositorio tiene 0 descargas y 0 likes; no existe evidencia de validacion por parte de la comunidad.
- El identificador del run (`L48`, `s1234r`, `objrel`) sugiere configuracion concreta de capas y semilla, pero no esta respaldada por documentacion explicita.
- Riesgo de sesgos y de alucinacion no evaluado para esta politica; los sesgos del backbone Qwen3.5 subyacente no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-S-s1234r-epoch3
- Perfil del autor: https://huggingface.co/yyuanuw
- Paper o blog de PEAR: no disponible en la informacion proporcionada
- Repositorio del arnes PEAR: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
