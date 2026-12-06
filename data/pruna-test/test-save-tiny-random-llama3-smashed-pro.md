# pruna-test/test-save-tiny-random-llama3-smashed-pro

## Resumen

`pruna-test/test-save-tiny-random-llama3-smashed-pro` es un artefacto de prueba publicado por la organizacion `pruna-test`, vinculado al framework de optimizacion de modelos Pruna (y su variante comercial Pruna Pro). No es un modelo entrenado para tareas reales: su nombre indica explicitamente que se trata de un modelo "tiny" y "random", es decir, pesos inicializados aleatoriamente sobre una arquitectura Llama 3 de juguete, empaquetado con el flujo de guardado de Pruna para validar el pipeline de compresion y serializacion.

El modelo tiene 4.111.696 parametros totales (segun los safetensors del repositorio) y esta pensado como fixture de pruebas para verificar que el guardado y la recarga de modelos "smashed" (optimizados) funciona correctamente con la libreria `pruna_pro`. El archivo `smash_config.json` incluido en el repo confirma que no se aplico ninguna tecnica de optimizacion: todas las banderas de compresion (awq, gptq, hqq, fp8, torch_compile, etc.) estan a `false`.

Por tanto, su relevancia no es funcional sino instrumental: sirve a desarrolladores que integran Pruna para comprobar la compatibilidad del formato de guardado, la carga via `PrunaProModel.from_pretrained` y la coherencia del manifiesto de configuracion antes de aplicar optimizaciones sobre modelos reales. No debe emplearse para generacion de texto en produccion ni para evaluacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 (configuracion "tiny") |
| Parametros totales | 4.111.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; el `smash_config.json` indica que no se aplico ninguna (awq, gptq, hqq, fp8, quanto, torchao: todos `false`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carga via transformers o `pruna_pro.PrunaProModel`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a una configuracion Llama 3 de tamano minimo, derivada del modelo de referencia `HuggingFaceM4/tiny-random-Llama3ForCausalLM` que el propio autor enlaza en la model card. Se trata de un transformer decoder-only con pesos aleatorios, sin entrenamiento supervisado, sin RLHF ni DPO. El objetivo del artefacto es exclusivamente validar el pipeline de Pruna: serializacion del modelo, generacion del manifiesto `smash_config.json` y recarga posterior.

El fichero `smash_config.json` documenta la configuracion de compresion aplicada. Todas las tecnicas disponibles en Pruna (AWQ, GPTQ, HQQ, FP8, FP4, `torch_compile`, `torch_structured`, `torch_unstructured`, `llama_cpp`, `sage_attn`, `kvpress`, distillation LoRA, etc.) aparecen desactivadas. Los campos `device` valen `"cpu"`, `batch_size` es `1`, `adaptive` y `auto` son `false`, y `load_fns` contiene unicamente `["transformers"]`. En la practica, el artefacto es un modelo Llama 3 tiny sin optimizar, guardado a traves del flujo de Pruna Pro.

## Capacidades

- Generacion de texto: tecnicamente posible con la API de transformers, pero la salida es aleatoria por construccion (pesos sin entrenar).
- Razonamiento, codigo y matematicas: no aplicable; el modelo no ha sido entrenado.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no disponible (sin datos de entrenamiento).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Uso previsto: validacion de pipelines de Pruna/Pruna Pro, tests de integracion y pruebas de serializacion.

## Casos de uso

- Test de integracion del pipeline de guardado de Pruna: verificar que `PrunaProModel.from_pretrained` recarga correctamente un modelo "smashed" y que el `smash_config.json` se interpreta sin errores.
- Validacion de compatibilidad con transformers: comprobar que el checkpoint safetensors se carga con `AutoModelForCausalLM` antes de aplicar optimizaciones reales.
- Pruebas de CI/CD en proyectos que integran Pruna: usar el modelo como fixture ligero (4,1 M de parametros) para ejecutar tests sin coste de GPU.
- Verificacion de esquemas de configuracion: comprobar que nuevas versiones de Pruna escriben y leen correctamente todas las banderas del manifiesto de compresion.
- Desarrollo de utilidades de empaquetado y publicacion en Hugging Face: probar el flujo completo de subida y descarga de un modelo optimizado sin mover pesos grandes.
- Reproduccion de bugs en el framework: al tener pesos deterministas y tamano minimo, permite aislar fallos en la capa de serializacion frente a fallos en la capa de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios y sin entrenamiento, cualquier metrica de calidad (MMLU, HumanEval, GSM8K, etc.) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (4,1 M de parametros); cabe en CPU sin problemas.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (RTX 3060 o superior) es sobredimensionada.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM`), `pruna_pro.PrunaProModel`, text-generation-inference (el tag `text-generation-inference` esta presente), endpoints compatibles.
- Latencia y throughput: no disponible. Dado el tamano minimo, la latencia estara dominada por el overhead del framework, no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| pruna-test/test-save-tiny-random-llama3-smashed-pro | 4,1 M | no disponible | Fixture de pruebas de Pruna | no disponible |
| HuggingFaceM4/tiny-random-Llama3ForCausalLM | ~4 M (referencia) | no disponible | Fixture de pruebas de transformers | no disponible |
| hf-internal-testing/tiny-random-LlamaForCausalLM | ~4 M | no disponible | Fixture de pruebas de transformers | no disponible |

La comparativa se limita a otros modelos "tiny random" usados como fixtures de testing. No existe comparacion significativa con modelos funcionales (Llama 3.1 8B, Mistral 7B, Qwen 2.5, etc.) porque el artefacto no esta disenado para inferencia real.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado; sus salidas son incoherentes y no deben interpretarse como respuestas.
- No apto para produccion: no debe desplegarse en aplicaciones de usuario final ni en pipelines que requieran calidad de generacion.
- Licencia no disponible: no se especifica licencia en el repositorio; no se debe asumir uso comercial permitido.
- Idiomas no especificados: al no haber entrenamiento, no hay cobertura linguistica declarada.
- Configuracion de compresion vacia: aunque el nombre incluye "smashed-pro", el `smash_config.json` confirma que no se aplico ninguna optimizacion; no debe usarse como referencia de rendimiento de Pruna.
- Sesgos y alucinacion: no evaluables, ya que no hay datos de entrenamiento ni evaluacion.
- Repositorio de test: el prefijo `pruna-test/` y el nombre `test-save-tiny-random` indican que es un artefacto interno de pruebas, no un modelo publicado para uso general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pruna-test/test-save-tiny-random-llama3-smashed-pro
- Modelo de referencia citado en la model card: https://huggingface.co/HuggingFaceM4/tiny-random-Llama3ForCausalLM?library=transformers
- Repositorio de Pruna: https://github.com/PrunaAI/pruna
- Documentacion de Pruna: https://docs.pruna.ai/en/stable/
- GitHub de PrunaAI: https://github.com/PrunaAI
- Twitter de PrunaAI: https://twitter.com/PrunaAI
- LinkedIn de PrunaAI: https://www.linkedin.com/company/93832878/
- Discord de PrunaAI: https://discord.gg/JFQmtFKCjd
- Reddit de PrunaAI: https://www.reddit.com/r/PrunaAI/
