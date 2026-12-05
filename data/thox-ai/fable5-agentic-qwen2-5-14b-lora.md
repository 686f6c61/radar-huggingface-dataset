# Thox-ai/fable5-agentic-qwen2.5-14b-lora

## Resumen

fable5-agentic es un adaptador LoRA de tipo PEFT publicado por Thox-ai para el modelo base Qwen/Qwen2.5-14B-Instruct. Se trata de un ajuste fino supervisado (SFT) orientado a destilación de comportamiento agéntico, entregado como adaptador de rango 16 y alpha 32, no como un modelo completo. El adaptador se publica junto con sus checkpoints de entrenamiento (checkpoint-161 y checkpoint-321) y el estado del optimizador, lo que permite reproducir o continuar el entrenamiento.

El modelo base sobre el que se aplica es un transformer decoder-only de Qwen con 14 mil millones de parametros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). El adaptador en si ocupa unos 275 MB en `adapter_model.bin` y el repositorio completo pesa 1,3 GB, incluyendo checkpoints. El autor declara explicitamente que el adaptador se publica sin validar: no hay resultado GATE49 publicado ni ninguna afirmacion de calidad, y no esta alineado en seguridad para exposicion publica directa.

La relevancia actual del modelo es limitada y conviene enmarcarla con precision: es un artefacto de investigacion para experimentar con adaptadores agénticos sobre un base solido, no un modelo listo para produccion. Su interes practico reside en la posibilidad de cargarlo en dos lineas con `peft` sobre Qwen2.5-14B-Instruct y en la disponibilidad de los checkpoints de entrenamiento, lo que lo hace util para estudiar metodologias de destilacion agéntica y para experimentos controlados de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-14B-Instruct |
| Parametros totales | 68.812.800 parametros del adaptador (base: 14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (base Qwen2.5-14B-Instruct: 32.768 tokens nativos, extensible a 131.072) |
| Tipos de cuantizacion | 4-bit (bitsandbytes) declarado en tags; GGUF f16 disponible (`fable5-agentic-qwen2.5-14b-lora-f16.gguf`, 0,13 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Qwen license terms (`license: other`, `license_name: qwen`) |
| Formato de pesos | safetensors y bin (`adapter_model.bin`, `checkpoint-161/adapter_model.safetensors`); GGUF f16 |
| Rango LoRA / alpha | 16 / 32 |
| Libreria | peft |
| Tamano del repositorio | 1,3 GB |
| Descargas / likes | 100 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only con atención causal estándar, RoPE, normalización RMSNorm y activación SwiGLU, en la configuración densa de 14B de la familia Qwen2.5. El adaptador es un LoRA de rango 16 y alpha 32, entrenado por THOX mediante SFT de destilación agéntica. El repositorio incluye `adapter_model.bin` (275.494.090 bytes), `checkpoint-161/adapter_model.safetensors` (275.341.720 bytes), `checkpoint-161/optimizer.pt` (140.565.460 bytes) y los estados de entrenamiento de `checkpoint-161` y `checkpoint-321`.

El corpus de entrenamiento no esta documentado en el repositorio, y la model card indica explicitamente que no se reclama ningun procedimiento mas alla de la afirmacion de "agentic distillation SFT". No consta informacion sobre numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales (decodificacion especulativa, atención lineal, etc.). El adaptador fue retenido para revision interna y publicado el 2026-11-01.

## Capacidades

- Generacion de texto conversacional sobre el base Qwen2.5-14B-Instruct, heredando las capacidades del modelo base.
- Ajuste orientado a comportamiento agéntico mediante SFT de destilacion, segun declara el autor; el alcance concreto de esta capacidad no esta validado.
- Soporte de tool calling y function calling: no confirmado para el adaptador; el base Qwen2.5-14B-Instruct lo soporta, pero el adaptador no ha sido evaluado en este aspecto.
- Razonamiento multi-paso y uso como agente: objetivo declarado del entrenamiento, sin evaluacion publicada.
- Capacidades multilingues: limitadas al ingles segun la model card; el base Qwen2.5 soporta multiples idiomas, pero el adaptador solo declara `en`.
- Modo thinking, vision o audio: no disponible.
- Capacidad de cargarse con `peft` en dos lineas sobre el base, lo que facilita experimentacion.

## Casos de uso

- Investigacion sobre destilacion agéntica: cargar el adaptador sobre Qwen2.5-14B-Instruct con `peft` y comparar el comportamiento frente al base en tareas de agente, usando los checkpoints incluidos para analizar la evolucion del entrenamiento.
- Reproduccion de experimentos de ajuste fino: el repositorio incluye `optimizer.pt` y estados de checkpoint, lo que permite reanudar o auditar el entrenamiento en un entorno controlado.
- Prototipado de asistentes conversacionales en ingles: el adaptador hereda la fluidez del base para dialogos multi-turno, adecuado para pruebas internas antes de validacion.
- Evaluacion comparativa de adaptadores LoRA: usar este adaptador como referencia en estudios sobre rango, alpha y datos de destilacion en modelos de 14B.
- Experimentos de cuantizacion: el GGUF f16 de 0,13 GB y el tag 4-bit bitsandbytes permiten probar despliegues en entornos con recursos limitados.
- Docencia y formacion: ejemplo practico de como se publica un adaptador PEFT con sus checkpoints y como se carga sobre un base de Qwen.
- Integracion en pipelines de investigacion con `transformers` y `peft`, sin exposicion a usuarios finales, dado que el autor no lo valida para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultado GATE49 publicado ni afirmacion de calidad para este adaptador.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en si ocupa unos 275 MB; el base Qwen2.5-14B-Instruct en fp16 requiere aproximadamente 28 GB de VRAM, en 8-bit unos 15 GB y en 4-bit unos 9-10 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con `device_map="auto"` o 8-bit; RTX 3090/4080 para 4-bit.
- Cabe en GPU de consumo: si, en 4-bit (bitsandbytes) en GPUs de 12-16 GB o superiores; en 8-bit en GPUs de 16-24 GB.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado), llama.cpp/Ollama con el GGUF f16 del adaptador, vLLM y TGI para el base con el adaptador fusionado (no documentado por el autor).
- Latencia y throughput: no disponible; no se han publicado mediciones.
- Dispositivos THOX: la model card indica compatibilidad calculada con ThoxAir (4 GB), ThoxMini (12 GB), ThoxClip (12 GB) y ThoxUltra (16 GB), y ThoxKey en host con 4 GB+ de RAM, a partir del tamano del fichero GGUF, no medido en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| fable5-agentic (este) | adaptador 68,8M sobre base 14B | no disponible (base 32.768) | Qwen terms | LoRA safetensors/bin + GGUF f16 | Publicado, sin validar |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32.768 (ext. 131.072) | Qwen terms | safetensors, GGUF | Modelo base, ampliamente usado |
| Adaptadores LoRA genericos sobre Qwen2.5-14B | variable | heredado del base | variable | safetensors | no disponible |
| Qwen2.5-7B-Instruct | 7B | 32.768 (ext. 131.072) | Qwen terms | safetensors, GGUF | Alternativa de menor tamano |

No se dispone de benchmarks comparativos publicados para este adaptador, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador esta sin validar y no emite ninguna afirmacion de calidad.
- No esta alineado en seguridad para exposicion publica directa; no debe usarse en produccion ni con usuarios finales.
- El corpus de entrenamiento no esta documentado, lo que impide evaluar sesgos, contaminacion o cobertura.
- Riesgo de alucinacion: heredado del base Qwen2.5-14B-Instruct y no evaluado para el adaptador.
- Idiomas: solo se declara ingles; el comportamiento en castellano no esta garantizado.
- Licencia: Qwen license terms (`license: other`, `license_name: qwen`); es necesario verificar las condiciones antes de cualquier uso o redistribucion, especialmente comercial.
- El adaptador debe cargarse sobre el base exacto Qwen/Qwen2.5-14B-Instruct; el uso con otras variantes no esta soportado.
- El repositorio incluye `optimizer.pt` y checkpoints de entrenamiento, lo que incrementa el tamano y requiere gestion de espacio.
- No hay datos de benchmarks, latencia ni throughput; cualquier afirmacion de rendimiento seria especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/fable5-agentic-qwen2.5-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catalogo de modelos THOX: https://www.thox.ai/models
- Programa para desarrolladores THOX: https://www.thox.ai/developers
- Especificaciones de dispositivos THOX: https://www.thox.ai
