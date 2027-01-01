# zeekay/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B (edición MLX 4-bit) es un modelo especializado en generación de código y programación agéntica, distribuido en formato MLX cuantizado para Apple Silicon. El repositorio analizado, `zeekay/zen7-coder-35b-a3b-mlx-4bit`, es un fork de investigación personal de Zach Kelling (zeekay) derivado del paquete canónico `zenlm/zen7-coder-35b-a3b-mlx-4bit`, publicado por Zen LM y Hanzo AI en colaboración con Zoo Labs Foundation.

La arquitectura es un transformer híbrido con mezcla de expertos (MoE): 40 capas, 256 expertos enrutados de los que se activan 8 por token, y una ventana de contexto declarada de 1.048.576 posiciones. El empaquetado cuantiza 586 módulos a 4 bits y 76 módulos a 8 bits, todos con grupos de 64, y suma 57 tensores fusionados. El repositorio ocupa 31,4 GB en 8 ficheros, con pesos en safetensors repartidos en 7 shards.

Su relevancia práctica radica en ofrecer un MoE de código de gran contexto ejecutable localmente en equipos Apple Silicon mediante MLX, bajo licencia Apache-2.0. No obstante, el propio autor advierte de que no acompaña ningún informe de benchmarks, de que los checksums del manifiesto de release no coinciden con los de `config.json` y `tokenizer_config.json`, y de que la certificación de formato emparejado está sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (MoE), 40 capas, 8 expertos enrutados de 256 por token, pesos de recurrencia adicionales (`ple_layer_ids = [2]`) |
| Parametros totales | No disponible de forma verificada; la model card indica que el recuento de parametros del alcance no esta verificado y no debe inferirse del tamano de pesos |
| Parametros activos | No disponible (el sufijo A3B sugiere unos 3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | 1.048.576 posiciones (el autor aclara que el limite de posiciones no establece por si solo la calidad de recuperacion a esa longitud) |
| Tipos de cuantizacion | 4 bits en 586 modulos indexados y 8 bits en 76 modulos, todos con grupos de 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards; 2.271 nombres de tensor en el indice; 31.391.799.519 bytes indexados y 31.416.349.343 bytes totales en 8 ficheros |

## Arquitectura y entrenamiento

El modelo emplea un transformer híbrido con MoE de 40 capas. Cada token activa 8 de los 256 expertos enrutados, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El paquete incorpora 57 tensores fusionados y un fichero separado de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.824 bytes) asociado a `ple_layer_ids = [2]`. La configuracion MLX cuantiza 586 modulos a 4 bits y 76 a 8 bits con grupos de 64.

El identificador de release del registro de empaquetado es `v20261222-v2g-hardortho-a085`, y la model card cita `zenlm/zen7-35b-a3b` como modelo base. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre tecnicas de decodificacion especulativa o atencion lineal. La model card declara explicitamente que no se acompana ningun informe de benchmarks para este paquete.

## Capacidades

- Generacion de codigo como especialidad principal del modelo (etiqueta `code`).
- Programacion agéntica y razonamiento multi-paso orientado a tareas de desarrollo (etiqueta `agentic-coding`).
- Generacion de texto conversacional en ingles (`pipeline: text-generation`, `conversational`).
- Contexto largo declarado de hasta 1.048.576 posiciones, aunque sin garantia documentada de calidad de recuperacion a esa longitud.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.
- Multilingue: no; solo ingles.

## Casos de uso

