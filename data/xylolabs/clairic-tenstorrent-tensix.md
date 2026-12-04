# Xylolabs/clairic-Tenstorrent-Tensix

## Resumen

Clairic-Tenstorrent-Tensix es una distribución de pesos cuantizados del modelo Cloudflare/clairic, preparada por Xylolabs para su ejecución nativa en aceleradores Tenstorrent mediante el stack TT-Metal/TT-NN. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos originales en BF16 a una rejilla de coma flotante por bloques (block-floating-point) que encaja de forma bit-exacta con los formatos de hardware `ttnn.bfloat4_b` y `ttnn.bfloat8_b`. De este modo, el hardware Tensix puede empaquetar las matrices sin una cuantización adicional que degradaría la precisión.

El modelo base, Cloudflare/clairic, es un modelo de generación de texto de propósito general. La contribución de esta ficha es la versión cuantizada: las matrices lineales de MLP y expertos se almacenan en bfloat4_b, las de atención en bfloat8_b, y las normas y embeddings se mantienen en BF16. El paquete pesa 22,415 GB empaquetado, frente a los 53,8 GB del repositorio completo, lo que supone una reducción de aproximadamente el 58 % del peso respecto a los pesos en BF16.

La relevancia de esta publicación es doble: por un lado, demuestra un flujo de cuantización calibrado (Hessian OBS más descenso por coordenadas) orientado a un formato de hardware concreto; por otro, ofrece una vía para desplegar el modelo base en placas Tenstorrent sin reentrenar ni recalibrar en destino. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la información publicada sobre el modelo base es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cloudflare/clairic; los tags indican MLP/expertos y atención, sin confirmar si es MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP/expertos), bfloat8_b (atención), BF16 (normas y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 empaquetado en rejilla BFP4/BFP8 para TT-NN) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Cloudflare/clairic: no se indica número de capas, dimensión oculta, número de cabezas de atención ni si emplea mezcla de expertos. Los tags de la versión cuantizada mencionan explícitamente matrices de MLP y de expertos, lo que sugiere una estructura con componentes tipo MoE, pero no se confirma en la información disponible. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación está en el proceso de cuantización. Se parte de los pesos BF16 del commit `2c161be5` y se aplica una calibración basada en Hessian OBS (Optimal Brain Surgeon) combinada con descenso por coordenadas, de modo que cada matriz lineal cuantizada queda alineada con la rejilla de bloque flotante que espera el hardware Tensix. El resultado es que TT-NN puede cargar los tensores directamente en `ttnn.bfloat4_b` o `ttnn.bfloat8_b` sin pérdida adicional por reempaquetado. La calidad de la conversión se mide con la divergencia KL media frente a BF16 (0,025524) y el Top-1 (93,65 %), lo que indica una degradación acotada pero no despreciable.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Cloudflare/clairic.
- Razonamiento y respuesta a instrucciones en la medida en que lo soporte el modelo base (no detallado en la información disponible).
- Ejecución nativa en hardware Tenstorrent mediante TT-NN, con pesos ya alineados a los formatos bfloat4_b y bfloat8_b.
- Carga alternativa con `transformers` usando los safetensors BF16 incluidos en el repositorio.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` con TT-NN para ejecutar inferencia de texto en placas Tensix aprovechando el empaquetado nativo bfloat4_b, sin recalibrar en destino.
- Sustitución de pesos BF16 en pipelines existentes: usar los safetensors del repositorio con `transformers` cuando se quiera reducir el peso en disco (22,4 GB empaquetados frente a 53,8 GB del repo completo) manteniendo una fidelidad medida de 0,025524 de KL media.
- Evaluación de cuantización BFP4/BFP8: comparar la salida del modelo cuantizado contra el base BF16 con el Top-1 del 93,65 % como referencia para decidir si la pérdida es aceptable en una tarea concreta.
- Prototipado en entornos con memoria limitada: al reducir el tamaño de los pesos, permite experimentar con el modelo base en nodos con menos VRAM o HBM, siempre que el backend soporte BFP4/BFP8.
- Investigación en formatos de hardware: servir como caso de estudio de cuantización guiada por hardware (Hessian OBS más descenso por coordenadas) para reproducir el flujo con otros modelos.
- Integración en servicios de generación de texto autoalojados: desplegar el modelo en infraestructura Tenstorrent propia con licencia Apache 2.0, sin dependencia de APIs externas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,025524 |
| Top-1 | 93,65 % |
| Tamano empaquetado (bfp4/) | 22,415 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de calidad son la KL media y el Top-1 frente a los pesos BF16 del modelo base.

## Requisitos de hardware

- VRAM/HBM estimada: el paquete empaquetado ocupa 22,415 GB; el repositorio completo pesa 53,8 GB. La memoria necesaria en ejecución depende del backend y del contexto, y no está detallada.
- GPU recomendadas: no disponible para GPU convencionales; el destino principal es hardware Tenstorrent Tensix.
- Compatibilidad con GPU de consumo: no confirmada; el formato bfloat4_b/bfloat8_b es específico de TT-NN y no se indica soporte en tarjetas consumer.
- Opciones de despliegue: TT-NN con las herramientas `tensix-bfp-gptq` y `tensix-runner`; también carga con `transformers` usando los safetensors BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-Tenstorrent-Tensix | no disponible | no disponible | safetensors BFP4/BFP8 | Apache 2.0 | Hugging Face |
| Cloudflare/clairic (base) | no disponible | no disponible | BF16 | no disponible en esta ficha | Hugging Face |

No se dispone de información suficiente sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta versión cuantizada.

## Limitaciones y advertencias

- La cuantización introduce pérdida: la KL media de 0,025524 y el Top-1 del 93,65 % implican que aproximadamente un 6,35 % de las predicciones top-1 difieren respecto a BF16.
- El formato bfloat4_b/bfloat8_b está atado al stack TT-NN; fuera de hardware Tenstorrent la ejecución requiere los safetensors BF16 y pierde la ventaja de empaquetado.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe del modelo base, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: no evaluado en la información disponible; debe medirse en el caso de uso concreto.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y las condiciones del modelo base Cloudflare/clairic antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- No se ofrecen garantías de soporte ni mantenimiento por parte del autor más allá de la actualización inicial del 2026-12-04.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de ejecución: https://github.com/XylolabsInc/tensix-runner
