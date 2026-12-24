# skypro1111/liltts

## Resumen

liltts v2 es un modelo de síntesis de voz (text-to-speech) en ucraniano desarrollado por el autor independiente skypro1111. Con tan solo 16,8 millones de parámetros (~65 MB), el modelo ofrece dos voces diferenciadas (`Siren`, femenina, y `Boyd`, masculina), doce etiquetas de estilo emocional con mezcla continua de emociones, énfasis lógico automático o explícito y risas integradas en el texto. Está diseñado para ejecutarse íntegramente en CPU (unas 30 veces más rápido que el tiempo real con ONNX Runtime) y también en el navegador.

El modelo combina una arquitectura acústica con Transformer en bucle, una etapa de flow-matching compacta (`SmallFlowDecoder`) y un vocoder GAN (`Vocos 384×8`), lo que elimina el reverberado metálico típico en susurros y risas. Su relevancia radica en demostrar que un TTS emocional de calidad puede caber en un peso de tamaño de móvil y funcionar sin GPU, algo poco común en el ecosistema del ucraniano, donde la oferta es escasa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acústico en bucle + head mel por flow-matching (SmallFlowDecoder) + vocoder GAN Vocos 384×8 |
| Parametros totales | 16.806.747 (~65 MB en `liltts.pt`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch y ONNX; no se documentan cuantizaciones explícitas) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`liltts.pt`), ONNX (opset 17, ~74 MB) y exportación web (`web/`) |

## Arquitectura y entrenamiento

La arquitectura acústica está entrenada desde cero con 100.000 pasos en bf16 sobre un dataset de unas 20 horas con dos voces etiquetadas (`skypro1111/ukrainian_emotional_dataset`). El encoder usa un Transformer con bucles (`text_loops=3`, `prosody_loops=3`, es decir, 12 y 6 capas efectivas) con inyección de entrada y embeddings de paso de bucle (+224K parámetros). El condicionamiento emocional se aplica mediante FiLM (`style_film`) sobre las etapas prosódica y acústica, y permite vector de mezcla continua con pesos positivos y negativos.

Entre el head mel grueso (`MelStage`, 256×4, 15.000 pasos) y el vocoder se ubica el `SmallFlowDecoder` (2,58M parámetros, 40.000 pasos, pesos EMA), un ConvNeXt condicional de flow-matching con 10 pasos de Euler que elimina el reverberado metálico. El vocoder `Vocos 384×8` (preentrenado durante 1.000.000 pasos) se ajusta con GAN sobre los mels del SmallFlow congelado (`--mrd 0.5`, sin `--gvar`, 15.000 pasos). El acento lógico se calibra con un `prosody_focus` que modula a nivel de frame y un scorer de foco afinado sobre texto ucraniano limpio con precisión de validación del 67,1%.

## Capacidades

- Síntesis de voz en ucraniano con dos voces: `Siren` (femenina) y `Boyd` (masculina).
- Doce etiquetas de estilo: `excited`, `angry`, `happy`, `annoyed`, `sad`, `surprised`, `thoughtful`, `curious`, `whispers`, `shouting`, `sarcastic`, `laughing`.
- Mezcla continua de emociones con pesos positivos y negativos (`"angry:0.9,whispers:0.9"`), con control de intensidad (`--style-strength`).
- Énfasis lógico oracional: explícito con marcas (`*palabra*`) o automático mediante scorer entrenado sobre texto.
- Risas escritas en el texto (`ха-ха-ха`, `хе-хе`, `х-х`).
- Control de velocidad dentro del texto mediante etiquetas `[speed=0.7]...[/speed]`.
- Acento automático con posibilidad de marcar manualmente (`ˈ` o acento combinado tras vocal).
- Inferencia en CPU a ~30× tiempo real con ONNX Runtime y ejecución íntegra en navegador.
- Salida mono a 24 kHz.
- No dispone de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros en ucraniano: el modelo permite narrar capítulos largos en CPU con control de velocidad y énfasis en palabras clave, lo que reduce costes de infraestructura al no requerir GPU.
- Asistentes de voz para aplicaciones ucranianas: la ejecución en navegador (`tts.skravchenko.dev`) posibilita lectura de respuestas en cliente sin enviar texto a servidores externos y respetando privacidad.
- Sistemas de accesibilidad para personas con discapacidad visual: el tamaño de 65 MB permite empaquetar el modelo en extensiones o apps de escritorio con latencia baja y funcionamiento sin conexión.
- Contenido de videojuegos y mods con personajes emocionales: las doce etiquetas y la mezcla de emociones permiten reaccionar con voz sospechosa, sorprendida o susurrada sin reentrenar por emoción.
- Locuciones publicitarias con prosodia controlada: las marcas `*palabra*` y el control de velocidad interna permiten ajustar el énfasis a guiones concretos sin edición posterior.
- Educación y aprendizaje de ucraniano: el acento automático y el mezclado de estilos permiten generar audios de ejemplo con entonación interrogativa, exclamativa o neutra.
- Integración en pipelines de generación de podcast o boletines automáticos: con dos voces y salida a 24 kHz, se puede alternar narrador y narradora en scripts generados por un LLM.
- Sistemas embebidos o Raspberry Pi: el modelo corre en CPU a 30× tiempo real, lo que permite síntesis en dispositivos de bajos recursos sin acelerador.

