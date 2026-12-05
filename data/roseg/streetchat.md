# RoseG/StreetChat

## Resumen

StreetChat es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, desarrollado por RoseG bajo la etiqueta TRiADiC Intelligence Labs. Su proposito declarado es la interaccion con personas en situacion de sinhogarismo en el condado de Orange (California), actuando como asistente conversacional y defensor de este colectivo. Se distribuye con licencia Apache 2.0 y un unico idioma declarado: ingles.

El modelo parte de la arquitectura Qwen3.5-4B, un transformer denso de aproximadamente 4.539 millones de parametros (4,54 B) segun los pesos en safetensors del repositorio. El ajuste se realizo sobre el dataset RoseG/StreetChat-SFT-Studio-Pro, lo que sugiere una fase de supervised fine-tuning orientada a conversacion especializada. El repositorio ocupa 17,5 GB y se publica con soporte para transformers.js, lo que facilita su ejecucion en entornos JavaScript y navegador.

Su relevancia es acotada pero concreta: es un ejemplo de ajuste de dominio social sobre un modelo base pequeno y abierto, orientado a un caso de uso muy especifico (servicios humanos y acompanamiento a personas sin hogar). No obstante, la documentacion publica es escasa y no se han publicado resultados de evaluacion, por lo que debe tratarse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con transformers.js) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StreetChat hereda la arquitectura del modelo base Qwen/Qwen3.5-4B, un transformer denso de 4,54 B de parametros. El autor indica que el ajuste se realizo sobre el dataset RoseG/StreetChat-SFT-Studio-Pro mediante supervised fine-tuning (SFT), segun la metadata de la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO.

No se documentan innovaciones tecnicas propias (atencion lineal, decodificacion especulativa, modos de razonamiento extendido) mas alla de las que aporte el modelo base. La model card menciona tanto Qwen/Qwen3.5-4B como Qwen/Qwen3.5-4B-Base como base, lo que introduce ambiguedad sobre el checkpoint exacto de partida.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a interaccion multi-turno.
- Acompanamiento y orientacion a personas en situacion de sinhogarismo (proposito declarado por el autor).
- Capacidades heredadas del modelo base Qwen3.5-4B, presumiblemente razonamiento y codigo, aunque no documentadas especificamente para este ajuste.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Capacidades especiales (vision, audio, modo thinking): no disponible; aunque la etiqueta image-text-to-text aparece en los tags, la model card declara text-generation, por lo que no se confirma vision.

## Casos de uso

- Atencion telefónica o por chat a personas sin hogar: el modelo puede mantener conversaciones de acompanamiento y derivacion a recursos sociales, siempre con supervision humana.
- Triaje de necesidades sociales: clasificacion y respuesta inicial a consultas sobre alojamiento, alimentacion o servicios sanitarios en el condado de Orange.
- Formacion de voluntarios: generacion de dialogos simulados para entrenar a personal de ONG en la interaccion con personas en situacion de calle.
- Borradores de comunicacion institucional: redaccion de mensajes y materiales divulgativos sobre programas de ayuda, revisados posteriormente por el equipo humano.
- Asistente embebido en web o aplicacion via transformers.js: al publicarse con esa libreria, puede integrarse en un cliente JavaScript para consultas basicas sin backend dedicado.
- Prototipado rapido de asistentes de dominio social: servir como base para experimentos de ajuste adicional sobre otros colectivos o regiones.
- Investigacion sobre sesgos en modelos de dominio social: analisis de como un modelo pequeno ajustado responde a tematicas de vulnerabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 9 GB solo para pesos (4,54 B x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5 GB; en 4 bits, en torno a 3 GB (estimaciones teoricas, no verificadas para este modelo).
- GPU recomendadas: A100 o H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers.js (soporte declarado), ademas de vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF, aunque no se confirma su disponibilidad en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| StreetChat | 4,54 B | no disponible | Apache 2.0 | Ajuste de dominio social en ingles |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Apache 2.0 | Modelo generalista de referencia |
| Llama 3.2 3B Instruct | 3,2 B | 128 K (segun model card publica) | Llama 3.2 Community License | Alternativa generalista pequena |
| Phi-3.5-mini-instruct | 3,8 B | 128 K (segun model card publica) | MIT | Alternativa generalista pequena |

La comparacion con el modelo base es la mas directa: StreetChat anade especializacion de dominio a costa de cobertura general. Frente a Llama 3.2 3B o Phi-3.5-mini, ofrece menor tamano de comunidad y ausencia de benchmarks publicos, aunque su licencia Apache 2.0 es mas permisiva que la de Llama.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad, seguridad ni robustez.
- Riesgo elevado de alucinacion en un dominio sensible: recomendaciones sobre recursos sociales, ayudas o servicios pueden ser inexactas y causar dano si no se verifican.
- Sesgos potenciales: entrenado sobre un dataset no documentado y orientado a una region concreta (condado de Orange), lo que puede limitar su validez geografica y cultural.
- Solo ingles: no apto para usuarios hispanohablantes sin traduccion intermedia.
- Documentacion ambigua: la model card cita tanto Qwen/Qwen3.5-4B como Qwen/Qwen3.5-4B-Base y mezcla etiquetas de pipeline (text-generation e image-text-to-text), lo que dificulta reproducir el entrenamiento.
- Uso comercial permitido por Apache 2.0, pero sin garantias del autor; en un contexto de servicios sociales se recomienda supervision humana obligatoria.
- No debe usarse como sustituto de trabajadores sociales, servicios de emergencia o asesoramiento legal.

## Enlaces

- Hugging Face: https://huggingface.co/RoseG/StreetChat
- Dataset de ajuste: https://huggingface.co/datasets/RoseG/StreetChat-SFT-Studio-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base alternativo citado: https://huggingface.co/Qwen/Qwen3.5-4B-Base
