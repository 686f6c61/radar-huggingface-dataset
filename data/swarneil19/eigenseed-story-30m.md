# Swarneil19/Eigenseed-Story-30M

## Resumen

Eigenseed Story 30M es un modelo de lenguaje causal de pequeno tamano (29.499.904 parametros) desarrollado por Swarneil19 dentro del proyecto Eigenseed, orientado especificamente a la generacion y continuacion de historias cortas en ingles. Se ha entrenado desde cero sobre el dataset TinyStories (roneneldan/TinyStories) y posteriormente se ha ajustado para dar mas peso a las acciones que resuelven problemas dentro de la narracion.

El modelo emplea una arquitectura de transformer causal con una longitud de contexto de 512 tokens y espera como entrada el inicio de una historia en texto plano, sin roles de chat ni instrucciones. Su interes practico reside en que es lo bastante pequeno para ejecutarse en CPU en FP32, lo que lo convierte en una pieza adecuada para prototipos educativos, investigacion sobre modelos de lenguaje de escala reducida y despliegues locales sin GPU.

La version publicada es una release experimental v0.2.0 que incluye el checkpoint D65-W y su tokenizador D37. El autor distribuye ademas una aplicacion de escritorio (Story Studio), un decodificador Python independiente y un runtime en C++17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), codigo personalizado (`eigenseed_foundation`) |
| Parametros totales | 29.499.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el ejemplo oficial usa FP32 en CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 29,5 millones de parametros con una ventana de contexto de 512 tokens, implementado mediante clases Python personalizadas que requieren `trust_remote_code=True` en Transformers. El tokenizador asociado es el denominado D37, y el checkpoint publicado corresponde a la iteracion D65-W. El modelo esta disenado para recibir texto plano (una frase inicial de historia) y continuar la narracion; no se ha entrenado para seguir instrucciones ni para mantener roles de chat.

El entrenamiento se realizo desde cero sobre historias en ingles del dataset TinyStories. Posteriormente se aplico un ajuste fino orientado a reforzar las acciones que resuelven problemas en la narracion. La model card menciona que la perdida del token de fin descendio de 0,3393 a 0,2617 nats tras dicho ajuste. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre el uso de tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a continuacion de historias cortas a partir de una frase inicial.
- Escritura creativa de narrativa sencilla, con vocabulario y estructuras propias de historias infantiles (dataset TinyStories).
- Seguimiento de entidades y coherencia narrativa basica, evaluada de forma limitada en el panel de 144 historias descrito en la model card.
- Generacion con decodificacion configurable: temperatura, top-p, semilla fija y limite de tokens (`cap`).
- Ejecucion en CPU en FP32 mediante el adaptador de Transformers o el decodificador Python independiente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades multimodales (ni vision ni audio).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado educativo de modelos de lenguaje: permite entrenar, evaluar y desplegar un LM causal completo en un portatil sin GPU, util para docencia sobre tokenizacion, decodificacion y evaluacion de modelos.
- Generacion de cuentos infantiles en local: el modelo produce continuaciones coherentes a partir de una frase inicial, adecuado para demos de escritura creativa sin conexion ni coste de API.
- Investigacion sobre coherencia narrativa: el panel de 144 historias (problemas practicos, situaciones sociales y seguimiento de objetos) sirve como banco de pruebas para estudiar resolucion de problemas en textos generados.
- Evaluacion de tecnicas de decodificacion: al soportar temperatura, top-p y semilla fija, se puede comparar el efecto de distintas estrategias de muestreo sobre la coherencia y la finalizacion de historias.
- Integracion en aplicaciones de escritorio: Story Studio y el runtime C++17 permiten empaquetar el modelo en herramientas locales de escritura asistida sin dependencias de red.
- Estudio de ajuste fino selectivo: el ajuste posterior sobre acciones que resuelven problemas sirve como caso de estudio de como el fine-tuning modifica el comportamiento narrativo de un modelo pequeno.
- Benchmarking de modelos de escala reducida: sus metricas de bits por byte (BPB) y perplejidad permiten comparar arquitecturas y tokenizadores en el rango de 30M de parametros.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Bits por byte (BPB) en 1.024 historias de desarrollo | 0,405014 (D65-W); referencia Foundation final: 0,397047; baseline bigram: 1,275041 |
| Perdida del token de fin | 0,2617 nats (frente a 0,3393 antes del ajuste) |
| Perplejidad por token (incluyendo marcadores de fin) | 3,1221 |
| Evaluacion cualitativa con juez ChatGPT (144 aperturas) | 131 con gramatica correcta; 127 con final natural; 99 relevantes; 45 con entidades consistentes; 19 resolvieron el problema; 14 cumplieron todos los criterios |
| Pares forzados de cambio de contexto (12 situaciones) | 12/12 en modo forzado; 10/12 en greedy; 8/12 en muestreo fijo; 279/384 en pares muestreados repetidos; 574/768 respuestas alcanzaron el token de fin |

