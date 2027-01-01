# Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix es una conversión cuantizada del modelo de texto a voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice de Qwen, empaquetada específicamente para las NPU Tensix de Tenstorrent mediante la pila TT-NN / tt-metal. La variante mantiene el pipeline text-to-speech del modelo base (0,6B parámetros, tasa de 12 Hz y selección de hablantes predefinidos) y ofrece dos formatos de pesos packed: bfp4-packed y bfp8-packed, con capas cuantizadas en bfloat4_b y bfloat8_b según el caso.

La relevancia de esta publicación radica en que permite ejecutar TTS de Qwen sobre aceleradores Tenstorrent (Blackhole p300c) sin depender de GPU NVIDIA, con benchmarks de RTF y consumo de chip publicados por el autor. Es un proyecto comunitario de Xylolabs, no afiliado a Tenstorrent ni a Qwen, distribuido bajo licencia Apache 2.0 y utilizable tanto con el runner tensix-runner como con oTensix.

El modelo está pensado para desarrolladores que despliegan TTS en hardware Tenstorrent, no como sustituto directo de las versiones GPU/CPU del modelo base, ya que los pesos están empaquetados en tiles Tensix y requieren herramientas específicas para su carga o desempaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz (Qwen3-TTS) con talker, code predictor y speech decoder; pesos empaquetados en tiles Tensix |
| Parametros totales | 0,6B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 en heads/text proj y capas residuales; block-floating-point GPTQ |
| Idiomas soportados | no disponible en la metadata; la model card muestra uso con `--language english` y valor por defecto `auto` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`tensix_pack.json`, `quant4.json`); carpetas `bfp4-packed/` y `bfp8-packed/` |
| Tamano del repo | 1,9 GB |
| Tarea (pipeline) | text-to-speech |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c probado) |

## Arquitectura y entrenamiento

El modelo deriva del Qwen3-TTS-12Hz-0.6B-CustomVoice, un sistema de síntesis de voz con arquitectura de talker (generación de tokens de audio a 12 Hz), code predictor y speech decoder. La conversión de Xylolabs no reentrena el modelo: aplica cuantización block-floating-point con GPTQ sobre los pesos del base y los empaqueta en tiles Tensix aptos para TT-NN / tt-metal. En la variante BFP4, la atención y el MLP del talker usan bfloat4_b, mientras que el code predictor y el speech decoder usan bfloat8_b; en BFP8 todos esos bloques usan bfloat8_b y las heads, la proyección de texto y el resto se mantienen en bf16. La calibración GPTQ para bfp4-packed se realizó con texto en inglés.

No se dispone de información sobre el volumen de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden al autor original (Qwen) y no aparecen en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con tasa de tokens de audio de 12 Hz.
- Selección de hablante incorporado mediante el parámetro `--speaker` (ejemplo de la card: `ryan`).
- Selección de idioma mediante `--language`, con detección automática por defecto (`auto`); la card ejemplifica con `english`.
- Generación de audio en formato WAV mediante la orden `tensix-runner speak`.
- Ejecución en NPU Tenstorrent Tensix mediante TT-NN y tt-metal, con variantes eager y trazada (`--kernels`).
- Soporte de empaquetado en dos precisiones (BFP4 y BFP8) para ajustar tamaño y consumo a costa de precisión.
- Integración en oTensix bajo el nombre corto `qwen3-tts:0.6b-customvoice`.
- No se han documentado capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso para esta conversión.

## Casos de uso

- Despliegue de TTS en NPU Tenstorrent: usar tensix-runner u oTensix para generar locuciones en un Blackhole p300c sin GPU NVIDIA, aprovechando los formatos BFP4/BFP8 para ajustar memoria y consumo a unos 34-47 W de chip según modo.
- Generación de locuciones para asistentes de voz en dispositivos con acelerador Tenstorrent: la API de `speak` con `--speaker` y `--language` permite fijar una voz consistente para avisos y respuestas habladas.
- Integración en pipelines de audio por lotes: el modo trazado (`--kernels`) alcanza un RTF de 0,312 (BFP4) y 0,325 (BFP8), adecuado para sintetizar guiones de varias frases en producción.
- Pruebas de concepto en investigación sobre hardware Tenstorrent: el proyecto permite comparar precisión BFP4 frente a BFP8 en la misma arquitectura, con el modelo base en bf16 como referencia.
- Evaluación de modelos TTS en entornos de bajo consumo: los benchmarks publicados muestran 34,1 W en modo eager y 43,4-47,2 W en modo trazado, útil para escenarios con restricciones energéticas.
- Generación de narraciones para prototipos de aplicaciones en inglés: la calibración GPTQ de bfp4-packed se realizó con texto en inglés y la card demuestra salida en ese idioma.
- Desempaquetado y estudio de pesos cuantizados: con tensix-bfp-gptq se pueden descomponer los tiles Tensix para analizar el impacto de bfloat4_b y bfloat8_b.

