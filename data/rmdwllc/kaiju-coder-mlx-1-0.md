# RMDWLLC/kaiju-coder-mlx-1.0

## Resumen

Kaiju-Coder MLX 1.0 es un ajuste fino (finetune) del modelo Qwen3.6-35B-A3B, desarrollado por RMDW (bajo la firma de Kiyomi) y publicado en Hugging Face bajo el identificador `RMDWLLC/kaiju-coder-mlx-1.0`. Se trata de un modelo de mezcla de expertos (MoE) orientado a tareas de negocio para pequenos emprendedores y autonomos: creacion de sitios web, integracion de pasarelas de pago como Stripe, generacion de facturas y propuestas, captacion de leads y flujos de CRM, ademas de automatizaciones ligeras. El modelo se distribuye en formato GGUF y esta pensado para ejecutarse en local mediante Ollama, LM Studio o llama.cpp, sin necesidad de claves de API ni envio de datos a servicios externos.

La arquitectura subyacente es `qwen3_5_moe`, con aproximadamente 35.900 millones de parametros totales y unos 3000 millones de parametros activos por token, lo que reduce el coste computacional por token aunque el conjunto completo de pesos debe residir en memoria. La model card indica que se trata de un modelo solo de texto, derivado del Qwen3.6-35B-A3B, con licencia Apache 2.0 y capacidades de tool calling y uso como agente.

Es relevante ahora porque ocupa un nicho poco cubierto: modelos locales con ajuste especifico para operaciones de negocio de una persona, con un enfasis explicito en que las URLs de imagenes generadas resuelvan correctamente (un problema recurrente en generacion de sitios web con modelos de texto). La version 1.0 referenciada en la ficha es la publicacion inicial; la model card describe la version 1.6 como la version actual, con correcciones en la generacion de imagenes y cuantizaciones adicionales en camino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mezcla de expertos, transformer) |
| Parametros totales | ~35,9 mil millones (35.9B) |
| Parametros activos | ~3 mil millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (~36,9 GB), Q5_K_M (~25 GB, proximamente), Q4_K_M (~21 GB, proximamente) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien se incluye adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) identificada como `qwen3_5_moe`. Cuenta con unos 35.900 millones de parametros totales y aproximadamente 3000 millones activos por token, lo que permite un coste de inferencia por token relativamente bajo en comparacion con modelos densos del mismo tamano total, aunque requiere memoria suficiente para alojar el conjunto completo de pesos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica mas destacada del ajuste es la correccion, a nivel de pesos, de la generacion de URLs de imagenes. Las versiones anteriores emitidan identificadores de fotos de stock inventados (por ejemplo, `images.unsplash.com/photo-<id>`) que no resolvian. La version 1.6 (y el enfoque descrito en la model card) hace que el modelo construya URLs a partir de fuentes basadas en patrones que resuelven para cualquier valor generado: `loremflickr.com/<w>/<h>/<keywords>` para fotos tematicas, `i.pravatar.cc/<size>?img=<n>` para avatares, `picsum.photos/seed/<seed>/<w>/<h>` para fotos estables genericas y SVG en linea para logos e iconos. El ajuste se distribuye tambien como adaptador LoRA para aplicar sobre el modelo base.

## Capacidades

- Generacion de texto y codigo orientado a tareas de negocio: sitios web, rutas de pago con Stripe, facturas, propuestas y flujos de captacion.
- Soporte de tool calling y function calling, con integracion en flujos de agente.
- Capacidad de razonamiento multi-paso para tareas de agente (se recomienda desactivar la salida de razonamiento en produccion de cara al cliente mediante `think:false`).
- Generacion de sitios web con imagenes que resuelven correctamente mediante URLs basadas en patrones (loremflickr, pravatar, picsum, SVG en linea).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Modelo de chat/instruct; la model card advierte de que puede emitir andamiaje vacio de etiquetas think si no se desactiva el modo de razonamiento.
- No dispone de capacidades de vision ni audio (modelo solo de texto).

