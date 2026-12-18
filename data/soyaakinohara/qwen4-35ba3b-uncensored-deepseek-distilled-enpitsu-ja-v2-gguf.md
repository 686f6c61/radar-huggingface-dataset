# soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF

## Resumen

Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2 (GGUF) es una cuantización GGUF en formato `UD-Q4_K_XL` de un ajuste fino DPO en japonés sobre `yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16`, publicado por el usuario soyaakinohara. El modelo parte de una arquitectura Qwen4 MoE (etiquetada como `qwen4_moe`) con 56.376.690.560 parámetros totales en los metadatos del Hub y un nombre que indica 35B totales con 3B activos, orientada a conversación en japonés e inglés.

El ajuste DPO se realizó con 2.000 pares on-policy de mínima diferencia en japonés editados con DeepSeek v4.1 Flash, con el objetivo de eliminar la fuga residual de chino simplificado y conservar la precisión de tool calling. El autor lo publica como versión experimental: mejora la fluidez natural en japonés con el modo de razonamiento desactivado, pero presenta bucles de repetición en generaciones largas (aproximadamente 2.000-8.000 caracteres o más).

La relevancia práctica está en que ofrece pesos GGUF listos para motores compatibles con Qwen4 (Strata y llama.cpp), con un perfil de expertos para enrutamiento y presets de muestreo verificados, lo que permite ejecutarlo en configuraciones de consumo como 2× RTX 5060 Ti de 16 GB a 105-122 tok/s según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (etiqueta `qwen4_moe`), con mezcla de expertos y tabla de embeddings n-gram PLE |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona contextos de 50k+ tokens en pruebas de estabilidad |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (dos shards: ~22,33 GB y ~13,11 GB); proyector de visión en BF16 (~0,84 GB) |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) según las etiquetas; la model card no detalla cobertura adicional |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multishard), más `mmproj-BF16.gguf`, `expert-profile-40x256.bin` y `recommended_sampling.json` |

## Arquitectura y entrenamiento

El modelo es una variante MoE de la familia Qwen4, con 56.376.690.560 parámetros totales en los metadatos y una nomenclatura 35B-A3B que sugiere 35.000 millones de parámetros totales y 3.000 millones activos por token. La cuantización GGUF incluye un shard principal con el tronco y los expertos MoE, y un segundo shard con la tabla de embeddings n-gram PLE. El autor indica que 220 tensores densos, de atención y de expertos compartidos entrenados en `Q8_0` se fusionaron de forma quirúrgica desde el adaptador LoRA de DPO, con verificación de permutación de cabezas GDN de Qwen4 a `cos > 0.99989`.

