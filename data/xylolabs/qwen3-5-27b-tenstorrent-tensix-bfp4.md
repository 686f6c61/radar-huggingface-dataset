# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos de Qwen/Qwen3.5-27B realizada por Xylolabs para su despliegue en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura multimodal image-text-to-text del original, pero almacena los pesos de las capas DeltaNet, atención y MLP en formato bfloat4_b (block floating point de 4 bits) empaquetados como tiles Tensix, mientras que el resto de tensores permanecen en bf16 o float32.

El paquete ocupa 20,6 GB en disco y presenta una divergencia media de 0,0254 en KL respecto al modelo base en BF16, lo que lo convierte en una alternativa de bajos requisitos de memoria para inferencia en hardware Tenstorrent. No es un checkpoint estándar de Transformers: requiere `tensix-runner` (versión e4361257 o posterior) para ejecutarse, o bien desempaquetarlo a BF16 mediante `tensix_bfp.packed` de `tensix-bfp-gptq` para cargarlo en Transformers.

Su relevancia radica en que permite ejecutar un modelo de 27B parámetros en NPUs Tensix con una huella de memoria reducida, algo poco común en el ecosistema open source, donde la mayoría de cuantizaciones de 4 bits se orientan a GPU (GGUF, AWQ, GPTQ).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet, atención y MLP (arquitectura base Qwen3.5) |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block floating point de 4 bits) en DeltaNet, atención y MLP; bf16/float32 en el resto |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors tras desempaquetar a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer multimodal de la familia Qwen3.5, orientado a agentes multimodales nativos según la cita del blog oficial. Incluye capas DeltaNet (mecanismo de atención lineal recurrente) junto con atención estándar y bloques MLP. La cuantización de Xylolabs aplica bfloat4_b —un formato de bloque de punto flotante de 4 bits con escala compartida— a las capas DeltaNet, atención y MLP, dejando el resto de parámetros en bf16 o float32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización se realizó mediante GPTQ con el formato BFP propietario de Xylolabs (`tensix-bfp-gptq`), y los pesos se almacenan como bytes de tiles Tensix que se cargan con `tensix-runner`. La divergencia KL media respecto a BF16 es de 0,0254, lo que indica una degradación moderada pero no despreciable.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes y texto combinados (capacidad heredada del modelo base Qwen3.5).
- Soporte multilingüe limitado a inglés y coreano según los metadatos del modelo.
- Capacidades de agente y razonamiento multi-paso propias de la familia Qwen3.5 (según la cita del blog "Towards Native Multimodal Agents").
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: el caso principal es ejecutar Qwen3.5-27B en Wormhole o Blackhole con 20,6 GB de pesos empaquetados, aprovechando la memoria reducida del formato bfloat4_b para modelos que en BF16 no cabrían en el dispositivo.
- Prototipado de agentes multimodales en hardware Tenstorrent: el pipeline image-text-to-text permite construir asistentes que reciben imágenes y texto en entornos con NPUs Tensix, usando `tensix-runner` como motor de ejecución.
- Evaluación de cuantización BFP4: investigadores pueden comparar la divergencia KL (0,0254) frente a BF16 para decidir si el formato es aceptable en sus tareas, usando el script de desempaquetado a BF16 para validar en Transformers.
- Despliegue en entornos con restricciones de memoria: al ocupar 20,6 GB, el modelo cabe en configuraciones de memoria moderadas donde un checkpoint BF16 de 27B (aproximadamente 54 GB) no sería viable.
- Investigación en atención lineal: las capas DeltaNet cuantizadas permiten estudiar el impacto de bfloat4_b en mecanismos de atención recurrente, un área menos explorada que la cuantización de atención estándar.
- Integración en pipelines de CI para validación de hardware: el comando `tensix-runner run` con una pregunta de prueba permite verificar que el entorno Tensix y la versión de `tensix-runner` (e4361257+) funcionan correctamente antes de desplegar cargas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la divergencia KL media respecto a BF16 (0,0254) y remite a `BENCHMARKS.md` para comparativas completas, sin incluir cifras en el texto proporcionado. Tampoco hay resultados headline en Blackhole (TT-QuietBox 2) según la propia model card.

## Requisitos de hardware

- VRAM/memoria estimada: 20,6 GB de pesos empaquetados en disco; la memoria de inferencia en dispositivo depende de la configuración de tiles Tensix y no está detallada en la información disponible.
- GPU recomendadas: no aplica; el modelo está diseñado para NPUs Tenstorrent Tensix (Wormhole y Blackhole), no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible en el formato empaquetado; tras desempaquetar a BF16 (aproximadamente 54 GB para 27B parámetros) requeriría GPUs de gama alta o múltiples GPU.
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior) para ejecución nativa en Tensix; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a BF16 y cargar en Transformers. vLLM, llama.cpp, Ollama y TGI no están soportados en el formato empaquetado según la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 | 27B | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen3.5-27B (GGUF, AWQ, GPTQ) | 27B | no disponible | GGUF/AWQ/GPTQ | Apache 2.0 | GPU/CPU |

La diferencia clave frente al modelo base y a las cuantizaciones orientadas a GPU es el formato de almacenamiento (tiles Tensix) y el hardware objetivo (NPUs Tenstorrent). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un checkpoint estándar de Transformers: requiere `tensix-runner` e4361257 o posterior, o desempaquetado previo a BF16, lo que añade fricción operativa.
- La cuantización bfloat4_b introduce una divergencia KL media de 0,0254 respecto a BF16; puede degradar tareas sensibles a precisión numérica.
- Idiomas soportados limitados a inglés y coreano; el español no figura entre los idiomas declarados.
- No hay resultados headline en Blackhole (TT-QuietBox 2) según la model card.
- El recuento de parámetros de 27B procede del nombre del modelo base y no está verificado; no debe inferirse VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; aplican los del modelo base Qwen3.5-27B.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los cambios listados en `NOTICE` y la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
