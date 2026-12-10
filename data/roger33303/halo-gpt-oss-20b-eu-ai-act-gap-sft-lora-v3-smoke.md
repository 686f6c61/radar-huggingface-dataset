# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke

## Resumen

Este repositorio contiene un adaptador LoRA de tipo *smoke test* sobre el modelo base `openai/gpt-oss-20b`, publicado por el usuario `roger33303` en el contexto de la competición White Circle Halo (pista `ft-gpt-oss`). No se trata de un modelo utilizable: según la propia model card, es una comprobación de cinco pasos del pipeline de entrenamiento SFT (carga de datos, evaluación, guardado, recarga del mejor checkpoint y push a Hugging Face) ejecutada con Halo 1.3.0 sobre 2x H200 en HF Jobs.

El adaptador apenas ha sido entrenado y su propósito es verificar la infraestructura del flujo de trabajo, no ofrecer capacidades de inferencia. El autor remite explícitamente al adaptador completo (`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3`) y al modelo finalmente presentado a la competición (`v5c Charlie`) para usos reales.

El modelo base es `openai/gpt-oss-20b`, un transformer denso de la familia gpt-oss de OpenAI, pero los detalles de arquitectura, contexto y entrenamiento no se documentan en este repositorio, que solo aloja los pesos del adaptador LoRA (1,8 GB en formato safetensors, librería PEFT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (PEFT) sobre `openai/gpt-oss-20b` (transformer denso, detalles no disponibles en este repo) |
| Parametros totales | no disponible (el adaptador ocupa 1,8 GB; el modelo base no se especifica aqui) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente un adaptador LoRA entrenado con la herramienta Halo 1.3.0 sobre el modelo base `openai/gpt-oss-20b`. El entrenamiento consistió en una ejecución de cinco pasos (HF Jobs `6b141322`, 2x H200) diseñada como *smoke test* del pipeline SFT: verificar la carga de datos, la evaluación, el guardado del checkpoint, su recarga y el push al Hub. No se documentan hiperparámetros, volumen de datos, composición del dataset ni técnicas de alineación (RLHF/DPO).

No hay información sobre innovaciones técnicas, decodificación especulativa ni detalles de la arquitectura interna del modelo base en este repositorio. El autor indica que el adaptador "apenas ha sido entrenado" y que no debe usarse.

## Capacidades

- No se documentan capacidades específicas en este repositorio.
- El adaptador es un *smoke test*: no se ha entrenado lo suficiente como para ofrecer generación de texto, razonamiento, código, matemáticas ni visión de forma fiable.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso en este adaptador.
- Capacidades multilingües: no disponibles.
- Cualquier capacidad del modelo base (`openai/gpt-oss-20b`) queda fuera del alcance de esta ficha, ya que el repositorio no la documenta.

## Casos de uso

- Verificación de pipelines de entrenamiento SFT: sirve como referencia para comprobar que la carga de datos, la evaluación, el guardado y el push funcionan en HF Jobs con Halo 1.3.0.
- Depuración de integraciones PEFT: permite validar que un adaptador LoRA se carga y se recarga correctamente desde el Hub.
- Pruebas de CI/CD para flujos de fine-tuning: útil como artefacto de prueba en pipelines automatizados que necesitan un adaptador pequeño y rápido de cargar.
- Reproducción del entorno de la competición White Circle Halo: referencia para otros participantes que quieran replicar el *smoke test*.
- Validación de infraestructura multigpu (2x H200): comprobar el aprovisionamiento y la comunicación entre GPUs antes de lanzar entrenamientos completos.
- Documentación de buenas prácticas: ejemplo de etiquetado claro de un artefacto no utilizable para evitar su uso accidental en producción.

No se recomienda ningún caso de uso de inferencia real con este adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,8 GB en disco; para inferencia es necesario cargarlo junto al modelo base `openai/gpt-oss-20b`, cuyos requisitos de VRAM no se documentan en este repositorio.
- Entrenamiento del *smoke test*: 2x H200 según la model card.
- GPU recomendadas para el modelo base: no disponibles en esta información.
- ¿Cabe en GPU de consumo? No disponible (depende del modelo base y de la cuantización elegida, no documentadas aquí).
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama o TGI no se mencionan en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke` | adaptador LoRA sobre gpt-oss-20b | no disponible | Apache 2.0 | Hugging Face (24 descargas) | Smoke test, no usable |
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3` | adaptador LoRA sobre gpt-oss-20b | no disponible | no disponible | Hugging Face | Entrenamiento completo del mismo autor |
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | adaptador LoRA sobre gpt-oss-20b | no disponible | no disponible | Hugging Face | Modelo presentado a la competición |
| `openai/gpt-oss-20b` | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Modelo base |

Los datos de la comparativa se limitan a lo indicado en la model card; no se dispone de información adicional sobre parámetros, contexto o rendimiento de las alternativas.

## Limitaciones y advertencias

- El adaptador es un *smoke test* y no debe usarse para inferencia ni para producción; el propio autor lo advierte.
- El entrenamiento es de cinco pasos y el adaptador "apenas ha sido entrenado", por lo que su calidad es irrelevante.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del adaptador; cualquier limitación del modelo base queda fuera del alcance de esta ficha.
- Licencia Apache 2.0 para el adaptador; las condiciones del modelo base deben consultarse en su propio repositorio.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar sesgos o procedencia de los datos.
- Fecha de creación (2026-12-05) y actualización (2026-12-09) recientes; el repositorio podría cambiar sin aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Entrenamiento completo: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Modelo presentado (v5c Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
