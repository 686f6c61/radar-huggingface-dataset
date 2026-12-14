# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Qwen3.5-9B-Base es un modelo de lenguaje de tipo base (preentrenado, sin ajuste conversacional) desarrollado por el equipo Qwen de Alibaba. Forma parte de la familia Qwen3.5, que introduce una arquitectura hibrida que combina Gated Delta Networks con mezcla de expertos dispersa (MoE), asi como un entrenamiento de fusion temprana multimodal que unifica vision y lenguaje. El modelo cuenta con 9.197.093.888 parametros totales y esta disenado para tareas de continuacion de texto, ajuste fino e investigacion, no para interaccion directa.

La ficha que nos ocupa, Xylolabs/Qwen3.5-9B-Base-GGUF, es una conversion a formato GGUF realizada por Xylolabs para su uso con llama.cpp. Incluye una cuantizacion Q4_K_M de 5,780 GB y proyectores multimodales (mmproj) en BF16 y Q8_0, lo que permite ejecutar el modelo en hardware de consumo con soporte de entrada visual. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos derivados.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 9B parametros con capacidades multimodales y un contexto de 32K tokens en GPUs de consumo como la RTX 4090, manteniendo una fidelidad respecto a los pesos BF16 originales del 92,3% en top-1 segun las metricas del autor de la cuantizacion. Es una opcion practica para experimentacion local, prototipado rapido y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated Delta Networks y mezcla de expertos dispersa (MoE), fusion temprana vision-lenguaje |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens (segun tabla de hardware del autor de la cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (pesos principales); mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko (segun metadatos del repositorio); la model card original de Qwen3.5 menciona 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida que combina Gated Delta Networks con mezcla de expertos dispersa. Esta combinacion busca alto rendimiento de inferencia con baja latencia y coste reducido. Ademas, integra un entrenamiento de fusion temprana sobre tokens multimodales, lo que permite paridad cross-generacional con Qwen3 y supera a los modelos Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual. La familia Qwen3.5 tambien se ha entrenado con aprendizaje por refuerzo escalado a entornos de millones de agentes con distribuciones de tareas progresivamente complejas.

No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card original menciona que los tokens de control (etiquetas im_start e im_end) fueron entrenados para permitir ajuste fino eficiente tipo LoRA con la plantilla de chat oficial, lo que reduce la necesidad de reentrenar embeddings. La cuantizacion GGUF de Xylolabs omite el codificador de vision en los pesos principales, pero proporciona proyectores multimodales separados para recuperar la capacidad visual.

## Capacidades

- Generacion de texto y continuacion de secuencias: el modelo es de tipo base, por lo que su funcion principal es completar texto a partir de un prefijo.
- Razonamiento y matematicas: la familia Qwen3.5 declara mejoras en razonamiento y codigo respecto a generaciones anteriores.
- Generacion de codigo: incluido en las capacidades destacadas de la familia Qwen3.5.
- Vision: soportada mediante los proyectores mmproj incluidos (BF16 y Q8_0), que permiten entrada de imagenes con llama-mtmd-cli.
- Capacidades de agente y razonamiento multi-paso: la familia Qwen3.5 se entrena con RL escalado en entornos de agentes.
- Soporte multilingue: los metadatos del repositorio listan en y ko; la model card original de Qwen3.5 menciona 201 idiomas y dialectos.
- Tool calling / function calling: no confirmado explicitamente para este modelo base en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Continuacion de texto y generacion de documentos: el modelo acepta un prefijo en prompt.txt y lo continua mediante llama-completion, lo que lo hace adecuado para generar borradores, articulos o documentacion tecnica a partir de una introduccion.
- Ajuste fino con LoRA: al ser un modelo base con tokens de control entrenados para PEFT, se puede adaptar a dominios especificos (legal, medico, financiero) con LoRA sin reentrenar embeddings, gracias a la plantilla de chat oficial.
- Experimentacion en investigacion: su licencia Apache 2.0 y su formato GGUF permiten reproducir experimentos de in-context learning y evaluacion de arquitecturas hibridas en hardware asequible.
- Prototipado de aplicaciones multimodales: con los proyectores mmproj, se puede construir un prototipo de descripcion de imagenes o respuesta a preguntas visuales usando llama-mtmd-cli en una RTX 4090 con 24 GB.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M de 5,8 GB cabe en GPUs de consumo y en sistemas con memoria unificada como Mac Studio o DGX Spark, lo que permite servir el modelo en local sin infraestructura cloud.
- Generacion de codigo asistida en local: integrado en editores o pipelines mediante llama.cpp, el modelo puede completar fragmentos de codigo o generar funciones a partir de docstrings, manteniendo los datos en la maquina del desarrollador.
- Educacion y divulgacion: al ejecutarse en hardware de consumo, sirve para demostraciones docentes de tecnicas de cuantizacion, arquitecturas MoE hibridas y evaluacion de fidelidad de cuantizaciones.

## Benchmarks y rendimiento

La model card de la cuantizacion proporciona metricas de fidelidad respecto a los pesos BF16 del modelo en WikiText-2, evaluadas con llama.cpp:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 5,780 GB | 0,024531 | 92,309% | 0,027924 | 92,255% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB para los pesos Q4_K_M, mas memoria adicional para el contexto (32K tokens) y el proyector multimodal si se usa (0,922 GB en BF16 o 0,624 GB en Q8_0).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con contexto de 32K. Tambien en sistemas de memoria unificada como DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (llama-completion para texto, llama-mtmd-cli para multimodal). El modelo base original es compatible con Hugging Face Transformers, vLLM y SGLang, aunque la version GGUF esta pensada para llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Qwen3.5-9B-Base (original) | 9,2B | no disponible | Apache 2.0 | safetensors | Pesos completos, compatible con Transformers, vLLM y SGLang |
| Xylolabs Qwen3.5-9B-Base-GGUF (este) | 9,2B | 32K | Apache 2.0 | GGUF Q4_K_M | Cuantizado para llama.cpp, incluye mmproj multimodal |
| Qwen3-VL (familia) | no disponible | no disponible | no disponible | no disponible | Referencia comparativa citada en la model card original; Qwen3.5 la supera en razonamiento, codigo, agentes y vision |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para conversacion: no debe usarse para interaccion directa sin ajuste fino o sin una plantilla de prompt adecuada.
- Riesgo de alucinacion: como todo modelo de lenguaje preentrenado, puede generar contenido facticamente incorrecto, especialmente en tareas de conocimiento especifico.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los sesgos de los datos de entrenamiento del modelo base.
- Limitaciones de idioma: los metadatos del repositorio solo listan en y ko, aunque la model card original menciona 201 idiomas. El rendimiento real en castellano no esta verificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y citar la release original de Qwen3.5-9B-Base.
- Caveat de produccion: la cuantizacion Q4_K_M introduce una divergencia del 7,7% en top-1 respecto a BF16; para tareas sensibles a la precision puede ser preferible usar los pesos originales en safetensors.
- El codificador de vision se omite en los pesos principales; para uso multimodal es imprescindible cargar el archivo mmproj correspondiente.
- La version de llama.cpp necesaria es la build enlazada en la model card o posterior; versiones anteriores pueden no soportar la arquitectura.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card original (version fijada): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
