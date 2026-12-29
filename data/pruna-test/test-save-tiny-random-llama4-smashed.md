# pruna-test/test-save-tiny-random-llama4-smashed

## Resumen

`pruna-test/test-save-tiny-random-llama4-smashed` es un modelo de generación de texto publicado por la cuenta de pruebas `pruna-test` mediante la librería Pruna, un framework de optimización de modelos desarrollado por PrunaAI. El modelo deriva de `hf-internal-testing/tiny-random-llama4`, una variante aleatoria y de tamaño mínimo de la arquitectura Llama 4 que se emplea habitualmente en pruebas internas de la librería `transformers`.

Con 6.519.792 parámetros de pesos totales, su propósito no es la inferencia en producción, sino servir de artefacto de verificación para el flujo de guardado y carga de modelos "smashed" (optimizados) de Pruna. La configuración `smash_config.json` incluida en el repositorio confirma que no se aplicó ninguna técnica de compresión: todas las banderas de optimización (AWQ, GPTQ, HQQ, llama_cpp, torch_compile, cuantizaciones, etc.) están a `false`, con `batch_size: 1` y `device: "cpu"`.

Su relevancia es, por tanto, metodológica: demuestra el formato de empaquetado de Pruna y la compatibilidad con la pipeline `text-generation` de `transformers`, además de figurar como endpoint compatible en el Hub. No debe evaluarse como un modelo de lenguaje funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama4_text (transformer de tipo Llama 4, variante aleatoria de tamaño mínimo) |
| Parametros totales | 6.519.792 |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la configuracion registra todas las cuantizaciones a `false`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `llama4_text` implementada en `transformers`, correspondiente a la familia Llama 4. Sin embargo, procede de `hf-internal-testing/tiny-random-llama4`, un checkpoint aleatorio de dimensiones reducidas (~6,5 millones de parámetros) destinado a tests unitarios, por lo que sus pesos no han sido entrenados sobre un corpus de lenguaje real y no incorpora datos de entrenamiento, RLHF ni DPO.

La única transformación documentada es el guardado mediante Pruna con la configuración almacenada en `smash_config.json`. Todas las técnicas de optimización del framework están desactivadas, de modo que el checkpoint resultante es funcionalmente equivalente al original salvo por el empaquetado gestionado por las funciones de carga `load_fns: ["transformers"]`.

## Capacidades

- Generación de texto a nivel arquitectónico: expone la interfaz `text-generation` de `transformers`, aunque los pesos son aleatorios y la salida no es lingüísticamente significativa.
- Compatibilidad con `transformers`: carga mediante `AutoModelForCausalLM` y `PrunaModel.from_pretrained`.
- Integración con el ecosistema Pruna: reproducible a través de `smash_config.json` para validar pipelines de optimización y guardado.
- Soporte de endpoints compatibles en el Hub (etiqueta `endpoints_compatible`).
- Capacidades lingüísticas reales, tool calling, agentes, razonamiento, visión o modo thinking: no disponibles.

## Casos de uso

- Pruebas de integración de Pruna: validar de extremo a extremo el guardado y la recarga de un modelo "smashed" con `PrunaModel.from_pretrained`, comprobando que el `smash_config.json` se respeta y las `load_fns` se aplican correctamente.
- Tests unitarios de `transformers` para `llama4_text`: usarlo como checkpoint diminuto y aleatorio para verificar la carga del modelo, la generación de la cabeza LM y la serialización safetensors sin consumir apenas recursos.
- Desarrollo de plantillas de configuración de optimización: partir de una configuración íntegramente a `false` como línea base al añadir técnicas como AWQ, GPTQ o `torch_compile` y comparar resultados en CI.
- Validación de pipelines de CI/CD de modelos: ejecutar un flujo completo de descarga, inferencia a `batch_size: 1` en `device: "cpu"` y comprobación de formas de salida en entornos sin GPU.
- Pruebas de compatibilidad de endpoints: verificar que el endpoint `text-generation` del Hub puede desplegar un modelo mínimo compatible con la API, útil para smoke tests de infraestructura.
- Formación interna sobre Pruna: servir de ejemplo didáctico del formato de artifacts y de los campos `save_fns` y `load_fns`, al ser un repositorio de 0,0 GB fácil de inspeccionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint aleatorio de pruebas, no existen métricas de calidad de lenguaje (MMLU, HumanEval, GSM8K, etc.) y cualquier medición comparativa carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (≈26 MB de pesos) y trivial en fp16 o bf16; no se publican requisitos oficiales.
- GPU recomendadas: no disponibles; el modelo puede ejecutarse en CPU, tal como indica la configuración (`"device": "cpu"`).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en la CPU de un portátil.
- Opciones de despliegue: `transformers` (vía `AutoModelForCausalLM`), Pruna (`PrunaModel.from_pretrained`) y endpoints compatibles del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; con 6,5 millones de parámetros y `batch_size: 1` en CPU la inferencia será del orden de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pruna-test/test-save-tiny-random-llama4-smashed` | 6.519.792 | no disponible | sin benchmarks (aleatorio) | no disponible | Hub (checkpoint de prueba) |
| `hf-internal-testing/tiny-random-llama4` | no disponible | no disponible | sin benchmarks (aleatorio) | no disponible | Hub (checkpoint de prueba) |
| Modelos Llama 4 reales (Meta) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no produce texto coherente ni responde a instrucciones; no debe usarse en producción.
- No se ha publicado licencia, lo que impide conocer las restricciones de uso comercial o redistribución.
- No se especifican idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingüe.
- El nombre y la cuenta (`pruna-test`) indican un artefacto de pruebas; el uso previsto es interno o de validación de infraestructura.
- No se aplicó ninguna optimización en el `smash_config.json` (todas las banderas están a `false`), por lo que las ventajas de tamaño o velocidad propias de Pruna no están demostradas en este checkpoint.
- Riesgo de alucinación inaplicable: al no generar lenguaje significativo, las salidas deben interpretarse únicamente como valores de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/pruna-test/test-save-tiny-random-llama4-smashed
- Modelo base: https://huggingface.co/hf-internal-testing/tiny-random-llama4?library=transformers
- Repositorio de Pruna: https://github.com/PrunaAI/pruna
- Documentación de Pruna: https://docs.pruna.ai/en/stable/
- Comunidad PrunaAI (X/Twitter): https://twitter.com/PrunaAI
- Comunidad PrunaAI (GitHub): https://github.com/PrunaAI
- Comunidad PrunaAI (LinkedIn): https://www.linkedin.com/company/93832878/admin/feed/posts/?feedType=following
- Comunidad PrunaAI (Discord): https://discord.gg/JFQmtFKCjd
- Comunidad PrunaAI (Reddit): https://www.reddit.com/r/PrunaAI/
