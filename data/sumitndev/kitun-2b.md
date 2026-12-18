# sumitndev/kitun-2b

## Resumen

KituN 2B es un modelo de lenguaje de ~2.030 millones de parámetros derivado de Dhīr 2B (ZenteiQ, licencia Apache-2.0) mediante un ajuste QLoRA y posterior fusión de pesos (`merge_and_unload`) en un único conjunto de safetensors en bf16. Está diseñado como asistente conversacional "grounded" orientado a llamadas a herramientas (tool calling) en negocios, donde los hechos y las herramientas se inyectan desde "packs" YAML gestionados por un runtime externo.

El modelo está pensado para despliegue local o on-premise, con soporte de chat en inglés y once idiomas índicos (hindi, maratí, tamil, telugu, bengalí, guyaratí, canarés, malabar, oriya, panyabí y asamés), lo que lo convierte en una opción específica para atención al cliente y automatización de catálogos en esos mercados. La adaptación se entrenó con QLoRA (`lora_r=64`, `lora_alpha=128`) sobre el base Dhīr 2B, con una mezcla multidominio de packs (catálogo, pedidos, inscripción, grounding).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Dhīr; requiere `trust_remote_code=True` con `configuration_dhir.py` / `modeling_dhir.py`) |
| Parametros totales | ~2.030.167.040 (≈2,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el base Dhīr 2B tiene variantes GGUF en `zenteiq-ai/Dhir-2B-GGUF`) |
| Idiomas soportados | en, hi, mr, ta, te, bn, gu, kn, ml, or, pa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Dhīr 2B (familia indicada como `dhir`), un transformer causal de ~2.030 millones de parámetros con tokenizador multilingüe heredado del base. La adaptación KituN se realizó con QLoRA sobre ese base (`lora_r=64`, `lora_alpha=128`), con un objetivo multidominio de asistente de packs: catálogo, pedidos, inscripción, grounding y cobertura índica. Tras el SFT, los adaptadores se fusionaron en los pesos base (`merge_and_unload`), de modo que la inferencia no requiere PEFT.

La línea de entrenamiento excluye Microsoft Updesh y se documenta en `TRAINING_ATTESTATION.md`, `MERGE_INFO.json` y `LICENSES.md` dentro del repo. El tokenizador se copia sin editar del base, incluyendo especiales multimodales o de espacio no usados (por ejemplo `<|image_soft_token|>`); cambiarlos desincronizaría los embeddings, por lo que en uso solo texto se ignoran. El `config.json` registra `transformers_version: 5.27.1`, así que se recomienda una versión actual de `transformers`; instalaciones 4.x pueden fallar.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`chat_template.jinja`).
- Tool calling / function calling, orientado a packs de negocio (hechos YAML + herramientas).
- Asistente "grounded": los hechos se inyectan desde el runtime, no solo desde los pesos.
- Razonamiento multi-paso y encadenamiento de herramientas en flujos de negocio.
- Multilingüe: inglés y once idiomas índicos (hi, mr, ta, te, bn, gu, kn, ml, or, pa).
- Capacidad de despliegue local/on-premise con runtime de packs (repositorio companion con `serve_pack.sh`).
- No se documentan capacidades de visión, audio ni modo "thinking" en la información disponible.

## Casos de uso

- Atención al cliente automatizada en mercados índicos: el modelo gestiona conversaciones multi-turno con el pack de negocio correspondiente, respondiendo en hindi, tamil, telugu, bengalí, etc., y delegando acciones a herramientas definidas por el runtime.
- Asistente de catálogo y pedidos: con un pack YAML de productos y herramientas de consulta/actualización, el modelo puede resolver consultas de disponibilidad, estado de pedido y cambios, siempre que el runtime inyecte los hechos.
- Flujos de inscripción y onboarding: el modelo conduce formularios conversacionales multi-paso, llamando a herramientas de validación de datos y registro.
- Soporte interno en centros de contacto con requisitos de datos: al ejecutarse localmente en bf16 (~4 GB), permite despliegue on-premise sin enviar datos a terceros.
- Prototipado de asistentes con grounding: el runtime de packs y los scripts de smoke (`evals/pack_smoke.py`) permiten iterar sobre packs YAML sin reentrenar el modelo.
- Chat multilingüe de bajo coste en entornos con GPU modesta: el tamaño de 2B permite servir el modelo en GPUs de consumo con cuantización adicional del base (variantes GGUF disponibles en el repo del base).
- Evaluación de pipelines de tool calling en CI: el tag `ship-multidomain-2026-12-18` y los checksums permiten fijar una versión reproducible para pruebas de regresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclaman cifras de leaderboards públicos y que la calidad debe evaluarse con el runtime de packs y evaluaciones propias. Existe un "live ship gate" (0 P0 / 0 P1) en `evals/ship_gate_live_pass.md` y un smoke test `evals/pack_smoke.py`, pero no se aportan métricas numéricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~4,1 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica, entre 6 y 8 GB para secuencias cortas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en producción; RTX 4090/3090 para desarrollo.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y, con cuantización adicional del base (GGUF), en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ruta oficial), runtime de packs del repositorio companion (`serve_pack.sh`); para cuantización GGUF, usar las variantes del base `zenteiq-ai/Dhir-2B-GGUF` con llama.cpp/Ollama (no se publican GGUF específicos de KituN en la información disponible). vLLM y TGI no están documentados para esta arquitectura con código remoto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| KituN 2B (este) | ~2,03 B | no disponible | en + 11 índicos | Apache-2.0 | Fine-tune QLoRA fusionado de Dhīr 2B, orientado a tool calling y packs |
| Dhīr 2B (`zenteiq-ai/Dhir-2B`) | ~2 B | no disponible | índicos + en | Apache-2.0 | Modelo base; sin adaptación a packs ni tool calling específico |
| Modelos 2B multilingües tipo Gemma 2 2B | ~2,6 B | 8K | multilingüe amplio | Términos propios de Google | No disponible en la información proporcionada para comparación detallada |

La comparación con alternativas de la misma categoría (asistentes 2B con tool calling y soporte índico) no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- No sustituye a modelos frontera en conocimiento abierto; el autor lo declara explícitamente.
- El grounding por packs lo impone el runtime, no los pesos; sin packs ni herramientas el modelo puede alucinar.
- No usar para diagnóstico médico, asesoramiento legal ni triaje de emergencias sin una capa de seguridad dedicada.
- Requiere `trust_remote_code=True` y una versión reciente de `transformers` (el config registra 5.27.1); instalaciones 4.x pueden fallar.
- El tokenizador incluye especiales multimodales no usados (`<|image_soft_token|>`); no deben modificarse los IDs de tokens añadidos.
- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune sobre un base índico, se esperan sesgos heredados del corpus del base.
- Licencia Apache-2.0 permite uso comercial, con obligaciones de atribución (ver `NOTICE` y `LICENSES.md`).
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta; es un corte público temprano, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/sumitndev/kitun-2b
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
- Base en GGUF: https://huggingface.co/zenteiq-ai/Dhir-2B-GGUF
- Paper del base: https://arxiv.org/abs/2612.09052
- Sitio del editor del base: https://zenteiq.ai/dhir/
- Ficha en AIKosh: https://aikosh.indiaai.gov.in/home/models/details/dhir_2b
