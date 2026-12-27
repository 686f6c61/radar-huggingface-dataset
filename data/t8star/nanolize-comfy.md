# t8star/Nanolize-Comfy

## Resumen

Nanolize-Comfy es un espejo del modelo Qwen3-1.7B de Alibaba Qwen en cuantización GGUF Q8_0, publicado por el usuario t8star bajo el nombre de su proyecto Nanolize. No es un modelo entrenado desde cero ni un fine-tuning: la model card declara explícitamente que los pesos son los originales de Qwen, sin modificar, redistribuidos bajo licencia Apache 2.0. Su función dentro del proyecto es actuar como "director" offline opcional que convierte una idea textual en sugerencias por plano de movimiento de cámara, iluminación y ritmo, que después renderiza Blender dentro de un flujo de trabajo de ComfyUI.

El modelo base Qwen3-1.7B pertenece a la familia Qwen3, con arquitectura transformer densa de aproximadamente 1.720 millones de parámetros y capacidad de razonamiento en modo *thinking* mediante etiquetas think. Al estar cuantizado en Q8_0, el archivo pesa 1.834.426.016 bytes (unos 1,83 GB), lo que permite ejecutarlo en local con llama.cpp sin GPU de gama alta.

Su relevancia ahora es práctica más que algorítmica: demuestra un patrón de integración de modelos de lenguaje pequeña escala dentro de pipelines creativos multimodales (ComfyUI + Blender) que funcionan completamente en local, sin depender de APIs externas, y con un coste de descarga de menos de 2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (unica version publicada en este repositorio) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen3-1.7B: un transformer denso de 1,72 mil millones de parámetros, con soporte de razonamiento explícito mediante etiquetas think y modo sin razonamiento, y con capacidad de generación de texto conversacional. Este repositorio no introduce cambios arquitectónicos: es una redistribución del archivo Qwen3-1.7B-Q8_0.gguf oficial de Qwen, con SHA-256 `061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF o DPO; esos datos pertenecen a la model card del modelo base Qwen3-1.7B y no se reproducen en la información proporcionada. La cuantización Q8_0 es una cuantización de 8 bits por peso introducida por llama.cpp, que mantiene una degradación mínima respecto a los pesos en punto flotante originales.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento en modo *thinking* (etiquetas think) y modo directo sin razonamiento, heredados de Qwen3.
- Sugerencia de dirección cinematográfica por plano: movimiento de cámara, iluminación y ritmo, que es el uso específico para el que se distribuye dentro de Nanolize.
- Integración con ComfyUI mediante el nodo Director en modo GGUF y con la aplicación Studio del proyecto Nanolize.
- Ejecución local con llama.cpp (`llama-completion`, versión verificada b13721).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de generación de código, matemáticas y tool calling: heredada del modelo base Qwen3-1.7B, aunque no se documenta explícitamente en esta model card.

## Casos de uso

- Previsualización de guiones en ComfyUI: el modelo recibe una descripción textual de una escena y devuelve, plano a plano, propuestas de movimiento de cámara, esquema de iluminación y ritmo, que el flujo de trabajo envía a Blender para renderizar un storyboard. Es adecuado porque el coste de cómputo es bajo (1,7B en Q8_0) y no requiere conexión a internet.
- Dirección automática en Studio: la aplicación del proyecto Nanolize puede apuntar al mismo archivo GGUF en la carpeta de configuración, de modo que creación y dirección comparten un único modelo descargado de 1,83 GB.
- Prototipado de flujos creativos sin GPU dedicada: al ser un GGUF Q8_0 de menos de 2 GB, cabe en CPU y en GPUs consumer de gama media, lo que permite iterar sobre prompts de dirección sin coste de API.
- Generación de texto conversacional bilingüe (zh/en) en local: el modelo base Qwen3-1.7B mantiene calidad aceptable para tareas de redacción, resumen y respuesta a preguntas en esos dos idiomas.
- Automatización de documentación técnica de planos: partiendo de una sinopsis, generar fichas por escena (plano, lente, luz, duración) que se incorporan a un pipeline de producción.
- Integración en flujos ComfyUI existentes mediante el ejemplo 09 (`09_Local_GGUF_Director.json`), que combina la sugerencia del modelo con una llamada a Blender para producir el storyboard final.
- Evaluación comparativa de modelos pequeños en tareas de dirección creativa: al ser un espejo sin modificar, sirve como línea base frente a fine-tunings del mismo tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el tamaño del archivo (1.834.426.016 bytes) y su hash SHA-256; no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas de dirección cinematográfica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q8_0 (1,83 GB de pesos más overhead de contexto KV). Con contexto largo, la memoria adicional del KV cache puede añadir varios cientos de MB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el modelo queda limitado por el cuello de botella de decodificación autoregresiva, no por memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-completion`, versión verificada b13721), ComfyUI (carpeta `ComfyUI/models/nanolize/`, nodo Director en modo `gguf`), Studio del proyecto Nanolize. vLLM, TGI y Ollama no se mencionan en la documentación proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanolize-Comfy (Qwen3-1.7B Q8_0) | 1,72B | No disponible | Apache 2.0 | GGUF Q8_0 | Hugging Face, 1,83 GB |
| Qwen3-1.7B original | 1,72B | No disponible | Apache 2.0 | safetensors | Hugging Face |
| Qwen3-1.7B-GGUF (oficial) | 1,72B | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Hugging Face |
| Alternativas de ~1-2B para dirección creativa | No disponible | No disponible | No disponible | No disponible | No disponible |

