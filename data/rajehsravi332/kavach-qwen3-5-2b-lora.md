# rajehsravi332/kavach-qwen3.5-2b-lora

## Resumen

Kavach es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario rajehsravi332 y entrenado con la herramienta Adaption AutoScientist. Su proposito es clasificar mensajes SMS y de WhatsApp en busca de fraudes (smishing), devolviendo una respuesta en JSON con un veredicto (scam, suspicious, spam o safe), el tipo de estafa, hasta cuatro senales de alerta y una linea de consejo. Esta orientado al contexto indio, con soporte para ingles, Hinglish, Tanglish, hindi y tamil.

El modelo resuelve un problema concreto de seguridad movil en India: la deteccion automatica de mensajes fraudulentos que suplantan entidades bancarias, servicios de paqueteria o administraciones publicas. Al ser un adaptador sobre un modelo de 2.000 millones de parametros, puede ejecutarse en local en una GPU de portatil de 4 GB en cuantizacion de 4 bits, lo que lo hace viable para despliegues en dispositivo o en entornos con recursos limitados.

Su relevancia actual radica en que demuestra que un ajuste fino ligero (LoRA) sobre un modelo pequeno puede igualar en precision balanceada a un modelo hospedado de 31.000 millones de parametros (gemma-4-31b-it) en un conjunto de prueba real de 1.000 mensajes, con un coste computacional mucho menor y sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (clase imagen+texto) |
| Parametros totales | No disponible (modelo base Qwen3.5-2B: 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (mencionado para ejecucion en GPU de 4 GB); no se detallan otras |
| Idiomas soportados | Ingles, Hinglish, Tanglish, hindi, tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5. La model card indica que el adaptador fue entrenado sobre la clase completa imagen+texto de Qwen3.5, por lo que debe cargarse con `AutoModelForImageTextToText`; si se usa la clase solo-texto, el adaptador queda sin aplicar y solo se emite una advertencia. El adaptador en si es un LoRA de PEFT, con un tamano de repositorio de 0,1 GB.

Los datos de entrenamiento provienen del conjunto rajehsravi332/kavach-india-scam-sms, que combina mensajes reales del dataset rasheq/scam-shield-sms (licencia CC BY 4.0, recopilado de trabajos como Agarwal et al. (ACM IMC 2025), Mishra y Soni (Mendeley Data, 2022) y Nahapetyan et al. (IEEE S&P 2024)) con mensajes sinteticos indios code-mixed generados con Adaption Invent a Dataset. El entrenamiento se realizo con Adaption AutoScientist. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de mensajes SMS y WhatsApp en cuatro veredictos: scam, suspicious, spam o safe.
- Identificacion del tipo de estafa y extraccion de hasta cuatro senales de alerta por mensaje.
- Generacion de una linea de consejo practico para el usuario.
- Salida estructurada en JSON, con una tasa de JSON valido del 98-99 % en los conjuntos de prueba.
- Soporte multilingue para ingles, Hinglish, Tanglish, hindi y tamil.
- Procesamiento de mensajes con formato de prompt especifico que incluye canal, remitente y texto del mensaje.
- Ejecucion offline en GPU de 4 GB en cuantizacion de 4 bits.
- Capacidad de razonamiento desactivable mediante el parametro `enable_thinking=False` en la plantilla de chat.

## Casos de uso

- Filtrado de SMS fraudulentos en aplicaciones de mensajeria: el modelo puede integrarse en el flujo de recepcion de una app Android para analizar cada mensaje entrante y mostrar una alerta al usuario si el veredicto es scam o suspicious, gracias a su capacidad de ejecucion local en GPU de 4 GB.
- Proteccion de banca movil: un banco podria desplegar el adaptador en su backend para clasificar mensajes reenviados por clientes que sospechan de fraude, aprovechando la precision del 88 % en deteccion de estafas sobre el conjunto de prueba real.
- Moderacion de canales de WhatsApp Business: las empresas pueden filtrar mensajes entrantes de clientes para detectar intentos de suplantacion o spam antes de que lleguen a los agentes humanos.
- Sistemas de alerta temprana para administraciones publicas: el modelo puede procesar reportes ciudadanos de mensajes sospechosos en hindi y tamil, identificando campanas de smishing activas en tiempo casi real.
- Investigacion academica sobre fraude movil: los investigadores pueden usar el adaptador para etiquetar grandes volumenes de mensajes en ingles e hindi, con la ventaja de que el modelo es abierto y reproducible.
- Asistentes personales de seguridad: integrado en un asistente de voz o chat, el modelo puede advertir al usuario antes de que pulse un enlace sospechoso, devolviendo el tipo de estafa y una recomendacion concreta.
- Clasificacion de spam en operadores de telecomunicaciones: el modelo puede procesar lotes de mensajes para separar spam de estafas, aunque la tasa de deteccion de spam es limitada (32-44 %), por lo que seria mas adecuado como primera capa de filtrado.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Kavach con el modelo base Qwen/Qwen3.5-2B y con gemma-4-31b-it (hospedado) en dos conjuntos de prueba.

Conjunto synthetic_test (250 mensajes: 110 scam, 80 safe, 40 spam):

| Sistema | Precision balanceada | Estafas detectadas | Falsas alarmas | Precision de veredicto | Spam marcado | Precision de tipo | JSON valido (estricto) | s/msg |
|---|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | 62 % | 97 % ±3 % | 74 % ±9 % | 49 % ±6 % | 82 % ±12 % | 35 % | 94 % (93 %) | 1,29 |
| Kavach (2B fine-tuned) | 73 % | 96 % ±4 % | 51 % ±11 % | 65 % ±6 % | 32 % ±14 % | 39 % | 98 % (78 %) | 1,24 |
| gemma-4-31b-it (hospedado) | 86 % | 100 % ±2 % | 28 % ±10 % | 77 % ±5 % | 20 % ±12 % | 74 % | 100 % (100 %) | 3,85 |

Conjunto test_real (1.000 mensajes: 500 scam, 400 safe, 100 spam):

| Sistema | Precision balanceada | Estafas detectadas | Falsas alarmas | Precision de veredicto | Spam marcado | Precision de tipo | JSON valido (estricto) | s/msg |
|---|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | 66 % | 91 % ±3 % | 58 % ±5 % | 57 % ±3 % | 90 % ±6 % | n/a | 92 % (91 %) | 1,16 |
| Kavach (2B fine-tuned) | 89 % | 88 % ±3 % | 10 % ±3 % | 80 % ±2 % | 44 % ±10 % | n/a | 99 % (88 %) | 1,12 |
| gemma-4-31b-it (hospedado) | 89 % | 89 % ±3 % | 10 % ±3 % | 78 % ±3 % | 28 % ±9 % | n/a | 100 % (100 %) | 4,13 |

En el conjunto real, Kavach iguala la precision balanceada de gemma-4-31b-it (89 %) con un modelo de 2.000 millones de parametros y un tiempo por mensaje de 1,12 s frente a 4,13 s del modelo hospedado. En el conjunto sintetico, Kavach queda por debajo del modelo grande (73 % frente a 86 %), pero mejora claramente al modelo base (62 %).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en cuantizacion de 4 bits, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 4 bits; para precision completa (fp16) se necesitarian del orden de 4-5 GB adicionales para el modelo base de 2.000 millones de parametros, aunque no se especifica en la documentacion.
- Cabe en GPU de consumo: si, en GPU de portatil con 4 GB o superior en cuantizacion de 4 bits.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` y `peft` (cargando `AutoModelForImageTextToText` y `PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, el despliegue con esas herramientas requeriria fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: 1,12-1,24 s por mensaje en el entorno de evaluacion del autor; no se especifica la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision balanceada (test_real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kavach (Qwen3.5-2B LoRA) | 2.000 millones (base) | No disponible | 89 % | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-2B (base) | 2.000 millones | No disponible | 66 % | Apache 2.0 | Hugging Face |
| gemma-4-31b-it | 31.000 millones (estimado por nombre) | No disponible | 89 % | No disponible en la informacion | Hospedado |

Kavach ofrece la misma precision balanceada que gemma-4-31b-it en el conjunto real con un modelo 15 veces menor, a costa de una tasa de JSON estricto inferior (88 % frente a 100 %) y una deteccion de spam mas debil. Frente al modelo base Qwen3.5-2B, el ajuste fino mejora la precision balanceada en 23 puntos porcentuales y reduce las falsas alarmas del 58 % al 10 %.

## Limitaciones y advertencias

- Hay pocos SMS reales de servicios legitimos (alertas bancarias, OTP) en los datos, por lo que las falsas alarmas sobre ellos solo se miden de forma aproximada.
- Hinglish y tamil se evaluan unicamente con mensajes sinteticos, no con datos reales.
- La tasa de JSON valido estricto es del 78 % en synthetic_test y del 88 % en test_real; en produccion habria que anadir validacion y reparacion de JSON.
- La deteccion de spam es debil (32-44 %), muy inferior a la del modelo base (82-90 %) y a gemma-4-31b-it (20-28 % en el conjunto real).
- El modelo es una ayuda, no una garantia; no debe usarse como unico mecanismo de decision en entornos de seguridad critica.
- El adaptador debe cargarse con la clase imagen+texto de Qwen3.5; con la clase solo-texto queda sin aplicar.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto ni restricciones adicionales de licencia mas alla de Apache 2.0.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/rajehsravi332/kavach-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/rajehsravi332/kavach-india-scam-sms
- Dataset de mensajes reales: https://huggingface.co/datasets/rasheq/scam-shield-sms
- Codigo, metodo y limitaciones: https://github.com/rajeshravi2004/kavach
- Referencia Mishra y Soni (2022): doi:10.17632/f45bkkt8pr.1
