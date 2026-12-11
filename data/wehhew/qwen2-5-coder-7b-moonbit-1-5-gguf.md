# wehhew/Qwen2.5-Coder-7B-MoonBit-1.5-GGUF

## Resumen

Qwen2.5-Coder-7B-MoonBit-1.5-GGUF es una adaptación del modelo Qwen2.5-Coder-7B de Alibaba Qwen, especializada en la generación de código en MoonBit 1.0, un lenguaje de programación moderno orientado a WebAssembly. El modelo ha sido desarrollado por el usuario wehhew y combina un ajuste fino supervisado (SFT) con entrenamiento continuado (CPT) sobre un corpus específico de MoonBit, con el objetivo de resolver el problema de la baja representación de este lenguaje en los modelos de código generalistas.

La relevancia del modelo radica en su enfoque en la verificación por compilador: el entrenamiento incluye trayectorias de reparación multi-turno donde el modelo aprende a corregir errores de compilación de forma iterativa. El repositorio distribuye únicamente la cuantización Q4_K_M en formato GGUF, con un tamaño de 4,46 GiB, lo que permite ejecución local en GPUs de consumo y en Apple Silicon.

Con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones), el modelo mantiene la arquitectura transformer densa del base Qwen2.5-Coder-7B. Su ventana de contexto nativa es de 32.768 tokens según el modelo base, aunque la configuración recomendada para el Modelfile de Ollama es de 8.192 tokens. Está disponible bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base); configuración recomendada de 8.192 en el Modelfile |
| Tipos de cuantizacion | Q4_K_M (4.9132 BPW) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen2.5-Coder-7B y se ha adaptado mediante un pipeline de dos fases: un entrenamiento continuado (CPT) de 400 pasos en BF16 y un ajuste fino supervisado (SFT) de 1,0 época en BF16 sobre el corpus `wehhew/moonbit-corpus` v1.5. Este corpus incluye 721 trayectorias multi-turno de reparación por compilador generadas de forma orgánica, así como una alineación del token de parada Base-EOS (`<|endoftext|>`).

La innovación técnica principal es el entrenamiento orientado a la reparación iterativa de errores de compilación. El modelo aprende a recibir diagnósticos del compilador y a corregir su propio código en hasta tres turnos, lo que se refleja en las evaluaciones de "3-turn compile recovery". El repositorio también publica un LoRA independiente en BF16 con rango 32, lo que permite reproducir el ajuste sobre el modelo base. No se detalla la composición exacta del dataset ni el número total de tokens de entrenamiento más allá de la época única de SFT.

## Capacidades

- Generación de código en MoonBit 1.0, incluyendo sintaxis, biblioteca estándar y patrones idiomáticos del lenguaje.
- Reparación multi-turno de errores de compilación: el modelo puede recibir diagnósticos del compilador y corregir el código en iteraciones sucesivas (hasta 3 turnos evaluados).
- Generación de código en otros lenguajes heredados del modelo base Qwen2.5-Coder-7B, aunque el ajuste se centra en MoonBit.
- Soporte de conversaciones multi-turno con formato ChatML.
- Capacidades multilingües limitadas a inglés y chino en la model card, aunque el código generado es independiente del idioma natural.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta modo de razonamiento explícito (thinking mode) ni capacidades de visión o audio.

## Casos de uso

- Generación de código MoonBit en producción: el modelo puede generar implementaciones completas de funciones y módulos en MoonBit 1.0, adecuado para equipos que adoptan este lenguaje y necesitan asistencia de código con conocimiento específico del ecosistema.
- Reparación automática de errores de compilación: integrado en un bucle de CI/CD, el modelo puede recibir la salida del compilador de MoonBit y proponer correcciones iterativas, reduciendo la intervención manual en pipelines de compilación.
- Asistente de desarrollo en editores: con 8.192 tokens de contexto configurados, puede gestionar conversaciones multi-turno con archivos de código y diagnósticos de error en el mismo contexto.
- Evaluación y benchmarking de modelos de código: el arnés de evaluación publicado (736 tareas, incluyendo HumanEval, MBPP y McEval-Hard adaptadas a MoonBit) permite reproducir y comparar resultados de forma controlada.
- Educación y formación en MoonBit: el modelo puede explicar conceptos del lenguaje y generar ejemplos didácticos, aunque su especialización es principalmente generativa.
- Ejecución local en entornos con recursos limitados: la cuantización Q4_K_M de 4,46 GiB permite desplegar el modelo en portátiles con Apple Silicon o GPUs de consumo para tareas de autocompletado y generación de código sin conexión.
- Investigación en adaptación de dominio: el pipeline CPT + SFT y el corpus publicado sirven como referencia para adaptar modelos de código a lenguajes de nicho.

## Benchmarks y rendimiento