## Casos de uso

- Creacion de sitios web para pequenos negocios: el modelo genera landing pages completas con CTAs y URLs de imagenes funcionales, adecuado para autonomos que necesitan una presencia web rapida sin depender de un desarrollador.
- Integracion de pagos con Stripe: puede escribir rutas de Checkout para depositos o pagos concretos (por ejemplo, un deposito de 250 dolares), integrandose en el backend de una pequena tienda.
- Generacion de facturas y propuestas comerciales: redacta documentos con estructura y contenido adaptados a un negocio unipersonal, reduciendo el tiempo administrativo.
- Captacion de leads y flujos de CRM: construye formularios de intake y pequenas automatizaciones para registrar y clasificar contactos.
- Automatizaciones de negocio ligeras: el soporte de tool calling permite conectar el modelo a APIs internas y orquestar tareas repetitivas en local.
- Asistente de codigo para emprendedores: ayuda a escribir y depurar scripts de negocio (por ejemplo, envio de correos, gestion de pedidos) manteniendo los datos en la maquina del usuario.
- Despliegue en local con privacidad: al ejecutarse con Ollama, LM Studio o llama.cpp y no requerir API key, es adecuado para negocios que manejan datos sensibles de clientes y no quieren enviarlos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~40 GB para Q8_0 (~36,9 GB en disco), ~28 GB para Q5_K_M (~25 GB en disco) y ~24 GB para Q4_K_M (~21 GB en disco). Las cifras de RAM son estimaciones del conjunto de trabajo segun la model card.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano de los pesos, se requiere hardware con al menos ~24-40 GB de memoria segun cuantizacion.
- Compatibilidad con GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M (proximamente) son las mas viables en GPUs de consumo con 24 GB; la Q8_0 requiere ~40 GB y probablemente no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: Ollama, LM Studio y llama.cpp (`llama-server -m ... --jinja`). Tambien existe una API alojada compatible con OpenAI en api.rmdw.ai (29 dolares al mes, sin medidor de tokens).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kaiju-Coder MLX 1.0 | ~35,9B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (GGUF) | Finetune de negocio sobre Qwen3.6-35B-A3B, solo texto, ingles |
| Qwen3.6-35B-A3B (base) | ~35,9B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista del que deriva Kaiju-Coder |
| Modelos densos de ~30B (categoria general) | ~30B | variable | variable | variable | Mayor coste por token al no ser MoE; comparacion no disponible en detalle |

La informacion proporcionada no incluye datos de rendimiento que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho: la model card lo describe explicitamente como un modelo de negocio acotado, no como un coder generalista de frontera; su rendimiento fuera de ese dominio puede ser inferior al de modelos generales.
- Solo texto e ingles: los metadatos indican un unico idioma (en) y no dispone de vision ni audio.
- Riesgo de alucinacion: aunque la version 1.6 corrige la generacion de URLs de imagenes, el modelo sigue siendo un modelo de lenguaje y puede inventar datos, identificadores o contenido en otros contextos.
- Salida de razonamiento: puede emitir andamiaje vacio de etiquetas think si no se desactiva el modo de razonamiento; la model card recomienda `think:false` para salidas visibles al cliente.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que limita la planificacion de casos con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero la model card remite a la seccion de limitaciones antes de confiar en el modelo en produccion.
- Distribucion: la model card indica que las nuevas versiones se publican en el RMDW Model Vault (rmdw.ai) con suscripcion de 200 dolares al ano, mientras que Hugging Face queda como archivo publico.
- Cuantizaciones reducidas: Q5_K_M y Q4_K_M estan marcadas como "proximamente" en la informacion disponible, por lo que la unica cuantizacion verificada es Q8_0.

## Enlaces

- Hugging Face: https://huggingface.co/RMDWLLC/kaiju-coder-mlx-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- RMDW Model Vault: https://rmdw.ai
- API alojada compatible con OpenAI: https://api.rmdw.ai
