# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke` es un adaptador LoRA de prueba (smoke test) publicado por el usuario roger33303 sobre el modelo base `openai/gpt-oss-20b`. No se trata de un modelo utilizable: el propio autor indica en la model card que es una comprobacion de cinco pasos del pipeline de entrenamiento, pensada para verificar que la carga de datos, la evaluacion, el guardado, la recarga del mejor checkpoint y el push a Hugging Face funcionan correctamente.

El adaptador se entreno con la herramienta Halo (version 1.3.0) en el contexto de la White Circle Halo Competition, en la pista `ft-gpt-oss`, con 2 GPU H200. El adaptador resultante apenas ha sido entrenado y el autor recomienda explicitamente no usarlo. El modelo completo del experimento se publica en otro repositorio (`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4`) y el modelo presentado a la competicion es la version v5c.

Por tanto, esta ficha documenta un artefacto de ingenieria (un checkpoint de validacion de pipeline), no un modelo de produccion. Su relevancia es limitada al ambito de reproducibilidad de experimentos de fine-tuning con PEFT sobre `gpt-oss-20b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `openai/gpt-oss-20b` (arquitectura del base: no disponible en la informacion proporcionada) |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el base es de 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repositorio | 1,8 GB |
| Libreria | peft |
| Modelo base | openai/gpt-oss-20b |
| Descargas | 30 |
| Likes | 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante PEFT sobre el modelo base `openai/gpt-oss-20b`. No se especifica en la informacion disponible la configuracion exacta del adaptador (rango, alpha, modulos objetivo) ni los hiperparametros de entrenamiento. El entrenamiento se ejecuto con Halo 1.3.0 sobre 2 GPU H200 mediante HF Jobs (identificador `6b1443cd`), en un pipeline de cinco pasos que incluye carga de datos, evaluacion, guardado, recarga del mejor checkpoint y push al Hub.

El objetivo declarado del experimento es el ajuste supervisado (SFT) orientado a un caso de uso de auditoria de brechas del Reglamento Europeo de IA (EU AI Act), segun el nombre del repositorio y el Space asociado. Sin embargo, este checkpoint concreto es un smoke test: no se ha entrenado de forma sustancial y no se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- No se puede atribuir ninguna capacidad funcional al adaptador: el autor indica explicitamente que apenas esta entrenado y que no debe usarse.
- Las capacidades teoricas heredadas del modelo base `gpt-oss-20b` (generacion de texto, razonamiento, codigo, etiquetas think) no estan verificadas en este adaptador.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles para este adaptador.

## Casos de uso

- Verificacion de pipelines de fine-tuning: sirve como referencia para comprobar que un flujo SFT con Halo, PEFT y HF Jobs completa sus cinco etapas (carga, eval, save, reload, push) sin errores.
- Reproducibilidad de experimentos: permite a otros equipos inspeccionar la estructura de un adaptador LoRA generado por Halo 1.3.0 antes de lanzar entrenamientos completos.
- Depuracion de integracion con PEFT: util para validar que la libreria `peft` carga y aplica correctamente adaptadores sobre `gpt-oss-20b` en entornos de CI.
- Pruebas de empaquetado y publicacion en el Hub: valida el flujo de subida de artefactos safetensors con metadatos de modelo base y licencia.
- Referencia para competiciones de fine-tuning: documenta el formato de entrega de la White Circle Halo Competition (pista `ft-gpt-oss`).
- Formacion y divulgacion: ejemplo didactico de como se estructura un smoke test de entrenamiento antes de invertir recursos en un run completo.
- En ningun caso debe emplearse para inferencia en produccion, generacion de contenido, atencion al cliente ni tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 1,8 GB, pero el adaptador LoRA requiere cargar el modelo base `gpt-oss-20b` para inferencia.
- Entrenamiento documentado: 2 GPU H200 mediante HF Jobs (identificador `6b1443cd`).
- GPU recomendadas para el modelo base: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles para este adaptador (vLLM, llama.cpp, Ollama, TGI no documentados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke` | Adaptador LoRA sobre 20B | no disponible | apache-2.0 | Smoke test, no usable |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4` | Adaptador LoRA sobre 20B | no disponible | no disponible | Run completo del mismo pipeline |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | Adaptador LoRA sobre 20B | no disponible | no disponible | Modelo presentado a la competicion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador "apenas esta entrenado" y que no debe usarse.
- Es un smoke test de pipeline, no un modelo funcional: no ha superado evaluaciones de calidad.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento en produccion porque no se ha evaluado.
- No se especifican idiomas soportados ni limitaciones de contexto.
- Aunque la licencia es apache-2.0, el uso comercial de este artefacto carece de sentido practico al no ser un modelo entrenado.
- Depende del modelo base `openai/gpt-oss-20b`; sus terminos y limitaciones se aplican de forma heredada.
- Fechas de creacion y actualizacion (diciembre de 2026) posteriores a la fecha habitual de referencia: conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Run completo: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Modelo presentado (v5c): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Space del proyecto: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio de Halo: https://github.com/whitecircle/halo
