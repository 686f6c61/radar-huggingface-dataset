# Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix

## Resumen

MiniCPM5-15B-A2.5B-Tenstorrent-Tensix es una exportación cuantizada en BFP8 del modelo MoE openbmb/MiniCPM5-15B-A2.5B, empaquetada en teselas nativas de 32x32 para los aceleradores Tenstorrent Blackhole y Wormhole. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su objetivo es permitir la ejecución del modelo sobre hardware Tensix mediante el runner tensix-runner en lugar de GPUs convencionales.

El modelo base es un Mixture of Experts con 15B de parámetros totales y aproximadamente 2,5B activos por token, orientado a generación de texto en inglés y chino. Esta variante mantiene en BF16 los embeddings de tokens, los routers y las capas de normalización, mientras que el resto de pesos se cuantiza a BFP8 (8,64 bits por peso considerando todos los pesos publicados). El repositorio ocupa 16,2 GB.

Su relevancia es práctica: demuestra que un MoE de 15B puede servirse en un único chip Blackhole p300c con 87 tok/s de decodificación y 54,1 W de consumo de placa, con una fidelidad de 0,007404 de KL media frente a BF16 y 95,8% de coincidencia top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, exportada en teselas Tensix 32x32 |
| Parametros totales | 15B (según nombre del modelo base) |
| Parametros activos | 2,5B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b), 8,64 bits por peso; embeddings, routers y normalización en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en teselas nativas Tensix (carpeta `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con mezcla de expertos: 15B de parámetros totales y 2,5B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. Xylolabs no reentrena el modelo, sino que aplica una cuantización post-entrenamiento a BFP8 (formato de bloque de punto flotante de 8 bits) y reempaqueta los pesos en teselas de 32x32 compatibles con los núcleos Tensix de Blackhole y Wormhole. Los embeddings de tokens, los routers del MoE y las capas de normalización se conservan en BF16 para preservar la precisión en los puntos más sensibles del modelo.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, ni si se aplicaron etapas de RLHF o DPO; la model card de esta exportación solo remite a la ficha upstream de openbmb. La cuantización reporta una pérdida media de KL de 0,007404 frente a BF16, una coincidencia top-1 del 95,8% y 38/40 respuestas correctas en un conjunto de evaluación de 40 elementos, idéntico al resultado de BF16 (38/40).

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Razonamiento y conocimiento general, evaluados cualitativamente en el conjunto de 40 preguntas incluido en la model card.
- Explicación de conceptos técnicos y divulgativos (el ejemplo de inicio rápido pregunta "How do tides work?").
- Inferencia con decodificación trazada (`--trace`) y kernels optimizados en tensix-runner.
- Compatibilidad con ejecución multi-chip (la model card documenta despliegues con una y varias fichas).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido; deben considerarse no disponibles para esta exportación.
- Coincidencia exacta entre ejecución eager y trazada en decodificación greedy (32/32 en la prueba reportada).

## Casos de uso

- Servicio de texto en inglés y chino sobre aceleradores Tenstorrent: el modelo puede atender solicitudes de generación de texto directamente en Blackhole o Wormhole mediante tensix-runner, sin depender de GPUs NVIDIA o AMD, lo que resulta adecuado para entornos que ya operan hardware de Tenstorrent.
- Despliegue de bajo consumo en edge: con 54,1 W de placa y 0,615 J/token medidos en un p300c, encaja en aplicaciones donde la eficiencia energética por token es crítica, como asistentes locales o generación de texto en dispositivos con presupuesto térmico reducido.
- Generación de documentación técnica y resúmenes en entornos bilingües inglés-chino, aprovechando que el modelo base está entrenado en ambos idiomas y que la cuantización mantiene un 95,8% de coincidencia top-1 con BF16.
- Prototipado e investigación en aceleradores Tensix: los desarrolladores pueden usar la exportación para evaluar el rendimiento de MoE sobre Tensix sin partir de pesos BF16, con el trazado y los kernels de tensix-runner como herramientas de perfilado.
- Evaluación de calidad de cuantización: la carpeta incluye BENCHMARKS.md y accuracy-by-size.csv con métricas de KL y coincidencia top-1, útiles para comparar técnicas de cuantización sobre el mismo modelo base.
- Aplicaciones conversacionales básicas en local: la model card proporciona un flujo de inicio rápido con una pregunta concreta; aunque no se documenta el contexto máximo, el patrón de ejecución sirve para asistentes de un solo turno o de contexto moderado.
- Integración en pipelines de agentes de programación: la propia card sugiere un prompt para que un agente de código ejecute el modelo en tensix-runner, lo que permite automatizar la validación de despliegues en hardware Tenstorrent.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,007404 |
| Coincidencia top-1 | 95,8% |
| Respuestas correctas (conjunto de 40) | 38/40 (BF16: 38/40) |
| Bits por peso | 8,64 |

Rendimiento medido en un chip Tenstorrent Blackhole p300c (batch 1, decodificación trazada, ttnn 0.83.0, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia de placa | Energia | Runner |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp8` | 1 | 419,68 | 87,11 | 81,79 | 87,94 | 54,1 W | 0,615 J/tok | source of 2026-12-21 |
| `bfp8` | 1 | 341,50 | 75,48 | 71,75 | - | - | - | source of 2026-12-21 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Aceleradores Tenstorrent Blackhole (p300c) y Wormhole: la exportación está empaquetada en teselas nativas 32x32 para estas dos arquitecturas; el rendimiento documentado corresponde a un Blackhole p300c.
- Tamaño en memoria: el repositorio ocupa 16,2 GB; la carpeta `bfp8/` se distribuye con 8,64 bits por peso (incluyendo el embedding en BF16). Es previsible que la carga completa requiera capacidad de memoria comparable al tamaño de los pesos, aunque el requisito exacto de memoria del dispositivo no se detalla en la información disponible.
- GPU de consumo: no aplica; esta exportación no está pensada para GPUs convencionales y no se ofrecen pesos GGUF ni safetensors estándar para llama.cpp u Ollama.
- Plataformas de despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con `ttnn 0.83.0` y un directorio de kernels Tensix (`/path/to/tensix-kernels`).
- Rendimiento: 419,68 tok/s en prefill (pp512), 87,11 tok/s en decodificación a contexto 0, 81,79 tok/s a contexto 4096 y 87,94 tok/s en tg512 con un solo chip; 54,1 W de consumo y 0,615 J/token.
- Consistencia: 32/32 coincidencias exactas entre ejecución eager y trazada en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tenstorrent-Tensix (esta ficha) | 15B totales / 2,5B activos | no disponible | KL 0,007404 vs BF16; 87 tok/s en Blackhole p300c | Apache 2.0 | Hugging Face (exportación Tensix) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | referencia BF16: 38/40 | Apache 2.0 | Hugging Face (pesos originales) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo upstream en BF16; no se detallan en la información disponible otros modelos equivalentes ni sus métricas.

## Limitaciones y advertencias

- Dependencia de hardware específico: solo funciona en núcleos Tensix (Blackhole y Wormhole); no es directamente ejecutable en GPUs, CPUs ni en vLLM, llama.cpp o TGI.
- Dependencia de un runner y kernels externos: la ejecución requiere tensix-runner y un directorio de kernels Tensix, lo que añade una capa de mantenimiento y versionado (ttnn 0.83.0 en las pruebas).
- Repositorio muy reciente: creado el 11 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencias de uso en producción.
- Idiomas limitados: solo inglés y chino; no se documenta soporte multilingüe adicional.
- Contexto no documentado: se mide decodificación a 4096 tokens, pero la longitud máxima de contexto del modelo base no figura en la información disponible.
- Riesgo de alucinación inherente al modelo base: no se documentan mecanismos específicos de mitigación en esta exportación.
- Cuantización con pérdida: aunque la fidelidad es alta (95,8% top-1), existe una degradación medible frente a BF16 (KL 0,007404) que puede acumularse en tareas largas o de razonamiento.
- Sesgos: no hay información sobre sesgos del modelo base ni de la cuantización en la documentación disponible.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio.
- Marcas registradas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo base (versión concreta): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/tree/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6/README.md
- Runner de ejecución: https://github.com/XylolabsInc/tensix-runner
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-tenstorrent-tensix/
- Carpeta de pesos BFP8: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/tree/main/bfp8
