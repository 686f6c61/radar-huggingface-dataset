# Sky-Kim/functiongemma-270m-finetune

## Resumen

FunctionGemma-270m-finetune es un ajuste fino del modelo google/functiongemma-270m-it, desarrollado por el usuario Sky-Kim, orientado a la llamada de funciones (function calling) en el ambito del hogar inteligente y con soporte bilingue ingles-coreano. El modelo parte de la arquitectura Gemma 3 de 270 millones de parametros y se especializa en transformar ordenes en lenguaje natural en llamadas estructuradas a un conjunto cerrado de 16 herramientas (luces, television, ordenador, aspirador, altavoz, volumen, ubicacion, clima, hora y busqueda web).

La relevancia de esta ficha reside en su enfoque de despliegue: no solo publica los pesos ajustados, sino tambien el dataset generado, los scripts de entrenamiento LoRA, el modelo fusionado y un grafo ONNX de aproximadamente 1 GB pensado para ejecutarse en dispositivo mediante Unity Sentis 2.6 (com.unity.ai.inference). Es, por tanto, una receta reproducible completa para integrar un modelo de lenguaje pequeno en un motor de videojuegos o aplicacion Unity sin depender de la nube.

El modelo conserva las caracteristicas del Gemma 3 base: 18 capas, atencion multi-query con head_dim 256, vocabulario de 262.144 tokens y atencion de ventana deslizante de 512 tokens. El ajuste se realizo con LoRA de rango 16 sobre 4.091 filas de datos bilingues, cubriendo llamadas simples, multiples y triples, ademas de rechazos explicitos para peticiones no soportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), 18 capas, atencion multi-query (MQA), head_dim 256, atencion de ventana deslizante de 512 tokens |
| Parametros totales | 270 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 512 tokens; longitud maxima de contexto completa no disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el export ONNX se distribuye en precision del grafo original (~1 GB) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (modelo fusionado), ONNX (grafo para Sentis), adaptador LoRA en el directorio work/ (no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (r=16) del FunctionGemma-270m-it de Google, que a su vez es un Gemma 3 de 270 millones de parametros. La arquitectura mantiene las 18 capas del original con atencion multi-query, dimension de cabeza de 256 y un vocabulario de 262.144 tokens. Un detalle critico es el uso de atencion de ventana deslizante de 512 tokens en la mayoria de capas, lo que obliga al runtime a construir una mascara deslizante explicita (`mask_sliding`); alimentar una mascara causal plana provoca que la generacion colapse silenciosamente cuando el prefijo supera los 512 tokens.

El entrenamiento consistio en SFT con LoRA de rango 16 y perdida restringida a los tokens de completacion (completion-only), fusionado posteriormente en un modelo completo. El dataset consta de 4.091 filas (3.764 de entrenamiento y 327 de validacion) en ingles y coreano, generadas de forma reproducible mediante semilla, e incluye llamadas simples, multiples y triples, ademas de casos de rechazo. Se entreno durante 5 epocas con tamano de lote 4 y checkpointing de gradientes en Apple MPS, aunque el pipeline tambien funciona en CUDA y CPU. El export a ONNX realiza cirugia especifica para Sentis: pesos en linea, sustitucion de Gelu por operaciones tanh, cache KV como entradas/salidas explicitas del grafo y tokens de parada 1, 50 y 106.

## Capacidades

- Generacion de llamadas a funciones en el formato nativo plano de FunctionGemma, encadenadas para intenciones multiples.
- Cobertura de 16 herramientas de hogar inteligente: encendido y apagado de luces con brillo y color, television, ordenador, aspirador, reproduccion musical por genero, control de volumen, ubicacion, clima, hora y busqueda web.
- Soporte bilingue ingles-coreano, tanto en la orden de entrada como en los argumentos (por ejemplo, nombres de habitacion en coreano).
- Manejo de llamadas simples, multiples y triples en una sola respuesta.
- Rechazo explicito en texto de conversacion informal, dispositivos no soportados y cambios relativos sin valor numerico, pensado para que un enrutador posterior escale la peticion.
- Salida estructurada delimitada por etiquetas start_function_call y end_function_call, con escape de cadenas mediante tokens de escape.
- Capacidad de ejecucion en dispositivo mediante ONNX Runtime y Unity Sentis 2.6, con verificacion de paridad (ORT parity gate) sobre un conjunto de comandos reservados.

## Casos de uso

- Control por voz de hogar inteligente en aplicaciones Unity: el modelo recibe la transcripcion del usuario y emite la llamada estructurada que el motor ejecuta; su tamano de 270M y su grafo ONNX permiten inferencia local sin latencia de red.
- Asistente embebido en dispositivos de consumo: al ejecutarse en Sentis sobre hardware modesto, puede desplegarse en gafas, altavoces o paneles sin enviar audio ni texto a la nube, lo que reduce costes y mejora la privacidad.
- Enrutador de intenciones en pipelines de agentes: las respuestas de rechazo permiten que un sistema posterior decida escalar a un modelo mayor o a un humano cuando la peticion queda fuera del catalogo de herramientas.
- Prototipado rapido de nuevos dominios: al ser una receta generica, basta con sustituir las herramientas y las utterances en schema.py y regenerar el dataset para adaptar el modelo a otro vertical (por ejemplo, electrodomesticos de cocina o domotica industrial).
- Demostraciones y pruebas de integracion en videojuegos: el grafo ONNX se puede copiar directamente a un proyecto Unity mediante la variable FG_UNITY_ASSET, lo que facilita validar el comportamiento del asistente dentro del propio juego.
- Investigacion sobre function calling en modelos pequenos: el paquete incluye dataset, scripts y registro de entrenamiento, lo que permite reproducir el ajuste y estudiar el comportamiento de un SLM en tareas de llamada a herramientas con datos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una puerta de paridad sobre ONNX Runtime que verifica que un conjunto reservado de comandos (BENCH en schema.py) produce la llamada esperada, sin reportar metricas numericas de exactitud, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 270 millones de parametros en fp32 el modelo ronda 1,1 GB de pesos, y el grafo ONNX distribuido ocupa aproximadamente 1 GB.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en Apple MPS y el pipeline declara compatibilidad con CUDA y CPU.
- Cabe en GPU de consumo: si, por el reducido numero de parametros; cualquier GPU con al menos 2-4 GB de memoria libre deberia poder alojarlo en fp32 o fp16, aunque no se aportan mediciones concretas.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime para la puerta de paridad y Unity Sentis 2.6 mediante el paquete com.unity.ai.inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Sky-Kim/functiongemma-270m-finetune | 270M | Ventana deslizante 512 | en, ko | Gemma Terms of Use | Function calling de hogar inteligente, export ONNX para Unity |
| google/functiongemma-270m-it (base) | 270M | Ventana deslizante 512 | No disponible en la informacion | Gemma Terms of Use | Function calling generico; punto de partida del ajuste |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta especializado en un catalogo cerrado de 16 herramientas de hogar inteligente; fuera de ese dominio su utilidad es limitada.
- La model card advierte de que los SLM pequenos siguen alucinando llamadas ocasionalmente, por lo que recomienda interponer un validador de esquema o lista blanca entre la salida del modelo y la ejecucion real.
- La atencion de ventana deslizante de 512 tokens exige construir la mascara correcta en el runtime; una mascara causal plana degrada la generacion de forma silenciosa al superar ese umbral.
- El soporte linguistico se limita a ingles y coreano; no se declara castellano ni otros idiomas.
- La licencia Gemma Terms of Use impone condiciones para uso comercial y redistribucion; debe revisarse antes de integrar el modelo en un producto.
- No se han publicado benchmarks ni mediciones de latencia, lo que dificulta estimar su rendimiento en produccion sin evaluacion propia.
- El repositorio tiene 0 descargas y solo 2 likes, por lo que no existe validacion comunitaria significativa del ajuste.
- El adaptador LoRA y el registro de entrenamiento no se incluyen en el repositorio (directorio work/), aunque los scripts permiten regenerarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sky-Kim/functiongemma-270m-finetune
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
