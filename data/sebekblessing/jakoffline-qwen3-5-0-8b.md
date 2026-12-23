# sebekblessing/jakoffline-qwen3.5-0.8b

## Resumen

JakOffline Qwen3.5-0.8B es un ajuste fino (fine-tuning) del modelo Qwen3.5-0.8B de Qwen, publicado por el usuario sebekblessing, orientado a la asistencia de transporte público de Yakarta y su área metropolitana (Jabodetabek): TransJakarta, Mikrotrans, MRT Jakarta, LRT Jakarta, LRT Jabodebek, KRL Commuter Line y KA Bandara. El modelo está diseñado para funcionar íntegramente en local, sin conexión, junto a un enrutador determinista GTFS RAPTOR que opera en iOS (Metal), Android (Vulkan/CPU) y escritorio Linux/macOS/Windows.

Se distribuye en dos formatos: un checkpoint fusionado en safetensors listo para `transformers` y dos cuantizaciones GGUF para `llama.cpp` (Q4_K_M de 505 MB y Q8_0 de 775 MB). El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada (imagen y texto), aunque la model card no detalla las capacidades de visión. La licencia es Apache 2.0 y los idiomas declarados son indonesio (id) e inglés (en).

Su relevancia radica en ser un ejemplo de especialización vertical de un modelo pequeño (0,8B) para un dominio concreto con restricciones de privacidad y conectividad, con etiquetas de tool calling y modo conversacional, pensado para ejecutarse en dispositivos móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 0,8B (según el nombre del modelo base; no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (505 MB) y Q8_0 (775 MB); checkpoint safetensors sin cuantizar |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha ajustado mediante LoRA (existe un adaptador separado en `sebekblessing/jakoffline-qwen3.5-0.8b-lora`), tras lo cual se ha fusionado con los pesos base para producir el checkpoint en safetensors. El conjunto de datos de ajuste está publicado como `sebekblessing/jakoffline-jakarta-transit-dataset`, orientado a consultas de transporte público de Yakarta.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se describe ninguna innovación arquitectónica propia más allá de la del modelo base. La etiqueta `tool-calling` sugiere que el ajuste incluyó ejemplos de llamadas a herramientas, presumiblemente para interactuar con el enrutador GTFS RAPTOR offline mencionado en la descripción.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, orientada a consultas de transporte público.
- Soporte de tool calling / function calling (etiqueta `tool-calling`), pensado para invocar el enrutador GTFS RAPTOR determinista.
- Razonamiento multi-turno en el contexto de asistencia de viaje (planificación de rutas, transbordos, horarios).
- Entrada multimodal image-text-to-text según el pipeline declarado (capacidades concretas de visión no detalladas).
- Ejecución 100% offline en dispositivo, con cuantizaciones GGUF para llama.cpp.
- Capacidades de razonamiento general heredadas del modelo base Qwen3.5-0.8B (no documentadas específicamente en la model card).

## Casos de uso

- Asistencia de rutas de TransJakarta en movilidad: el modelo interpreta la consulta del usuario en indonesio y genera la llamada a herramienta adecuada para que el enrutador GTFS RAPTOR calcule el trayecto; su tamaño de 0,8B permite ejecutarlo en el propio móvil sin conexión.
- Planificación de viajes multimodales en Jabodetabek: combinación de KRL Commuter Line, MRT Jakarta, LRT y KA Bandara en una conversación multi-turno donde el modelo mantiene el contexto del viaje y consulta el enrutador para cada segmento.
- Aplicación móvil de transporte sin conectividad: integración en apps iOS (Metal) o Android (Vulkan/CPU) usando el GGUF Q4_K_M de 505 MB, con latencias declaradas de ~450-550 ms en iPhone y ~150 ms en GPU Vulkan de escritorio.
- Kioscos o terminales de información en estaciones: despliegue en escritorio Linux/Windows con el GGUF Q8_0 de 775 MB para mayor precisión en la comprensión de nombres de paradas y líneas.
- Atención al cliente de operadores de transporte: respuestas en indonesio sobre incidencias, transbordos y horarios, con privacidad garantizada al no enviar datos a la nube.
- Prototipado de agentes de dominio específico: servir como base para investigar ajustes finos de modelos pequeños con tool calling en dominios de datos estructurados (GTFS) y entornos sin red.
- Traducción y asistencia bilingüe para viajeros: consultas en inglés sobre el sistema de transporte de Yakarta con respuestas en indonesio o inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta latencias de inferencia aproximadas: ~150 ms en GPU Vulkan de escritorio y ~450-550 ms en GPU Metal de iPhone con la cuantización Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint safetensors completo ocupa parte de los 3,1 GB del repositorio, mientras que los GGUF ocupan 505 MB (Q4_K_M) y 775 MB (Q8_0).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona GPU Vulkan de escritorio e iPhone con Metal.
- Cabe en GPU de consumo: sí, por el tamaño de 0,8B y las cuantizaciones GGUF de 505-775 MB, es apto para GPU de consumo y dispositivos móviles.
- Opciones de despliegue: `transformers` (checkpoint safetensors) y `llama.cpp` (GGUF); la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: ~150 ms en GPU Vulkan de escritorio y ~450-550 ms en iPhone Metal GPU con Q4_K_M (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JakOffline Qwen3.5-0.8B | 0,8B | No disponible | Apache 2.0 | safetensors, GGUF | Ajuste fino para transporte de Yakarta, offline, tool calling |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | No disponible | Modelo base generalista; sin especialización de dominio |
| Alternativas de 0,8B para movil | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de benchmarks ni de comparativas cuantitativas con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste está orientado al transporte público de Yakarta y Jabodetabek; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación en datos de rutas, horarios y paradas: aunque el diseño prevé delegar el cálculo en un enrutador GTFS determinista, cualquier respuesta generada sin invocar la herramienta puede contener información incorrecta.
- Idiomas limitados a indonesio e inglés; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para conversaciones muy largas.
- Capacidades de visión declaradas por el pipeline (`image-text-to-text`) pero no documentadas en la model card; no asumir funcionamiento fiable sin validación.
- El recuento de parámetros no está verificado y las métricas de calidad (benchmarks) no se han publicado.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; sin restricciones adicionales conocidas.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b
- Adaptador LoRA: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b-lora
- Dataset de ajuste: https://huggingface.co/datasets/sebekblessing/jakoffline-jakarta-transit-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
