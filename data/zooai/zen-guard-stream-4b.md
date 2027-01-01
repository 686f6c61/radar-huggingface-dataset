# zooai/zen-guard-stream-4b

## Resumen

zen-guard-stream-4b es un modelo de guardrail y moderacion de contenido publicado por Zen LM, desarrollado conjuntamente por Hanzo AI y Zoo Labs Foundation. La variante indexada en `zooai/zen-guard-stream-4b` es una edicion distribucion de investigacion derivada mediante ajuste fino del checkpoint canonico `zenlm/zen-guard-stream-4b`. Su proposito es clasificar texto en flujos en tiempo real, actuando como filtro de seguridad antes o despues de la generacion de un LLM.

El modelo parte de una base de la familia Qwen3 (tag `qwen3` y `custom_code` en los metadatos) y cuenta con 4.025.102.336 parametros, lo que lo situa en la categoria de 4B orientada a despliegue en GPU de consumo y servidores de una sola tarjeta. Se distribuye en formato safetensors con licencia Apache-2.0, lo que facilita su integracion comercial y su uso en pipelines propios.

Su relevancia radica en que cubre una necesidad operativa concreta: la moderacion continua de conversaciones y salidas de modelos, no solo la clasificacion puntual de un texto aislado. Al estar etiquetado como `text-classification` y `guardrail`, encaja en arquitecturas de filtrado previo y posterior a la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (tag `qwen3`, `custom_code`) |
| Parametros totales | 4.025.102.336 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; sin GGUF confirmado) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano de repo 8,1 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de los metadatos del Hub, que indican una base Qwen3 con codigo personalizado (`custom_code`) y una relacion de ajuste fino respecto a `zenlm/zen-guard-stream-4b`. No se especifica si se trata de un transformer denso estandar o de una variante con atencion modificada, ni se documentan capas, dimensiones de atencion o el mecanismo concreto de "streaming" que da nombre al modelo.

Tampoco se publican datos sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. Lo unico verificable es que el modelo deriva por finetune del checkpoint canonico de la coleccion Zen Guard de moderacion de contenido, y que la edicion Zoo se presenta como distribucion abierta para investigacion.

## Capacidades

- Clasificacion de texto orientada a seguridad y moderacion de contenido (`text-classification`).
- Deteccion de contenido inapropiado en flujos continuos, segun la denominacion "stream" del modelo.
- Uso como guardrail en pipelines de generacion: filtrado de entrada (prompt) y de salida del modelo.
- Integracion mediante la libreria `transformers` con pesos safetensors.
- Compatibilidad declarada con Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles.
- Capacidad multilingue: no disponible; el modelo declara unicamente ingles.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible.

## Casos de uso

- Moderacion de chats en produccion: el modelo se situa entre el usuario y el LLM para clasificar cada turno y bloquear contenido prohibido antes de que llegue al modelo generativo.
- Filtrado de salidas de modelos: se ejecuta sobre las respuestas generadas para retener o marcar aquellas que vulneran politicas de contenido, con la ventaja de ejecutarse en una sola GPU.
- Monitorizacion de comunidades y foros: clasificacion por lotes de mensajes entrantes en plataformas UGC para derivar a revision humana los casos marcados.
- Pipelines de moderacion de datos de entrenamiento: etiquetado de grandes corpus para depurar conjuntos de datos antes de entrenar otros modelos.
- Sistemas de atencion al cliente automatizada: control de seguridad sobre conversaciones multi-turno, rechazando peticiones abusivas o maliciosas.
- Evaluacion de seguridad de LLM: uso como clasificador de referencia en pruebas de red teaming y auditorias de contenido generado.
- Integracion via HTTP con Text Embeddings Inference: despliegue del modelo como servicio de clasificacion dentro de una arquitectura de microservicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 8 GB solo para pesos, mas memoria para activaciones y overhead, lo que situa el uso practico en torno a 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB de pesos (calculos teoricos, ya que el repo no publica ficheros cuantizados).
- GPU de datacenter recomendadas: A100 40/80 GB, H100, L40S para cargas con alta concurrencia.
- GPU de consumo: cabe con holgura en RTX 4090 (24 GB) en FP16; en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) en FP16 con margen ajustado o mediante cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), Text Embeddings Inference (`text-embeddings-inference` segun tags) y servidores compatibles con endpoints. No se documentan integraciones con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-guard-stream-4b | 4.025.102.336 | no disponible | Clasificacion / guardrail | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| zenlm/zen-guard-stream-4b | no disponible | no disponible | Clasificacion / guardrail | no disponible en esta ficha | Checkpoint canonico referenciado por el autor |
| Alternativas de la misma categoria | no disponible | no disponible | Clasificacion de seguridad | no disponible | No se proporcionan datos de modelos comparables |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; cualquier uso en castellano u otros idiomas carece de garantias.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques adversarios de evasion (prompt injection, ofuscacion).
- Riesgo de alucinacion y falsos positivos/negativos no cuantificado: al ser un clasificador de seguridad, los errores tienen impacto directo en la experiencia de usuario.
- No se publica longitud de contexto, lo que impide planificar el tamaño de las ventanas de moderacion en flujos largos.
- Las metricas de rendimiento y seguridad no estan disponibles, por lo que cualquier despliegue en produccion deberia acompanarse de una evaluacion propia.
- El modelo es una edicion derivada (`zoo-edition`) del checkpoint canonico; conviene verificar diferencias de comportamiento frente al original antes de adoptarlo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de redactar la ficha, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio por si anaden condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen-guard-stream-4b
- Checkpoint canonico: https://huggingface.co/zenlm/zen-guard-stream-4b
- Arbol de ficheros del checkpoint canonico: https://huggingface.co/zenlm/zen-guard-stream-4b/tree/main
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Plataforma Zoo Network: https://zoo.network
