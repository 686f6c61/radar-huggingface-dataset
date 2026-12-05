# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 8-bit es una cuantizacion en 8 bits para MLX del modelo microsoft/Aion-1.0-Instruct-2.3B, un modelo de lenguaje instructivo de 2.288 millones de parametros desarrollado originalmente por Microsoft. Esta version la publica Xylolabs, que ha convertido los pesos a formato MLX de 8 bits e incluye un puerto propio del codigo del modelo (`aion_instruct.py`) para poder ejecutarlo con la libreria `mlx-lm` en hardware Apple Silicon.

El modelo resuelve el problema de desplegar un LLM pequeno y conversacional en equipos Mac con memoria unificada, sin necesidad de GPU dedicada. Con un peso de 2,43 GB en disco y una ventana de contexto de 32K tokens, esta pensado para tareas de generacion de texto, chat multi-turno y asistentes locales en ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones).

La relevancia actual radica en que combina un modelo base de Microsoft con licencia MIT, cuantizacion de alta fidelidad (0,00047 de divergencia KL media frente a BF16 y 98,96% de acuerdo top-1) y un ecosistema de ejecucion nativo para Apple Silicon, lo que lo hace atractivo para prototipado local y aplicaciones de privacidad en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (segun modelo base microsoft/Aion-1.0-Instruct-2.3B; detalles no disponibles) |
| Parametros totales | 2.288.831.488 (2,29B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | MLX 8-bit (esta version); MLX 4-bit disponible en otro repo (1,64 GB) |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 2,4 GB |
| Divergencia KL media (vs BF16) | 0,00047 |
| Acuerdo top-1 (vs BF16) | 98,96% |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base microsoft/Aion-1.0-Instruct-2.3B mas alla de que es un transformer instructivo de 2,29B parametros. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: Xylolabs convirtio los pesos originales a MLX 8-bit y anadio `aion_instruct.py`, su puerto del codigo del modelo para MLX. La evaluacion de fidelidad se realizo contra los pesos BF16 en float32 sobre datos de chat reservados y WikiText-2, obteniendo una divergencia KL media de 0,00047 y un acuerdo top-1 del 98,96%, valores que indican una perdida de calidad muy baja respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas.
- Razonamiento y respuesta a instrucciones (modelo etiquetado como instruct).
- Soporte de chat con plantilla de conversacion (`aion_instruct`).
- Capacidades multilingues: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ejecucion local en Apple Silicon mediante MLX.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes de chat locales en Mac: el modelo se ejecuta con `mlx-lm` en equipos Apple Silicon con 36 GB o mas de memoria unificada, permitiendo conversaciones privadas sin enviar datos a la nube.
- Prototipado rapido de aplicaciones conversacionales: su tamano de 2,43 GB y su contexto de 32K permiten iterar en local antes de desplegar en produccion.
- Procesamiento de documentos largos en espanol: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos sin truncar.
- Traduccion y atencion multilingue: al cubrir ocho idiomas, puede usarse para respuestas de soporte o generacion de contenido en mercados europeos y asiaticos.
- Educacion y tutoria automatizada: genera explicaciones y respuestas de chat con bajo coste de infraestructura al correr en hardware de consumo.
- Clasificacion y etiquetado de texto por lotes: su bajo requisito de memoria permite procesar grandes volumenes en un solo Mac Studio.
- Base para fine-tuning ligero: al ser un modelo de 2,29B con licencia MIT, sirve como punto de partida para adaptaciones especificas de dominio.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 1,64 GB | 2,43 GB |
| Divergencia KL media (texto mixto) | 0,01738 | 0,00047 |
| Acuerdo top-1 | 94,17% | 98,96% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,43 GB de pesos; con contexto de 32K se recomienda al menos 8-16 GB de memoria unificada en la practica (no documentado explicitamente).
- Hardware recomendado segun la model card: Mac Studio M5 Max, MacBook Pro 14 pulgadas M5 Max (32 o 40 nucleos de GPU), Mac Studio M5 Ultra (96, 256 o 512 GB).
- Cabe en GPU de consumo Apple Silicon; no se documenta soporte para GPU NVIDIA en esta version MLX.
- Despliegue: `mlx-lm==0.32.2` con `--trust-remote-code` (obligatorio para cargar `aion_instruct.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Aion 1.0 Instruct 2.3B MLX 8-bit | 2,29B | 32K | MIT | MLX safetensors | Version cuantizada de Xylolabs |
| microsoft/Aion-1.0-Instruct-2.3B | 2,29B | no disponible | MIT (segun repo base) | safetensors | Modelo base original de Microsoft |
| Aion 1.0 Instruct 2.3B MLX 4-bit | 2,29B | 32K | MIT | MLX safetensors | Version mas ligera (1,64 GB), mayor perdida de calidad |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a modelos de 2,29B; no se han publicado evaluaciones de factualidad.
- El contexto de 32K es menor que el de modelos frontier actuales (128K o mas).
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo Python del autor del modelo; conviene auditar `aion_instruct.py` antes de usarlo en produccion.
- Esta version esta limitada a MLX y Apple Silicon; no es directamente portable a CUDA sin conversion.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base de Microsoft.
- No se documentan capacidades de tool calling ni agentes, por lo que no es adecuado para pipelines agenticos sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit/blob/main/LICENSE
