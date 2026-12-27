# strayaway/Qwen4-35B-A3B-Ukrainian-GGUF

## Resumen

Qwen4-35B-A3B-Ukrainian-GGUF es una fusión de pesos en formato GGUF publicada por el usuario strayaway, que integra un LoRA de ajuste lingüístico en ucraniano (versión 2.0) sobre el modelo base Qwen/Qwen4-35B-A3B. El resultado es un único archivo listo para llama.cpp, sin necesidad de cargar el adaptador por separado, orientado a mejorar la naturalidad del ucraniano y eliminar artefactos léxicos (palabras medio en latín o caracteres chinos intercalados) que aparecían en el modelo base.

El paquete se distribuye en dos cuantizaciones: la UD-Q4_K_XL de 37,6 GB (recomendada) y la UD-Q4_K_XL de la versión previa v1.0 de 37,4 GB, esta última de menor calidad. El modelo conserva la cabeza MTP (multi-token prediction) del base, lo que permite usar decodificación especulativa en llama.cpp con `--spec-type draft-mtp`.

El interés inmediato reside en que demuestra un pipeline de merge de LoRA sobre cuantizaciones GGUF sin pasar por dequantización y recuantización, preservando las 912 tensores del base y manteniendo el rendimiento de razonamiento y código casi intacto, con mejoras medibles en calidad de ucraniano y en HumanEval sin thinking (84,8% en v1.0 frente a 89,0% en v2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas DeltaNet; incluye cabeza MTP |
| Parametros totales | 56.376.690.560 (57,3 GB en BF16 según metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo indica 35B-A3B, pero no se detalla en la model card) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de arranque usa `-c 32768` (32.768 tokens) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (37,6 GB), UD-IQ4_XS (32,0 GB) y UD-IQ3_S (29,8 GB) |
| Idiomas soportados | Ucraniano (uk) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp; tensores mixtos F16 y cuantización UD de Unsloth) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora capas DeltaNet (atención lineal) junto con atención estándar, y lleva una cabeza MTP de 6 tensores (`blk.40.nextn.*`) que llama.cpp puede usar para decodificación especulativa. Sobre este base, el autor entrena un LoRA en ucraniano (v2.0) que afecta a 220 tensores: 100 de las capas de atención y DeltaNet, y 120 del `shared_expert`. El merge se realiza directamente sobre la cuantización UD-Q4_K_XL de Unsloth mediante `llama-export-lora`, sin pasar por un ciclo de dequantización y recuantización, y los 220 tensores tocados se escriben en F16 para preservar la precisión del adaptador.

Los datos de entrenamiento concretos (tokens, composición del dataset, uso de RLHF o DPO) no se describen en la model card; se remite a la ficha del LoRA para el detalle completo. La evaluación que acompaña al modelo se realizó con 57 prompts propios, no con `lm-evaluation-harness`, y se verificó la integridad de tensores y de la cabeza MTP con `GGUFReader`, además de una prueba de humo de `llama-completion` en CPU con salida exitosa.

## Capacidades

- Generación de texto conversacional en ucraniano e inglés, con énfasis en eliminar artefactos léxicos (palabras medio en latín, intrusos CJK) que el modelo base producía.
- Razonamiento de varios pasos y modo thinking activable (los resultados de GSM8K y HumanEval se reportan para `off` y `on`).
- Generación de código: HumanEval pass@1 de 89,0% en `off` y 92,1% en `on`.
- Matemáticas: GSM8K de 96,7% sin thinking y 97,3% con thinking en 150 ejemplos.
- Conocimiento general: Global-MMLU ucraniano de 68,5% en 200 muestras, ligeramente por encima del base (64,5%).
- Capacidades de visión heredadas del base: la LoRA no toca la torre de visión; se activan pasando `--mmproj mmproj-BF16.gguf` del paquete `unsloth/Qwen4-35B-A3B-GGUF`.
- Decodificación especulativa con la cabeza MTP (`--spec-type draft-mtp`, `--spec-draft-n-max 2`).
- No se documenta soporte de tool calling ni de agentes en la model card.

## Casos de uso

- Atención al cliente en ucraniano: el modelo mantiene conversaciones multi-turno en un contexto configurado de 32.768 tokens y, según el autor, evita las derivas a latín o CJK que el base producía en respuestas largas.
- Generación de documentación técnica en ucraniano: útil para equipos que mantienen repositorios y guías en ese idioma y necesitan prosa consistente sin mezcla de alfabetos.
- Asistentes de programación en ucraniano: con el modo thinking activado alcanza 92,1% en HumanEval, adecuado para completar funciones, escribir pruebas o explicar código en ucraniano.
- Análisis multimodal de documentos: combinando el GGUF con el `mmproj-BF16.gguf` del base se pueden procesar capturas o escaneos y generar resúmenes en ucraniano.
- Herramientas de localización y traducción asistida: se puede emplear como motor de reescritura para pulir traducciones del inglés al ucraniano, aprovechando el ajuste lingüístico sobre el base.
- Resolución de problemas matemáticos con verificación paso a paso: el modo thinking eleva GSM8K a 97,3%, útil en entornos educativos o de validación donde se requiere explicitud en el razonamiento.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_XS (32,0 GB) e IQ3_S (29,8 GB) permiten ejecutar en configuraciones con 32–48 GB de VRAM, sin necesidad de servidores A100/H100.

## Benchmarks y rendimiento

