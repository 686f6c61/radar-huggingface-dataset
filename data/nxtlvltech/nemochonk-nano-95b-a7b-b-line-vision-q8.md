# nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-Vision-Q8

## Resumen

NemoChonk-Nano-95B-A7B-B-Line-Vision-Q8 es un paquete de cuantizacion del torre de vision Pixtral (30 capas ViT) para el modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `nxtlvltech`. No es un modelo de lenguaje completo, sino un pack de pesos del encoder visual en formato safetensors (`pixtral_vision_q8g128.safetensors`, 1,684 GiB) disenado para ejecutarse junto con los pesos de texto de NemoChonk en el motor B-Line (`v1.4.2-rc1+`) sobre GPUs Intel Arc Pro B70/B60.

El pack aplica cuantizacion mixta con proteccion de valores atipicos: 145 modulos lineales ViT en INT8 simetrico con grupo de 128 (`Q8-g128`), 9 tensores criticos mantenidos en BF16 exacto (convolucion de parches, merger, adaptador vision-lenguaje y atenciones/FFN de las capas 0 y 29) y 62 pesos RMSNorm en F32. El resultado reduce el tamano un 45,4% frente a BF16 (de 3,08 GiB a 1,684 GiB) con una fidelidad casi exacta frente a referencia FP32 (coseno 0,9974 en GPU y 0,9997 en CPU).

Su relevancia practica es que permite anadir vision a un modelo de 95B parametros MoE (7B activos) en GPUs Intel Arc con solo +1,708 GiB de VRAM en la tarjeta 0, o incluso con offload completo a CPU sin consumo de VRAM en GPU, manteniendo latencias de codificacion de imagen de 84,1 ms en caliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pixtral Vision Tower (ViT de 30 capas) empaquetado como pack de cuantizacion para el modelo base NemoChonk-Nano-95B-A7B |
| Parametros totales | 276 tensores de vision (el modelo base completo es de 95B, segun el nombre del repo; no se detalla el reparto exacto) |
| Parametros activos | 7B activos en el modelo base (MoE, segun el sufijo A7B); el pack de vision no es MoE |
| Longitud de contexto | No disponible para el pack de vision; tokens de imagen evaluados: 98, 140 y 192 |
| Tipos de cuantizacion | Q8-g128 (INT8 simetrico con grupo de 128) en 145 modulos lineales ViT; BF16 exacto en 9 tensores criticos; F32 en 62 pesos RMSNorm |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | safetensors (`pixtral_vision_q8g128.safetensors`, 1.807.684.632 bytes / 1,684 GiB) |

## Arquitectura y entrenamiento

El pack contiene el torre de vision Pixtral de 30 capas del modelo base NemoChonk-Nano-95B-A7B-Preview. La cuantizacion es mixta y selectiva: 145 modulos lineales ViT se cuantizan a INT8 simetrico con grupos de 128 (`Q8-g128`), alcanzando un coseno minimo de peso de 0,999851, un SQNR global de 42,63 dB, un error L2 relativo de 0,007386 y un error absoluto maximo de 0,003649. Los 9 tensores con valores atipicos extremos se conservan en BF16: `patch_conv`, `patch_merger.merging_layer`, `vision_language_adapter.{w_in,w_out}`, `layers.0.attention.{qkv,wo}` (que protege valores atipicos de 393,7x en `wk` y 298,0x en `wq`) y `layers.29.feed_forward.{w1,w2,w3}` (que protege un atipico de 130,3x en `w2`).

Los 62 pesos 1D RMSNorm (`ln_pre`, `pre_mm_projector_norm` y los `attention_norm`/`ffn_norm` de las 30 capas) se mantienen en F32 exacto. El pack incorpora la permutacion RoPE interleaved-a-NeoX de `wq`/`wk` de Mistral y el insight de flujo residual FP32 en GPU para parches de magnitud ~2e5, aportado por `@deriknel` en el PR #55. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Codificacion de imagenes para el modelo multimodal NemoChonk: produce representaciones visuales integrables en el pipeline de texto.
- Preguntas y respuestas visuales (VQA) verificadas en tres tareas: OCR (`B70-42` / `STATUS: READY`), conteo de objetos (`Red circles: 5, Blue squares: 3`) y lectura de graficos de barras (`Category B highest; A=20, B=80, C=50`).
- Dos modos de ejecucion: GPU en tarjeta 0 (`--vision 1`, 84,1 ms en caliente) y offload a CPU (`--vision-cpu 1`, 32 hilos, 2,16-3,77 s).
- Cero regresion en modo solo texto: la decodificacion de texto pasa de 66,41 a 66,90-66,93 tokens/s con el pack activo (`0.0%` de regresion).
- Soporte multilingue heredado del modelo base: 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion del pack (dependen del modelo base, no documentadas aqui).

## Casos de uso

