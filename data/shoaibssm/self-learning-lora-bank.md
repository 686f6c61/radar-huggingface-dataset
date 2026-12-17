# ShoaibSSM/self-learning-lora-bank

## Resumen

Self Learning LoRA research collection es un repositorio de adaptadores LoRA experimentales publicado por el usuario ShoaibSSM en Hugging Face, orientado a la investigacion en aprendizaje continuo (continual learning), enrutado de adaptadores (adapter routing), seleccion de curriculo y adaptacion con retroalimentacion diferida. No se trata de un modelo base, sino de una coleccion de checkpoints de adaptadores de bajo rango entrenados sobre distintos modelos subyacentes (incluidos Llama 3.1, Llama 3.2 y Qwen2.5 3B, segun la model card) que se cargan mediante la libreria PEFT sobre el modelo base correspondiente.

El repositorio ocupa 21,9 GB e incluye tanto pruebas intermedias como intentos fallidos, empaquetados en archivos comprimidos con zstd. El autor advierte explicitamente de que son artefactos de investigacion y no modelos validados para despliegue: no se proporcionan pesos base, peticiones ni respuestas en bruto. La relevancia actual reside en su uso como material de estudio para tecnicas de adaptacion modular y enrutado de adaptadores, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos causales de distinto tamano (Llama 3.1, Llama 3.2, Qwen2.5 3B, entre otros segun index.json) |
| Parametros totales | No disponible (depende del modelo base y del rango LoRA de cada adaptador) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en el repositorio; sujeta a las licencias de los modelos base (Meta Community License para Llama, Qwen Research License para Qwen2.5 3B) |
| Formato de pesos | Adaptadores PEFT (adapter_config.json + pesos) empaquetados en archivos tar con compresion zstd |

## Arquitectura y entrenamiento

La coleccion se compone de adaptadores LoRA de bajo rango cargados mediante `peft.PeftModel.from_pretrained` sobre modelos base identificados en el archivo `index.json`. Cada directorio de adaptador corresponde a un experimento concreto, identificado por nombre, condicion de entrenamiento y paso (step) en el que se registro. Los tags del repositorio indican lineas de investigacion en aprendizaje continuo, enrutado de adaptadores y seleccion de curriculo, con inclusion de retroalimentacion diferida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion de los datasets, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia propuesta de enrutado y seleccion de adaptadores. El autor indica que los checkpoints pueden degradar la precision o introducir salidas inseguras, y recomienda evaluarlos sobre datos disjuntos.

## Capacidades

- Generacion de texto y adaptacion de comportamiento mediante actualizaciones de bajo rango sobre el modelo base.
- Enrutado de adaptadores (adapter routing) para seleccionar especialistas segun la tarea o condicion.
- Aprendizaje continuo y adaptacion con retroalimentacion diferida (delayed feedback).
- Seleccion de curriculo durante el entrenamiento.
- Capacidades heredadas del modelo base correspondiente (Llama 3.1, Llama 3.2, Qwen2.5 3B), no documentadas de forma especifica para cada adaptador.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en aprendizaje continuo: los adaptadores permiten estudiar como se comporta un modelo base al aplicar actualizaciones LoRA sucesivas sin reentrenar los pesos completos, comparando condiciones de entrenamiento registradas en el nombre de cada directorio.
- Estudio de enrutado de adaptadores: el repositorio incluye especialistas y adaptadores agrupados, lo que permite experimentar con mecanismos de seleccion de adaptador por tarea o dominio.
- Analisis de curriculo de entrenamiento: los checkpoints por paso permiten trazar la evolucion del comportamiento a lo largo del entrenamiento y evaluar el efecto del orden de los datos.
- Reproduccion de experimentos fallidos: al incluir intentos no exitosos, sirve como referencia para analizar modos de fallo en adaptacion LoRA.
- Evaluacion de retroalimentacion diferida: util para disenar y probar pipelines donde la senal de recompensa llega con retraso respecto a la generacion.
- Base para prototipos de investigacion con PEFT: los scripts de carga con `PeftModel.from_pretrained` permiten integrar rapidamente los adaptadores en entornos de experimentacion con Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del modelo base y del adaptador seleccionado (el repositorio completo ocupa 21,9 GB en disco).
- GPU recomendadas: no disponibles; el modelo base Qwen2.5 3B puede ejecutarse en GPUs consumer de gama alta, mientras que los adaptadores sobre Llama 3.1 y Llama 3.2 requieren VRAM acorde al tamano del modelo base elegido.
- Cabe en GPU consumer: depende del modelo base; para Qwen2.5 3B es viable en GPUs con suficiente VRAM, para Llama 3.1/3.2 depende de la variante.
- Opciones de despliegue: carga mediante PEFT y Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La coleccion no es un modelo unitario comparable con alternativas de la misma categoria, sino un conjunto de adaptadores LoRA experimentales sobre modelos base distintos. Como referencia de los modelos base mencionados en la model card:

| Modelo base | Parametros | Contexto | Licencia |
|---|---|---|---|
| Llama 3.1 | No disponible en la informacion | No disponible en la informacion | Meta Community License |
| Llama 3.2 | No disponible en la informacion | No disponible en la informacion | Meta Community License |
| Qwen2.5 3B | 3B | No disponible en la informacion | Qwen Research License (no comercial) |

## Limitaciones y advertencias

- Artefactos de investigacion: el autor advierte explicitamente de que no son modelos validados para despliegue.
- Los checkpoints pueden degradar la precision o introducir salidas inseguras.
- Incluye intentos fallidos e intermedios, por lo que no todos los adaptadores son funcionales.
- No se proporcionan pesos base, peticiones ni respuestas en bruto.
- Restricciones de licencia: los adaptadores sobre Llama estan sujetos a la Meta Community License y a la Acceptable Use Policy; los de Qwen2.5 3B son solo para investigacion no comercial bajo la Qwen Research License. El repositorio no concede derechos sobre materiales upstream.
- El archivo `index.json` describe la coleccion planificada durante la subida; solo estan disponibles los archivos presentes en el listado.
- Debe emparejarse `adapter_config.json` con su modelo base exacto.
- Recomendacion del autor: evaluar sobre datos disjuntos antes de cualquier uso.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShoaibSSM/self-learning-lora-bank
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria Transformers: https://huggingface.co/docs/transformers
- Licencia de la comunidad de Meta Llama: https://llama.meta.com/llama3_1/license/
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