- Asistentes de programacion locales en Mac: el modelo se puede cargar con MLX en un Apple Silicon y usarse como asistente de autocompletado y generacion de funciones dentro de un IDE, sin depender de APIs externas, gracias a la licencia Apache-2.0 y al empaquetado 4-bit.
- Agentes de refactorizacion sobre repositorios grandes: la ventana declarada de 1.048.576 posiciones permite, en principio, pasar ficheros y contexto de proyecto amplios; conviene validar la calidad de recuperacion en la longitud real de uso antes de produccion.
- Generacion de tests unitarios y documentacion: tareas de longitud media donde el modelo puede recibir el codigo fuente y devolver tests o comentarios en Markdown, integrándose en scripts de pre-commit o CI.
- Revisión de codigo automatizada: el modelo puede analizar diffs o ficheros completos y señalar problemas, con la cautela de revisar las salidas por riesgo de alucinacion en APIs inexistentes.
- Prototipado de chatbots tecnicos en ingles: su naturaleza conversacional permite construir asistentes internos de soporte a desarrolladores sobre documentacion propia.
- Experimentacion de investigacion con MoE cuantizado en MLX: el paquete incluye verificacion SHA256 y manifiestos, lo que lo hace util para estudios de cuantizacion 4/8 bits y de despliegue en Apple Silicon.
- Evaluacion comparativa de forks: al existir un fork personal sobre el paquete canonico, se puede usar para reproducir y auditar diferencias de empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no acompana ningun informe de benchmarks a estos pesos.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 31,4 GB en 8 ficheros, por lo que la inferencia requiere al menos ~32 GB de memoria unificada mas overhead de ejecucion y cache KV; con contexto muy largo el requisito crece de forma significativa.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada de 32 GB o superior (series M2/M3/M4 Max y Ultra); no es un formato CUDA, por lo que tarjetas NVIDIA como A100, H100 o RTX 4090 no lo ejecutan directamente con MLX.
- Cabe en consumer GPU del ecosistema Apple: si en equipos con 48-64 GB o mas de memoria unificada; en Mac de 32 GB queda muy justo y limita el contexto efectivo.
- Opciones de despliegue: libreria `mlx` en macOS; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete. La model card aporta un comando `hf download` con verificacion SHA256.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zeekay/zen7-coder-35b-a3b-mlx-4bit | 40 capas MoE, 8/256 expertos, totales no verificados | 1.048.576 posiciones | MLX safetensors 4/8 bits | Apache-2.0 | Fork personal; sin benchmarks; 31,4 GB en disco |
| zenlm/zen7-coder-35b-a3b-mlx-4bit | Mismo empaquetado canonico | 1.048.576 posiciones | MLX safetensors 4/8 bits | Apache-2.0 | Modelo base del fork; no disponible informacion adicional en esta ficha |
| zenlm/zen7-35b-a3b | No disponible | No disponible | No disponible | No disponible | Citado en la model card como modelo base de la familia |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de terceros para comparar rendimiento real frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sin benchmarks: no existe informe de rendimiento publicado para este paquete, por lo que no se puede certificar su calidad frente a otros modelos de codigo.
- Integridad de release: el manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los ficheros publicados a esa estampa.
- Carga del indice: el indice declara 31.391.799.519 bytes incluyendo 284.655 bytes de cabeceras de shard; un cargador que valide el indice contra los bytes de tensores unicamente (31.391.514.864) puede rechazar esta revision.
- Certificacion de formato emparejado sin verificar, segun la propia model card.
- Alcance de parametros no verificado: no se deben inferir el tamano de pesos ni la VRAM a partir del recuento de parametros del alcance.
- Contexto declarado frente a contexto usable: el autor advierte que el limite de 1.048.576 posiciones no garantiza la calidad de recuperacion a esa longitud.
- Idioma limitado a ingles (en); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion tipico en modelos de codigo sin benchmarks ni evaluacion publicada; conviene validar las salidas en pipelines de CI.
- Es un fork de investigacion personal (`zeekay-edition`), con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte o mantenimiento continuo.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar el fichero NOTICE y las atribuciones del proyecto base (Zen LM, Hanzo AI, Zoo Labs Foundation).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen7-coder-35b-a3b-mlx-4bit
- Paquete canonico base: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base de la familia: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums SHA256: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/NOTICE
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling (founding CTO): https://www.linkedin.com/in/zeekay/
