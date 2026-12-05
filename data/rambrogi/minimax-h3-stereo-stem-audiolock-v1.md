# rambrogi/minimax-h3-stereo-stem-audiolock-v1

## Resumen

MiniMax-H3 Stereo-Stem AudioLock v1 es un adaptador LoRA de rango 32 en precisión BF16 desarrollado por rambrogi sobre el modelo base MiniMaxAI/MiniMax-H3 (también conocido como Hailuo 3). Su propósito es reasignar los dos canales latentes de audio estéreo nativos del modelo para que funcionen como buses de control semánticos independientes: un canal dedicado exclusivamente a voces (lip-sync y articulación facial) y otro dedicado a ritmo (percusión y bajo, controlando movimiento corporal, iluminación e impactos de cámara). El adaptador no modifica la arquitectura del DiT ni añade parámetros al modelo base.

El problema que resuelve es doble y muy concreto en la generación de vídeos musicales: por un lado, el modelo base tiende a mover la boca del personaje durante pasajes instrumentales sin voz (falsos positivos de lip-sync provocados por sintetizadores, metales o cajas); por otro, la respuesta al ritmo se emborrona porque voces y batería comparten el mismo espacio espectral, de modo que reforzar el lip-sync debilita la reacción cinética a los transitorios de percusión. AudioLock separa ambas señales en canales distintos para que cada una gobierne un aspecto visual diferente.

El adaptador se distribuye como LoRA drop-in para ComfyUI, con un tamaño de repositorio de 0,3 GB, licencia "other" y pipeline declarado image-to-video. Está pensado para flujos de trabajo de vídeo musical, anime y audio-a-vídeo sobre el modelo base MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el DiT de MiniMaxAI/MiniMax-H3 |
| Parametros totales | no disponible (rango 32, BF16; tamaño de repo 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (entrenado y distribuido en BF16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo de 0,3 GB orientado a ComfyUI; el decoder de ejemplo se cita como safetensors) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el DiT de MiniMax-H3 sin introducir cambios arquitectónicos. El Audio VAE del modelo base codifica audio estéreo a 32 kHz con forma `[B, 32, 2, T_40]` y asigna a las dos posiciones estéreo coordenadas RoPE 3D distintas (`w_low` y `w_high`). En lugar de interpretar esos dos slots como paneo espacial izquierda/derecha, el LoRA de rango 32 —que incluye explícitamente la capa `audio_patch_proj`— los reasigna como buses de tallo semántico: el canal L (`w_low`) transporta `mono(Vocals)` más un dither gaussiano a -70 dBFS, y el canal R (`w_high`) transporta `0.7 × (mono(Drums) + mono(Bass)) + 0.3 × mono(Other)`.

La innovación clave del entrenamiento es que cada clip se somete a un volteo horizontal aleatorio del 50 % manteniendo fija la asignación `(L=Vocals, R=Rhythm)`. Esto borra el prior de paneo espacial izquierda/derecha del modelo base y fuerza a `audio_patch_proj` y a la atención cruzada a vincularse estrictamente a la semántica de los tallos. El audio de salida final no debe decodificarse desde la pista de condicionamiento empaquetada: la model card indica que debe multiplexarse el máster original de 48 kHz en el nodo `CreateVideo`.

## Capacidades

- Control de lip-sync y articulación facial gobernado exclusivamente por el canal de voces: un canal L en silencio fuerza boca cerrada durante pasajes instrumentales.
- Control de kineticismo rítmico gobernado por el canal de ritmo: acentos de cabeza y cuerpo, iluminación estroboscópica y de contorno, fotogramas de impacto estilo sakuga y latigazos de cámara sincronizados con los transitorios de batería.
- Generación de vídeo musical de anime con separación explícita entre expresión vocal y respuesta rítmica.
- Integración con flujos image-to-video y audio-to-video del modelo base MiniMax-H3 en ComfyUI.
- Soporte de prompts con letras mediante etiquetas lyrics (la model card cita etiquetas lyrics start/end).
- Compatibilidad con multi-referencia de imágenes (la model card menciona `<Picture 1>` en el render de clímax de coro).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio de entrada distinto del condicionamiento estéreo descrito.

## Casos de uso

- Vídeos musicales de anime con lip-sync fiable: se alimenta el canal L con la pista de voces aislada y el canal R con batería y bajo, de modo que la boca del personaje permanece cerrada en los drops instrumentales y solo se abre cuando hay voz real.
- Producción de vídeos con reacción rítmica marcada: el canal R gobierna latigazos de cámara, flashes de iluminación y fotogramas de impacto sakuga sincronizados con los transitorios de percusión, sin que ello degrade la articulación facial.
- Postproducción de vídeos musicales existentes: se separan los tallos con herramientas de source separation, se empaquetan en los canales L y R y se renderiza con el LoRA para corregir fallos de lip-sync del modelo base.
- Creación de contenido para redes con estética anime: renders de 1024×576 a 124 fotogramas y 24 fps, como los mostrados en la model card, adecuados para clips cortos de promoción musical.
- Iteración controlada en estudio: el adaptador permite ajustar la fuerza del LoRA (la model card cita `Step 1500 @ 1.0`) y comparar A/B con el modelo base usando la misma semilla, prompt, imágenes de referencia, CFG 4.0 y 25 pasos.
- Flujos de trabajo en ComfyUI para artistas técnicos: al ser un LoRA drop-in sobre MiniMax-H3, se integra en grafos existentes de image-to-video sin reentrenar ni sustituir el modelo base.
- Muxing de audio final profesional: el máster original de 48 kHz se multiplexa en `CreateVideo`, preservando la calidad de estudio mientras el condicionamiento empaquetado a 32 kHz solo actúa como señal de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card presenta comparativas cualitativas A/B (misma semilla, prompt, imágenes de referencia, CFG 4.0, 25 pasos, `MiniMaxH3SigmaShift(12.0, 3.0)` y `audio_noise_mask = 0`) con clips de demostración, pero no tablas de métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax-H3, no del LoRA (0,3 GB de pesos del adaptador).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (librería declarada del adaptador); el decoder de ejemplo citado es `minimaxH3Seamless_v10_fp16.safetensors`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de vídeo de este tipo y no se documentan.
- Latencia y throughput: no disponibles; la model card cita renders de 124 fotogramas a 24 fps con 25 pasos de muestreo, sin tiempos de ejecución.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de control de audio para vídeo generativo) con parámetros, contexto, rendimiento o licencia verificables.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los términos exactos del autor y del modelo base MiniMaxAI/MiniMax-H3 antes de cualquier uso comercial.
- El adaptador depende del modelo base MiniMax-H3; no es un modelo autónomo y hereda las limitaciones de este.
- El audio de condicionamiento empaquetado no debe decodificarse como salida: hay que multiplexar el máster original de 48 kHz en `CreateVideo`, según advierte la model card.
- El entrenamiento asume una separación previa de tallos (voces, batería, bajo, otros); la calidad del resultado depende de la calidad de esa separación.
- El volteo horizontal aleatorio durante el entrenamiento elimina el prior de paneo espacial, por lo que no debe esperarse un control estéreo izquierda/derecha convencional.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria publicada.
- Los resultados mostrados son cualitativos y con semillas concretas; no hay métricas objetivas que respalden las mejoras en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rambrogi/minimax-h3-stereo-stem-audiolock-v1
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Artículo técnico del autor: https://ricardoambrogi.com/notes/minimax-h3-stereo-stem-audiolock
- Demos A/B en el repositorio: https://huggingface.co/rambrogi/minimax-h3-stereo-stem-audiolock-v1/tree/main/demos
