# ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4

## Resumen
Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4 es la version cuantizada a 4 bits (NVFP4) del checkpoint ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1, un modelo derivado de la familia Qwen3.8 con 27,78 B de parametros. Esta afinado para atencion al cliente en coreano en el ambito de pequenos negocios (intenciones y slots de pedidos). El autor es ThakiCloud, y la licencia declarada en el repositorio es Apache 2.0.

El problema que aborda es el de sistemas de atencion al cliente y gestion de pedidos para comercios coreanos: el modelo clasifica intencion y extrae slots que despues deben renderizarse en codigo a partir de los datos del perfil de la tienda. Con este build NVFP4 los pesos pasan de unos 55,6 GB a 22,88 GB (6,59 bits por peso sobre 27,78 B), lo que permite servir el modelo en una unica GPU Blackwell (B200 y similares).

La relevancia practica es la de un despliegue 4-bit verificado frente al original BF16: segun la model card, la tasa de resolucion baja 0,9 pp en el conjunto IID (0,708 frente a 0,700) y la diferencia en el conjunto Hard queda dentro del intervalo estadistico. Es un modelo de pipeline image-text-to-text y text-generation, con ventana de servicio de 8.192 tokens en la evaluacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5), con proyecciones de atencion FP8, MLP en NVFP4, torre de vision, lm_head, embeddings y cabeza de prediccion multi-token en BF16 |
| Parametros totales | 27,78 B (segun la model card, sobre el checkpoint original) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la configuracion de evaluacion (--max-model-len 8192); maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones, solo capas MLP) con GPTQ de llm-compressor; FP8 en self_attn y linear_attn; BF16 en embeddings, lm_head, torre de vision y cabeza de prediccion multi-token; formato compressed-tensors de precision mixta |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors (22.879.027.496 bytes, 22,88 GB) |

## Arquitectura y entrenamiento
El modelo parte de una base de la familia Qwen3.8 (etiqueta qwen3_5 en el repositorio del modelo) con 27,78 B de parametros e incluye torre de vision y una cabeza de prediccion multi-token, lo que explica la etiqueta image-text-to-text junto a text-generation. La cuantizacion se aplica de forma selectiva: solo las capas MLP pasan a NVFP4 (pesos y activaciones), las proyecciones de atencion (self_attn y linear_attn) se mantienen en FP8 y los componentes mas sensibles (embeddings, lm_head, torre de vision y cabeza de prediccion multi-token) siguen en BF16. Esto da un promedio de 6,59 bits por peso, coherente con que el repositorio ocupe 22,88 GB.

La receta de cuantizacion es GPTQ de llm-compressor con calibracion sobre 1.024 muestras de texto general de 2.048 tokens cada una, sin datos del servicio de tienda en la calibracion. El modelo original se entreno con el dataset de AI Hub «소상공인 고객 주문 질의-응답 텍스트» (AI Hub 102), financiado por el Ministerio de Ciencia y TIC y con apoyo de la NIA; ese dataset no se redistribuye ni se incluye en este repositorio. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y clasificacion de intencion en coreano para consultas y pedidos de clientes de pequenos comercios.
- Extraccion de slots (entidades de pedido, parametros de la consulta) pensada para ser renderizada por codigo, no para enviar texto libre al cliente.
- Capacidad multimodal de entrada de imagen y texto (pipeline image-text-to-text), en principio por la torre de vision presente en el checkpoint.
- Conversacion multi-turno en el contexto de atencion al cliente.
- Modo de razonamiento opcional gestionado con etiquetas think y el parametro chat_template_kwargs={"enable_thinking": false} en la configuracion de servicio.
- Compatible con endpoints (etiqueta endpoints_compatible) y con vLLM en formato compressed-tensors.
- No hay en la informacion disponible datos sobre soporte de function calling, uso como agente, capacidades de audio ni cobertura multilingue fuera del coreano.

## Casos de uso
- Atencion al cliente de pequenos comercios: el modelo recibe la consulta del cliente en coreano, devuelve intencion y slots y el codigo construye la respuesta a partir del perfil de la tienda. Es el escenario para el que se afinó y el evaluado en la model card.
- Gestion de pedidos por chat: extraccion de items, cantidades y modificaciones en pedidos repetidos, integrable en un backend de pedidos siempre que la generacion final de texto se haga fuera del modelo.
- Clasificacion de intenciones en bandejas de entrada: enrutar consultas a colas humanas o automaticas segun la intencion detectada, con umbrales de confianza del clasificador.
- Asistente interno para dependientes: extraer slots de una conversacion y mostrar confirmaciones en pantalla generadas por plantilla y datos de la tienda.
- Evaluacion de sistemas de QA de servicio: uso como componente en pipelines ofline para medir tasas de resolucion sobre conjuntos IID y Hard, replicando la configuracion de evaluacion publicada.
- Despliegue en hardware Blackwell: el formato NVFP4 permite servir el modelo en una sola GPU B200 con kernels nativos, reduciendo de ~55,6 GB a ~22,9 GB la huella de pesos para entornos con VRAM limitada.
- Analisis multiservicio por lote en coreano: procesamiento de conversaciones de tienda almacenadas para extraer intenciones y slots agregados, con la precaucion de no publicar el texto generado tal cual.

