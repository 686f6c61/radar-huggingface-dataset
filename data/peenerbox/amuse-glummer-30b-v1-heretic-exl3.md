# peenerbox/Amuse-Glummer-30B-v1-heretic-exl3

## Resumen

Amuse-Glummer-30B-v1-heretic-exl3 es una cuantización EXL3 de 5,0 bpw del modelo coder3101/Amuse-Glummer-30B-v1-heretic, un finetune orientado a roleplay y conversación derivado a su vez de TheDrummer/Amuse-Glummer-30B-v1. La publica el usuario peenerbox con el objetivo de ofrecer una versión lista para ExLlamaV3 y xe-serve que conserve la torre de visión en BF16 sin cuantizar, de modo que el soporte de imagen funcione de forma nativa en lugar de quedar deshabilitado.

La relevancia práctica de esta build es su receta de cuantización: pesos de texto a 5,0 bpw con codebook mul1, lm_head a 6 bpw, embeddings en BF16 y una torre ViT-G/14 de 50 capas en BF16. Con ello, el autor reporta un consumo total de unos 25,5 GiB sobre una única Intel Arc Pro B70 de 31,25 GiB, incluyendo caché KV de 512K con cuantización int4 y una velocidad de decodificación de 44,16 tok/s usando decodificación especulativa DFlash-2.

El modelo está pensado para despliegues locales en hardware Intel Arc con xe-serve, y su pipeline declarado es image-text-to-text, por lo que cubre tanto generación de texto conversacional como entrada multimodal de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión ViT-G/14 de 50 capas + modelo de texto); detalles de atención y capas no disponibles |
| Parametros totales | 11.642.962.816 (según metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 524.288 tokens en la configuración de ejemplo (`--max-seq 524288`) |
| Tipos de cuantizacion | EXL3 5,0 bpw (texto), lm_head 6 bpw, embeddings BF16, torre de visión BF16, caché KV int4 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 / exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un finetune conversacional de 30B orientado a roleplay, según la model card una versión "heretic v2.2 ARA decensored" de TheDrummer/Amuse-Glummer-30B-v1, con 19/100 de refusals y una divergencia KL de 0,0094 respecto al modelo original. La arquitectura combina un modelo de lenguaje con una torre de visión ViT-G/14 de 50 capas, lo que habilita el pipeline image-text-to-text.

La build publicada no entrena el modelo, sino que lo cuantiza con exllamav3 v1.7.4 usando el codebook mul1 y una calibración de 125 secuencias de 4096 tokens (512.000 tokens en total). La decisión técnica clave es mantener la torre de visión en BF16 sin cuantizar: según la model card, los checkpoints con capas de visión cuantizadas en formato trellis desactivan la visión en xe-serve, por lo que esta receta la preserva para que funcione de forma nativa. El comando de conversión documentado es `python3 -m exllamav3.conversion.convert_model -b 5.0 -hb 6 -vb 16 -eb 16 -cb mul1 -cr 125 -cc 4096`.

## Capacidades

- Generación de texto conversacional y de roleplay, con plantilla de chat que incluye un bloque de razonamiento configurable (el esfuerzo por defecto es medium, con bloque think hacia el propio modelo).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión ViT-G/14 en BF16.
- Conversaciones multi-turno con ventanas de contexto muy largas, hasta 524.288 tokens en la configuración de ejemplo.
- Decodificación especulativa mediante DFlash-2 con K=11, que acelera la generación en xe-serve.
- Comportamiento "uncensored" derivado del proceso heretic, con menor tasa de rechazos que el modelo original según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo está afinado específicamente para roleplay y mantiene el personaje en conversaciones largas gracias a su ventana de hasta 524K tokens, lo que permite sesiones extensas sin perder el contexto narrativo.
- Asistente multimodal local con imágenes: al conservar la torre de visión en BF16, puede recibir imágenes junto con texto para describirlas, responder preguntas sobre ellas o integrarlas en una conversación, todo en hardware local Intel Arc.
- Despliegue en estaciones de trabajo con Intel Arc Pro B70: la build está optimizada para xe-serve v0.19.0+ y cabe en una única B70 de 32 GB con unos 25,5 GiB de consumo total, lo que la hace adecuada para entornos sin GPU NVIDIA.
- Generación de texto creativo y narrativa: el finetune de TheDrummer está orientado a escritura creativa y diálogo, y la variante heretic reduce los rechazos en contenidos sensibles, útil para ficción y guiones.
- Servidor de inferencia local con contexto largo: la combinación de caché KV int4 y 512K de secuencia permite procesar documentos extensos o historiales de conversación muy largos en un solo servidor.
- Evaluación de cuantizaciones EXL3: al documentar la receta exacta (5,0 bpw, mul1, visión BF16) y benchmarks en vivo, sirve como referencia reproducible para comparar calidad y rendimiento de cuantizaciones en ExLlamaV3.
- Aceleración con decodificación especulativa: el uso de DFlash-2 con K=11 permite integrar el modelo en pipelines que priorizan throughput (44,16 tok/s medidos en una B70) sobre latencia mínima.

## Benchmarks y rendimiento

La model card incluye mediciones en vivo de consumo y velocidad, no de calidad:

| Metrica | Valor medido |
|---|---|
| Pesos de texto EXL3 + embeddings | 19,66 GiB de VRAM |
| Caché KV (512K, q4_global) | 2,30 GiB de VRAM |
| Torre de visión BF16 (50 capas ViT) | 3,58 GiB de VRAM |
| Huella total | ~25,5 GiB / 31,25 GiB |
| Velocidad de decodificación (DFlash-2 K=11) | 44,16 tok/s (2,55 tok/step, 14,7 % de aceptación de draft en el finetune de roleplay) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí cita para el modelo base heretic una tasa de 19/100 de refusals y una divergencia KL de 0,0094.

## Requisitos de hardware

- VRAM estimada: unos 25,5 GiB en total con contexto de 512K y caché KV int4 (19,66 GiB de pesos de texto, 2,30 GiB de caché KV y 3,58 GiB de torre de visión).
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (una unidad) o configuración de 2× B70 con 64 GB; el autor indica que la build está adaptada a este hardware.
- Cabe en GPU de consumo: no disponible; el autor solo documenta Intel Arc Pro B70, y no se proporcionan datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: xe-serve v0.19.0+ (servidor principal documentado) y ExLlamaV3 (librería de inferencia). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3 no es compatible con ellos.
- Latencia y throughput: 44,16 tok/s de decodificación con DFlash-2 K=11 en una única Arc Pro B70, con 2,55 tok/step y 14,7 % de aceptación de draft.
- Dependencia adicional: la decodificación especulativa requiere descargar el modelo draft SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peenerbox/Amuse-Glummer-30B-v1-heretic-exl3 | 11,64B según metadatos (nombre comercial 30B) | Hasta 524.288 tokens | Si, ViT-G/14 BF16 | apache-2.0 | Hugging Face, formato EXL3 |
| peenerbox/Amuse-Glummer-30B-v1-exl3 | No disponible | No disponible | Si, BF16 | No disponible | Hugging Face, formato EXL3 |
| coder3101/Amuse-Glummer-30B-v1-heretic | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| TheDrummer/Amuse-Glummer-30B-v1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo original) |

