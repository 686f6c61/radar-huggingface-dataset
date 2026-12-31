# shashwatai/Hast-v2-2B-SFT-GRPO

## Resumen

Hast-v2.0-2B-SFT-GRPO es un adaptador LoRA (PEFT) publicado por el usuario `shashwatai` (Shashwat Singh) sobre el modelo base `Qwen/Qwen3.5-2B`. Está entrenado con un pipeline de SFT seguido de GRPO sobre 11.331 filas en inglés e Hinglish (10.764 de entrenamiento y 567 de validación), con trazas de razonamiento explícitas mediante etiquetas think y un envoltorio de shell `hand.sh("...")`. Su dominio principal es la generación de comandos PowerShell para automatización en Windows, además de tareas de grounding visual evaluadas en los benchmarks ScreenSpot y OSWorld-G.

El adaptador ocupa 125,09 MB en formato `adapter_model.safetensors` (PEFT 0.21.2) y el repositorio completo 0,1 GB. No es un modelo autónomo: requiere cargar el base `Qwen/Qwen3.5-2B` (Apache-2.0) y aplicar el adaptador. La propia model card lo marca como **superseded** por `Hast-v2.1-2B-SFT-GRPO` y `Hast-v2.1-2B-GGUF-15Matrix`, y lo conserva únicamente como control con etiquetas think activadas en el estudio de latencia v2.0 → v2.1.

Su relevancia es metodológica más que de producción: documenta de forma explícita el coste de latencia del razonamiento plantillado (2,28× más lento que el base, 60,8 frente a 42,9 tokens de media) y el compromiso entre eliminar ese razonamiento y perder capacidades multimodales de grounding (−13,47 pp en ScreenSpot-v2-Desktop al pasar de v2.0 a v2.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador de 125,09 MB; base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador no está cuantizado ni fusionado a GGUF; existe una versión GGUF separada en v2.1) |
| Idiomas soportados | Inglés e Hinglish en el conjunto de entrenamiento; idiomas del base no disponibles |
| Licencia | MIT (adaptador y reportes); base Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT 0.21.2) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, entrenado en dos fases: SFT y posteriormente GRPO (Group Relative Policy Optimization). El conjunto de datos consta de 11.331 filas en inglés e Hinglish, divididas en 10.764 de entrenamiento y 567 de validación, con trazas de razonamiento explícitas en etiquetas think y el envoltorio de shell `hand.sh("...")` para emitir comandos PowerShell. El pipeline declarado es `text-generation` con `library_name: peft`.

La model card documenta una auditoría de contaminación del dataset que detectó 738 entradas MCP defectuosas, 525 binarios no-Windows, 28 elementos basura de Linux y 24 cmdlets PowerShell ficticios (`Get-Hash`, `Get-Size`, `Get-RecycleBin`). En la versión v2.1 posterior el autor validó contra 2.094 cmdlets reales de Windows 11 y `Parser::ParseInput` con 0 fallos de AST. No se especifican detalles del número de tokens de entrenamiento, composición exacta del dataset, ni si hubo DPO adicional más allá del GRPO.

## Capacidades

- Generación de texto conversacional en inglés e Hinglish, con modo de razonamiento mediante etiquetas think.
- Generación de comandos PowerShell para automatización en Windows, con envoltorio `hand.sh("...")` y validación de sintaxis mediante AST de `pwsh`.
- Grounding visual y localización de elementos de interfaz evaluada en ScreenSpot-v2-Desktop, ScreenSpot-v2-Web, ScreenSpot-Pro-Windows y OSWorld-G.
- Razonamiento multi-paso con trazas explícitas (formato `Obs | Route | Check` en la plantilla de razonamiento).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes autónomos más allá de la generación de comandos.
- Capacidades multimodales: el adaptador mantiene exposición multimodal heredada del base (la propia model card señala que v2.0 conservaba 85,93% en ScreenSpot-v2-Desktop frente a 74,25% de v2.1), pero no se detallan las modalidades exactas soportadas.

## Casos de uso

- Automatización de tareas administrativas en Windows: el modelo genera comandos PowerShell a partir de instrucciones en lenguaje natural, con validación sintáctica mediante AST de `pwsh`, lo que permite integrarlo en scripts de provisioning y mantenimiento.
- Asistente de línea de comandos para usuarios no expertos: traducción de peticiones en inglés o Hinglish a comandos PowerShell concretos, aprovechando el envoltorio `hand.sh("...")` para ejecución controlada.
- Grounding visual en escritorios Windows: localización de iconos y elementos de interfaz en capturas de pantalla, útil para pipelines de automatización de GUI (RPA) que necesitan seleccionar controles por descripción.
- Investigación sobre razonamiento plantillado: el modelo sirve como control experimental con etiquetas think activadas para medir el coste de latencia (2,28× más lento que el base) frente a variantes sin razonamiento explícito.
- Evaluación comparativa de adaptadores LoRA: por su documentación detallada de benchmarks y análisis de fallos, es adecuado como referencia para estudios de SFT+GRPO en modelos de 2B.
- Automatización de tareas de sistema con validación de sintaxis: el pipeline puede filtrar comandos generados mediante `Parser::ParseInput` antes de ejecutarlos, reduciendo errores de ejecución en producción.
- Generación de scripts de diagnóstico: consulta de estado del sistema, procesos y servicios mediante comandos PowerShell generados a partir de descripciones en lenguaje natural.

## Benchmarks y rendimiento

Comparativa de generación de comandos PowerShell en `sumit-s-nair/command-dataset` `test.jsonl` (n=200, AST de `pwsh`):

