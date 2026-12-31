# xiluw/speech-coach-2b-mlx

## Resumen

Speech Coach 2B (Slim, 4-bit MLX) es un modelo de lenguaje de 2B parámetros del autor `xiluw`, derivado de `Qwen/Qwen3.5-2B` mediante destilación con LoRA multitarea y recorte de arquitectura, orientado a entrenamiento de oratoria y coaching de reuniones en tiempo real sobre Apple Silicon. El modelo elimina las cabezas de visión y MTP del modelo base, reduce el vocabulario BPE a inglés, código y puntuación (de 248.044 a 136.984 tokens), y cuantiza en 4 bits con MLX (`group_size=64`, 4,504 bpw) para caber en 898 MB de disco.

Su propósito es resolver dos tareas muy concretas en local: generar retroalimentación de coaching de voz en JSON compacto a partir de métricas deterministas (WPM, muletillas) y transcrito, y sugerir la siguiente frase en una conversación de reunión, distinguiendo si debe responder a `[Other]` o continuar como `[Me]`. Está pensado para emparejarse con `senstella/parakeet-tdt-0.6b-v2-mlx` dentro de la aplicación Speech Coach (`SpeechCoach-arm64.dmg`). Su relevancia radica en demostrar cómo un modelo pequeño, destilado y cuantizado puede ejecutar tareas de copiloto de reunión con TTFT inferior a 165 ms y más de 100 tok/s en un Apple M3 Pro, sin salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, `model_type: qwen3_5`), sin cabezas de visión ni MTP |
| Parametros totales | 1.654B en texto antes de cuantizar (3,31 GB en BF16); tamaño en disco tras cuantizar: 898 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (`group_size=64`, 4,504 bpw) |
| Idiomas soportados | Inglés (vocabulario recortado; no multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 888 MB |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only heredada de `Qwen/Qwen3.5-2B` tras un proceso de *slimming*: se eliminaron 297 tensores de visión (`model.visual.*`) y 15 tensores MTP (`mtp.*`), y se recortó el vocabulario BPE a inglés, código y puntuación con cierre transitivo de merges (de 248.044 a 136.958 tokens base, 136.984 con 26 especiales, ampliado a 137.088). El modelo resultante, solo texto, tiene 1.654B parámetros antes de la cuantización.

Sobre esa base se aplicó una destilación LoRA multitarea (`r=24`, `alpha=48`, 2 épocas) con 3.060 ejemplos de entrenamiento y 340 de validación procedentes de reuniones laborales en EE. UU.: 1.200 filas de `coach` (retroalimentación a partir de métricas deterministas y transcrito), 1.200 de `suggest_other` (respuesta directa cuando habló `[Other]`) y 1.000 de `suggest_me` (continuación natural cuando `[Me]` pausa o cambia de tema). Las fuentes incluyen corpus públicos de reuniones y discursos (`QMSum`, `MeetingBank`, `SalesTranscriptQA`, `DisfluencySpeech`) y escenarios empresariales curados. Métricas finales de entrenamiento: `train_loss=1.08`, `eval_loss=1.073`, `eval_mean_token_accuracy=73.6%`. El paquete final incluye `text_config` y `eos_token_id: [136960, 136958]` para `mlx-lm>=0.32.2`.

## Capacidades

- Generación de texto en inglés orientada a turnos cortos de reunión.
- Coaching de oratoria: emite JSON compacto con claves `pace`, `clarity`, `issue`, `cue`, `rewrite` a partir de métricas (`words`, `wpm`, `fillers`) y transcrito.
- Sugerencia de siguiente frase en modo copiloto, con dos modos según el último turno (`[Other]` → respuesta directa; `[Me]` → continuación).
- Salida estructurada en JSON válido (100 % en los 12 ejemplos de validación por tarea reportados).
- Acepta contexto opcional de reunión (título, rol, tono, tema) antepuesto a los turnos.
- Ejecución local en Apple Silicon mediante MLX, con modo *thinking* desactivado (`enable_thinking=False`).
- No soporta visión, audio ni codificación generalista tras el recorte; el autor lo declara explícitamente dentro de un alcance de MVP.

## Casos de uso

- **Coaching de oratoria en tiempo real**: durante una intervención, un módulo ASR como Parakeet produce el transcrito y un script calcula WPM y muletillas; el modelo devuelve en menos de 0,8 s un JSON con ritmo, claridad, problema, indicación y reformulación, ideal para mostrarlo en una superposición de la aplicación mientras el usuario sigue hablando.
- **Copiloto de reuniones con sugerencia de respuesta**: cuando un asistente remoto termina de hablar (`[Other]`), el modelo propone en ~0,47 s una respuesta y una intención, lo que permite al usuario decidir antes de que la conversación avance.
- **Continuación de discurso cuando el usuario pausa**: si el último turno es `[Me]`, el modelo genera la siguiente frase como continuación natural, útil para guiones de presentación, demos de producto o ruedas de preguntas con latencia imperceptible.
- **Revisión posterior de reuniones**: ejecutado en lote sobre los transcritos almacenados, el modo `coach` puede generar una ficha de retroalimentación estructurada por participante sin salida a la nube.
- **Integración en SaaS de notas con requisito de privacidad**: al pesar 898 MB y ejecutarse en local con MLX, encaja en flujos donde no se permite enviar audio ni transcritos a servidores externos, siempre que el usuario esté en Apple Silicon.
- **Evaluación de calidad de oratoria en simuladores de ventas**: combinando `SalesTranscriptQA` y escenarios curados, el modelo puede actuar como evaluador offline de turnos cortos y devolver métricas en JSON para agregarlas en un panel.

## Benchmarks y rendimiento

Medidos por el autor en Apple M3 Pro (18 GB) sobre 12 ejemplos de validación por tarea, decodificación greedy y con `enable_thinking=False`:

| Tarea | JSON válido | TTFT promedio | Tiempo total promedio | Velocidad |
|---|---:|---:|---:|---:|
| `COACH` | 12/12 (100 %) | 107,2 ms | 791,9 ms | 109,8 tok/s |
| `SUGGEST` | 12/12 (100 %) | 161,6 ms | 472,8 ms | 112,7 tok/s |

Tiempo de carga: ~0,62 s.

## Requisitos de hardware

- Pesos en disco: 898 MB (`model.safetensors` de 888 MB en 4 bits MLX).
- VRAM/memoria unificada: suficiente en equipos Apple Silicon con 16 GB o más; el M3 Pro de 18 GB del autor ejecuta el modelo con holgura.
- Plataforma objetivo: Apple Silicon (M1/M2/M3/M4/M5+). No se distribuye versión para GPU NVIDIA, CPU o GGUF.
- Despliegue: exclusivamente mediante `mlx-lm>=0.32.2`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: ~0,62 s de carga, TTFT entre 107 y 162 ms y >100 tok/s por encima de las pruebas del autor, suficiente para interacción en tiempo real.
- No cabe uso con visión ni otras cabezas recortadas; el modelo es solo texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / ejecución | Licencia | Notas |
|---|---|---|---|---|---|
| Speech Coach 2B (Slim, 4-bit MLX) | 1,654B (898 MB en disco, 4 bits) | No disponible | MLX, Apple Silicon | Apache 2.0 | Especializado en coaching de reuniones y sugerencia de respuesta en inglés |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible | Safetensors transformadores | Apache 2.0 | Multimodal y multilingüe, sin ajuste de coaching |
| `senstella/parakeet-tdt-0.6b-v2-mlx` | 0,6B | No disponible | MLX | No disponible | ASR en local, se usa aguas arriba del modelo como entrada de transcrito |
| Alternativas generalistas de 2B en 4 bits | ~1-2B | Variable | GGUF/MLX | Variable | No disponibles como comparación directa en la información proporcionada |

La comparación con modelos de propósito general del mismo tamaño no está disponible en el material consultado; la única referencia directa es el modelo base `Qwen/Qwen3.5-2B`, del cual este modelo se obtiene recortando visión y MTP, reduciendo el vocabulario y applying una LoRA multitarea.

## Limitaciones y advertencias

- **Solo inglés**: el recorte de vocabulario elimina la mayor parte de tokens no ingleses; no es apto para uso multilingüe.
- **Solo texto**: las cabezas de visión y MTP se eliminaron durante el recorte; no hay capacidades multimodales.
- **Alcance de MVP**: está ajustado a turnos cortos de reuniones laborales en EE. UU. y salidas JSON compactas; no es un asistente general ni un modelo de código.
- **Métricas externas**: el WPM y el conteo de muletillas deben calcularse de forma determinista en código y pasarse en la línea `Metrics:`; no hay que pedirle al modelo que cuente.
- **Modo thinking**: el autor recomienda siempre `enable_thinking=False` en la plantilla de chat y decodificación greedy o de baja temperatura (`temp=0.0`); utilizar etiquetas think o muestreo alto puede degradar el formato JSON.
- **Riesgo de alucinación**: con 3.060 ejemplos de entrenamiento y ajuste LoRA, la generalización fuera de los estilos de reunión cubiertos es limitada; en producción conviene validar el JSON y el contenido sugerido.
- **Licencia**: Apache 2.0 (heredada de `Qwen/Qwen3.5-2B`), permisiva para uso comercial, aunque el comportamiento del modelo ajustado no está garantizado por el autor fuera de los escenarios descritos.
- **Hardware**: dependencia de Apple Silicon; no hay pesos GGUF ni versiones para otras plataformas.
- **Recuento de descargas y likes**: 0 descargas y 0 likes en el momento del registro, lo que indica un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xiluw/speech-coach-2b-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo ASR recomendado: https://huggingface.co/senstella/parakeet-tdt-0.6b-v2-mlx
