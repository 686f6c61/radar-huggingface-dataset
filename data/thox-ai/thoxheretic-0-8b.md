# Thox-ai/ThoxHeretic-0.8B

## Resumen

ThoxHeretic-0.8B es un modelo de generacion de texto de 0,8B parametros desarrollado por THOX.ai LLC, destilado a partir del modelo profesor ThoxHeretic-9B (cuantizado en Q4_K_M) sobre la base de Qwen/Qwen3.5-0.8B. El objetivo es ofrecer un modelo pequeno capaz de ejecutarse en dispositivos locales con recursos muy limitados (incluidos placas Allwinner A733 con 4 GB de RAM y moviles iPhone mediante MLX), manteniendo la arquitectura y el tokenizador del modelo base.

La relevancia del lanzamiento radica en su enfoque on-device: incluye tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0) listas para Ollama, un build MLX 4-bit para Apple y un proyector de vision F16 para llama.cpp. El modelo esta pensado para chat local, resumenes cortos y borradores, con una ventana de contexto configurada de 4.096 tokens. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B (no se detalla variante interna) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto configurado en Ollama) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B como estudiante y aplica destilacion de conocimiento desde ThoxHeretic-9B (profesor cuantizado en Q4_K_M). El entrenamiento consistio en un ajuste fino completo durante 1 epoca y 250 pasos de optimizador, segun los datos declarados en la model card. El dataset citado en las etiquetas es HuggingFaceH4/ultrachat_200k. La torre de vision del modelo base se mantuvo congelada durante la destilacion de texto, y el proyector de vision se distribuye como un archivo F16 independiente para llama.cpp.

El estudiante conserva la arquitectura del modelo base y aprende de las respuestas y preferencias de token del profesor. La model card no detalla la composicion completa del dataset, el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional en ingles para chat local.
- Resumenes cortos y redaccion de borradores.
- Razonamiento basico y resolucion de problemas matematicos elementales (se evalua GSM8K y MATH L1-4, aunque los resultados por cuantizacion no estan publicados).
- Soporte de tool calling nativo (se evalua "Tool calls (native / exact)").
- Modo de pensamiento configurable: la model card indica desactivar el pensamiento (`--think=false` en Ollama) para replicar los ajustes de generacion reportados; se mencionan etiquetas think en la documentacion.
- Capacidades de vision a traves del proyector F16 separado para llama.cpp (la torre de vision no se entreno durante la destilacion).
- Ejecucion on-device en Ollama, MLX y llama.cpp.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Chat local en dispositivos de bajos recursos: el modelo cabe en 1.078 MiB de memoria estimada con Q8_0 y contexto de 4.096 tokens, lo que permite ejecutarlo en placas Allwinner A733 con 4 GB de RAM (alias ThoxAir) o en iPhone mediante MLX 4-bit.
- Asistentes de redaccion y borradores: adecuado para generar checklists, resumenes de notas de proyecto y textos cortos en ingles, tal como muestra el ejemplo de la model card con Ollama.
- Automatizacion de tool calling en flujos simples: el modelo soporta llamadas a herramientas nativas, lo que permite integrarlo en agentes ligeros que consulten APIs o ejecuten acciones acotadas.
- Procesamiento de documentos con vision en local: combinando el modelo de texto con el proyector F16 en llama.cpp se pueden describir imagenes o extraer texto en entornos sin conexion.
- Prototipado rapido en entornos de desarrollo: al estar disponible en Ollama con tags versionados (`latest`, `thoxair`, `thoxmini`, `thoxclip`, `thoxultra`), se puede desplegar en minutos para pruebas de integracion.
- Educacion e investigacion sobre destilacion: el modelo sirve como caso de estudio reproducible de destilacion de un profesor de 9B a un estudiante de 0,8B con ajuste fino completo en 250 pasos.
- Inferencia embebida en aplicaciones de escritorio o moviles: el build MLX 4-bit y los GGUF permiten distribuir el modelo dentro de apps sin depender de la nube.

## Benchmarks y rendimiento

La model card indica que los resultados por cuantizacion no estan disponibles y que las puntuaciones base frente a estudiante provienen del entorno de evaluacion del entrenamiento, pero no se publican cifras concretas en la informacion proporcionada.

| Size | File | GSM8K | MATH L1–4 | ARC-C | Tool calls (native / exact) |
|---|---|---|---|---|---|
| Q4_0 | 501 MB | – | – | – | – |
| Q4_K_M | 535 MB | – | – | – | – |
| Q8_0 | 812 MB | – | – | – | – |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con contexto de 4.096 tokens y margen de runtime: 1.078 MiB con Q8_0 (segun la model card; excluye sistema operativo y proyector de vision).
- Tamano de archivo por cuantizacion: Q4_0 501 MB, Q4_K_M 535 MB, Q8_0 812 MB.
- Dispositivos objetivo declarados: ThoxAir (Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB), ThoxMini (Allwinner A733, 12 GB), ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB).
- Compatible con Apple mediante MLX 4-bit (iPhone y runtimes Apple compatibles).
- Opciones de despliegue: Ollama (tags `latest`, `thoxair`, `thoxmini`, `thoxclip`, `thoxultra`), llama.cpp (con proyector de vision F16), MLX, transformers.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU y dispositivos embebidos, no se documentan requisitos de GPU dedicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxHeretic-0.8B | 752 M | 4.096 | Apache-2.0 | HF, Ollama, MLX, llama.cpp | Destilado de ThoxHeretic-9B |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | no disponible | HF | Modelo base del estudiante |
| ThoxHeretic-9B | 9 B (profesor) | no disponible | no disponible | HF | Profesor usado en la destilacion |

No se dispone de datos de benchmarks ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- La model card advierte de que el modelo puede omitir detalles, malinterpretar instrucciones y producir errores con seguridad.
- La evaluacion de rechazos se basa en contar marcadores de texto en dos conjuntos de prompts; no mide correccion factual ni seguridad real de las respuestas.
- Los benchmarks por cuantizacion no estan publicados; solo se hicieron pruebas de humo de generacion de texto.
- La torre de vision no se entreno durante la destilacion de texto, por lo que las capacidades visuales dependen del proyector F16 separado y del modelo base.
- El contexto esta limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Aunque la licencia es Apache-2.0, se recomienda revisar los terminos del modelo base Qwen/Qwen3.5-0.8B antes de uso comercial.
- La model card incluye notas de fundador y de la Chief Agentic Officer que no afectan a las condiciones tecnicas de uso, pero conviene revisarlas para contexto.
- El modelo esta pensado para chat local y borradores; no se recomienda para tareas de alta precision sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset citado: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Referencia arXiv de destilacion: https://arxiv.org/abs/1503.02531
