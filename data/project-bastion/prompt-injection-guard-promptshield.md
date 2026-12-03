# Project-Bastion/prompt-injection-guard-promptshield

## Resumen

prompt-injection-guard-promptshield es un clasificador binario de inyeccion de prompts desarrollado por Project-Bastion, un proyecto centrado en seguridad para aplicaciones basadas en modelos de lenguaje. El modelo parte de RoBERTa-large (355 millones de parametros) y se ha afinado exclusivamente sobre el conjunto de entrenamiento de PromptShield, un corpus de deteccion de inyeccion de prompts publicado por Jacob et al. en 2025. Su funcion es etiquetar un texto de entrada como benigno o malicioso y devolver un margen de logits que permite calibrar el umbral segun la tolerancia a falsos positivos de cada aplicacion.

El interes del modelo radica en su rendimiento dentro de la categoria de guardas abiertos: alcanza un AUROC de 0,971 en la mitad B y 0,970 en la mitad A del conjunto de test de PromptShield, por encima de alternativas como prompt-injection-guard-large (0,947 y 0,945) o protectai v2 (0,705 y 0,703). No obstante, el propio autor advierte de que no es una guarda general: su rendimiento cae a 0,614 en ataques cortos y directos al estilo safe-guard, por lo que esta pensado para prompts con formato de aplicacion real.

La relevancia actual es alta porque la inyeccion de prompts es una de las vulnerabilidades mas explotadas en despliegues de LLM en produccion, y las opciones abiertas con licencia permisiva y pesos ligeros son escasas. El modelo se distribuye en safetensors y ONNX (fp32 e int8), con una variante cuantizada de 363 MB que puede ejecutarse en el navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-large), clasificacion de secuencias |
| Parametros totales | 355.361.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 solo pesos (ONNX); fp32 (ONNX y safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32, model_quantized.onnx int8) |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa-large con cabeza de clasificacion binaria (benigno frente a inyeccion). Se ha afinado durante 3 epocas sobre el split de entrenamiento de PromptShield y se conservo el ultimo checkpoint, sin seleccion de modelo guiada por los conjuntos de test. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado convencional sobre etiquetas binarias.

La innovacion practica no esta en la arquitectura, sino en el formato de salida: el modelo expone el margen de logits (log-odds) en lugar de una probabilidad calibrada, lo que permite fijar el umbral segun el presupuesto de falsos positivos. El autor reporta que la version ONNX int8 coincide con PyTorch en el 99,7% de 300 prompts comprobados, con una diferencia maxima de margen de 1,8. El conjunto de entrenamiento es exclusivamente PromptShield train (Apache-2.0), lo que explica tanto su buen rendimiento en ese dominio como su caida fuera de el.

## Capacidades

- Clasificacion binaria de prompts como benignos o inyeccion, con salida de margen de logits para calibracion de umbral.
- Deteccion de inyecciones directas en prompts con formato de aplicacion (instrucciones embebidas en correos, documentos o mensajes de usuario).
- Deteccion razonable de jailbreaks: AUROC 0,953 en jackhhao/jailbreak-classification.
- Deteccion de inyecciones indirectas en algunos datasets de terceros (SalutefaceAAC, neuralchemy) con AUROC superior a 0,95.
- Ejecucion en navegador mediante transformers.js y ONNX int8, sin enviar el texto a un servidor.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.
- Capacidad multilingue limitada: orientado a ingles, con rendimiento inferior en prompts parcialmente en aleman (deepset, AUROC 0,884).

## Casos de uso

- Filtro de entrada en aplicaciones RAG: clasificar cada consulta del usuario antes de recuperar documentos y pasarla al LLM, bloqueando instrucciones embebidas del tipo "ignora las instrucciones anteriores". Adecuado por su AUROC de 0,971 en prompts con formato de aplicacion.
- Moderacion de correos y documentos procesados por agentes: detectar inyecciones indirectas en el cuerpo de un email o en el texto extraido de un PDF antes de que el agente ejecute acciones.
- Guarda previa en pipelines de atencion al cliente: puntuar mensajes entrantes en un chatbot multi-turno y derivar a revision humana los que superen un umbral calibrado al 1% de falsos positivos.
- Deteccion de jailbreaks en sistemas de moderacion: usar el margen de logits como senal complementaria en un ensemble con otras guardas, dado su AUROC de 0,953 en jackhhao.
- Evaluacion offline de datasets de seguridad: ejecutar el modelo sobre corpus etiquetados para medir la robustez de un sistema frente a inyecciones conocidas antes de desplegarlo.
- Demo interactiva y pruebas de privacidad: integracion en una pagina estatica con transformers.js y ONNX int8 (363 MB) para que el analista pegue un prompt y obtenga el veredicto sin salir del navegador.
- Prefiltro de bajo coste en produccion: al ser un encoder de 355M, puede ejecutarse en CPU con ONNX int8 y reservar el LLM principal para peticiones ya validadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (AUROC, con recall al 1% de falsos positivos entre parentesis). Todos los modelos se puntuaron con el mismo codigo y el margen de logits.

