# Willlzh/mofh6

## Resumen

mofh6 es un conjunto de tres adaptadores LoRA para el modelo base Qwen/Qwen3.5-9B, publicados por el usuario Willlzh. Su tarea es concreta y acotada: extraer de articulos cientificos sobre metal-organic frameworks (MOFs) los parrafos que describen procedimientos de sintesis. No es un modelo independiente, sino pesos de adaptacion (PEFT/LoRA) que deben cargarse sobre el modelo base.

El repositorio incluye tres variantes diferenciadas por el numero de ejemplos de entrenamiento: shot50 (39 ejemplos), shot99 (79) y shot198 (158). Cada adaptador contiene 43.278.336 parametros LoRA almacenados en 496 tensores FP32 (173,2 MB por fichero), sumando un tamano de repositorio de aproximadamente 0,5 GB. El directorio raiz replica el adaptador shot198, que actua como predeterminado.

Es relevante porque muestra el patron habitual de especializacion de bajo coste sobre un modelo ya desplegado: reutilizar Qwen3.5-9B con adaptadores pequenos para una tarea de extraccion de informacion cientifica, comparando ademas el efecto del tamano del conjunto de entrenamiento en el rendimiento (few-shot). El modelo tiene un uso muy limitado por ahora (6 descargas, 0 likes) y no incluye documentacion de licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer base Qwen/Qwen3.5-9B |
| Parametros totales | 43.278.336 parametros LoRA por adaptador (solo pesos LoRA); parametros del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no especificado; el contenido de entrenamiento es en ingles por dominio) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), configuracion PEFT en adapter_config.json |

## Arquitectura y entrenamiento

mofh6 no define una arquitectura propia: son adaptadores LoRA de tipo PEFT que modifican pesos del modelo base Qwen3.5-9B. Cada adaptador se entrega como un fichero `adapter_model.safetensors` con 496 tensores en precision FP32 y su `adapter_config.json`, con 43.278.336 parametros entrenables. Se recomienda usar un unico adaptador a la vez junto al modelo base.

Los datos de entrenamiento se limitan a tres configuraciones por volumen: shot50 con 39 ejemplos de entrenamiento, 5 de validacion y 5 de test; shot99 con 79/10/10; y shot198 con 158/20/20. La tarea comun es la extraccion, desde articulos de investigacion sobre MOFs, de parrafos que describen procedimientos de sintesis. La model card indica que los tres adaptadores se entrenaron con el modo de razonamiento desactivado y recomienda `enable_thinking=False` al aplicar el chat template durante la inferencia. No se documentan detalles de hiperparametros, datos adicionales, RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de parrafos que describen procedimientos de sintesis en articulos cientificos sobre MOFs.
- Especializacion few-shot con tres niveles de datos: shot50, shot99 y shot198.
- Instrucciones de formato de salida activables mediante chat template con el pensamiento desactivado (`enable_thinking=False`).
- Soporte de adaptadores PEFT/LoRA (carga con la libreria `peft` sobre Qwen3.5-9B).
- Capacidades generales de generacion y razonamiento: no documentadas especificamente; se descartan al estar especializados los adaptadores.
- Tool calling, agentes, vision, audio o multilingue: no disponible.
- Modo de razonamiento (etiquetas think): entrenado con el modo desactivado; no se recomienda su uso para esta tarea.

## Casos de uso

- Extraccion automatica de secciones de sintesis: procesar lotes de PDFs de articulos sobre MOFs y recuperar los parrafos que describen la sintesis para alimentar bases de datos estructuradas de materiales, aprovechando que el adaptador esta ajustado especificamente a este patron de texto.
- Construccion de corpus cientifico para mineria de literatura: usar shot198 para pasadas de mayor calidad y shot50/shot99 para la seleccion exploratoria de conjuntos con menos ejemplos etiquetados.
- Apoyo a revisiones sistematicas en quimica de materiales: identificar rapidamente los procedimientos experimentales relevantes en cientos de articulos y priorizar los candidatos a lectura manual.
- Integracion en pipelines de curacion de datos: invocar el adaptador via libreria `peft` sobre Qwen3.5-9B y combinar con reglas o filtros posteriores para validar parrafos extraidos.
- Fine-tuning iterativo en esquemas con pocos datos: usar shot50 como plantilla para crear adaptadores nuevos en dominios similares (p. ej. otros tipos de nanomateriales) con 36–40 ejemplos.
- Aplicaciones en investigacion cientifica asistida: extraer automaticamente informacion experimental para formularios de registro de materiales dentro de una base interna, con verificacion humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no determinable a partir de mofh6; depende enteramente del modelo base Qwen/Qwen3.5-9B (no se han publicado cifras). Los adaptadores solo anaden 173,2 MB por fichero en FP32.
- GPU recomendadas: no disponibles.
- GPU consumer: no hay informacion para asegurarlo; el requisito efectivo lo fija Qwen3.5-9B, no el adaptador.
- Opciones de despliegue: PEFT con transformadores sobre Qwen3.5-9B; no se documentan otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| mofh6 (adaptador LoRA) | 43,3M LoRA sobre Qwen3.5-9B | no disponible | no disponible | sin benchmarks publicados | Hugging Face, 6 descargas |
| Qwen/Qwen3.5-9B (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otros adaptadores LoRA para extraccion cientifica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de la misma tarea documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo independiente: requiere descargar y ejecutar Qwen/Qwen3.5-9B como base.
- Solo debe usarse un adaptador a la vez; no esta documentada la combinacion de variantes.
- Uso muy limitado y sin validacion comunitaria: 6 descargas y 0 likes, sin benchmarks ni metricas de evaluacion publicadas.
- Licencia no especificada: no se puede confirmar si se permite uso comercial.
- Idiomas no declarados: previsiblemente centrado en ingles cientifico, pero no verificado.
- Entrenamiento con pensamiento desactivado: activar el modo de razonamiento puede degradar el formato de salida esperado.
- Conjuntos de entrenamiento muy pequenos (39–158 ejemplos): riesgo de sobreajuste y de que el rendimiento fuera de dominio de MOFs caiga drasticamente.
- Extraccion de fragmentos de texto: no valida la fidelidad del contenido extraido; se recomienda revision humana en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Willlzh/mofh6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador shot50: https://huggingface.co/Willlzh/mofh6/tree/main/shot50
- Adaptador shot99: https://huggingface.co/Willlzh/mofh6/tree/main/shot99
- Adaptador shot198: https://huggingface.co/Willlzh/mofh6/tree/main/shot198