## Benchmarks y rendimiento

La tarjeta del modelo no publica resultados de benchmarks estándar (como MMLU o similares, no aplicables a TTS) ni métricas objetivas de MOS o WER comparadas con otros TTS. Los únicos datos numéricos aportados son internos del entrenamiento y rendimiento operativo:

| Métrica | Valor |
|---|---|
| Parámetros totales | 16.806.747 |
| Tamaño `liltts.pt` | ~65 MB |
| Tamaño ONNX (opset 17) | ~74 MB |
| Diferencia ONNX vs PyTorch | < 1e-4 |
| Velocidad CPU | ~30× tiempo real (ONNX Runtime) |
| Precisión del scorer de foco | val_acc = 67,1% |

No se han publicado resultados de benchmarks comparativos de calidad de voz en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente; el modelo está pensado para CPU. En GPU ocuparía menos de 1 GB.
- GPU recomendadas: cualquier GPU moderna (A100, H100, RTX 4090) es sobredimensionada; el modelo está optimizado para CPU.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, GTX 1650 y similares) y en CPU de escritorio, Raspberry Pi o navegador.
- Opciones de despliegue: PyTorch (`liltts speak`), ONNX Runtime, exportación web (`liltts export-web`) y ejecución en navegador vía ONNX.
- Latencia y throughput: ~30× tiempo real en CPU con ONNX Runtime; el resto de mediciones no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| liltts v2 | 16,8M | Ucraniano | MIT | HF + GitHub + demo web | TTS emocional en CPU, 2 voces, 12 estilos |
| liltts v1 | 14M | Ucraniano | MIT | Tag `v1` en repo HF | Versión anterior sin flow-matching |
| Modelos TTS ucranianos de código abierto | no disponible | Ucraniano | no disponible | no disponible | No se identifican alternativas comparables en los datos disponibles |
| Modelos TTS multilingües comerciales (tipo XTTS) | no disponible | Multilingüe | no disponible | no disponible | Fuera del alcance por licencia y tamaño |

No se dispone de comparación cuantitativa con otros TTS ucranianos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ucraniano; no es apto para otros idiomas.
- La precisión del scorer de énfasis automático es del 67,1%, por lo que puede fallar en frases complejas o ambiguas; conviene usar `*palabra*` cuando el énfasis sea crítico.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni evaluaciones de sesgo; la evaluación auditiva subjetiva queda por parte del usuario.
- El modelo se entrenó con ~20 horas de audio de dos voces; la variedad de acentos, edades y registros fuera de esas voces será limitada.
- Riesgo de alucinación prosódica o entonación incorrecta en textos largos sin puntuación clara.
- La licencia MIT permite uso comercial y modificación, pero el dataset de entrenamiento (`skypro1111/ukrainian_emotional_dataset`) tiene su propia licencia que debe verificarse antes de redistribuir derivados.
- El modelo no implementa detección de contenido sensible ni moderación; el filtrado debe hacerse en la capa de aplicación.
- Los archivos de `training/` requieren el script `scripts/two_voices/run_v2.sh` y no están pensados para inferencia directa.

## Enlaces

- Hugging Face: https://huggingface.co/skypro1111/liltts
- Repositorio de código: https://github.com/skypro1111/liltts
- Demo en navegador (HF Space): https://huggingface.co/spaces/skypro1111/liltts
- Demo externa: https://tts.skravchenko.dev
- Dataset: https://huggingface.co/datasets/skypro1111/ukrainian_emotional_dataset
- Tag v1: `hf download skypro1111/liltts liltts.pt --revision v1`
