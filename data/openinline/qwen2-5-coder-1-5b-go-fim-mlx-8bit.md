# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit es un checkpoint cuantizado a 8 bits en formato MLX del modelo Qwen2.5-Coder-1.5B, afinado específicamente para completado de código Go mediante la técnica fill-in-the-middle (FIM). Lo publica OpenInline, un proyecto centrado en autocompletado de código local para editores, y está pensado para ejecutarse en Apple silicon a través de la librería `mlx` y el servidor oMLX. El adaptador LoRA del ajuste ya está fusionado en los pesos, por lo que el checkpoint es autocontenido y no requiere cargar adaptadores adicionales.

El modelo resuelve un problema muy concreto: ofrecer sugerencias de autocompletado en Go dentro del editor (la extensión OpenInline para VS Code) sin depender de servicios en la nube ni de suscripciones. Para ello se entrena sobre dos conjuntos de datos propios y públicos (`OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`) y se distribuye en varias cuantizaciones (BF16, MLX-8bit, MLX-4bit y GGUF).

Su relevancia actual radica en que demuestra un flujo completo de ajuste fino y cuantización para un caso de uso de desarrollo local en macOS, con métricas de evaluación propias (OpenInline Quality Score) y una integración directa con VS Code. El tamaño de pesos del checkpoint es de 1,64 GB en un único archivo `model.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (familia Qwen2.5-Coder), ajustado para fill-in-the-middle |
| Parametros totales | 1,5B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el proyecto ofrece también BF16, MLX-4bit y GGUF |
| Idiomas soportados | no disponible (orientado a código Go y prompts FIM) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 archivo `model.safetensors` de 1,64 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2, y se ha especializado mediante ajuste fino supervisado (SFT) para la tarea de fill-in-the-middle en Go. El prompt sigue la convención de tokens FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), de modo que el modelo recibe el código anterior y posterior al cursor y genera únicamente el fragmento intermedio. El adaptador LoRA resultante se ha fusionado y posteriormente cuantizado a 8 bits en formato MLX para ejecución en Apple silicon.

Los datos de entrenamiento provienen de `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`, ambos listados en la model card. No se detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible. La innovación principal es de producto y despliegue: un pipeline completo de ajuste, fusión de LoRA y cuantización MLX con evaluación propia (OQS) y métricas de latencia (OQS-250), orientado a autocompletado con latencia objetivo de 250 ms.

## Capacidades

- Autocompletado de código Go mediante fill-in-the-middle con tokens FIM de Qwen.
- Generación de texto y código en modo conversacional (pipeline `text-generation`, tags `conversational`).
- Inserción de identificadores, expresiones y fragmentos de código a partir del contexto anterior y posterior al cursor.
- Integración con la extensión OpenInline para VS Code a través de un servidor local oMLX con endpoint `/v1` y plantilla `qwen`.
- Ejecución local en Apple silicon sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en el editor para proyectos Go: el modelo recibe el prefijo y el sufijo alrededor del cursor y genera el fragmento intermedio; encaja en el flujo de la extensión OpenInline para VS Code con un servidor oMLX local.
- Desarrollo con privacidad de código: al ejecutarse íntegramente en Apple silicon mediante MLX, el código fuente no sale de la máquina, lo que resulta adecuado para repositorios con restricciones de confidencialidad.
- Relleno de funciones incompletas: dado un esqueleto de función con `return a +` y el cierre `}`, el modelo completa la expresión; útil para prototipado rápido y refactorizaciones guiadas.
- Corrección asistida de código Go: el dataset `sumpterc/go-fix-sft` sugiere entrenamiento en tareas de corrección; el modelo puede proponer arreglos sobre fragmentos delimitados por el cursor.
- Evaluación de pipelines de cuantización: al existir variantes BF16, MLX-8bit, MLX-4bit y GGUF, sirve como banco de pruebas para medir el impacto de la cuantización en calidad de autocompletado (métricas OQS y OQS-250).
- Integración en herramientas de CI o revisión local: el checkpoint puede invocarse desde scripts con `mlx-lm` para generar sugerencias sobre archivos Go en entornos macOS, siempre con revisión humana de las salidas.

## Benchmarks y rendimiento

La model card publica resultados de evaluación propia (OpenInline Quality Score v0.1, OQS, de 0 a 100, y OQS-250, que exige completar en menos de 250 ms) sobre 2.096 casos Go puntuados para la comparativa de desarrollo del modelo de 1,5B en MLX 8-bit:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,7 |
| Go v0.3.0 | 45,3 | 45,3 |
| Go v0.4.0 | 47,5 | 47,5 |

La versión v0.4.0 mejora 2,16 puntos sobre v0.3.0 en ambas medidas. Además, con 600 prompts por build, decodificación greedy y límite de 128 tokens, se reportan estos resultados:

| Comprobación | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 220 / 507 | 229 / 507 | +9 |
| Identificadores | 71 / 96 | 74 / 96 | +3 |
| Hechos soportados | 23 / 144 | 26 / 144 | +3 |
| Errores de parseo (menor es mejor) | 3 / 244 | 3 / 244 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 1,64 GB solo de pesos en 8-bit MLX, más overhead de contexto y runtime; el repo ocupa 6,6 GB en total por incluir otros artefactos.
- GPU recomendadas: Apple silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con soporte MLX; el modelo está pensado para macOS con memoria unificada.
- Cabe en equipos consumer Apple silicon con 8 GB o más de memoria unificada; no está orientado a GPU NVIDIA con CUDA en este formato (para ello existen las variantes GGUF).
- Opciones de despliegue: `mlx-lm` (librería `mlx`), servidor oMLX con endpoint `/v1`, y variantes GGUF para llama.cpp/Ollama; la extensión OpenInline para VS Code actúa como cliente.
- Latencia y throughput: la model card reporta que todos los aciertos puntuados de las dos versiones cumplieron el límite de 250 ms en la comparativa OQS-250; no se ofrecen cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B MLX-8bit (este) | 1,5B | no disponible | OQS 47,5 / OQS-250 47,5 | Apache 2.0 | MLX-8bit, MLX-4bit, BF16, GGUF, LoRA |
| Qwen2.5-Coder-1.5B Base | 1,5B | no disponible | OQS 42,9 / OQS-250 42,7 | Apache 2.0 | Múltiples formatos en Hugging Face |
| OpenInline Go FIM 1.5B v0.3.0 | 1,5B | no disponible | OQS 45,3 / OQS-250 45,3 | Apache 2.0 | Versión anterior del mismo proyecto |
| OpenInline Go FIM 7B (v0.3.0) | 7B | no disponible | no disponible | Apache 2.0 | Colección OpenInline Go FIM 7B |

La comparativa se limita a la propia familia y al modelo base, ya que no hay datos de benchmarks estándar frente a otros modelos de código.

## Limitaciones y advertencias

- Riesgo de alucinación en código: la model card advierte de que el modelo de 1,5B en MLX 8-bit ofreció texto en los 432 casos en que faltaba información requerida, y puede repetir expresiones o insertar código en sentencias ya correctas.
- Un comentario posterior al cursor puede cambiar la respuesta correcta; conviene verificar constantes numéricas contra el código y los comentarios del sufijo.
- En un prompt de OpenID Connect, tanto esta versión como la anterior añadieron `SkipClientIDCheck: true` sin que se pidiera; hay que revisar ajustes de seguridad y direcciones de servicio.
- Un parseo sintácticamente correcto no garantiza corrección funcional; las sugerencias deben revisarse antes de aceptarlas.
- Especialización estrecha: el modelo está entrenado para FIM en Go y no se documentan capacidades generales multilingües ni de otros lenguajes.
- El checkpoint está en formato MLX y orientado a Apple silicon; para otros entornos hay que usar las variantes GGUF o BF16.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar avisos de licencia y atribución.
- El recuento de parámetros de 1,5B proviene del nombre del modelo y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él más allá del dato declarado de 1,64 GB.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/tree/v0.4.0
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.4.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.4.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.4.0
- Colección 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/blob/main/SHA256SUMS
- Documentación: https://docs.openinline.dev/
- Documentación de oMLX: https://docs.openinline.dev/providers/omlx/
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metodología OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