- OCR en documentos de produccion: el pack codifica imagenes con 192 tokens y un coseno de 0,9974 frente a FP32, por lo que se puede usar para extraer texto de facturas, etiquetas o tickets en pipelines automatizados con latencia de 84 ms en caliente en GPU.
- Analisis de graficos y dashboards: la prueba de bar chart (`Category B highest; A=20, B=80, C=50`) demuestra que el modelo puede extraer valores y comparaciones de graficos, util para informes automaticos y monitorizacion.
- Conteo de objetos en imagenes: la prueba de conteo (`Red circles: 5, Blue squares: 3`) valida el uso en inspeccion visual, inventario o control de calidad.
- Despliegue con VRAM limitada en Intel Arc: el modo CPU offload (`+0.000 GiB` de VRAM en todas las tarjetas) permite anadir vision a un servidor que ya ocupa 24,07 GiB en la tarjeta 0 con los pesos de texto, sin necesidad de una segunda GPU.
- Asistentes multimodales en produccion: al no degradar el rendimiento de texto (66,90 frente a 66,41 tokens/s, 0,0% de regresion), el pack se puede activar en un asistente conversacional que intercale imagenes y texto sin penalizar la generacion textual.
- Evaluacion de cuantizacion y reproducibilidad: el repositorio incluye `SHA256SUMS`, `vision_manifest.json` y `vision_config.json`, lo que permite verificar integridad y reproducir los resultados en entornos de investigacion con GPUs Intel Arc.

## Benchmarks y rendimiento

Resultados verificados en 2x Intel Arc Pro B70 con `XEN_NEMO_INT8=1 XEN_NEMO_FUSE_GDP=1 --kv int8-v4 --graphs 1`:

| Modo | VRAM Card 0 | VRAM Card 1 | Coseno E2E vs FP32 | Latencia encode (98/140/192 tok) | VQA (OCR/Count/Chart) | Decode texto (med tok/s) |
|---|---|---|---|---|---|---|
| Solo texto (`--vision 0`) | 0,000 GiB (base 24,070 GiB) | 0,000 GiB (base 24,825 GiB) | — | — | — | 66,41 |
| GPU Card-0 (`--vision 1`) | +1,708 GiB idle / +1,775 GiB peak | +0,000 GiB | 0,997409 (media 0,997897) | 736,9 ms frio / 342,2 ms / 84,1 ms caliente | 3/3 PASS (1,17-1,48 s E2E) | 66,90 (0,0% reg.) |
| CPU Offload (`--vision-cpu 1`) | +0,000 GiB | +0,000 GiB | 0,999701 (media 0,999709) | 2,16 s / 2,77 s / 3,77 s | 3/3 PASS (2,98-4,85 s E2E) | 66,93 (0,0% reg.) |

Metricas de fidelidad de cuantizacion: coseno minimo de peso 0,999851, SQNR global 42,63 dB, error L2 relativo 0,007386, error absoluto maximo 0,003649. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para vision en GPU: +1,708 GiB en reposo y +1,775 GiB en pico en la tarjeta 0; 0,000 GiB en la tarjeta 1.
- VRAM para el modelo base (texto, segun los datos del autor): 24,070 GiB en la tarjeta 0 y 24,825 GiB en la tarjeta 1, con tensor parallelism de 2.
- GPU recomendadas: Intel Arc Pro B70 y B60 (validado en 2x Intel Arc Pro B70). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Modo sin VRAM: offload a CPU con 32 hilos (`--vision-cpu 1`), que no consume VRAM en ninguna GPU.
- Despliegue: motor `xenithium-server` de B-Line (`v1.4.2-rc1+`), con flags `--vision 1 --vision-pack` o `--vision-cpu 1 --vision-pack`, `--tp 2`, `--kv int8-v4`, `--graphs 1`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia de codificacion: 84,1 ms en caliente y 736,9 ms en frio en GPU; 2,16-3,77 s en CPU segun el numero de tokens de imagen.
- Throughput de texto: 66,90-66,93 tokens/s con vision activa, frente a 66,41 tokens/s sin vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-B-Line-Vision-Q8 (este pack) | 276 tensores de vision (modelo base 95B / 7B activos) | No disponible | Coseno 0,9974-0,9997 vs FP32; 84,1 ms encode en GPU | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas, 0 likes |
| NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8 | Modelo base 95B / 7B activos | No disponible | Texto 66,41 tok/s sin vision | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repositorio del mismo autor) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El pack es solo el torre de vision: no es un modelo autonomo y requiere el modelo base y el motor B-Line (`v1.4.2-rc1+`) para funcionar.
- La ejecucion en GPU esta validada exclusivamente en 2x Intel Arc Pro B70 con el motor `xenithium-server`; la compatibilidad con otras GPU o motores no esta documentada.
- El modo CPU offload introduce una latencia de 2,16-3,77 s por imagen, adecuada para procesos por lotes pero no para interaccion en tiempo real.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de atribucion (`2026 - Mistral`) y puede restringir el uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad fuera de las pruebas del autor.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.
- La cuantizacion INT8 introduce un error medido (coseno 0,9974 en GPU), aceptable para VQA pero no equivalente a BF16 en tareas de vision de alta precision.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-Vision-Q8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack de texto complementario: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8
- Estandares de release B-Line: https://github.com/nxtlvlyt/b-line/blob/main/docs/RELEASE-CONDITIONS.md
