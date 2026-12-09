# TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ8e

## Resumen

LFM2.5-1.2B-Instruct-MLX-oQ8e es una distribucion cuantizada del modelo LFM2.5-1.2B-Instruct, publicada por el usuario TiGa-RCE en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado: el autor ha aplicado cuantizacion de precision mixta mediante la herramienta oQ (oMLX v0.8.6rc1) sobre los pesos originales de Liquid AI, y ha empaquetado el resultado en formato MLX para su ejecucion en hardware Apple Silicon.

El modelo base pertenece a la familia LFM2 de Liquid AI, disenada para despliegue eficiente en dispositivos. Con 1.170.340.608 parametros totales y un tamano de repositorio de 1,2 GB, esta pensado para inferencia local en equipos con memoria unificada, no para servidores de gran escala. La cuantizacion aplicada es de tipo affine de 8 bits con grupo de 64, lo que arroja una media efectiva de 8,501 bits por peso.

La relevancia de esta ficha es acotada: se trata de una republicacion de un modelo de terceros, sin pipeline declarado, sin licencia explicita en los metadatos y sin informacion sobre idiomas o benchmarks. Resulta util para quien quiera ejecutar LFM2.5-1.2B-Instruct en macOS con MLX sin tener que cuantizar el modelo por su cuenta, pero no aporta informacion nueva sobre capacidades o rendimiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2 de Liquid AI; detalles no incluidos en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit con grupo de 64 (99,989% de los pesos); BF16 (0,011%); media efectiva 8,501 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El tag `lfm2` sugiere que deriva de la familia LFM2 de Liquid AI, pero la model card de esta republicacion no describe la arquitectura (transformer, MoE, SSM o hibrida), ni el volumen de tokens de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: se aplico oQ (oMLX v0.8.6rc1) con cuantizacion de precision mixta, resultando en un 99,989% de los pesos en affine 8-bit con grupo de 64 y un residual del 0,011% en BF16. El checkpoint completo ocupa 1,244 GB (1,158 GiB). El autor indica que el modelo fue re-cuantizado el 2026-12-09 y recomienda volver a descargarlo si se tenia una copia anterior.

## Capacidades

- Generacion de texto e instrucciones: el sufijo "Instruct" del nombre indica ajuste para seguir instrucciones, aunque no se detalla el metodo de alineacion.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en Apple Silicon: el formato MLX permite inferencia nativa en chips de la serie M de Apple.

## Casos de uso

- Prototipado local en macOS: cargar el modelo con la libreria MLX en un Mac con chip M para experimentar con generacion de texto sin depender de servicios en la nube, aprovechando el formato ya cuantizado.
- Pruebas de integracion en pipelines MLX: validar flujos de inferencia y comparar el comportamiento del checkpoint cuantizado frente al modelo original antes de adoptar una version en produccion.
- Aplicaciones de escritorio con IA embebida: integrar el modelo en una app nativa de macOS que requiera generacion de texto offline con un consumo de almacenamiento de aproximadamente 1,2 GB.
- Evaluacion de la cuantizacion oQ: investigadores interesados en medir la perdida de calidad de la cuantizacion affine 8-bit con grupo de 64 frente a BF16 en un modelo de 1,2B parametros.
- Educacion y experimentacion: usar el modelo como base para talleres sobre cuantizacion y despliegue local, dado su tamano manejable y su formato estandar de safetensors.
- Benchmarking de hardware Apple: medir latencia y throughput de un modelo de 1,2B en distintos chips M para dimensionar despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits de la cuantizacion y el tamano del checkpoint, sin metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo original en BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 1,244 GB en disco; en memoria, la inferencia requiere espacio para pesos (aproximadamente 1,16 GiB) mas overhead de activaciones y cache KV, que no se especifica.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA o AMD en esta distribucion.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M y memoria unificada suficiente (8 GB o mas como referencia practica, aunque no confirmado por el autor).
- Opciones de despliegue: libreria MLX y herramientas compatibles con el formato MLX (el autor menciona oMLX). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-MLX-oQ8e (esta ficha) | 1,17B | no disponible | MLX safetensors 8-bit | no disponible | Hugging Face |
| LFM2.5-1.2B-Instruct (modelo base) | 1,17B | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de la misma categoria para establecer una comparativa tecnica fiable.

## Limitaciones y advertencias

- Licencia no declarada en los metadatos: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base LFM2.5-1.2B-Instruct de Liquid AI antes de cualquier despliegue en produccion.
- Modelo derivado y no oficial: se trata de una cuantizacion de terceros (usuario TiGa-RCE), no publicada por el equipo original; no hay garantia de soporte ni de mantenimiento.
- Perdida de calidad por cuantizacion: la conversion a 8 bits puede degradar ligeramente el rendimiento respecto al checkpoint en BF16; no se aportan metricas que lo cuantifiquen.
- Sin informacion sobre sesgos ni alucinacion: la model card no documenta evaluaciones de seguridad, sesgo o tendencia a la alucinacion.
- Idiomas no especificados: se desconoce el alcance multilingue real del modelo.
- Contexto desconocido: no se indica la longitud maxima de contexto, lo que impide planificar casos de uso con documentos largos.
- Dependencia de hardware Apple: el formato MLX limita su uso a ecosistemas Apple Silicon.
- Versionado: el autor actualizo el checkpoint el 2026-12-09; conviene verificar hashes o fecha de descarga para evitar mezclar versiones.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ8e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base LFM2.5-1.2B-Instruct de Liquid AI: no disponible en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponible
