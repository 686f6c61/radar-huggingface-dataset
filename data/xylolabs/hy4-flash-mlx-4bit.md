# Xylolabs/Hy4-flash-MLX-4bit

## Resumen

Hy4-flash-MLX-4bit es una version cuantizada a 4 bits y convertida al formato MLX del modelo multimodal tencent/Hy4-flash, desarrollado por Tencent. La conversion y cuantizacion la firma Xylolabs, que publica el paquete listo para ejecutar en Apple silicon mediante `mlx-lm`. El modelo base es un Mixture of Experts (MoE) de 220.000 millones de parametros totales con 12.000 millones activos, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) en ingles y chino.

El interes de esta ficha radica en que permite ejecutar un MoE multimodal de 220B en hardware Apple con memoria unificada: el repositorio ocupa 163,5 GB y el autor indica que requiere un Mac Studio M5 Ultra con 256 GB o mas de memoria unificada para funcionar con 1M de contexto. Frente al BF16 original, la cuantizacion a 4 bits mantiene una divergencia KL de 0,256 en WikiText-2 y una tasa de coincidencia top-1 del 83,6 %, segun la model card.

La relevancia actual es practica: ofrece un camino de despliegue local en Mac para un modelo de razonamiento multimodal de gran tamano, con modos de esfuerzo de razonamiento (`no_think`, `high`, `max`) y un borrador especulativo DFly2 integrado en el comando de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, segun tags de la model card |
| Parametros totales | 220B (modelo base tencent/Hy4-flash) |
| Parametros activos | 12B |
| Longitud de contexto | 1M (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors en formato MLX |

Datos adicionales del repositorio: tamano del repo 163,5 GB, libreria `mlx`, 869 descargas, 0 likes, creado el 2026-11-19 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

La model card se limita a indicar que el modelo base es un MoE multimodal con 220B de parametros totales y 12B activos, etiquetado como `hy_v4_flash` y `moe`. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Si se documenta la existencia de tres niveles de esfuerzo de razonamiento (`no_think`, `high`, `max`), lo que apunta a un modo de pensamiento configurable, y se mencionan archivos "Engram" que se leen de forma aleatoria durante la generacion, lo que sugiere un componente de memoria o conocimiento externo al backbone estandar.

Xylolabs aporta tecnicas de despliegue mas que de entrenamiento: la cuantizacion a 4 bits con conversion a MLX y un borrador especulativo DFly2 adaptado de codigo Apache-2.0 (licencia en `hy4_mlx/LICENSE.transformers`), que se usa por defecto en el comando de chat. La decodificacion especulativa sirve para mitigar el coste de generar con un MoE de 220B cuando solo 12B estan activos, aprovechando memoria unificada amplia en lugar de ancho de banda de GPU dedicada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y texto (image-text-to-text), no solo texto.
- Modos de razonamiento con esfuerzo configurable: `no_think`, `high` y `max`.
- Capacidad de manejar contextos de hasta 1M tokens en la configuracion de hardware recomendada.
- Ejecucion local en Apple silicon mediante MLX y `mlx-lm==0.32.2`.
- Decodificacion especulativa con borrador DFly2 integrada en el comando de chat.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o entrada de audio.

## Casos de uso

- Analisis de documentos extensos en local: con 1M de contexto el modelo puede resumir, buscar y responder preguntas sobre libros tecnicos, contratos o informes largos sin fragmentar en trozos, manteniendo la coherencia a lo largo de la conversacion.
- Procesamiento de imagenes para soporte: al aceptar texto e imagen, sirve para describir capturas de pantalla, extraer informacion de diagramas o comparar tablas escaneadas en flujos de trabajo internos.
- Prototipado de asistentes en Apple silicon: investigadores con Mac Studio M5 Ultra pueden validar conversaciones multi-turno con un MoE de 220B sin depender de infraestructura cloud, lo que reduce coste y permite trabajar con datos sensibles sin salir del equipo.
- Razonamiento asistido en tareas de analisis: usando el modo `high` o `max` de esfuerzo, el modelo encaja en revisiones tecnicas, depuracion conceptual de problemas y comparativas estructuradas donde interesa mas precision que latencia.
- Traduccion y generacion bilingue ingles-chino: util para equipos que necesitan producir documentacion o atencion al cliente en ambos idiomas, con el modelo traducido o reescrito en local.
- Evaluacion comparativa de cuantizacion: el paquete incluye metricas de KL y top-1 frente a BF16, por lo que sirve como referencia empirica para ingenieros que quieran medir perdida de calidad en sus propios dominios antes de adoptar 4-bit en produccion.
- Generacion de borradores en pipelines editoriales: combinando el modo `no_think` para respuestas rapidas y `max` para revisiones profundas, se puede armar un flujo de dos pasadas sobre el mismo modelo.

## Benchmarks y rendimiento

La model card publica unicamente metricas de calidad de cuantizacion frente a BF16, no benchmarks estandar de razonamiento o codigo.

| Metrica | Xylolabs MLX 4-bit (160,18 GB) |
|---|---|
| WikiText-2 KL | 0,256439 |
| WikiText-2 top-1 | 83,608 % |
| Chat KL | 0,397236 |
| Chat top-1 | 83,821 % |
| Held-out KL | 0,184808 |
| Held-out top-1 | 86,922 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 163,5 GB; el autor indica que los equipos con hasta 128 GB de memoria unificada no tienen ningun archivo apto.
- Configuracion minima soportada en la tabla del autor: Mac Studio M5 Ultra con 256 GB de memoria unificada para el 4-bit con 1M de contexto.
- Configuracion recomendada: Mac Studio M5 Ultra de 80 nucleos GPU y 512 GB de memoria unificada.
- No cabe en GPU de consumo (RTX 4090, etc.): el propio autor solo documenta Mac con memoria unificada y el formate MLX esta orientado a Apple silicon. No se aporta estimacion de VRAM para CUDA.
- Requiere SSD local: los archivos "Engram" se leen de forma aleatoria durante la generacion, por lo que almacenar el modelo en disco externo lento perjudicara la latencia.
- Despliegue: `mlx-lm==0.32.2` y el modulo `hy4_mlx.chat` dentro del directorio del modelo. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Si se indica que la decodificacion especulativa DFly2 viene activada por defecto, lo que sugiere mejora de velocidad, pero sin numeros publicados.

## Comparativa con modelos similares

| Modelo | Parametros (total/activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Hy4-flash-MLX-4bit | 220B / 12B (MoE, multimodal) | 1M | Tencent Hy License 1.0 | Hugging Face, MLX 4-bit, 163,5 GB |
| tencent/Hy4-flash (modelo base) | 220B / 12B (MoE, multimodal) | no disponible en la ficha | Tencent Hy License 1.0 | Hugging Face, formato original |
| Alternativas comparables (otros MoE multimodales) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

La diferencia relevante entre la version de Xylolabs y el modelo base es el formato: MLX 4-bit apto para Apple silicon frente a pesos sin cuantizar en BF16, con metricas de degradacion respecto a BF16 publicadas.

## Limitaciones y advertencias

- Idiomas: solo se soportan ingles y chino. No hay garantia de calidad en castellano ni en lenguas cooficiales de Espana.
- Riesgo de alucinacion: inherente a un modelo conversacional de este tamano; sin benchmarks de tareas factuales publicados no se puede cuantificar. En contextos de 1M la atencion a informacion intermedia puede degradarse.
- Licencia: Tencent Hy License 1.0, con condiciones a revisar en el archivo `LICENSE`. No es una licencia permisiva tipo Apache o MIT, por lo que conviene verificar restricciones para uso comercial y de redistribucion antes de integrarlo en productos.
- Requisitos extremos: el modelo solo se ha probado con hardware Apple de 256 GB o mas de memoria unificada. En equipos de 32, 48, 64, 96 o 128 GB el autor no lista ningun archivo funcional.
- Rendimiento en disco: depender de archivos Engram leidos aleatoriamente implica necesidad de SSD rapido y puede generar picos de latencia si el sistema paginaciona memoria.
- Menor precision frente a BF16: la cuantizacion pierde calidad medible (KL 0,256 en WikiText-2, 0,397 en Chat). En tareas sensibles a errores finos conviene validar con el BF16 de referencia.
- Soporte de herramientas: no se documenta tool calling ni function calling ni integracion con frameworks de agentes; en caso de necesitarlos, habria que implementarlos por encima del modelo.
- Formato MLX: incompatible con flujos habituales en CUDA, por lo que no es trasladable a un servidor Linux con GPU sin reconvertir pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy4-flash-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de utilidades de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
