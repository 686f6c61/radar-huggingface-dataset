# viswamaicoe/ace-music-phone-models

## Resumen

ACE Music v1 Flash (phone build) es un paquete de pesos derivado del modelo ACE Music v1 Flash de TimeDomain, Inc., publicado en el Hub por el usuario viswamaicoe bajo la licencia ACE Music v1 Flash Community License. Se trata de una adaptación específica para la aplicación privada de pruebas en Android «ace-music-mobile»: un modelo de generación musical compuesto por un modelo de lenguaje (derivado de Qwen3.5-2B-Base), un bloque DiT y un decodificador de audio en LiteRT.

El repositorio no contiene código, solo archivos de pesos: un `lm.gguf` de 8 bits con vocabulario recortado, un `dit-head.gguf` con los codificadores de texto y capas de entrada/salida del DiT, cuatro particiones `dit-part0.tflite`–`dit-part3.tflite` con las 20 capas retrenadas del DiT para GPU de teléfono, y `decoder-128.tflite` como decodificador de audio a 128 tramas por ejecución.

El total de parámetros declarado en los metadatos del Hub es de 1.351.650.240 (aproximadamente 1,35 mil millones) y el tamaño del repositorio es de 8,0 GB. Es relevante ahora porque muestra una estrategia de despliegue on-device de un sistema de música generativo (LLM + DiT + códec de audio) particionado en formatos ligeros (GGUF 8 bits y LiteRT), aunque se trata de una publicación de pruebas privadas con cero descargas y sin documentación de contexto, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto: modelo de lenguaje derivado de Qwen3.5-2B-Base (GGUF 8 bits) + DiT (20 capas retrenadas en LiteRT) + decodificador de audio LiteRT |
| Parametros totales | 1.351.650.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en `lm.gguf`; LiteRT para DiT y decodificador |
| Idiomas soportados | no disponible |
| Licencia | ACE Music v1 Flash Community License (license_name: ace-music-v1-flash-community-license) |
| Formato de pesos | GGUF (`lm.gguf`, `dit-head.gguf`) y LiteRT/TFLite (`dit-part0.tflite` a `dit-part3.tflite`, `decoder-128.tflite`) |

## Arquitectura y entrenamiento

El paquete combina dos componentes de aprendizaje profundo más un decodificador: un modelo de lenguaje en formato GGUF de 8 bits con vocabulario recortado, derivado de Qwen3.5-2B-Base (Apache 2.0), y un Diffusion Transformer (DiT) dividido en un «head» (codificadores de texto y capas de entrada/salida) y 20 capas retrenadas repartidas en cuatro archivos LiteRT para ejecución en GPU de teléfono. El decodificador de audio se distribuye también en LiteRT con 128 tramas por ejecución.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset), ni si hubo ajuste por RLHF/DPO. Las capas del DiT indicadas como «retrenadas» sugieren un proceso de adaptación respecto al modelo original ACE Music v1 Flash, pero no se especifica la metodología ni los hiperparámetros. El modelo base de lenguaje procede de la familia Qwen3.5-2B-Base, de licencia Apache 2.0.

## Capacidades

- Generación musical: el conjunto LLM + DiT + decodificador está orientado a la síntesis de audio musical, según la documentación de los archivos incluidos.
- Procesamiento de texto para control musical: el componente de lenguaje derivado de Qwen3.5-2B-Base gestiona la entrada textual que condiciona la generación.
- Generación condicionada por texto mediante codificadores de texto dentro del `dit-head.gguf`.
- Decodificación de audio a 128 tramas por ejecución en el decodificador LiteRT.
- Ejecución on-device: los formatos GGUF y LiteRT están pensados para Android (GPU del teléfono).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio adicional): no disponible.

## Casos de uso

- Generación musical en aplicaciones móviles Android: el paquete está pensado para la app privada de pruebas «ace-music-mobile», integrando el LLM en GGUF y las capas DiT y decodificador en LiteRT para ejecutar en la GPU del teléfono.
- Prototipado de texto-a-música on-device: equipos que quieran probar generación musical local sin depender de servidores pueden usar el conjunto particionado en GGUF y LiteRT como referencia de despliegue.
- Investigación sobre partición de modelos en dispositivos ligeros: los cuatro archivos `dit-part*.tflite` muestran cómo dividir las 20 capas del DiT para ajustarse a restricciones de memoria y cómputo móvil.
- Estudio de cuantización 8 bits para modelos de lenguaje en móviles: `lm.gguf` permite analizar el impacto de la cuantización de 8 bits y el recorte de vocabulario en un LLM derivado de Qwen3.5-2B-Base.
- Integración en pipelines de audio con decodificador LiteRT: el `decoder-128.tflite` a 128 tramas por ejecución puede emplearse como componente de decodificación de audio en aplicaciones con presupuesto de memoria reducido.
- Base para comparativas de arquitecturas híbridas LLM+DiT en entornos de borde: sirve como referencia de cómo combinar un lenguaje en GGUF con un Transformer de difusión en LiteRT dentro de un mismo flujo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Como referencia, los metadatos indican 1.351.650.240 parámetros totales y el repositorio ocupa 8,0 GB; el reparto entre `lm.gguf` (8 bits), `dit-head.gguf`, las cuatro particiones LiteRT y el decodificador no permite estimar con exactitud el consumo de memoria sin más datos.
- GPU recomendadas: no disponibles. El diseño está orientado a GPU de teléfono Android (los archivos LiteRT lo indican explícitamente).
- Cabe en GPU de consumo: no confirmado; está empaquetado para dispositivos móviles, no para GPU de sobremesa.
- Opciones de despliegue: inferencia GGUF mediante llama.cpp u Ollama para `lm.gguf`; LiteRT/TFLite para las capas DiT y el decodificador; no hay código incluido en el repositorio que documente el orquestado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE Music v1 Flash (phone build, este repo) | 1.351.650.240 totales | no disponible | ACE Music v1 Flash Community License | Hub de Hugging Face, 0 descargas |
| ACE Music v1 Flash (versión original, TimeDomain, Inc.) | no disponible | no disponible | ACE Music v1 Flash Community License | acemusic.ai |
| Qwen3.5-2B-Base (componente de lenguaje) | no disponible en la información | no disponible | Apache 2.0 | Hub de Hugging Face |

No se dispone de datos comparativos de parámetros, contexto o rendimiento para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es una publicación etiquetada como «private test»: el repositorio solo contiene pesos, sin código ni documentación de uso, y registra 0 descargas y 0 likes.
- Licencia ACE Music v1 Flash Community License: uso sujeto a su Acceptable Use Policy (Exhibit A); conviene revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El componente de lenguaje deriva de Qwen3.5-2B-Base (Apache 2.0), pero el conjunto publicado se ampara en la licencia comunitaria de ACE Music, no solo en Apache 2.0.
- Idiomas soportados no especificados.
- Longitud de contexto no especificada.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información disponible.
- La cuantización a 8 bits y el recorte de vocabulario del `lm.gguf` pueden degradar la calidad respecto al modelo original; no se aportan métricas que lo cuantifiquen.
- El particionado en cuatro archivos LiteRT para las 20 capas del DiT implica requisitos específicos de orquestación que no están documentados en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/viswamaicoe/ace-music-phone-models
- ACE Music (TimeDomain, Inc.): https://acemusic.ai
