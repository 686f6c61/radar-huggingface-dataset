# Xylolabs/Raon-1-mini-tt-model

## Resumen

Raon-1-mini-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje KRAFTON/Raon-1-mini sobre aceleradores Tenstorrent Blackhole, concretamente en una unica chip P150. No es un modelo nuevo: es un bundle de scripts, manifiesto y configuracion de inferencia que adapta los pesos originales de KRAFTON a la pila de software de Tenstorrent (ttnn 0.83.0) mediante un runtime denominado tensix-runner, que expone un servidor HTTP compatible con la API de OpenAI.

El bundle se apoya en una version de los pesos empaquetada en formato bfp4m (block floating point de 4 bits, empaquetado), almacenada en el repositorio complementario Xylolabs/Raon-1-mini-Tenstorrent-Tensix con un tamano de 25,18 GB. La propuesta resuelve un problema muy concreto para desarrolladores: disponer de una via reproducible para servir un modelo de chat con soporte de tool calling sobre hardware no NVIDIA, sin tener que construir a mano los kernels.

Su relevancia es practica mas que algorítmica: demuestra que un modelo base con licencia Apache 2.0 puede portarse a aceleradores alternativos y servirse con una interfaz compatible con OpenAI, integrándose asi en clientes y agentes existentes. El bundle incluye cuantizacion bfp4, plantilla de chat, modo de razonamiento desactivable y una longitud maxima de modelo configurada en 4224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-mini; el bundle no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len configurado en el servidor del bundle) |
| Tipos de cuantizacion | bfp4m empaquetado (bfp4), formato propio de Tenstorrent |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (scripts y manifiesto del bundle; pesos heredados de KRAFTON/Raon-1-mini, tambien Apache 2.0) |
| Formato de pesos | bfp4m-packed (cargados desde Xylolabs/Raon-1-mini-Tenstorrent-Tensix, 25,18 GB) |

## Arquitectura y entrenamiento

La model card de este repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo subyacente; se limita a indicar que se ejecuta KRAFTON/Raon-1-mini sobre una chip Blackhole P150 con tensix-runner sobre ttnn 0.83.0. Los detalles de arquitectura, composicion del dataset, numero de tokens de entrenamiento y posibles fases de ajuste (RLHF, DPO u otras) no estan disponibles en la informacion proporcionada.

Lo que si describe el bundle es la capa de ejecucion: un servidor HTTP compatible con OpenAI con max_num_seqs = 1 y max_model_len = 4224, lo que implica procesamiento estrictamente secuencial de una peticion cada vez. Los kernels se compilan en tiempo de arranque en el directorio .tt-cache; en un TT-QuietBox 2 con cuatro nucleos de CPU y una chip, el primer arranque completo tardo 191 segundos. La primera peticion de una longitud nueva de prompt (hasta 373 tokens) puede tardar hasta 25 segundos, mientras que una repeticion de la misma longitud baja a unos 2 segundos, lo que indica compilacion o cacheo dependiente de la forma del prompt.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat, servida por un endpoint compatible con OpenAI.
- Modo de razonamiento opcional: desactivado por defecto y activable por peticion con el parametro chat_template_kwargs con enable_thinking a true.
- Soporte de tool calling / function calling, verificado por el propio bundle con el comando tt-model check --tools; segun el changelog, las llamadas a herramientas conservan los tipos de los argumentos.
- Soporte de streaming de respuestas, con manejo de listas en los deltas y ocultacion de cadenas de parada.
- Integracion con agentes de programacion: la model card incluye un prompt listo para que un agente de codigo ejecute el despliegue.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el pipeline declarado es unicamente text-generation.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 4224 tokens, suficiente para historiales de soporte de longitud media y consultas con documentacion adjunta breve. El servidor compatible con OpenAI permite enchufarlo a frameworks de chat existentes sin adaptadores propios.
- Asistentes de programacion integrados en agentes: gracias al soporte de tool calling y a la conservacion de tipos en los argumentos, puede invocarse desde agentes que ejecutan herramientas locales (lectura de ficheros, busqueda, ejecucion de comandos) en flujos de varios pasos.
- Despliegue en entornos con hardware Tenstorrent: equipos con TT-QuietBox 2 o tarjetas Blackhole P150 pueden servir un modelo de chat completo sin GPU NVIDIA, lo que resulta util en laboratorios y entornos de evaluacion con hardware alternativo.
- Prototipado de aplicaciones con API OpenAI: al exponer un endpoint compatible, permite sustituir modelos en clientes y SDK existentes cambiando unicamente la URL base y el puerto (20000 por defecto), lo que acelera pruebas de integracion y benchmarks de latencia.
- Razonamiento paso a paso bajo demanda: con el modo thinking desactivado por defecto, se puede reservar el razonamiento extendido para consultas concretas activando enable_thinking por peticion, manteniendo baja la latencia del trafico general.
- Automatizacion reproducible mediante tt-model-manager: el flujo pull, serve, check y stop permite versionar el despliegue del modelo en scripts de infraestructura, util para replicar entornos de demostracion o validacion.
- Evaluacion de cuantizacion bfp4 en produccion: el bundle sirve como banco de pruebas para medir precision y latencia de un modelo cuantizado a 4 bits en hardware Blackhole frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible de este repositorio. La model card remite a Xylolabs/Raon-1-mini-Tenstorrent-Tensix para informes de precision y mediciones de rendimiento.