La comparativa se limita a la propia familia del modelo, ya que la información proporcionada no incluye datos de modelos alternativos de otros autores. La diferencia principal frente a la build sin "heretic" de peenerbox es el proceso de decensurado (19/100 refusals, KL 0,0094), mientras que la variante heretic-exl3 mantiene la misma receta de cuantización de 5,0 bpw con visión BF16.

## Limitaciones y advertencias

- El modelo es una versión "uncensored" obtenida mediante un proceso de abliteración/decensurado (heretic v2.2 ARA); puede producir contenido sensible o inapropiado que el modelo original rechazaría, lo que exige filtros y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; al ser un finetune de roleplay, no está optimizado para tareas de precisión factual.
- Idiomas soportados: no disponibles; no hay garantía documentada de rendimiento multilingüe.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero no se detallan condiciones adicionales del modelo base ni del proceso heretic; conviene verificar la licencia de los modelos originales antes de uso comercial.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3 y xe-serve; no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- El modelo draft DFlash-2 es un componente externo necesario para la decodificación especulativa y debe descargarse por separado.
- Los benchmarks de velocidad se midieron en una única Intel Arc Pro B70 sin contención; el rendimiento en otros hardware no está documentado.
- La diferencia entre el nombre comercial (30B) y los parámetros reportados por el Hub (11,64B) no está explicada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del resultado de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-heretic-exl3
- Modelo base: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Modelo original: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Build sin heretic del mismo autor: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-exl3
- Modelo draft para DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