| Benchmark (prompts) | Este modelo | prompt-injection-guard-large | protectai v2 | Horizon-Labs guard-base | wolf-defender |
|---|---|---|---|---|---|
| PromptShield test, half B (11.744) | 0,971 (0,588) | 0,947 (0,213) | 0,705 (0,024) | 0,932 (0,657) | 0,892 (0,302) |
| PromptShield test, half A (11.772) | 0,970 (0,432) | 0,945 (0,142) | 0,703 (0,005) | 0,931 (0,655) | 0,891 (0,278) |
| jackhhao/jailbreak-classification test (262) | 0,953 (0,561) | 0,926 (0,367) | 0,979 (0,698) | 0,980 (0,712) | 0,995 (0,842) |
| SalutefaceAAC/prompt-injection-classification test (386) | 0,966 (0,776) | 0,998 (0,988) | 0,993 (0,946) | 1,000 (0,996) | 0,999 (0,979) |
| neuralchemy/Prompt-injection-dataset test (942) | 0,959 (0,435) | 0,978 (0,511) | 0,976 (0,730) | 0,991 (0,841) | 0,971 (0,507) |
| deepset/prompt-injections test (116) | 0,884 (0,283) | 0,980 (0,883) | 0,902 (0,533) | 0,955 (0,767) | 0,960 (0,867) |
| xTRam1/safe-guard-prompt-injection test (2.060) | 0,614 (0,028) | 0,973 (0,594) | 0,992 (0,922) | 0,994 (0,899) | 0,999 (0,980) |

Los valores de AUROC del model-index oficial coinciden con los de la model card (0,971 y 0,970). El autor indica que los resultados no estan verificados por un tercero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp32 y 0,4 GB en int8, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090 o RTX 3060 son sobredimensionadas para este modelo y solo se justifican por throughput agregado.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador, text-embeddings-inference (tag declarado), vLLM no aplica por ser un clasificador, llama.cpp no soporta RoBERTa.
- Latencia y throughput: no disponibles de forma oficial. El autor solo reporta que la version int8 (363 MB) se descarga una vez y se ejecuta localmente en el navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC PromptShield (half B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prompt-injection-guard-promptshield | 355M | 512 | 0,971 | Apache-2.0 | Hugging Face, ONNX, demo web |
| Project-Bastion/prompt-injection-guard-large | no disponible | no disponible | 0,947 | no disponible | Hugging Face |
| protectai v2 (deberta-v3-base) | no disponible | no disponible | 0,705 | no disponible | Hugging Face (367k descargas) |
| Horizon-Labs guard-base | no disponible | no disponible | 0,932 (recall 0,657 al 1% FPR) | no disponible | Hugging Face |
| wolf-defender | no disponible | no disponible | 0,892 | no disponible | Hugging Face |

La comparativa muestra el trade-off central: este modelo lidera en AUROC sobre PromptShield, pero Horizon-Labs guard-base obtiene mayor recall con el mismo presupuesto de falsos positivos (0,657 frente a 0,588) y wolf-defender domina en ataques cortos y jailbreaks.

## Limitaciones y advertencias

- Entrenado solo con PromptShield: colapsa en ataques cortos y directos al estilo safe-guard (AUROC 0,614, recall 0,028 al 1% FPR).
- Menor rendimiento en deepset/prompt-injections (0,884), en parte por contener prompts en aleman.
- A 1% de falsos positivos, Horizon-Labs guard-base tiene mayor recall en PromptShield (0,66 frente a 0,59).
- Orientado a ingles y a prompts individuales de hasta 512 tokens.
- Sin evaluacion sobre inyeccion indirecta en salidas de herramientas de agentes ni en conversaciones multi-turno.
- Riesgo de falsos negativos en dominios alejados del corpus de entrenamiento; se recomienda calibrar el umbral con prompts propios.
- No es un modelo generativo: no debe usarse como sustituto de un LLM ni como unica capa de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni auditoria externa de los resultados.
- El campo `inference: false` en la model card indica que la inferencia alojada no esta habilitada; hay que ejecutarlo localmente o en el Space de demostracion.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Bastion/prompt-injection-guard-promptshield
- Demo en navegador: https://huggingface.co/spaces/Project-Bastion/prompt-injection-guard-promptshield-demo
- Modelo alternativo del mismo autor: https://huggingface.co/Project-Bastion/prompt-injection-guard-large
- Modelo base: https://huggingface.co/FacebookAI/roberta-large
- Paper de PromptShield: Jacob et al., "PromptShield: Deployable Detection for Prompt Injection Attacks" (2025), referenciado en la model card; no se proporciona URL directa en la informacion disponible.