Las mediciones provienen del autor, ejecutadas con `llama.cpp` sobre Vulkan, `temperature=0`, `seed=42`, con prompts propios y no con `lm-evaluation-harness`. Las filas del base y de v1.0 en GSM8K y HumanEval se corrieron sobre `UD-IQ3_S`; las de v2.0 y todas las de `UD-IQ4_XS` se corrieron sobre `UD-IQ4_XS`.

| Metrica | Base | v1.0 | v2.0 (`UD-IQ4_XS`) |
|---|---:|---:|---:|
| Respuestas limpias en ucraniano (`off` 26 / `long` 5, `UD-IQ4_XS`) | 17 / 2 | 24 / 4 | 26 / 5 (100%) |
| Palabras rotas medio en latín o CJK (`off` + `long`, `UD-IQ4_XS`) | 8 | 0 | 0 (0 también en `on`) |
| Respuestas cortadas (`off` + `long`, `UD-IQ4_XS`) | 9 | 1 | 0 |
| Blind A/B frente al base (`UD-IQ4_XS`, 31 pares en ucraniano, 2 rondas) | 1 | — | 25 (consenso global, p=8e-7) |
| Global-MMLU ucraniano (200 muestras, `UD-IQ4_XS`, `off`) | 64,5% | 65,0% | 68,5% (dentro del ruido muestral) |
| GSM8K (150 primeros), `off` / `on` | 98,0% / 98,0% | 98,0% / 96,0% | 96,7% / 97,3% |
| HumanEval pass@1 (164), `off` | 92,7% | 84,8% | 89,0% |
| HumanEval pass@1 (164), `on` | 95,1% | 93,3% | 92,1% |

No se han publicado benchmarks comparativos frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: 37,6 GB para el archivo UD-Q4_K_XL más overhead de contexto; 32,0 GB para UD-IQ4_XS y 29,8 GB para UD-IQ3_S. Añade entre 2 y 4 GB adicionales si se carga el `mmproj-BF16.gguf` para visión.
- GPU recomendadas: A100 80GB, H100 80GB o RTX 6000 Ada 48GB para la versión Q4_K_XL con contexto largo; para IQ4_XS e IQ3_S pueden valer configuraciones de 40–48 GB (dos RTX 4090, RTX 6000 Ada, A6000, L40S).
- GPU de consumo: cabe en 48 GB (dos RTX 4090, RTX 5090 con 32 GB iría justo en IQ3_S). En una sola RTX 4090 de 24 GB no entra el modelo completo; sería necesario offloading a CPU, lo que degrada mucho el throughput.
- Despliegue: llama.cpp vía `llama-server` (ejemplo en la model card con `--spec-type draft-mtp --spec-draft-n-max 2 -c 32768 --jinja`). Compatible con Ollama y con cualquier frontend que consuma endpoints GGUF.
- Rendimiento: no se publican tasas de aceptación ni throughput de la decodificación especulativa en el archivo fusionado; el autor indica que no se reejecutaron benchmarks completos sobre el merge final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ukrainian v2.0 (este) | 56,4B totales (53,6 GB en el Hub) | no disponible; ejemplo usa 32.768 | uk, en | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,4B | no disponible | multilingüe, enfoque inglés y CJK | Apache 2.0 | Safetensors y GGUF (Unsloth) |
| strayaway/Qwen4-35B-A3B-Ukrainian-LoRA | 50,2 MB (adaptador) | depende del base | uk, en | Apache 2.0 | adaptador para llama.cpp |
| Qwen4-35B-A3B-Ukrainian v1.0 (esta repo) | 56,4B | no disponible | uk, en | Apache 2.0 | GGUF UD-Q4_K_XL de 37,4 GB |

Las alternativas realmente comparables son las variantes del mismo base; no se dispone de modelos de terceros en la misma categoría de ajuste al ucraniano en la información proporcionada.

## Limitaciones y advertencias

- El autor explicita que es una fusión de calidad lingüística, no un modelo "más inteligente": el conocimiento y el razonamiento permanecen al nivel del base.
- Programación sin thinking sigue por debajo del base: 89,0% frente a 92,7% en HumanEval. Para tareas de código exigentes conviene activar el modo thinking.
- El modelo puede inventar lugares, URLs o artículos legales; hay que verificar hechos, normativa y cifras antes de usar en producción.
- Las respuestas largas (prompts de 1.000 a 1.500 palabras) se mantienen coherentes, pero suelen terminar alrededor de 730–960 palabras, no del todo completas.
- El veredicto del blind A/B se obtuvo con jueces Gemini y no se ha contrastado con una familia de modelos independiente.
- Los benchmarks GSM8K y HumanEval del base y de v1.0 se midieron sobre IQ3_S, no sobre IQ4_XS; la comparación directa con v2.0 tiene ese sesgo de cuantización.
- No se han publicado tasas de aceptación ni benchmarks sobre el archivo fusionado final; los datos corresponden a base + LoRA.
- Idiomas soportados oficialmente: ucraniano e inglés. Otros idiomas pueden degradarse respecto al base.
- La cabeza MTP heredada depende de que el servidor de llama.cpp soporte `--spec-type draft-mtp`; sin ella se pierde la ventaja de latencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el contrato de la versión base y las condiciones de Qwen por si aplicanrestricciones adicionales.

## Enlaces

- Modelo GGUF: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-GGUF
- Adaptador LoRA del autor: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (mmproj y cuantizaciones adicionales): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
