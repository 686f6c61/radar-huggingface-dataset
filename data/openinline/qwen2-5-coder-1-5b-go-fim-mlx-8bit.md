# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit

## Resumen

OpenInline Go FIM 1.5B MLX-8bit es un checkpoint cuantizado a 8 bits en formato MLX del modelo OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16, desarrollado por OpenInline sobre la base de Qwen2.5-Coder-1.5B. Está especializado en generación de código Go mediante la técnica fill-in-the-middle (FIM), es decir, completar el hueco entre un prefijo y un sufijo de código usando los tokens FIM de Qwen. El adaptador LoRA ya está fusionado en los pesos, por lo que el modelo se usa directamente sin cargar adaptadores adicionales.

La relevancia del modelo radica en su orientación a autocompletado inline en editores como VS Code a través de la extensión OpenInline, con inferencia local en Apple silicon mediante oMLX o mlx-lm. Con 1,64 GB de pesos en 8 bits, está pensado para ejecutarse en equipos Mac con memoria unificada, sin depender de servicios en la nube. La versión documentada es la v0.4.0, que mejora ligeramente a la v0.3.0 en las métricas internas de evaluación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fine-tuning con LoRA fusionado para FIM en Go |
| Parametros totales | 1.5B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe también versión MLX-4bit, BF16 y GGUF del mismo modelo |
| Idiomas soportados | no disponible (orientado a código Go; el modelo base Qwen2.5-Coder es multilingüe en código, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un único archivo `model.safetensors` de 1,64 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2, y se ha especializado mediante fine-tuning con LoRA (ya fusionado en estos pesos) para la tarea de fill-in-the-middle en Go. La entrada se construye con los tokens FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), colocando el código anterior al cursor como prefijo y el posterior como sufijo; el modelo genera el fragmento intermedio. No se emplean plantillas de chat y debe preservarse el espacio en blanco.

Los datasets citados en la model card son OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización a 8 bits se realiza en formato MLX para ejecución en Apple silicon. El autor publica una comparativa interna (OpenInline Quality Score, OQS) sobre 2.096 casos de Go evaluados, con decodificación greedy y límite de 128 tokens en las pruebas de comprobación.

## Capacidades

- Autocompletado de código Go en modo fill-in-the-middle entre un prefijo y un sufijo dados.
- Generación de identificadores, expresiones, condiciones y fragmentos de funciones a partir del contexto circundante.
- Uso directo en editores mediante la extensión OpenInline para VS Code, con servidor local (oMLX) y endpoint `/v1`.
- Inferencia local en Apple silicon con `mlx-lm` y `huggingface-hub`.
- No está diseñado para conversación con plantillas de chat: la model card indica explícitamente omitir plantillas de chat y usar los tokens FIM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado inline en VS Code: el modelo completa el hueco entre el código antes y después del cursor usando los tokens FIM, integrándose con la extensión OpenInline y un servidor local oMLX en Apple silicon, de modo que las peticiones no salen de la máquina.
- Asistentes de edición para proyectos Go en equipos Mac: con 1,64 GB de pesos en 8 bits, puede cargarse en memoria unificada de portátiles Apple para ofrecer sugerencias con latencia inferior a 250 ms en el conjunto evaluado por el autor (todas las sugerencias puntuadas cumplieron ese plazo en su configuración de prueba).
- Generación de fragmentos de funciones Go a partir de firma y cuerpo parcial: útil para esbozar cuerpos de funciones, condiciones o expresiones aritméticas cuando se dispone de contexto a ambos lados del cursor.
- Prototipado y pruebas de pipelines FIM: sirve como referencia para validar la integración de tokens FIM de Qwen en herramientas propias de autocompletado, ya que la model card incluye un ejemplo reproducible con `mlx-lm`.
- Evaluación comparativa de cuantizaciones: al existir versiones BF16, MLX-8bit, MLX-4bit y GGUF del mismo modelo, permite medir el impacto de la cuantización en la calidad de las sugerencias en un caso concreto (Go FIM).
- Entornos sin conectividad o con requisitos de privacidad: al ejecutarse localmente con MLX, es adecuado para desarrollo en máquinas aisladas donde no se permite enviar código a servicios en la nube.

## Benchmarks y rendimiento