El entrenamiento del ajuste fino consistió en DPO on-policy con 2.000 pares de mínima diferencia en japonés, editados por DeepSeek v4.1 Flash. El objetivo declarado fue eliminar la fuga residual de chino simplificado manteniendo el 100 % de precisión en tool calling. El autor recomienda parámetros de muestreo específicos para evitar bucles: `temperature=0.65` o `0.7`, `top_p=0.88` o `0.90`, `top_k=20`, `min_p=0.04`, `presence_penalty=0.4` o `0.8` y `penalty_last_n=128`, con `repetition_penalty=1.0`. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF adicional.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con mejor fluidez natural en japonés cuando el modo de razonamiento está desactivado (`enable_thinking=False` o `reasoning_effort="off"`).
- Razonamiento con modo thinking activable, con etiquetas think internas y un presupuesto de razonamiento configurable (`reasoning_budget_tokens=4096` en el preset recomendado).
- Tool calling y function calling en ambos modos (thinking activado y desactivado), con una precisión del 100 % reportada por el autor tras el DPO.
- Capacidades multimodales: el repositorio incluye un proyector de visión `mmproj-BF16.gguf` (~0,84 GB), lo que indica soporte de entrada de imágenes en motores compatibles.
- Soporte de contextos largos, con pruebas del autor en ventanas de 50k+ tokens usando los parámetros de muestreo recomendados.
- Perfil de enrutamiento de expertos (`expert-profile-40x256.bin`) para el motor Strata.
- Supresión de fuga de chino simplificado como característica específica del ajuste DPO.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno con contexto largo (el autor valida 50k+ tokens con los parámetros recomendados) y tool calling para consultar sistemas internos, lo que encaja en soporte automatizado en japonés.
- Asistentes de código con tool calling: la precisión del 100 % en tool calling reportada permite integrarlo en pipelines que invocan herramientas externas, aunque conviene limitar las respuestas a longitudes medias para evitar bucles de repetición.
- Generación de documentación técnica en japonés e inglés: adecuado para resúmenes, explicaciones y traducción bidireccional ja-en, con la ventaja de que el modo thinking desactivado produce frases japonesas más naturales y rápidas.
- Procesamiento de imágenes con descripción textual: gracias al proyector de visión incluido, puede usarse para extraer texto o describir capturas en flujos de accesibilidad o indexación documental.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización `UD-Q4_K_XL` (~35,4 GB en dos shards) permite ejecución en configuraciones como 2× RTX 5060 Ti de 16 GB a 105-122 tok/s en Strata, según el autor.
- Agentes multi-paso con razonamiento acotado: el preset con `effort=low` y `reasoning_budget_tokens=4096` está pensado para tareas de agente donde se necesita razonamiento sin disparar el coste ni la latencia.
- Experimentación con modelos sin censura en japonés: el ajuste "uncensored" y la eliminación de fuga de chino lo hacen útil para investigación sobre alineamiento y comportamiento multilingüe, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas operativas: 105-122 tok/s de decodificación en 2× RTX 5060 Ti de 16 GB con Strata, 100 % de precisión en tool calling y verificación de la permutación de cabezas GDN con `cos > 0.99989`.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos GGUF `UD-Q4_K_XL` ocupan ~22,33 GB (shard principal) más ~13,11 GB (tabla PLE), es decir, ~35,4 GB en total; el proyector de visión añade ~0,84 GB. Con overhead de contexto y caché KV, se necesita un total superior a 36 GB de VRAM para cargar todo en GPU.
- GPU recomendadas: el autor reporta funcionamiento en 2× RTX 5060 Ti de 16 GB (32 GB de VRAM combinada) con Strata; para cargar los pesos completos en una sola GPU se requeriría una A100 de 80 GB, H100 o similar.
- GPU de consumo: cabe en configuraciones multi-GPU de consumo como 2× RTX 5060 Ti de 16 GB; en una única RTX 4090 de 24 GB no caben los ~35,4 GB de pesos en cuantización Q4, por lo que haría falta offload a CPU o una cuantización más agresiva (no incluida en el repositorio).
- Opciones de despliegue: Strata (motor principal, con `expert-profile-40x256.bin` y presets de muestreo) y llama.cpp mediante `llama-server`; la model card incluye ejemplos de lanzamiento para ambos.
- Latencia y throughput: 105-122 tok/s de decodificación en 2× RTX 5060 Ti de 16 GB con Strata, según el autor. No se proporcionan cifras de latencia por token ni de throughput en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2 (GGUF) | 56.376.690.560 totales (nombre 35B-A3B, 3B activos) | No disponible explícito; validado a 50k+ tokens | Sin benchmarks publicados; 105-122 tok/s en 2× RTX 5060 Ti | Apache-2.0 | Hugging Face, GGUF |
| yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16 (modelo base) | 35B-A3B según nombre | No disponible | No disponible | No disponible en la información | Hugging Face, BF16 |
| soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2 (BF16) | 56.376.690.560 totales | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- Versión experimental: el autor advierte de bucles de repetición en generaciones largas (aproximadamente 2.000-8.000 caracteres o más), especialmente en novelas, explicaciones extensas y chats multi-turno con thinking desactivado.
- Los parámetros de muestreo por defecto de Qwen4 (`temperature=1.0`, `top_p=0.95`, `min_p=0.0`) no producen la mejor calidad en japonés ni estabilidad en contexto largo; es obligatorio aplicar los presets recomendados.
- En Strata, `strata launch` elimina `presence_penalty` y `penalty_last_n` del JSON de arranque, por lo que hay que editar la configuración manualmente para mantenerlos activos.
- Riesgo de fuga de chino simplificado si se usa `presence_penalty` alto (1,2-1,5) sin ventana de penalización; el ajuste DPO lo mitiga, pero la interacción con parámetros de muestreo es sensible.
- Sesgos conocidos: no se documentan en la información disponible; el etiquetado "uncensored" implica que el modelo puede producir contenido que otros modelos rechazarían, lo que exige controles de moderación en producción.
- Cobertura de idiomas limitada a japonés e inglés según las etiquetas; no hay datos sobre otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no detalladas en la información disponible.
- La cuantización Q4 puede degradar la calidad respecto al BF16 original; el autor no publica comparativas de calidad entre cuantizaciones.
- El repositorio ocupa 39,0 GB y los pesos requieren más de 36 GB de VRAM para cargarse completos en GPU, lo que limita su despliegue en hardware de consumo de una sola tarjeta.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF
- Modelo base BF16 de soyaakinohara: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2
- Modelo base de yasono-enpitsu: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16
- README en japonés: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF/blob/main/README_ja.md
- Presets de muestreo: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF/blob/main/recommended_sampling.json
