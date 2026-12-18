# zelusmeetai/LFM3-Omni-2B-RP-heretic-Q4_0-GGUF

## Resumen

LFM3-Omni-2B-RP-heretic-Q4_0-GGUF es una cuantización en formato GGUF Q4_0 del modelo ragraph-ai/LFM3-Omni-2B-RP-heretic, un modelo derivado de la familia LFM3-Omni de 2B parámetros de Liquid AI, ajustado para roleplay y con un proceso de "abliteración" (eliminación de rechazos) según indica el sufijo "heretic". El autor de esta cuantización es zelusmeetai, que la publica en Hugging Face con el objetivo explícito de disponer de pesos Q4_0 puros para los backends Qualcomm Hexagon (NPU) de llama.cpp y para sus propias pruebas de GPU.

La relevancia de esta versión radica en que los GGUF publicados originalmente mezclan tipos de cuantización, lo que impide su uso en ciertos backends que exigen bloques Q4_0 homogéneos. Este repositorio ofrece un único archivo de 982.038.880 bytes con todos los pesos cuantizables en Q4_0, generado con `llama-quantize --allow-requantize --pure` a partir del Q8_0 de origen.

El modelo está pensado para inferencia en dispositivo (on-device) y conversación, con 1.728.801.600 parámetros de pesos completos según los metadatos del Hub. La licencia declarada es LFM Open License v1.0, que permite uso comercial por debajo de 10 millones de dólares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM3-Omni; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. El nombre "LFM3-Omni-2B" sugiere que pertenece a la tercera generacion de modelos Liquid Foundation Models de Liquid AI, con aproximadamente 2.000 millones de parametros y capacidades "omni" (posiblemente multimodales), pero estos extremos no se confirman en la model card disponible.

Lo que si se documenta es el proceso de cuantizacion: se parte del archivo `LFM3-Omni-2B-RP-heretic-Q8_0.gguf` del repositorio ragraph-ai/LFM3-Omni-2B-RP-heretic (commit `86b7de4144bdcb1c8d800ebb9361f5bde0573fac`, SHA-256 `a81f9773906cfa17590794368ca1668836e6d85eebc9785ae9a07aace67ad4ee`) y se aplica `llama-quantize` de llama.cpp release b13368 con los flags `--allow-requantize --pure` para forzar Q4_0 en todos los bloques cuantizables. El sufijo "RP" indica un ajuste para roleplay y "heretic" sugiere un proceso de abliteración para reducir rechazos, aunque no se aportan detalles tecnicos del entrenamiento o del ajuste.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y el sufijo "RP" indican uso orientado a dialogo y roleplay.
- Capacidades "omni": el nombre del modelo base sugiere soporte multimodal, pero no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "thinking" o etiquetas think: no disponible.
- Inferencia en dispositivo: el tag "on-device" y el soporte de llama.cpp con backend NPU Qualcomm Hexagon apuntan a despliegue en hardware de consumo y movil.
- Reduccion de rechazos: el sufijo "heretic" sugiere un ajuste orientado a disminuir negativas del modelo, sin detalles tecnicos.

## Casos de uso

- Roleplay y conversacion creativa en local: el ajuste RP y la cuantizacion Q4_0 de ~1 GB permiten ejecutar el modelo en portatiles o dispositivos con poca memoria, manteniendo conversaciones de personaje sin depender de la nube.
- Inferencia en NPU Qualcomm Hexagon: el proposito declarado de esta cuantizacion es alimentar el backend Hexagon de llama.cpp, por lo que encaja en despliegues en dispositivos Snapdragon con aceleracion NPU.
- Pruebas de GPU y validacion de backends: el autor indica que la usa en su "GPU self-test"; sirve para verificar que un backend concreto produce resultados correctos con bloques Q4_0 puros.
- Prototipado rapido de chatbots: con ~1 GB de pesos y llama.cpp, se puede levantar un servidor local compatible con la API de OpenAI (tag "endpoints_compatible") para iterar sobre prompts y flujos conversacionales.
- Educacion e investigacion sobre cuantizacion: el repositorio documenta comando, version de llama.cpp y hashes SHA-256, lo que lo convierte en un ejemplo reproducible de cuantizacion pura Q4_0.
- Aplicaciones offline de asistente personal: al caber en memoria de dispositivos moviles o mini-PC, permite asistentes conversacionales sin conexion.
- Evaluacion de modelos "abliterados": util para investigadores que estudian el efecto de la abliteracion en la tasa de rechazos y la calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_0 ocupa 982.038.880 bytes (~0,92 GiB); con overhead de contexto y buffers de llama.cpp, se estima un uso de entre 1,2 y 1,5 GB de memoria, aunque no se aportan mediciones oficiales.
- GPU recomendadas: no disponible; el autor menciona pruebas en GPU y el backend NPU Qualcomm Hexagon, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: por tamano, cabe en cualquier GPU con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante), aunque no se confirma con datos de rendimiento.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extension cualquier runtime compatible con GGUF como Ollama o LM Studio; el tag "endpoints_compatible" sugiere compatibilidad con endpoints estilo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/LFM3-Omni-2B-RP-heretic-Q4_0-GGUF | 1.728.801.600 | no disponible | GGUF Q4_0 | lfm1.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| ragraph-ai/LFM3-Omni-2B-RP-heretic | no disponible (mismo base, en Q8_0 y otras cuantizaciones) | no disponible | GGUF | lfm1.0 (segun fuente) | Hugging Face |
| Modelos LFM3-Omni-2B originales de Liquid AI | ~2B (por nombre) | no disponible | safetensors / GGUF | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste "heretic" (abliterado) para roleplay, es probable que presente menor tendencia a rechazar peticiones, lo que puede aumentar la generacion de contenido sensible o inapropiado.
- Riesgo de alucinacion: no cuantificado; los modelos de ~2B parametros suelen tener mayor tasa de alucinacion que modelos de mayor tamano, aunque no hay datos especificos.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; el ajuste RP sugiere predominio del ingles, pero no se confirma.
- Restricciones de licencia: LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de USD de ingresos anuales; por encima es necesario contactar con Liquid AI.
- Caveats para produccion: la cuantizacion Q4_0 introduce perdida de calidad frente a Q8_0 o pesos originales; el repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; el pipeline no esta declarado; la fecha de creacion (2026-12-18) es posterior a la fecha actual, lo que sugiere metadatos anomalos o de un entorno de pruebas.
- El modelo base es un derivado de terceros (ragraph-ai) sobre un modelo de Liquid AI; conviene verificar la cadena de licencias antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/LFM3-Omni-2B-RP-heretic-Q4_0-GGUF
- Modelo base: https://huggingface.co/ragraph-ai/LFM3-Omni-2B-RP-heretic
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
- Liquid AI (titular de la licencia LFM): https://www.liquid.ai/
