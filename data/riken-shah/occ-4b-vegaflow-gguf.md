# riken-shah/OCC-4B-Vegaflow-GGUF

## Resumen

OCC-4B-Vegaflow-GGUF es una cuantización en formato GGUF del modelo OCC-4B-Vegaflow, un checkpoint de 4.000 millones de parámetros especializado en control de escritorio (*computer use*) en macOS. Lo publica el usuario de Hugging Face riken-shah y deriva del modelo base occ-ai/OCC-4B, a su vez construido sobre la arquitectura Qwen3.5-4B de Qwen y afinado con GRPO-RL. La variante Vegaflow añade un adaptador LoRA de la técnica WiSE-FT que fusiona el ajuste supervisado con datos de política (DAgger/DPO) directamente en los pesos del modelo base.

El modelo está pensado como el motor local por defecto de la aplicación Vegaflow en su nivel "Fast · Default", con un tamaño de descarga inferior a 3 GB y una sola cuantización publicada, Q4_K_M. Su relevancia radica en que demuestra que un modelo de 4B cuantizado a 4 bits puede ejecutar tareas de automatización de interfaz gráfica (controles de macOS, aplicaciones cruzadas, CLIs de programación) en hardware local con Metal, sin depender de APIs en la nube.

El repositorio ocupa 2,8 GB y contiene un único archivo GGUF verificado con SHA256. La licencia es Apache-2.0, la misma del modelo base y de la arquitectura upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (etiqueta `qwen3_5`); adaptador LoRA fusionado |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16 convertido y cuantizado a Q4_K_M) |
| Tamaño del archivo | 2.815.891.392 bytes (Q4_K_M) |
| Modelo base | occ-ai/OCC-4B (Qwen/Qwen3.5-4B GRPO-RL) |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y hereda la arquitectura transformer de Qwen3.5. Sobre occ-ai/OCC-4B se fusiona el adaptador `v3-wise` de Vegaflow, un WiSE-LoRA con rango 16 y escala 2,0 que combina `0,35 * SFT + 0,65 * on-policy DAgger/DPO`. La fusión se aplicó en float32 sobre las 124 capas de texto (`124/124`) y el resultado se pasó a bfloat16 antes de convertir a GGUF y cuantizar a Q4_K_M, evitando así pérdida por doble cuantización.

El modelo base occ-ai/OCC-4B se entrenó con GRPO-RL (Group Relative Policy Optimization) según la model card. Las etiquetas del repositorio incluyen `computer-use`, `macos`, `lora` y `wise-ft`, lo que confirma que el ajuste está orientado a tareas de control de interfaz en macOS y a la combinación por interpolación de pesos (WiSE-FT) entre el modelo supervisado y el de política online.

## Capacidades

- Control de escritorio en macOS: interacción con controles del sistema y aplicaciones nativas.
- Automatización de aplicaciones cruzadas (*cross-app*), según los pilares evaluados en la verificación.
- Interacción con CLIs de programación (categoría "coding CLIs" en el informe de benchmarks).
- Tareas de correo electrónico y redacción de prosa.
- Gestión de juegos (categoría "games" en la verificación).
- Pedir aclaraciones ante instrucciones ambiguas (pilar "clarify").
- Salida estructurada compatible con gramática GBNF (`JSON_GBNF` en `node-llama-cpp`).
- Capacidad conversacional (etiqueta `conversational` del repositorio).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Automatización de tareas repetitivas en macOS: el modelo puede ejecutar secuencias sobre controles del sistema (100 % de acierto en el pilar de controles de macOS en la verificación GGUF), apropiado para flujos de trabajo internos ejecutados en local.
- Asistente de escritorio integrado en una aplicación: al ser el modelo por defecto del nivel "Fast · Default" de Vegaflow, puede embeberse en apps de escritorio con un peso de descarga inferior a 3 GB y carga en 1,03 s.
- Redacción y gestión de correo: el 100 % en el pilar de email/prosa lo hace adecuado para borradores, respuestas y clasificación dentro de clientes de correo.
- Asistencia en CLIs de desarrollo: con un 80 % en el pilar de CLIs de programación, puede interpretar salida de terminal y proponer comandos o correcciones en entornos de desarrollo local.
- Orquestación entre aplicaciones: con un 80 % en el pilar *cross-app*, sirve para traspasar datos de una aplicación a otra (por ejemplo, de un gestor de notas a un calendario) mediante automatización de la interfaz.
- Flujos que requieren aclaración: el 80 % en el pilar de clarificación indica que el modelo puede detenerse y pedir información antes de ejecutar acciones destructivas.
- Entornos con requisitos de privacidad: al ejecutarse en local con GGUF y Metal, es apto para escritorios de trabajo que no pueden enviar datos a APIs externas.
- Automatización de pruebas de interfaz: puede usarse como agente de pruebas que interactúa con controles de macOS en pipelines de QA.