La única diferencia real entre Nanolize-Comfy y Qwen3-1.7B-GGUF Q8_0 es el empaquetado y la documentación específica para ComfyUI y Blender; los pesos son idénticos, como confirma el hash SHA-256 declarado y la propia model card.

## Limitaciones y advertencias

- Los pesos no han sido fine-tuneados para tareas de dirección cinematográfica: las sugerencias de cámara, luz y ritmo provienen de las capacidades generales de Qwen3-1.7B, por lo que su calidad depende en gran medida del prompt que use el flujo de ComfyUI.
- Riesgo de alucinación heredado del modelo base: puede inventar movimientos, lentes o esquemas de iluminación que no sean válidos en Blender o incoherentes con la escena.
- Idiomas: solo se declaran chino e inglés; no hay soporte documentado de castellano ni de otros idiomas.
- El modelo está diseñado para ejecutarse en local con llama.cpp; el SHA-256 del archivo debe verificarse antes de usarlo, ya que el repositorio redistribuye un binario de casi 2 GB.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero debe mantenerse la atribución al proyecto Qwen y el aviso de licencia.
- Este repositorio es un espejo de terceros (autor t8star), no mantenido por Qwen; conviene usar el repositorio oficial Qwen3-1.7B-GGUF para revisiones de seguridad y actualizaciones.
- No se documentan kernel de atención ni configuraciones especiales; el rendimiento depende de la versión de llama.cpp (se cita b13721 como verificada).

## Enlaces

- Repository en Hugging Face: https://huggingface.co/t8star/Nanolize-Comfy
- Descarga directa GGUF: https://huggingface.co/t8star/Nanolize-Comfy/resolve/main/Qwen3-1.7B-Q8_0.gguf?download=true
- Repositorio GitHub del proyecto: https://github.com/T8mars/Comfyui-Nanolize-T8
- Guía en inglés: https://github.com/T8mars/Comfyui-Nanolize-T8/blob/main/README.en.md
- Flujo de ejemplo 09 (GGUF Director): https://github.com/T8mars/Comfyui-Nanolize-T8/blob/main/example_workflows/09_Local_GGUF_Director.json
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF oficial de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release llama.cpp b13721: https://github.com/ggml-org/llama.cpp/releases/tag/b13721
- Licencia del repositorio: https://huggingface.co/t8star/Nanolize-Comfy/blob/main/LICENSE
- Perfil de autor en Hugging Face: https://huggingface.co/t8star
