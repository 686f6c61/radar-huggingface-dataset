# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke

## Resumen

Este repositorio contiene un adaptador LoRA de tipo *smoke test* sobre el modelo base `openai/gpt-oss-20b`, publicado por el usuario `roger33303` en el contexto de la competición White Circle Halo (pista `ft-gpt-oss`). Según la propia model card, no se trata de un modelo utilizable: es una comprobación de cinco pasos del pipeline de entrenamiento supervisado (SFT) v1 y v2, ejecutada con la herramienta Halo 1.3.0 sobre 2 GPU H200, cuyo objetivo era verificar que la carga de datos, la evaluación, el guardado de checkpoints, la recarga del mejor checkpoint y el push a Hugging Face funcionan correctamente.

El adaptador está "apenas entrenado" (barely trained) y el autor indica explícitamente que no debe usarse. Su relevancia es, por tanto, metodológica y de trazabilidad: documenta el flujo de trabajo reproducible de un experimento de ajuste fino sobre gpt-oss-20b orientado a auditar brechas de cumplimiento del Reglamento Europeo de IA (EU AI Act), con enlaces al run completo, al modelo presentado a la competición y a un Space con el writeup.

El modelo base, `openai/gpt-oss-20b`, es un transformer de tipo mezcla de expertos (MoE) de OpenAI con 20 mil millones de parámetros totales y aproximadamente 3,6 mil millones activos por token, contexto de 131 072 tokens y licencia Apache 2.0. La información proporcionada sobre este repositorio concreto no incluye detalles adicionales de arquitectura, datos de entrenamiento ni evaluación más allá de lo citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `openai/gpt-oss-20b` (transformer MoE) |
| Parametros totales | no disponible para el adaptador; modelo base: 20 000 millones (20B) |
| Parametros activos | no disponible para el adaptador; modelo base: ~3,6 mil millones (MoE) |
| Longitud de contexto | no disponible en el repositorio; modelo base: 131 072 tokens |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors del adaptador) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio pesa 12,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre `openai/gpt-oss-20b`. El pipeline utilizado es Halo 1.3.0 (repositorio `whitecircle/halo`), ejecutado en Hugging Face Jobs con identificadores `6b13042c`, `6b132783` y `6b132c10` sobre 2 GPU H200. Se trata de una prueba de humo de cinco pasos: carga de datos, evaluación, guardado, recarga del mejor checkpoint y push al Hub. No se especifican hiperparámetros, número de tokens de entrenamiento, composición del dataset ni técnicas de alineación adicionales (RLHF/DPO).

La model card remite al run completo (`charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora`) y al modelo presentado a la competición (`charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c`) para obtener información sustantiva sobre el entrenamiento. En este repositorio no se documenta ninguna innovación técnica adicional más allá del propio flujo de verificación del pipeline.

## Capacidades

- No se documentan capacidades funcionales propias del adaptador; el autor indica que no es un modelo utilizable.
- Hereda teóricamente las capacidades del modelo base `openai/gpt-oss-20b` (generación de texto, razonamiento, código), pero el adaptador apenas ha sido entrenado y no se ha evaluado.
- Soporte de tool calling / function calling: no evaluado en este adaptador.
- Soporte de agentes y razonamiento multi-paso: no evaluado en este adaptador.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Verificación de pipelines de ajuste fino: sirve como referencia para comprobar que un flujo SFT con Halo carga datos, evalúa, guarda checkpoints y publica en el Hub sin errores.
- Plantilla de reproducibilidad: permite a otros equipos replicar la estructura de un experimento de ajuste sobre gpt-oss-20b antes de lanzar runs completos.
- Depuración de integraciones con Hugging Face Jobs: documenta identificadores de job y configuraciones de 2x H200 útiles para diagnosticar fallos de infraestructura.
- Auditoría de trazabilidad en competiciones: el repositorio enlaza al run completo y al modelo final, lo que facilita reconstruir el historial de un envío.
- Formación interna: puede usarse como ejemplo didáctico de qué es un smoke test y por qué no debe confundirse con un modelo desplegable.
- Base para experimentos de cumplimiento del EU AI Act: el writeup asociado en el Space describe el caso de uso de auditoría de brechas regulatorias, aunque este adaptador concreto no lo implementa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí es ligero, pero requiere cargar el modelo base `openai/gpt-oss-20b` para su uso.
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada; depende de la cuantización elegida (el repo no documenta cuantizaciones).
- GPU recomendadas: el entrenamiento del smoke test se ejecutó sobre 2x H200; para inferencia del modelo base se requiere hardware de gama alta, aunque no se especifica en esta ficha.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke` | Adaptador LoRA sobre 20B (MoE) | no disponible | Apache 2.0 | Hugging Face | Smoke test, no usable |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora` | Adaptador LoRA sobre 20B (MoE) | no disponible | no disponible en la informacion | Hugging Face | Run completo del mismo pipeline |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | Adaptador LoRA sobre 20B (MoE) | no disponible | no disponible en la informacion | Hugging Face | Modelo presentado a la competición |
| `openai/gpt-oss-20b` | 20B totales / ~3,6B activos | 131 072 | Apache 2.0 | Hugging Face | Modelo base |

## Limitaciones y advertencias

- El autor declara explícitamente que el adaptador "apenas está entrenado" y que no debe usarse.
- No es un modelo desplegable en producción: es una prueba de humo del pipeline.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad para este artefacto.
- No se especifican idiomas soportados ni limitaciones de contexto propias del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el estado del entrenamiento hace inviable cualquier uso real.
- Cualquier evaluación de capacidades debe realizarse sobre el modelo base o sobre el run completo enlazado, no sobre este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Run completo: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora
- Modelo presentado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