Los unicos datos de rendimiento disponibles son de infraestructura:

| Metrica | Valor |
|---|---|
| Tiempo de compilacion de kernels en primer arranque | 191 s (una chip, TT-QuietBox 2, 4 nucleos de CPU) |
| Latencia de primera peticion con nueva longitud de prompt (hasta 373 tokens) | hasta 25 s |
| Latencia de peticion repetida con la misma longitud | hasta 2 s |
| Concurrencia maxima del servidor | 1 peticion (max_num_seqs = 1) |

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole P150. El bundle tambien lista la etiqueta quietbox2, indicando compatibilidad con el sistema TT-QuietBox 2.
- Sistema operativo y pila: Linux x86_64, TT-KMD version 2.11 o superior, ttnn 0.83.0 y tt-model-manager de Tenstorrent.
- Memoria del acelerador: los pesos ocupan 25,18 GB en formato bfp4m empaquetado; el requisito exacto de memoria de la chip no se detalla en la informacion disponible.
- GPU NVIDIA: no aplica. Este despliegue no esta pensado para CUDA; no hay datos de VRAM ni de GPU recomendadas (A100, H100, RTX 4090) para esta variante. El modelo base KRAFTON/Raon-1-mini podria ejecutarse en otras pilas, pero sus requisitos no estan documentados aqui.
- Opciones de despliegue: tt-model-manager (tt-model pull, tt-model serve, tt-model check, tt-model stop) con tensix-runner como servidor HTTP compatible con OpenAI. Las etiquetas vllm aparecen en el repositorio, pero la model card no describe un despliegue con vLLM funcional en este bundle.
- Latencia y throughput: sin datos de tokens por segundo. Con max_num_seqs = 1 no hay paralelismo de peticiones; el coste dominante en la primera peticion de cada longitud de prompt es de hasta 25 segundos.

## Comparativa con modelos similares

| Modelo | Ejecucion | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/Raon-1-mini-tt-model | Tenstorrent Blackhole P150 (una chip) | 4224 tokens | Apache 2.0 | Bundle de despliegue de Raon-1-mini en bfp4m; sin benchmarks publicados en la ficha |
| KRAFTON/Raon-1-mini | No disponible (modelo base original) | No disponible en la informacion proporcionada | Apache 2.0 | Modelo origen del que deriva el bundle; pesos sin cuantizar especifica de Tenstorrent |
| Xylolabs/Raon-1-mini-Tenstorrent-Tensix | Tenstorrent Blackhole P150 | No disponible en la informacion proporcionada | Apache 2.0 | Repositorio de pesos bfp4m y de informes de precision y rendimiento referenciados por el bundle |

No se dispone de datos de calidad ni de contexto de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto efectivo reducido: el servidor esta configurado con max_model_len = 4224, muy por debajo de los 32K o 128K habituales en modelos actuales, lo que limita conversaciones largas y prompts con documentos extensos.
- Sin paralelismo: max_num_seqs = 1 impide atender varias peticiones simultaneas; en produccion conviene encolarlas o desplegar varias instancias.
- Latencia de arranque: la compilacion inicial de kernels tarda aproximadamente 191 segundos y la primera peticion de cada nueva longitud de prompt puede llegar a 25 segundos, algo incompatible con flujos interactivos sin precalentamiento.
- Cuantizacion agresiva: el formato bfp4 puede degradar la precision frente a los pesos originales; no hay benchmarks publicados en esta ficha que cuantifiquen la perdida.
- Riesgo de alucinacion y sesgos: no hay informacion sobre datos de entrenamiento, evaluaciones de seguridad o sesgos del modelo base; deben asumirse los riesgos habituales de un modelo generativo sin datos de alineacion documentados.
- Idiomas: no se documenta que idiomas soporta; no conviene asumir multilingue.
- Dependencias fragiles: requiere Linux x86_64, TT-KMD 2.11 o superior, SFPI 7.96.0 y ttnn 0.83.0; el bundle provisiona SFPI en el entorno virtual si es necesario, pero la combinacion de versiones es estricta.
- Licencia: el bundle y los pesos son Apache 2.0, permisiva para uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del bundle para cumplir con las atribuciones.
- Aviso de marcas: se trata de un proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc. y el proyecto no cuenta con su respaldo.
- Repositorio recien creado: cero descargas y cero likes en el momento de redactar la ficha, lo que implica poca validacion de la comunidad.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Raon-1-mini-tt-model
- Pesos bfp4m y benchmarks: https://huggingface.co/Xylolabs/Raon-1-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-mini-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner (commit fijado en la model card): https://github.com/XylolabsInc/tensix-runner/tree/5d1b86997567325370c8ed38b3a2eea6120818a8
- Repositorio tensix-bfp-gptq (imagenes usadas en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
