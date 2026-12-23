# rawanai966/jais-3-0.9b-sft-nothink-gguf

## Resumen

Jais-3-0.9B SFT (no-think) en formato GGUF es una conversión de cuantización del modelo rawanai966/jais-3-0.9b-sft-nothink, que a su vez deriva de inception42/Jais-3-0.9B (rama SFT, commit ad64eea2a1846060fd85bb91bef7c49cd7873417). Se trata de un modelo de lenguajes de 0,9 mil millones de parámetros, denso, con arquitectura K2HorizonForCausalLM, orientado a generación de texto conversacional en árabe e inglés.

El modelo resuelve el problema de ejecutar un LLM árabe-inglés de tamaño compacto en hardware modesto mediante cuantización GGUF para llama.cpp. La variante "no-think" elimina los bloques de razonamiento explícito: se han retirado seis tokens de razonamiento del vocabulario (de 64.256 a 64.250) y la plantilla de chat no incluye etiquetas think, lo que simplifica la inferencia en producción.

Es relevante ahora porque el soporte de K2 Horizon se integró en llama.cpp master mediante el PR 29535 (6 de octubre de 2026, commit de merge 4625240437c6821ee5c2da99e12d4817c6a8f07f), lo que permite ejecutar este modelo con builds recientes de llama.cpp. No es una release oficial: requiere compilar una versión posterior a ese merge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (dense k2_horizon, 0 expertos) |
| Parametros totales | 0,9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q5_0, Q5_K_M, Q6_K, Q8_0, bf16, f16 (sin Q7) |
| Idiomas soportados | ar, en |
| Licencia | Apache-2.0 (heredada) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 64.250 tokens (6 tokens de razonamiento eliminados) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura K2HorizonForCausalLM, un transformer denso sin expertos (0 experts). La conversión a GGUF se realizó con llama.cpp master tras la fusión del soporte K2 Horizon en el PR 29535. El modelo base inception42/Jais-3-0.9B fue entrenado por inception42; esta ficha corresponde a una derivación SFT (supervised fine-tuning) de la rama SFT del modelo base, con seis tokens de razonamiento eliminados del vocabulario.

No se realizó entrenamiento ni evaluación adicional sobre esta derivación GGUF: es exclusivamente una conversión de formato y cuantización. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base o en su rama SFT. La plantilla de chat está presente en todos los ficheros (tokenizer.chat_template) y es simple, sin bloques de razonamiento ni etiquetas think.

## Capacidades

- Generación de texto conversacional en árabe e inglés.
- Instrucciones mediante plantilla de chat: `<|ifm|im_start|>user`, pregunta, `<|ifm|im_end|>`, `<|ifm|im_start|>assistant`.
- Modo "no-think": sin bloques de razonamiento explícito, lo que reduce la longitud de las respuestas y simplifica el parseo en producción.
- Completado de texto sin formato conversacional mediante llama-simple.
- Soporte de cuantización amplio para despliegue en CPU y GPU.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No disponible: tool calling, function calling, capacidades de agentes, visión, audio, modo thinking explícito, capacidades multilingües más allá de árabe e inglés.

## Casos de uso

- Asistente conversacional árabe-inglés en local: el modelo puede gestionar diálogos multi-turno aplicando la plantilla de chat, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Generación de texto en árabe en dispositivos de borde: con cuantizaciones Q4_0 (634 MB) o Q4_K_M (666 MB) cabe en Raspberry Pi, móviles o portátiles sin GPU dedicada mediante llama.cpp.
- Completado de texto en pipelines de procesamiento documental: usando llama-simple con prompts sin plantilla conversacional para tareas de relleno o resumen de fragmentos en árabe.
- Prototipado rápido de aplicaciones NLP árabes: el tamaño de 0,9B permite iterar en local con latencias bajas antes de escalar a modelos mayores.
- Servicio de chat ligero con endpoints compatibles: al incluir el tag endpoints_compatible, puede desplegarse detrás de una API compatible con OpenAI en infraestructura propia.
- Educación e investigación: modelo pequeño y de licencia Apache-2.0 adecuado para experimentos de fine-tuning, cuantización o estudio de arquitecturas K2 Horizon en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las comprobaciones realizadas son de carga y generación (load-and-generate checks) con llama-simple, no evaluaciones de calidad. No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de fichero, sin contar overhead de contexto ni KV cache):
  - Q4_0: ~635 MB
  - Q4_K_M: ~666 MB
  - Q5_0: ~757 MB
  - Q5_K_M: ~773 MB
  - Q6_K: ~887 MB
  - Q8_0: ~1,15 GB
  - bf16 / f16: ~2,16 GB
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para cuantizaciones Q4-Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para Q8_0 y bf16. En A100/H100 el modelo ocupa una fracción mínima de la memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna; también en CPU y dispositivos de borde con Q4_0.
- Opciones de despliegue: llama.cpp (requiere build posterior al merge del PR 29535, commit 4625240437c6821ee5c2da99e12d4817c6a8f07f); llama-simple para completado; llama-cli no estaba disponible en el build usado por el autor. No hay confirmación de soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento. Comparación estructural con alternativas de tamaño similar:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jais-3-0.9B SFT (no-think) GGUF | 0,9B (no verificado) | no disponible | ar, en | Apache-2.0 | GGUF |
| Jais-3-0.9B (base) | 0,9B | no disponible | ar, en | Apache-2.0 | safetensors (no confirmado) |
| Alternativas 0,9B árabe-inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos de la misma categoría (0,9B, árabe-inglés, GGUF) con datos verificables.

## Limitaciones y advertencias

- No se ha realizado ninguna evaluación de calidad sobre esta derivación; las comprobaciones del autor son solo de carga y generación.
- El recuento de parámetros "0,9B" procede del nombre del modelo y no está verificado.
- Requiere un build de llama.cpp posterior al merge del PR 29535 (octubre de 2026); no funciona con releases estables anteriores.
- llama-cli no estaba disponible en el build usado por el autor; la generación se verificó con llama-simple.
- La variante no-think elimina los bloques de razonamiento; si se necesita razonamiento explícito, esta versión no lo ofrece.
- Solo soporta árabe e inglés; no hay información sobre otros idiomas.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto.
- Licencia Apache-2.0 heredada: permite uso comercial, pero conviene verificar las condiciones del modelo base inception42/Jais-3-0.9B.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación comunitaria.
- El tamaño del repo (9,2 GB) incluye los ocho ficheros GGUF; no implica que el modelo requiera esa memoria en inferencia.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rawanai966/jais-3-0.9b-sft-nothink-gguf
- Modelo intermedio (SFT no-think): https://huggingface.co/rawanai966/jais-3-0.9b-sft-nothink
- Modelo base: https://huggingface.co/inception42/Jais-3-0.9B
- PR de llama.cpp con soporte K2 Horizon: https://github.com/ggml-org/llama.cpp/pull/29535