## Benchmarks y rendimiento

Tabla tomada de los datos publicados en la model card (la primera fila es sobre la referencia fusionada en 4 bits con MLX, no sobre el GGUF):

| Evaluación | Resultado | Referencia |
|---|---|---|
| OOD-140 no visto (MLX 4 bits, referencia) | 83,6 % (117/140) | +27,2 puntos frente a Qwen3.5-4B sin ajustar (56,4 %, 79/140) |
| Verificación GGUF en LocalProvider (node-llama-cpp 3.22.4 + Metal + JSON_GBNF) | 32/40 (80,0 %) estratificado en 8 pilares | 100 % email/prosa, 100 % controles macOS, 80 % CLIs de código, 80 % cross-app, 80 % aclaración, 80 % juegos |
| Carga del GGUF | 1,03 s | — |
| Memoria residente (RSS) | 3,35 GB | 0 errores durante la verificación |

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M: aproximadamente 2,6-2,8 GB de pesos más overhead; la verificación en Metal reporta 3,35 GB de RSS.
- GPU recomendadas: Apple Silicon con Metal (verificado con `node-llama-cpp`); tarjetas consumer con al menos 4 GB de VRAM son suficientes para el modelo cuantizado.
- Cabe en GPU consumer: sí, en cualquier tarjeta con ≥ 4 GB de VRAM (por ejemplo, RTX 3050/3060 y superiores) y en Apple Silicon.
- Opciones de despliegue: `node-llama-cpp@3.22.4` (verificado), llama.cpp, Ollama y cualquier runtime compatible con GGUF; la model card no verifica vLLM ni TGI para este checkpoint.
- Latencia y throughput: no se publican números de tokens por segundo; el único dato de latencia disponible es el tiempo de carga de 1,03 s en el entorno verificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OCC-4B-Vegaflow-GGUF | 4B (no verificado) | No disponible | Apache-2.0 | GGUF Q4_K_M | Especializado en computer use en macOS |
| occ-ai/OCC-4B | 4B | No disponible | Apache-2.0 | Peso base BF16 | Modelo base con GRPO-RL, sin el adaptador Vegaflow |
| Qwen/Qwen3.5-4B | 4B | No disponible | Apache-2.0 | Pesos oficiales | Modelo generalista sin ajuste para control de escritorio; 56,4 % en OOD-140 frente al 83,6 % de la referencia fusionada |

No se han identificado en la información proporcionada otros modelos especializados en control de escritorio comparables con los que realizar una comparativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al tratarse de un ajuste específico sobre datos de interacción de escritorio, puede heredar sesgos del conjunto de entrenamiento de Vegaflow, que no se describe.
- Riesgo de alucinación: no se cuantifica; el uso de salida con gramática GBNF en la verificación sugiere que parte del riesgo de formato se mitiga con restricciones sintácticas, pero no el de contenido.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni los idiomas soportados están publicados. El ajuste está orientado a macOS y a tareas de escritorio, por lo que el rendimiento fuera de ese dominio no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución; las obligaciones son las de la propia licencia Apache-2.0 (incluir aviso de licencia y NOTICE si existe).
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y la model card no incluye detalles de composición del dataset de entrenamiento. El tiempo de carga de 1,03 s y la memoria de 3,35 GB se han medido en un entorno concreto (node-llama-cpp, Metal, macOS), no en despliegues Linux o CUDA. El recuento de parámetros de 4B proviene del nombre del modelo y no está verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/riken-shah/OCC-4B-Vegaflow-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Arquitectura upstream: https://huggingface.co/Qwen/Qwen3.5-4B