El autor publica métricas internas (no benchmarks estándar como MMLU o HumanEval) sobre 600 prompts por versión con decodificación greedy y límite de 128 tokens:

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 220 / 507 | 229 / 507 | +9 |
| Identificadores | 71 / 96 | 74 / 96 | +3 |
| Hechos soportados | 23 / 144 | 26 / 144 | +3 |
| Errores de parseo (menor es mejor) | 3 / 244 | 3 / 244 | 0 |

Comparativa de desarrollo (1.5B MLX 8-bit, 2.096 casos Go puntuados):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,7 |
| Go v0.3.0 | 45,3 | 45,3 |
| Go v0.4.0 | 47,5 | 47,5 |

OQS mide decisiones correctas del editor en una mezcla ponderada de tareas (0 a 100, mayor es mejor); OQS-250 solo cuenta la decisión si el editor la completa en 250 ms. La v0.4.0 gana 2,16 puntos sobre la v0.3.0 en ambas medidas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 1,64 GB en 8 bits; el consumo total en inferencia será mayor por el contexto y el runtime de MLX, pero no se proporciona una cifra oficial.
- Plataforma: MLX está diseñado para Apple silicon (Mac con chip M); no es un formato para GPU NVIDIA.
- GPU recomendadas: no aplica en el sentido habitual; se ejecuta sobre memoria unificada de Apple silicon. No hay datos sobre GPUs NVIDIA.
- Cabe en equipos consumer Apple silicon con memoria unificada suficiente para 1,64 GB de pesos más el contexto; no se especifican modelos concretos.
- Despliegue: `mlx-lm` con `load` y `stream_generate`, o servidor oMLX con endpoint `/v1` para la extensión OpenInline en VS Code. Existen versiones GGUF y MLX-4bit para otros entornos.
- Latencia y throughput: en la evaluación del autor, todas las sugerencias puntuadas de las versiones v0.3.0 y v0.4.0 cumplieron el plazo de 250 ms en su configuración de prueba (Apple silicon con MLX). No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B MLX-8bit (v0.4.0) | 1.5B | no disponible | OQS 47,5; OQS-250 47,5 | Apache 2.0 | Hugging Face, formato MLX |
| OpenInline Go FIM 1.5B BF16 | 1.5B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OpenInline Go FIM 1.5B MLX-4bit | 1.5B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OpenInline Go FIM 1.5B GGUF | 1.5B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder Base (referencia en la comparativa del autor) | 1.5B | no disponible | OQS 42,9; OQS-250 42,7 | Apache 2.0 (modelo base) | Hugging Face |

El autor menciona además una línea de 7B (OpenInline Go FIM 7B) que permanece en v0.3.0, sin datos de rendimiento en la información disponible para esta ficha.

## Limitaciones y advertencias

- Riesgo de sugerencias incorrectas: el modelo de 1.5B en MLX 8-bit ofreció texto en los 432 casos en que faltaba información requerida; puede repetir una expresión o insertar código en una sentencia ya correcta. Hay que verificar nombres y condiciones contra el código circundante.
- Un comentario posterior al cursor puede cambiar la respuesta correcta; conviene comprobar constantes numéricas contra el código y los comentarios que siguen al cursor.
- En una prueba con un prompt de OpenID Connect, tanto esta versión como la anterior añadieron `SkipClientIDCheck: true` sin que se pidiera; deben revisarse los ajustes de seguridad y las direcciones de servicio.
- Un parseo correcto no garantiza corrección semántica: el autor lo advierte explícitamente sobre sus métricas de errores de parseo.
- Uso restringido a FIM: no debe usarse con plantillas de chat; hay que preservar espacios en blanco y decodificar los IDs generados en conjunto para conservar el espacio inicial.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets tienen sus propias condiciones que conviene revisar.
- Idiomas y contexto: la model card no documenta idiomas soportados ni longitud de contexto; el entrenamiento está orientado a Go, por lo que el rendimiento en otros lenguajes no está garantizado.
- Dependencia de Apple silicon para el formato MLX; para otros entornos existen las variantes GGUF y BF16.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/blob/main/SHA256SUMS
- Documentación: https://docs.openinline.dev/
- Guía de oMLX: https://docs.openinline.dev/providers/omlx/
- Guía de inicio: https://docs.openinline.dev/getting-started/
- GitHub: https://github.com/OpenInline/OpenInline
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Colección 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Documentación OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
