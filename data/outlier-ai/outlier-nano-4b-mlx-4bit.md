# Outlier-Ai/Outlier-Nano-4B-MLX-4bit

## Resumen

Outlier Nano 4B (MLX 4-bit) es una conversión a 4 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por Outlier-Ai. Se trata de un modelo de generación de texto de 4.000 millones de parámetros, derivado de la familia Qwen3.5, pensado para ejecutarse en local sobre Apple Silicon (M1, M2, M3, M4) con un mínimo de 6 GB de memoria unificada. El autor no aplica fine-tuning ni merge: únicamente cuantiza los pesos y elimina el codificador de visión, de modo que el resultado es un modelo solo de texto.

La relevancia de esta ficha reside en que ofrece un LLM de 4B con capacidades de razonamiento, tool calling y 15 idiomas soportados, empaquetado específicamente para el stack MLX de Apple, con un tamaño de descarga de 2,37 GB. Es la variante "Nano" de la aplicación Outlier para macOS, que descarga exactamente estos archivos. El modelo base es Qwen3.5-4B, y la licencia resultante es Apache 2.0, la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (segun el identificador del modelo base Qwen3.5-4B; el recuento no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repo | 4.8 GB |
| Tamano de descarga | 2.37 GB |
| Memoria unificada minima | 6 GB (Apple Silicon) |
| Modalidad | Solo texto (codificador de vision eliminado) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del modelo base Qwen/Qwen3.5-4B a MLX 4-bit. Segun la model card, no se ha realizado fine-tuning ni merge: el único cambio respecto al original es la cuantizacion a 4 bits y la eliminación del codificador de visión, lo que convierte el modelo en solo texto. La arquitectura subyacente es la de la familia Qwen3.5, un transformer de 4.000 millones de parámetros; no se detalla en la información disponible si emplea innovaciones concretas como atención lineal o decodificación especulativa.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detalla la metodología de cuantizacion más allá de la indicación "4-bit" en MLX. El repositorio incluye una etiqueta `combined-v1` que contiene un checkpoint fusionado experimental de mayo de 2026 que no ha superado las pruebas de release de la aplicación; la rama `main` es la conversión probada.

## Capacidades

- Generación de texto y conversación multi-turno (etiquetas `chat`, `conversational`, `instruct`).
- Razonamiento con modo de pensamiento (etiquetas `reasoning`, `thinking`; la model card menciona etiquetas think).
- Tool calling y function calling (etiquetas `function-calling`, `tool-use`).
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline sin nube (etiquetas `local-llm`, `no-cloud`, `offline`, `on-device`, `private-ai`).
- Optimizado para Apple Silicon con Metal y MLX (etiquetas `apple-silicon`, `metal`, `mlx-lm`).
- Diseñado para bajo consumo de RAM (etiquetas `low-ram`, `8gb-mac`, `edge-ai`).
- No dispone de visión: el codificador de visión fue eliminado en la conversión.

## Casos de uso

- Asistente de chat local en macOS: el modelo puede gestionar conversaciones multi-turno en el equipo del usuario sin conexión a internet, aprovechando su tamaño de 2,37 GB y el requisito de 6 GB de memoria unificada para funcionar en MacBook Air o Mac mini.
- Automatización de tareas con tool calling: al soportar function calling, puede integrarse en flujos que invoquen APIs, ejecuten comandos o consulten bases de datos locales desde una aplicación de escritorio.
- Privacidad de datos en entornos sensibles: al ejecutarse completamente en local y sin nube, es adecuado para procesar documentos confidenciales en sectores como salud, legal o finanzas donde no se permite enviar datos a servicios externos.
- Generación de código y asistencia de desarrollo en el editor: con 4B de parámetros y modo de razonamiento, puede ofrecer autocompletado y explicación de fragmentos de código integrado en herramientas locales de desarrollo para macOS.
- Atención al cliente en dispositivos de borde: puede desplegarse en aplicaciones de escritorio para gestionar consultas frecuentes en varios idiomas (15 soportados) sin coste de inferencia en la nube.
- Prototipado rápido de agentes: su soporte de razonamiento multi-paso y tool use permite construir prototipos de agentes en local antes de escalar a modelos mayores de la misma familia (Outlier Lite 9B, Quick 26B, Core 27B).
- Traducción y procesamiento multilingüe de documentos: con 15 idiomas, puede usarse para tareas de traducción o resumen de textos en un entorno de escritorio sin conexión.

## Benchmarks y rendimiento

Los datos declarados por el autor en la model card son los siguientes:

| Test | Resultado | Metodo |
|---|---|---|
| MMLU | 52,0 % (104/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24; `verified: false` |
| HumanEval | No medido | — |
| SWE-bench Verified | No medido | — |
| Velocidad de decodificacion (M1 Ultra 64 GB) | 82,3 tok/s | App 1.11.1025, 2026-12-22; mediana de 3 ejecuciones, prompt de 4.162 tokens mas las instrucciones propias de la app |

El autor advierte que con n=200 la cifra de MMLU puede tener un margen de error de hasta 7 puntos en cualquier dirección. La cifra de MMLU procede de una build anterior y no se ha vuelto a ejecutar.

## Requisitos de hardware

- Memoria unificada mínima: 6 GB en Apple Silicon.
- Tamaño de descarga: 2,37 GB (repositorio de 4,8 GB).
- GPU compatibles: chips Apple M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio). No se indica compatibilidad con GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 6 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Nano-4B-MLX-4bit`) y la aplicación Outlier para macOS (`brew install --cask outlier-host/tap/outlier`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 82,3 tok/s de decodificación en un M1 Ultra de 64 GB con un prompt de 4.162 tokens, según la medición del autor.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Nano 4B (MLX 4-bit) | 4B | no disponible | MMLU 52,0 % (n=200) | Apache 2.0 | Hugging Face, app Outlier |
| Outlier Lite 9B (MLX 4-bit) | 9B | no disponible | no disponible | no disponible | Hugging Face (gratuito) |
| Outlier Quick 26B (MoE) | 26B (MoE) | no disponible | no disponible | no disponible | Hugging Face (Pro) |
| Outlier Core 27B | 27B | no disponible | no disponible | no disponible | Hugging Face (Pro) |

Las alternativas de la misma organización se mencionan en la model card como niveles superiores de la aplicación Outlier. No se dispone de datos de benchmarks ni de contexto para esas variantes en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- El resultado de MMLU (52,0 %) procede de una muestra de solo 200 preguntas, con un margen de error declarado de hasta 7 puntos; además, la métrica figura como no verificada (`verified: false`).
- No hay resultados publicados de HumanEval ni de SWE-bench Verified, por lo que el rendimiento en código y en tareas de ingeniería de software no está acreditado.
- El modelo es solo texto: el codificador de visión fue eliminado, por lo que no puede procesar imágenes.
- No se especifica la longitud de contexto soportada.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base Qwen3.5-4B en tareas sensibles a la precisión numérica.
- El checkpoint experimental `combined-v1` no ha superado las pruebas de release y no debe usarse en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una conversión de terceros: el autor aclara que el trabajo original corresponde a los autores de Qwen3.5-4B.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de 4B; conviene validar las salidas en aplicaciones críticas.
- Sesgos conocidos: no se documentan en la información disponible.
- La velocidad medida (82,3 tok/s) corresponde a un M1 Ultra de 64 GB; en chips con menos recursos el rendimiento será inferior y no se publican cifras para otros modelos de chip.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Aplicación Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks por nivel de la aplicación: https://outlier.host/data/outlier-tier-benchmarks-2026-08/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks locales en Mac: https://outlier.host/data/local-ai-benchmarks-mac-2026/?utm_source=huggingface&utm_medium=modelcard
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Qwen3.5-397B-A17B (conversión comunitaria MLX): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Qwen3.8-27B (conversión comunitaria MLX): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
