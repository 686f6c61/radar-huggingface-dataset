# philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX

## Resumen

Wisp-2.1-1.5B-Pro-MLX es la edición cuantizada a 8 bits en formato MLX de Wisp-2.1-1.5B-Pro, un modelo de autocompletado de código (fill-in-the-middle) de 1.543 millones de parámetros desarrollado por Wisp Science Lab. Está construido como un derivado de Qwen2.5-Coder-1.5B, destilado a partir del profesor Qwen2.5-Coder-32B, y empaquetado junto con un drafter especulativo EAGLE-3 v2 para acelerar la inferencia en Apple Silicon.

El modelo resuelve un problema muy concreto: la latencia de las sugerencias fantasma en el editor. En lugar de generar un token por pasada, emite ráfagas especulativas de tres tokens más una segunda rama raíz dentro de una única pasada de verificación (TREE_5_T5), lo que se traduce en una latencia caliente de 30,4 ms p50 y 74,4 ms p95 (1,65x más rápido que su propia decodificación autorregresiva). Todo el bundle pesa 1,64 GB.

La relevancia actual radica en su orientación a despliegue local en Mac con Apple Silicon: cuantización MLX de 8 bits, decodificación especulativa sin pérdida (0 errores de paridad sobre 1.189 comparaciones greedy) y licencia Apache-2.0, lo que lo hace apto para integración comercial en herramientas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), tronco Pure-FA, con drafter especulativo EAGLE-3 v2 Pre-Norm 3-Tap |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base BF16 está disponible por separado |
| Idiomas soportados | código (11 lenguajes en el benchmark: incluye Rust, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El tronco es un transformer Qwen2 de 1,5B parámetros ("Pure-FA") obtenido por destilación del modelo Qwen2.5-Coder-32B, ejecutada según el autor en un único Mac. Sobre ese tronco se acopla un sidecar de decodificación especulativa EAGLE-3 v2 con arquitectura Pre-Norm de 3 tomas, que borradoriza ráfagas de tres tokens y una segunda rama raíz en una sola pasada de verificación con árbol T=5 (TREE_5_T5). El resultado es una aceleración de 1,65x frente a la decodificación autorregresiva del propio modelo, con 0 errores de paridad sobre 1.189 comparaciones greedy.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo está especializado en fill-in-the-middle (FIM), con soporte de los formatos PSM y SPM, y el artefacto MLX ha superado 13 de 13 puertas de certificación Stage-11 según el autor.

## Capacidades

- Autocompletado de código fill-in-the-middle (FIM) en formatos PSM y SPM.
- Generación de texto y conversación (pipeline text-generation, etiqueta conversational).
- Completado de código en contexto de repositorio (repo-context FIM).
- Soporte de 11 lenguajes de programación en el benchmark declarado (incluye Rust, entre otros).
- Decodificación especulativa EAGLE-3 v2 integrada para baja latencia por pulsación.
- Auto-parada limpia en la generación de sugerencias.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en el editor de código: el modelo emite sugerencias fantasma en 30,4 ms p50 en caliente, por debajo del umbral de 50 ms de sensación instantánea, lo que permite mostrarlas mientras el desarrollador escribe sin interrumpir el flujo.
- Integración en IDE para macOS con Apple Silicon: al estar cuantizado en MLX 8 bits y ocupar 1,64 GB, cabe en un Mac con memoria unificada y se ejecuta localmente sin depender de la nube.
- Relleno de huecos en refactorizaciones: el soporte FIM en PSM y SPM permite insertar código entre un prefijo y un sufijo existentes, útil para completar funciones a medias o cuerpos de bloque.
- Completado con contexto de repositorio: el benchmark Tier-1 evalúa FIM con contexto de repositorio sobre 30 repositorios, escenario representativo de asistentes que leen archivos cercanos antes de sugerir.
- Generación de código ejecutable en tareas acotadas: su 90,0% de pass@1 en Tier-2A (n=80, 8 lenguajes) lo hace adecuado para completar snippets que deben compilar y ejecutarse en pipelines de validación.
- Prototipado y demos locales: el playground en Spaces y el bundle ligero permiten probar el modelo en el navegador o en local sin infraestructura GPU dedicada.
- Asistencia en entornos con requisitos de privacidad: la ejecución local en MLX evita enviar código propietario a servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | Exact Match (PSM/SPM mixto, MLX-8bit) | 37,99% |
| Wisp Blind Tier-1 Repo-Context FIM | Exact Match (SPM, orden warm-cache) | 40,64% |
| Tier-2A ejecutable (n=80, 8 lenguajes) | pass@1 | 90,0% |
| Tier-2B repositorio real (n=240, 8 lenguajes) | pass@1 | 12,5% |
| Latencia caliente por pulsación (M5 Max, EAGLE-3 v2) | p50 (ms) | 30,41 |
| Latencia caliente por pulsación (M5 Max, EAGLE-3 v2) | p95 (ms) | 74,4 |
| Aceleración frente a AR propia | factor | 1,65x |
| Errores de paridad greedy | recuento | 0 / 1.189 |

El autor sitúa el modelo como número 1 de 19 modelos probados en Tier-2A ejecutable. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Peso del bundle: 1,64 GB en MLX 8 bits, lo que permite ejecución en Mac con memoria unificada modesta.
- Hardware de referencia del autor: Apple M5 Max para las mediciones de latencia (30,4 ms p50, 74,4 ms p95).
- Cabe en GPU de consumo y en Apple Silicon; no requiere A100 ni H100 para inferencia.
- Despliegue principal mediante la librería MLX en macOS; el modelo base BF16 puede desplegarse con otros runners, pero el artefacto MLX y el drafter EAGLE-3 v2 están orientados a Apple Silicon.
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia caliente medida: 30,4 ms p50 y 74,4 ms p95 por pulsación; escalado a archivos de 3.000 tokens: 41,2 ms según la figura del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro-MLX | 1,5B | no disponible | 37,99% EM Tier-1; 90,0% pass@1 Tier-2A; 30,4 ms p50 | Apache-2.0 | Hugging Face (MLX 8 bits) |
| Qwen2.5-Coder-1.5B (padre) | 1,5B | no disponible | 51,6 ms p50 en la carrera del autor | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B (profesor) | 32B | no disponible | 252,1 ms p50 en la carrera del autor | Apache-2.0 | Hugging Face |
| JetBrains Mellum-4B | 4B | no disponible | 229,5 ms p50 en la carrera del autor | no disponible | no disponible |
| DeepSeek-V2-Lite | 16B | no disponible | 90,9 ms p50 en la carrera del autor | no disponible | no disponible |

Las cifras de latencia provienen de la figura comparativa del autor y no de una evaluación independiente. Los datos de contexto de los modelos comparados no se recogen en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- El pass@1 en repositorio real (Tier-2B) es solo del 12,5%, muy inferior al 90,0% en tareas ejecutables acotadas: el rendimiento cae en escenarios de código real complejo.
- El modelo está especializado en código; su utilidad fuera de tareas de completado es limitada y no se documentan capacidades generales de razonamiento.
- Solo se declara el idioma "code"; no hay evidencia de soporte multilingüe natural.
- No se documenta la longitud de contexto, lo que dificulta planificar su uso en archivos o repositorios grandes.
- El artefacto está orientado a Apple Silicon y a la librería MLX; el despliegue en otras plataformas requiere el modelo base BF16.
- Riesgo de alucinación de APIs o firmas inexistentes inherente a los modelos de completado; conviene validar el código sugerido.
- No se documentan sesgos conocidos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Modelo base BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground (Space): https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Colección de la familia Wisp: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Sitio del laboratorio: https://wisp.science/
- Página de modelos del laboratorio: https://wisp.science/models/
- Modelo profesor (Qwen2.5-Coder-32B): https://huggingface.co/Qwen/Qwen2.5-Coder-32B
- Modelo padre arquitectónico (Qwen2.5-Coder-1.5B): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
