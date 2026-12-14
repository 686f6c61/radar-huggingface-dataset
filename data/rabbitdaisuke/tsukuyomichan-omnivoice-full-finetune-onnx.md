# RabbitDaisuke/tsukuyomichan-omnivoice-full-finetune-onnx

## Resumen

Tsukuyomichan OmniVoice Full Finetune ONNX es una conversión a formato ONNX del modelo de síntesis de voz Tsukuyomichan OmniVoice, desarrollado originalmente por kizuna-intelligence y empaquetado para inferencia en navegador y entornos sin PyTorch por el usuario RabbitDaisuke. El modelo base es un sistema de text-to-speech que combina un decodificador LLM con el decodificador de waveform Higgs Audio 2, y esta versión distribuye los grafos ONNX separados en cuatro componentes: `audio_embeddings_encoder`, `llm_decoder`, `audio_heads_decoder` y `higgs_decoder`.

La relevancia de este artefacto no reside en el modelo lingüístico en sí, sino en el trabajo de conversión y validación numérica: el pipeline de conversión rechaza pesos INT4, INT8, GPTQ, FP16 y BF16 en la rama FP32 y compara numéricamente cada componente exportado contra su salida en PyTorch antes de publicar. Además, preserva la máscara de atención no causal booleana de rango 4 de OmniVoice en el `llm_decoder`, que se ejecuta sin caché KV, lo que permite ejecutar el modelo completo en el navegador mediante WebGPU y WebAssembly.

El repositorio ocupa 5,9 GB e incluye cuatro perfiles de distribución en ramas separadas (FP32, LLM FP16, Mobile INT8 y Mobile INT4), con un runtime FP32 de aproximadamente 2,4 GiB para el PoC en navegador. Está pensado para japonés y su licencia es "other", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con decodificador LLM y decodificador de waveform Higgs Audio 2, exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (baseline), LLM FP16, Mobile INT8, Mobile INT4 |
| Idiomas soportados | japones (segun tags del repositorio) |
| Licencia | other |
| Formato de pesos | ONNX con datos externos (onnxruntime) |

## Arquitectura y entrenamiento

El modelo base es un sistema de síntesis de voz de kizuna-intelligence que combina un decodificador basado en LLM con el decodificador de waveform de Higgs Audio 2 (revision `5337ba6bfe0ab30725fed141678a054fbedbf7da`). La conversión a ONNX divide el runtime en cuatro grafos: `audio_embeddings_encoder`, `llm_decoder`, `audio_heads_decoder` y `higgs_decoder`, cada uno con datos externos.

El detalle técnico más relevante es que el `llm_decoder` conserva la máscara de atención no causal booleana de rango 4 de OmniVoice y se ejecuta sin caché KV; el gate de publicación rechaza explícitamente un contrato LLM con máscara causal/padding 2-D. El flujo de conversión verifica numéricamente cada componente exportado contra su salida en PyTorch y aplica verificación SHA-256 antes de publicar. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto de entrada.
- Generación de waveform mediante el decodificador Higgs Audio 2.
- Ejecución en navegador mediante WebGPU + WebAssembly en el PoC oficial.
- Perfiles de cuantización para despliegue móvil (INT4, INT8) y de precisión (FP16, FP32).
- Fallback a WebAssembly en navegadores sin la ruta WebGPU requerida.
- Caché persistente de assets del modelo mediante Service Worker y Cache Storage para uso offline.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones web sin backend: el runtime ONNX se descarga al navegador y se ejecuta localmente con WebGPU, lo que permite generar audio sin enviar texto a un servidor.
- Lectura de contenido en japonés en dispositivos móviles: los perfiles Mobile INT4 e INT8 reducen el peso del decodificador LLM para despliegue en entornos con memoria limitada.
- Asistentes de voz offline: el uso de Service Worker y Cache Storage permite reutilizar el modelo entre recargas sin conexión tras la primera descarga.
- Prototipado de TTS en Python sin PyTorch: los grafos ONNX pueden ejecutarse con ONNX Runtime nativo, como demuestran los samples generados en el runner de GitHub Actions.
- Evaluación de calidad de audio por perfil: las ramas FP32, FP16, INT8 e INT4 incluyen muestras WAV comparables para medir el impacto de la cuantización antes de elegir un perfil.
- Integración en pipelines de CI para verificación de conversiones: el repositorio documenta gates de verificación numérica y SHA-256 reutilizables como referencia para validar exportaciones ONNX de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye muestras de audio WAV por perfil de cuantización (FP32, LLM FP16, Mobile INT8, Mobile INT4) generadas en un runner CPU de GitHub Actions, pero no se aportan métricas objetivas como MOS, WER ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el runtime FP32 para navegador ocupa aproximadamente 2,4 GiB, por lo que se requiere al menos esa cantidad de memoria disponible en el dispositivo.
- GPU recomendadas: no disponible; el PoC valida una ruta WebGPU + WebAssembly híbrida, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el diseño está orientado a navegador y a perfiles móviles INT4/INT8.
- Opciones de despliegue: ONNX Runtime (nativo en Python y ONNX Runtime Web en navegador).
- Latencia y throughput: no disponibles.
- Almacenamiento: la primera preparación en navegador consume más de 2 GB de transferencia de red y almacenamiento persistente local.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio es un espejo de runtime, no una redistribución del checkpoint original: el checkpoint de voz original y el checkpoint de Higgs no se redistribuyen aquí.
- La licencia es "other" y hereda las restricciones del modelo base; no se detallan los términos exactos, por lo que el uso comercial requiere revisar la licencia de kizuna-intelligence/tsukuyomichan-omnivoice-full-finetune.
- El soporte de idiomas se limita al japonés según los tags; no hay información sobre otros idiomas.
- El perfil Mobile INT8 no puede ejecutar el LLM en WebGPU con la ruta `MatMulNBits` de ONNX Runtime Web, y el perfil Mobile INT4 mostró divergencia reproducible de tokens al ejecutar el LLM en WebGPU; ambos usan LLM en WebAssembly.
- El `llm_decoder` se ejecuta sin caché KV, lo que puede afectar al rendimiento en secuencias largas.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad objetivas.
- La validación con ChatGPT GPT-5.6 Sol se presenta como señal de revisión de ingeniería, no como sustituto de las comprobaciones numéricas reproducibles del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RabbitDaisuke/tsukuyomichan-omnivoice-full-finetune-onnx
- Modelo base: https://huggingface.co/kizuna-intelligence/tsukuyomichan-omnivoice-full-finetune
- Repositorio del conversor: https://github.com/DaisukeDaisuke/tsukuyomichan-omnivoice-onnx
- PoC en navegador: https://daisukedaisuke.github.io/typed-voice/poc.html
- Rama Mobile INT4: https://huggingface.co/RabbitDaisuke/tsukuyomichan-omnivoice-full-finetune-onnx/tree/mobile-int4
- Rama Mobile INT8: https://huggingface.co/RabbitDaisuke/tsukuyomichan-omnivoice-full-finetune-onnx/tree/mobile-int8
- Rama LLM FP16: https://huggingface.co/RabbitDaisuke/tsukuyomichan-omnivoice-full-finetune-onnx/tree/fp16
- Rama FP32: https://huggingface.co/RabbitDaisuke/tsukuyomichan-omnivoice-full-finetune-onnx/tree/main