## Benchmarks y rendimiento

Resultados publicados por el autor en un único Tenstorrent Blackhole p300c con `tensix-runner speak` (modo eager: 4 frases en inglés, hablante Ryan, semilla 0; modo trazado con `--kernels`: greedy bit-exact frente a eager, 1520/1520 códigos coincidentes):

| Variante | Modo | Warm RTF | Wall / First audio (s) | Audio (s) | Chip power (W) |
|---|---|---:|---:|---:|---:|
| bfp4 | traced `--kernels` | 0,312 | 2,37 | 7,60 | 47,2 |
| bfp8 | traced `--kernels` | 0,325 | 2,47 | 7,60 | 43,4 |
| bfp4-packed | eager | 1,5170 | 9,97 | 26,32 | 34,1 |
| bfp8-packed | eager | 1,5383 | 10,17 | 26,48 | 34,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco hay comparativa numérica frente al modelo base en bf16.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Tensix; los benchmarks se han medido en un único chip Blackhole p300c.
- Tamaño en disco de cada variante empaquetada: 1368,13 MiB para bfp4-packed y 1578,12 MiB para bfp8-packed (el repo completo ocupa 1,9 GB).
- Memoria: no se especifica VRAM/HBM mínima; se requiere espacio para los tiles Tensix cargados en el chip y para la compilación de kernels en el primer arranque.
- No hay datos de compatibilidad con GPU consumer (RTX 4090 y similares) porque los pesos están empaquetados para Tensix; para ejecutar el modelo base en GPU habría que acudir a la versión original de Qwen.
- Herramientas de despliegue: tensix-runner `v0.4.0` o superior, oTensix y tensix-bfp-gptq para desempaquetado.
- Latencia y throughput: primer audio en 2,37 s (bfp4 trazado) y 9,97 s (bfp4-packed eager) sobre Blackhole p300c; RTF de 0,312 a 1,5170 según variante y modo. El primer arranque compila kernels y tarda más.
- Consumo: 34,1 W en eager y hasta 47,2 W en trazado, medido como potencia de chip.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix (bfp4/bfp8) | 0,6B | bfloat4_b / bfloat8_b + bf16 en residuales | Tenstorrent Tensix (Blackhole p300c) | Apache 2.0 | Hugging Face + tensix-runner |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (modelo base) | 0,6B | bf16 (original) | no disponible en la información | Apache 2.0 (según la card derivada) | Hugging Face |
| Otras alternativas TTS de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada datos de benchmarks que permitan comparar rendimiento entre estas opciones; la única referencia objetiva es la propia comparativa bfp4 frente a bfp8 dentro de la conversión.

## Limitaciones y advertencias

- Es un proyecto comunitario de Xylolabs; la card indica expresamente que no está afiliado ni respaldado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los pesos no son compatibles con herramientas habituales de inferencia (vLLM, llama.cpp, Ollama, TGI) sin conversión; requieren tensix-runner u oTensix y el formato de tiles Tensix.
- La cuantización BFP4 introduce pérdida de precisión respecto al base en bf16; aunque el modo trazado se declara bit-exact frente a eager, no hay evaluación frente al modelo original.
- La calibración GPTQ de bfp4-packed usó texto en inglés, por lo que la calidad en otros idiomas no está garantizada.
- El primer arranque compila kernels y tiene mayor latencia; los RTF de 0,312/0,325 corresponden a modo trazado con `--kernels` y hablante/es semilla fijos, no a condiciones arbitrarias.
- Los datos de benchmarks proceden de una única configuración (4 frases en inglés, Ryan, semilla 0) en un solo chip; no hay datos de escalado ni de otras placas.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- Licencia Apache 2.0 del repositorio derivado; es necesario respetar los cambios documentados en `NOTICE` y comprobar la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice/tree/85e237c12c027371202489a0ec509ded67b5e4b5
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-0.6b-customvoice-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto oTensix: https://github.com/XylolabsInc/oTensix