## Benchmarks y rendimiento
Resultados publicados en la model card (rule compiler aplicado, prompt v1.2):

| Metrica | Modelo base | Original BF16 | Este modelo (NVFP4) |
|---|---|---|---|
| Tasa de resolucion, IID 6.000 items | 0,609 | 0,708 | 0,700 |
| Tasa de resolucion, Hard 600 items | 0,473 | 0,557 | 0,550 |
| Hechos no soportados | 0 | 0 | 0 |

Diferencias reportadas frente al modelo base: +9,1 pp en IID y +7,7 pp en Hard. Frente al original BF16: -0,9 pp en IID (intervalo -1,4 a -0,4) y -0,7 pp en Hard dentro del intervalo (-2,2 a +0,9). El BF16 original se midio en H200 y este modelo en B200, por lo que las diferencias incluyen un efecto de hardware; en una medicion lado a lado en la misma B200 con 400 items de calibracion, BF16 dio 0,698 y NVFP4 0,713. La variabilidad entre dos ejecuciones de la misma receta de cuantizacion no se midio. Las tablas de capacidad general y seguridad estan en la model card original en BF16.

## Requisitos de hardware
- Peso de los archivos: 22,88 GB (22.879.027.496 bytes), 6,59 bits por peso sobre 27,78 B. No se debe inferir VRAM a partir del recuento de parametros sin verificar.
- GPU objetivo: una unica GPU Blackwell (B200 y similares), donde corren los kernels nativos NVFP4.
- Compatibilidad consumer: no disponible en la informacion proporcionada; el soporte nativo de NVFP4 se limita a la generacion Blackwell.
- Despliegue: vLLM 0.28 con el formato compressed-tensors tal cual, con --max-model-len 8192, decodificacion greedy y chat_template_kwargs={"enable_thinking": false}.
- Latencia y throughput: no disponibles.
- Ejecucion en H200 y Mercurio: la model card indica que el original BF16 se midio en H200, pero no detalla opciones de despliegue alternativas para el build NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1 (BF16) | 27,78 B | 8.192 en evaluacion | IID 0,708; Hard 0,557 | Apache 2.0 | Hugging Face, ~55,6 GB |
| Este modelo (NVFP4) | 27,78 B | 8.192 en evaluacion | IID 0,700; Hard 0,550 | Apache 2.0 | Hugging Face, 22,88 GB |
| Modelo base de referencia de la card | no disponible | no disponible | IID 0,609; Hard 0,473 | no disponible | no disponible |no disponible |
| Alternativas de la misma categoria (QA coreano de pymes) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible comparaciones con modelos de terceros de tamano o tarea equivalentes.

## Limitaciones y advertencias
- Advertencia explicita de la model card: no enviar directamente a los clientes frases generadas por el modelo. Los numeros asumen que solo se toman intencion y slots del modelo y que la frase se construye en codigo con los valores del perfil de la tienda.
- El modelo esta afinado exclusivamente en coreano (idioma declarado: ko); el comportamiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado de forma general; la metrica de "hechos no soportados" es 0 en la evaluacion publicada, pero depende del compilador de reglas y del prompt v1.2.
- La cuantizacion NVFP4 reduceprecision en MLP y FP8 en atencion; se observa una perdida de 0,9 pp en IID frente al BF16, aunque las diferencias de hardware (B200 frente a H200) estan mezcladas en la comparacion.
- No se midio el suelo de ruido de reconstruccion entre dos ejecuciones de la misma receta de cuantizacion.
- El dataset de entrenamiento (AI Hub 102) no es redistribuible y no se incluye; cualquier uso derivado debe respetar las condiciones de AI Hub.
- Licencia Apache 2.0 declarada en el repositorio, aunque la procedencia de datos de terceros puede anadir restricciones adicionales no detalladas en la model card.
- Soporte limitado a kernels NVFP4 nativos en Blackwell; en otras generaciones de GPU el comportamiento de los kernels no esta documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4
- Modelo base: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4/blob/main/MODEL_CARD.ko.md
- AI Hub: https://aihub.or.kr
- NIA: no disponible en la informacion proporcionada
- vLLM: no disponible en la informacion proporcionada
- llm-compressor: no disponible en la informacion proporcionada