| Modelo | Exact | Token F1 | Cmdlet | Cmdlet F1 | AST `pwsh` | Toks medios | Latencia media T4 | Latencia P90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base-Qwen3.5-2B-NativePS | 0,50% | 29,85% | 18,50% | 39,51% | 91,50% | 42,9 | 2,353 s | 4,312 s |
| Hast-v2.0-2B (think ON) | 2,50% | 41,46% | 31,00% | 50,27% | 97,00% | 60,8 | 5,356 s | 7,402 s |
| Hast-v2.1-2B (zero-think) | 0,50% | 39,78% | 28,50% | 46,94% | 98,00% | 30,5 | 1,635 s | 2,656 s |

Suite de referencia de 7 benchmarks (v2.0 frente al base):

| Benchmark (n) | Base Qwen3.5-2B | Hast-v2.0-2B | Delta |
|---|---:|---:|---:|
| Hast-TextDSL-Val (567) — Verb | 6,00% | 92,59% (Syntax 95,24%, Safety 93,33%) | Comparación no válida (ver nota) |
| ScreenSpot-v2-Desktop (334) | 87,72% (Icon 82,14%) | 85,93% (Icon 81,43%) | −1,79 pp |
| ScreenSpot-Pro-Windows (927) | 38,30% (Icon 16,89%) | 38,94% (Icon 17,94%) | +0,64 pp |
| ScreenSpot-v2-Web (437) | 83,30% (Icon 76,85%) | 84,44% (Icon 80,30%) | +1,14 pp |
| OSWorld-G (510) | 49,41% | 48,43% | −0,98 pp |
| SSv2-Desktop-THIN-GRID (334) | 80,24% | 81,74% | +1,50 pp |
| SSPro-Win11-81-THIN-GRID (81) | 20,99% | 23,46% | +2,47 pp |

Nota metodológica de la model card: la puntuación de 6,00% del base en `Hast-TextDSL-Val` se debe a que el base nunca fue entrenado en el esquema DSL personalizado, por lo que esa comparación no es válida para afirmar mejoras de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 125,09 MB y requiere cargar el base Qwen/Qwen3.5-2B; el consumo total dependerá de la cuantización del base.
- GPU recomendadas: las mediciones de latencia se realizaron en una T4 (2,353 s de media para el base, 5,356 s para v2.0 con think activado y 1,635 s para v2.1 sin think).
- Cabida en GPU de consumo: no disponible explícitamente; un modelo de 2B es compatible con GPUs de consumo razonables, pero no se documenta.
- Opciones de despliegue: no disponible para este adaptador concreto. La model card indica que no está fusionado ni cuantizado a GGUF; existe una versión GGUF separada en `Hast-v2.1-2B-GGUF-15Matrix`.
- Latencia y throughput: 5,356 s de latencia media y 7,402 s P90 en T4 para v2.0 con think activado, con 60,8 tokens de media por comando. El base rinde 2,353 s de media y 42,9 tokens. La variante v2.1 sin think alcanza 1,635 s de media y 30,5 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PowerShell Token F1 | AST `pwsh` | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Base Qwen3.5-2B | 2B | No disponible | 29,85% | 91,50% | Apache-2.0 | Hugging Face |
| Hast-v2.0-2B-SFT-GRPO (este) | 2B + LoRA | No disponible | 41,46% | 97,00% | MIT (adaptador) | Hugging Face |
| Hast-v2.1-2B-SFT-GRPO | 2B + LoRA | No disponible | 39,78% | 98,00% | MIT (adaptador) | Hugging Face |
| Hast-v2.1-2B-GGUF-15Matrix | 2B + LoRA (GGUF) | No disponible | No disponible | No disponible | MIT (adaptador) | Hugging Face |

## Limitaciones y advertencias

- Modelo marcado como **superseded** por v2.1; se conserva solo como control con etiquetas think activadas. Para automatización Windows priorizando CPU, v2.1 es 3,28× más rápido.
- Penalización de latencia del razonamiento plantillado: 2,28× más lento que el base (5,356 s frente a 2,353 s) por añadir unos 25 tokens redundantes por comando.
- Solo se publica el adaptador: requiere el base `Qwen/Qwen3.5-2B` y no está fusionado ni cuantizado a GGUF.
- Semilla única de entrenamiento, sin estimaciones de varianza multi-semilla.
- Contaminación documentada en el dataset original: 738 entradas MCP defectuosas, 525 binarios no-Windows, 28 elementos basura de Linux y 24 cmdlets PowerShell ficticios (`Get-Hash`, `Get-Size`, `Get-RecycleBin`).
- Compromiso de grounding visual: eliminar el razonamiento explícito mejora la velocidad pero degrada la localización visual (−13,47 pp en ScreenSpot-v2-Desktop de v2.0 a v2.1).
- Riesgo de alucinación de cmdlets: la generación de comandos PowerShell puede producir cmdlets inexistentes si no se valida con `Parser::ParseInput` o contra el catálogo real de Windows 11.
- Idioma: el entrenamiento se limita a inglés e Hinglish; no se documenta cobertura multilingüe adicional.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen/Qwen3.5-2B es Apache-2.0; el uso comercial debe cumplir ambas.
- Envoltorio `hand.sh("...")` con comillas anidadas frágiles para scripts PowerShell largos con tuberías complejas.
- No se documenta soporte de tool calling ni de function calling, lo que limita su integración en frameworks de agentes estándar.

## Enlaces

- Hugging Face: https://huggingface.co/shashwatai/Hast-v2-2B-SFT-GRPO
- Modelo sucesor v2.1: https://huggingface.co/shashwatai/Hast-v2.1-2B-SFT-GRPO
- Versión GGUF v2.1: https://huggingface.co/shashwatai/Hast-v2.1-2B-GGUF-15Matrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación: `sumit-s-nair/command-dataset` (referenciado en la model card; no se proporciona URL directa)