Los benchmarks se han evaluado sobre 736 tareas de holdout bloqueadas (HumanEval: 154, MBPP: 355, McEval-Hard: 227) con decodificación greedy (T = 0,0) y sin fuga de tests. Se comparan la versión BF16 del ajuste y la cuantización Q4_K_M de este repositorio.

| Modelo / precisión | Protocolo | compile@1 | strict@1 | pass@1 (n/736) | Δ vs BF16 | HumanEval | MBPP | McEval-Hard | Recuperación 3 turnos |
|---|---|---|---|---|---|---|---|---|---|
| v1.5 BF16 | 512 · 1 turno | 76,36% | 72,15% | 47,01% (346) | — | 53,25% | 57,75% | 25,99% | — |
| v1.5 Q4_K_M (este repo) | 512 · 1 turno | 77,58% | 73,23% | 46,74% (344) | -0,27 pp (p=0,90) | 51,95% | 59,15% | 23,79% | — |
| v1.5 BF16 | 1024 · 1 turno | 79,21% | 74,59% | 47,28% (348) | — | 54,55% | 58,03% | 25,55% | — |
| v1.5 Q4_K_M (este repo) | 1024 · 1 turno | 80,16% | 74,73% | 47,83% (352) | +0,54 pp (p=0,72) | 54,55% | 59,15% | 25,55% | — |
| v1.5 BF16 | 1024 · 3 turnos | 87,36% | 82,47% | 52,04% (383) | — | 60,39% | 61,13% | 32,16% | 40,00% (62/155) |
| v1.5 Q4_K_M (este repo) | 1024 · 3 turnos | 87,36% | 81,39% | 51,09% (376) | -0,95 pp (p=0,49) | 58,44% | 61,13% | 30,40% | 37,58% (56/149) |

Pruebas de McNemar exacto pareado frente a v1.0 BF16 LoRA: +4,21 pp en 512 1 turno (+31 tareas, p = 0,00752); +4,48 pp en 1024 1 turno (+33 tareas, p = 0,00293); +3,26 pp en 1024 3 turnos frente a 1 turno (+24 tareas, p = 3,86e-05). La cuantización Q4_K_M muestra una degradación prácticamente nula frente a BF16, con diferencias no significativas estadísticamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (4,46 GiB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6-8 GB de VRAM; también en Apple Silicon mediante Ollama o llama.cpp.
- Opciones de despliegue: Ollama (recomendado, con el Modelfile incluido que fija num_ctx 8192 y tokens de parada exactos), llama.cpp directamente con `-c 8192`, y otros runners compatibles con GGUF.
- Latencia y throughput: no se proporcionan datos concretos de latencia o tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-MoonBit-1.5 (este repo) | 7,6 B | 32.768 (base) | MoonBit 1.0, reparación multi-turno | Apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-Coder-7B (base) | 7,6 B | 32.768 | Código generalista multilingüe | Apache-2.0 | Safetensors, GGUF |
| Qwen2.5-Coder-1.5B | 1,5 B | 32.768 | Código generalista, menor tamaño | Apache-2.0 | Safetensors, GGUF |
| DeepSeek-Coder-6.7B | 6,7 B | 16.384 | Código generalista | DeepSeek License | Safetensors, GGUF |

La comparativa se limita a modelos de tamaño similar y propósito de generación de código. No se dispone de benchmarks directos entre este modelo y las alternativas en las mismas tareas de MoonBit, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- El ajuste está especializado en MoonBit 1.0; el rendimiento en otros lenguajes puede degradarse respecto al modelo base Qwen2.5-Coder-7B.
- Los idiomas documentados son inglés y chino; no se garantiza un rendimiento óptimo en castellano para explicaciones o documentación.
- Riesgo de alucinación en APIs de MoonBit poco comunes o en versiones futuras del lenguaje; el corpus se basa en MoonBit 1.0 y puede quedar desactualizado.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia del corpus de entrenamiento `wehhew/moonbit-corpus` v1.5, que el autor declara estrictamente permisiva.
- El repositorio solo distribuye la cuantización Q4_K_M; no se ofrecen otras cuantizaciones (Q5, Q8, etc.) en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.
- La configuración de contexto recomendada es de 8.192 tokens, inferior a la ventana nativa del modelo base; usos que requieran contextos mayores deben ajustarse manualmente.
- No se documentan mecanismos de tool calling ni function calling, lo que limita su integración en agentes que dependan de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.5-GGUF
- LoRA BF16 independiente: https://huggingface.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.5-LoRA
- Corpus de entrenamiento: https://huggingface.co/datasets/wehhew/moonbit-corpus
- Pipeline, sandbox Wasm y arnés de evaluación: https://github.com/wehhew/moonbit-corpus
- Dashboard interactivo de benchmarks: https://wehhew.github.io/moonbit-corpus-site/
- Apoyo al proyecto: https://afdian.com/a/wehhew
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
