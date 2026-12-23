# rydeZHADE/Vyrex-Hyperion-3

## Resumen

Vyrex Hyperion 3 es un adaptador LoRA de tipo PEFT entrenado mediante QLoRA sobre el modelo base Qwen/Qwen3-1.7B-Base, un transformer causal decoder-only de 1.700 millones de parametros con 28 capas y atencion grouped-query (16 cabezas de consulta y 8 de clave/valor). Lo publica el usuario rydeZHADE (autor declarado: Suborno Roy Chowdhury) como repositorio independiente de 0,1 GB que contiene unicamente los pesos del adaptador (`adapter_model.safetensors`) y los ficheros de tokenizer y plantilla de chat, no los pesos completos del modelo base.

El adaptador se entrena con rango LoRA 16, alpha 32, dropout 0,05 y cuantizacion 4-bit NF4 con doble cuantizacion sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Su proposito declarado es experimental y educativo: conversacion general, explicaciones tecnicas y asistencia de programacion en un modelo pequeno. Es relevante como ejemplo de flujo QLoRA completo y de despliegue ligero, pero no como modelo de produccion: no hay benchmarks publicados, la licencia del adaptador no esta declarada en la model card y el propio autor advierte de que no se ha demostrado que supere a su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (heredada de Qwen3-1.7B-Base); adaptador PEFT LoRA sobre ella |
| Parametros totales | 1.700 millones en el modelo base; el adaptador LoRA no declara su numero de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion (QLoRA); pesos del adaptador en safetensors; el demo publico carga el base en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 en los metadatos de Hugging Face; la model card indica que no se declara licencia en el texto |
| Formato de pesos | Safetensors (`adapter_model.safetensors`), formato PEFT/LoRA; requiere cargar el base Qwen/Qwen3-1.7B-Base y adjuntar el adaptador |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B-Base es un transformer causal decoder-only con 28 capas y atencion grouped-query de 16 cabezas de consulta y 8 cabezas de clave/valor. Sobre el se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 en los siete modulos lineales habituales de atencion y MLP. El entrenamiento se realizo con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion para el base y computo en BF16 para el adaptador.

El registro de entrenamiento del proyecto documenta una ejecucion QLoRA V3 de 2 epocas y 806 pasos totales, con una perdida de validacion final de aproximadamente 1,3671. El dataset se identifica como `vyrex_v3_sft`, sin que se documenten su composicion, procedencia ni licencia. No se menciona uso de RLHF ni DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El proyecto incluye un controlador de generacion en Python para parada por limite de frase y gestion de repeticiones, pero es codigo de aplicacion y no forma parte de los pesos del adaptador.

## Capacidades

- Generacion de texto conversacional en ingles (idioma declarado implicitamente por la model card, sin lista oficial de idiomas).
- Explicaciones tecnicas y asistencia de programacion a nivel basico, segun el uso previsto declarado por el autor.
- Carga como adaptador PEFT sobre Qwen/Qwen3-1.7B-Base mediante la libreria `peft`.
- Soporte de plantilla de chat incluida en el repositorio.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion educativa con QLoRA y PEFT: el repositorio sirve para estudiar como se publica y se carga un adaptador LoRA sobre un base de 1.7B, con configuracion de rango, alpha y modulos objetivo documentada.
- Prototipado de chatbots conversacionales ligeros: el adaptador se puede montar sobre el base en BF16 en una GPU de consumo para probar flujos de chat con plantilla de chat propia.
- Asistencia de programacion en entornos de bajo presupuesto: con 1.7B de parametros y cuantizacion 4-bit del base, cabe en GPUs de 8 GB o menos para tareas de autocompletado y explicacion de fragmentos de codigo.
- Evaluacion comparativa de tecnicas de fine-tuning: el registro de 2 epocas, 806 pasos y perdida de validacion de 1,3671 permite reproducir y contrastar experimentos QLoRA con otros rangos y datasets.
- Investigacion sobre controladores de generacion: el proyecto separa el adaptador del controlador Python de parada por frase y repeticiones, util para estudiar el impacto del post-procesado en la calidad percibida.
- Docencia y talleres de IA open source: el tamano de 0,1 GB del adaptador y la disponibilidad del codigo fuente en GitHub facilitan su distribucion en entornos formativos.
- Integracion en demos de Hugging Face Spaces: el autor publica un Space de demostracion que carga el base en BF16 y aplica logica de aplicacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion final de aproximadamente 1,3671 en la ejecucion de entrenamiento QLoRA V3 (2 epocas, 806 pasos), que el propio autor advierte que no debe interpretarse como una puntuacion de capacidad general ni compararse con otros modelos sin conocer dataset y protocolo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con el base en BF16, en torno a 3,4 GB solo para pesos mas overhead de activaciones y KV cache; con el base cuantizado a 4-bit, aproximadamente 1-1,5 GB de pesos mas overhead. No hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para BF16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en GPUs de 6-8 GB con cuantizacion del base; el adaptador en si ocupa decenas de MB.
- Opciones de despliegue: carga con `peft` sobre Transformers; el base puede servirse con vLLM o TGI y el adaptador LoRA aplicarse en tiempo de inferencia si la version lo soporta; para llama.cpp u Ollama seria necesario fusionar el adaptador con el base y convertir a GGUF, paso no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyrex Hyperion 3 (adaptador sobre Qwen3-1.7B-Base) | 1.7B en el base; adaptador LoRA de rango 16 | no disponible | sin benchmarks; perdida de validacion 1,3671 en entrenamiento | apache-2.0 en metadatos, no declarada en la model card | Hugging Face (18 descargas, 0 likes) y GitHub |
| Qwen/Qwen3-1.7B-Base | 1.7B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3-1.7B | 1.7B en el base | depende del base | habitualmente sin benchmarks | variable segun autor | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas concretas; el propio autor indica que el modelo no ha demostrado superar a su base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tuning sobre un base pequeno y un dataset `vyrex_v3_sft` sin descripcion, los sesgos del base y del dataset no se pueden evaluar.
- Riesgo de alucinacion: alto por el tamano de 1.7B y por la ausencia de evaluacion; el autor recomienda verificar de forma independiente cualquier salida factual, matematica o de codigo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el seguimiento de instrucciones y el recuerdo multi-turno pueden variar segun el prompt y la longitud de la conversacion.
- Restricciones de licencia: los metadatos indican apache-2.0, pero la model card afirma que no se declara licencia; antes de uso comercial hay que verificar la licencia del base Qwen3-1.7B-Base y de todos los datasets usados en el fine-tuning, cuya procedencia no esta documentada.
- El repositorio no contiene los pesos completos del base: es imprescindible descargar Qwen/Qwen3-1.7B-Base y cargar el adaptador con PEFT.
- El demo publico incluye logica de aplicacion (aritmetica determinista y hechos de configuracion VYREX) que no reside en los pesos del adaptador; no debe atribuirse al modelo.
- La cuantizacion 4-bit NF4 se uso solo en entrenamiento; el demo publico infiere en BF16, por lo que el comportamiento en 4-bit no esta validado.
- Repositorio con muy baja adopcion (18 descargas, 0 likes) y sin evaluacion externa: no es adecuado para produccion sin una bateria de pruebas propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rydeZHADE/Vyrex-Hyperion-3
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio fuente en GitHub: https://github.com/subornoroychowdhury7-afk/Vyrex-AI
- Repositorio del autor en Hugging Face: https://huggingface.co/subornoroychowdhury7-afk/vyrex-hyperion-3
- Demo publico: https://huggingface.co/spaces/subornoroychowdhury7-afk/vyrex-hyperion-3-demo
