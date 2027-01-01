# qwfasf/Qwen4-35B-A3B-UnrealEngine

## Resumen

Qwen4-35B-A3B-UnrealEngine es un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario qwfasf el 29 de diciembre de 2026. Está orientado específicamente al desarrollo con Unreal Engine en chino, cubriendo C++, interfaces de Blueprint, renderizado en GPU, HLSL, Niagara, Lua, UnLua, TypeScript, callbacks asíncronos y aclaración de requisitos. Se distribuye como modelo BF16 completo con un LoRA de factor 0,125 ya fusionado, además de adaptadores PEFT independientes y cinco variantes GGUF cuantizadas para inferencia de texto.

El modelo parte de una arquitectura MoE (mixture of experts) con 35B de parámetros totales y 3B activos, según indica su nombre y las referencias a "120 proyecciones de expertos enrutados" y "130 proyecciones LoRA" presentes en la model card. El repositorio ocupa 291,4 GB e incluye pesos en safetensors (BF16) y GGUF, con licencia Apache 2.0. El pipeline declarado es image-text-to-text, aunque el autor advierte que el GGUF principal está pensado para inferencia de texto y que la versión base incorpora componentes de visión y de predicción multi-token.

Su relevancia radica en que ofrece un ajuste fino de dominio muy especializado (Unreal Engine) con una evaluación detallada por categorías y por intensidad de LoRA (0,125× a 1,0×), lo que permite a desarrolladores e investigadores elegir el equilibrio entre capacidad general y precisión en tareas concretas de Unreal Engine. Los datos de evaluación muestran que 0,125× obtiene la mejor puntuación global (80,91/100) mientras que 1,0× maximiza los aciertos en módulos específicos de UE (126/160).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); familia qwen4_moe; incluye componentes de visión y predicción multi-token en el modelo base |
| Parámetros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (completo), GGUF: NVFP4, IQ4_XS, Q4_K_M, Q5_K_M, IQ3_M; LoRA en PEFT (r=16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards, 113,65 GB), GGUF (dos shards por formato), adaptadores PEFT |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`), un transformer MoE con 35B de parámetros totales y 3B activos, con 120 proyecciones de expertos enrutados y 130 proyecciones objetivo de LoRA. El ajuste se realizó mediante LoRA de rango 16, con dos variantes: una recomendada (alpha=2, equivalente a 0,125×) y una completa (alpha=16, equivalente a 1,0×). Ambas comparten las mismas matrices A y B; la diferencia de intensidad reside en el escalado `alpha/r` definido en `adapter_config.json`.

El checkpoint BF16 del repositorio y las cinco variantes GGUF ya incorporan la LoRA 0,125× fusionada, por lo que no debe volverse a cargar la LoRA sobre ellos. Las cuantizaciones GGUF emplean precisión mixta: NVFP4 para las 120 proyecciones de expertos enrutados (más escalas independientes de expertos), IQ4_XS para expertos enrutados con vocabulario IQ4_NL, Q4_K y Q6_K mezclados para Q4_K_M, Q5_K y Q6_K para Q5_K_M, e IQ3_S con vocabulario IQ4_NL para IQ3_M. Las 130 proyecciones LoRA se empaquetan en 100 tensores guardados en Q8_0. No se usaron matrices de calibración de activación independientes. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y código para desarrollo con Unreal Engine: C++, interfaces Blueprint, HLSL, Niagara, Lua, UnLua y TypeScript.
- Razonamiento sobre implementación: discusión de esquemas de solución, comprobación de interfaces y planificación de orden de ejecución.
- Aclaración de requisitos y descomposición de tareas de desarrollo.
- Razonamiento multi-paso en el ámbito de asincronía, callbacks y ciclo de vida de recursos.
- Capacidades multilingües limitadas a chino e inglés.
- Componentes de visión y predicción multi-token presentes en el modelo base, aunque el GGUF principal está orientado solo a texto.
- Soporte de cuantización GGUF (llama.cpp con soporte de `qwen4exp`, multi-shard y los tipos de cuantización empleados).

## Casos de uso

- Asistencia en desarrollo de C++ en Unreal Engine: el modelo responde preguntas sobre llamadas a miembros y declaraciones/definiciones con alta precisión (117/135 en llamadas a miembros y 49/49 en declaraciones/definiciones con ambas ordenaciones en 0,125×), útil como copiloto en revisión de código.
- Integración de módulos y dependencias: su conocimiento de módulos de UE (hasta 148/158 en 1,0×) lo hace adecuado para resolver problemas de inclusión de módulos y dependencias en archivos Build.cs.
- Diseño de pipelines de renderizado y shaders HLSL: con puntuación de 188/211 en píxeles y filtrado (0,125×), es útil para escribir y depurar superficies, post-procesado y operaciones de píxel.
- Implementación de sistemas asíncronos y callbacks: sus 38/75 en callbacks asíncronos y puntuaciones de 16/19 en reproducción de callbacks lo señalan para revisar y redactar código de flujos asíncronos.
- Programación de script de nivel con UnLua/Lua: el modelo puede proponer pequeños fragmentos de código y explicar la interacción entre Lua y C++.
- Discusión de diseño y aclaración de requisitos: útil para convertir especificaciones ambiguas de juego o herramientas en tareas técnicas concretas antes de implementarlas.
- Formación y soporte a desarrolladores: como referencia para preguntas frecuentes sobre APIs, ciclo de vida de recursos y convenciones de módulos.

## Benchmarks y rendimiento

Los resultados proceden de la evaluación interna del autor (no de benchmarks estándar como MMLU o HumanEval). Se reportan por intensidad de LoRA.

| Versión | Principal /100 | Respuesta corta /972 | Opción original /420 | Opción reordenada /420 | Ambas correctas /420 | Específico UE /160 | Global /100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BaseModel | 83,44–84,03 | 664–672 | 412–416 | 415–416 | 410–413 | 79–84 | 80,25–80,46 |
| 0,125× | 83,31 | 658 | 416 | 415 | 414 | 96 | 80,91 |
| 0,25× | 82,31 | 649 | 409 | 413 | 406 | 100 | 80,27 |
| 0,5× | 78,92 | 583 | 413 | 409 | 406 | 83 | 76,13 |
| 0,75× | 65,75 | 474 | 346 | 349 | 308 | 89 | 64,71 |
| 1,0× | 59,87 | 384 | 345 | 329 | 281 | 126 | 61,82 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 113,65 GB en disco (33 shards), por lo que requiere múltiples GPU de gama alta (p. ej. 2×H100 80 GB o 4×A100 80 GB) para carga completa.
- Tamaños GGUF: IQ3_M 28,90 GB, IQ4_XS 32,01 GB, Q4_K_M 36,96 GB, NVFP4 43,27 GB y Q5_K_M 48,01 GB; el espacio en VRAM depende del contexto, KV-cache y descarga a CPU. Las variantes IQ4_XS e IQ3_M podrían caber en una RTX 4090 (24 GB) solo con descarga parcial a CPU o contextos reducidos; Q4_K_M en adelante requieren GPU de 48 GB o más para residir completas.
- GPU recomendadas: H100/A100 80 GB para BF16 o GGUF de mayor tamaño; RTX 4090/RTX 5090 para IQ4_XS/IQ3_M con offload.
- Opciones de despliegue: Transformers con soporte `qwen4_moe` (BF16 + LoRA PEFT), llama.cpp con soporte `qwen4exp`, multi-shard y tipos de cuantización correspondientes (GGUF). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento evaluado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UnrealEngine (0,125×) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | 80,91/100 global interno; 96/160 específico UE |
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | Apache 2.0 | Hugging Face | 80,25–80,46/100 global interno; 79–84/160 específico UE |
| Otras variantes del mismo fine-tune (0,25×–1,0×) | Igual | Igual | Apache 2.0 | Hugging Face | 80,27/100 (0,25×) a 61,82/100 (1,0×) |

No se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el repositorio; el tamaño de pesos y la VRAM deben estimarse a partir de los ficheros, no del nombre.
- El checkpoint BF16 y los GGUF ya tienen la LoRA 0,125× fusionada: cargar otra LoRA encima produce un resultado incorrecto.
- Los LoRA independientes solo deben aplicarse sobre el modelo base original (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`); si el backend renombra capas, la adaptación puede no montarse correctamente.
- Las cuantizaciones GGUF son de texto; la visión del modelo base no está soportada en esa ruta.
- NVFP4 en este repositorio es un formato GGUF de llama.cpp, no un checkpoint NVFP4 nativo de TensorRT-LLM.
- El código generado debe compilarse y probarse en la versión de Unreal Engine objetivo; el autor lo advierte explícitamente.
- El ajuste 1,0× degrada respuestas cortas y preguntas de elección múltiple (384/972 y 281/420 en ambas ordenaciones), por lo que no es adecuado para tareas generales.
- Riesgo de alucinación en APIs, nombres de módulos y versiones específicas de UE, especialmente fuera del dominio evaluado.
- No hay información sobre sesgos, longitud de contexto ni estrategias de mitigación de alucinaciones.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin garantía; conviene revisar las condiciones del modelo base Qwen.
- Los benchmarks son internos y no comparables con evaluaciones estándar externas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- LoRA recomendado (0,125×): https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/tree/main/adapters/lora-0.125
- LoRA completo (1,0×): https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/tree/main/adapters/lora-1.0
- GGUF NVFP4: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/tree/main/GGUF/NVFP4
- GGUF IQ4_XS: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/tree/main/GGUF/IQ4_XS
- GGUF Q4_K_M: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/tree/main/GGUF/Q4_K_M
- GGUF Q5_K_M: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/tree/main/GGUF/Q5_K_M
- GGUF IQ3_M: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/tree/main/GGUF/IQ3_M
- Sumas de verificación: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/blob/main/SHA256SUMS
- Notas del tokenizador: https://huggingface.co/qwfasf/Qwen4-35B-A3B-UnrealEngine/blob/main/README-tokenizer.md