Los resultados provienen de un conjunto de desarrollo reutilizado y con evaluacion automatica mediante IA; no existe un conjunto de test sellado ni validacion humana independiente. El objetivo de desarrollo era de 96 historias utilizables, y una evaluacion anterior del mismo checkpoint sobre el mismo panel habia puntuado 17.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29,5M de parametros en FP32 los pesos ocupan aproximadamente 118 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; el ejemplo oficial funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (secuencia unica sin padding en CPU, FP32), decodificador Python independiente con PyTorch, runtime C++17 del repositorio y la aplicacion Story Studio.
- Latencia y throughput estimados: no disponibles. El ejemplo de Transformers fija `torch.set_num_threads(1)` y no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Eigenseed Story 30M | 29,5M | 512 | Ingles | MIT | Entrenado desde cero en TinyStories; ejecucion en CPU |
| TinyStories-33M (variantes de la comunidad) | ~33M | 512 | Ingles | variable | Modelos derivados del mismo dataset; comparativa no verificada en esta ficha |
| Modelos de 30M-50M de la familia GPT-2 pequena | ~124M en GPT-2 small | 1.024 | Ingles | MIT | Mayor tamano y contexto; no entrenados especificamente en TinyStories |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento en TinyStories implica un dominio muy restringido (historias infantiles) y vocabulario limitado.
- Riesgo de alucinacion: en la evaluacion cualitativa, 108 de las 127 historias con final natural dejaron sin resolver el problema original; el modelo tiende a generar desenlaces plausibles pero no necesariamente correctos.
- Limitaciones de contexto: ventana de 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Limitaciones de idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo se distribuye como release experimental v0.2.0 y su codigo requiere `trust_remote_code=True`, por lo que conviene revisar el codigo antes de ejecutarlo.
- Caveats para produccion: la evaluacion se realizo sobre un conjunto de desarrollo reutilizado con juez automatico (ChatGPT) y sin validacion humana independiente; el modelo no soporta instrucciones, tool calling ni roles de chat, y solo procesa una secuencia sin padding a la vez en el adaptador de Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swarneil19/Eigenseed-Story-30M
- Archivos del modelo: https://huggingface.co/Swarneil19/Eigenseed-Story-30M/tree/main
- Historial de commits: https://huggingface.co/Swarneil19/Eigenseed-Story-30M/commits/main
- Repositorio GitHub: https://github.com/Swarneil1905/eigenseed-public
- Descarga de Story Studio v0.2.0: https://github.com/Swarneil1905/eigenseed-public/releases/download/v0.2.0/Eigenseed-Story-Studio-v0.2.0.zip
- Runtime C++17: https://github.com/Swarneil1905/eigenseed-public/tree/v0.2.0/runtime
- Metodos y datos de evaluacion: https://github.com/Swarneil1905/eigenseed-public/tree/6d08d5d8e697a5b1c77b6ea78e3bee961c68f3c6/met
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
