# optimum-intel-internal-testing/tiny-random-qwen4-35b-a3b

## Resumen

`optimum-intel-internal-testing/tiny-random-qwen4-35b-a3b` es un modelo publicado en Hugging Face por la organizacion `optimum-intel-internal-testing`, orientada a pruebas internas de integracion de la libreria Optimum de Intel. A pesar del nombre, que sugiere una variante Qwen4 de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, los metadatos del Hub indican que el checkpoint contiene unicamente 34.358.491 parametros reales y que el repositorio ocupa 0,2 GB. Se trata, por tanto, de un modelo aleatorio miniatura ("tiny-random") construido para validar pipelines, no de un modelo entrenado para uso productivo.

El modelo usa la arquitectura `qwen4_moe` declarada en los tags del Hub, con pesos en formato `safetensors` y licencia Apache 2.0. Su relevancia es estrictamente tecnica: sirve como fixture de pruebas para verificar el soporte de arquitecturas MoE de la familia Qwen4 en herramientas de Intel (Optimum, OpenVINO, IPEX y similares) sin necesidad de descargar checkpoints de decenas de gigabytes.

No debe confundirse con un modelo real de Qwen4: no hay model card con detalles de entrenamiento, no se declaran idiomas soportados y no existen resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (Mixture-of-Experts, segun tag del Hub) |
| Parametros totales | 34.358.491 (metadatos del Hub); el nombre sugiere ~35B pero no coincide con los pesos reales |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `qwen4_moe`, lo que indica un transformer con capas de mezcla de expertos (MoE) en lugar de un transformer denso. Sin embargo, no hay informacion disponible sobre el numero de capas, dimensiones ocultas, numero de expertos, funcion de enrutamiento ni top-k de activacion. El nombre del checkpoint (`tiny-random-qwen4-35b-a3b`) apunta a una configuracion MoE con 35.000 millones de parametros totales y 3.000 millones activos, pero los 34,4 millones de parametros reales en los safetensors confirman que se trata de una version reducida y aleatoria.

No hay datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o SFT. Al ser un modelo aleatorio de pruebas, no se ha entrenado con corpus reales ni incorpora innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento. La model card se limita a declarar la licencia Apache 2.0.

## Capacidades

- Generacion de texto: no aplicable en la practica; los pesos son aleatorios y no producen texto coherente.
- Razonamiento, codigo y matematicas: no disponible; sin entrenamiento no hay capacidades emergentes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Uso previsto: fixture de pruebas para validar la carga y exportacion de arquitecturas `qwen4_moe` en herramientas de Intel (Optimum, OpenVINO, IPEX).

## Casos de uso

- Pruebas unitarias de carga de modelos MoE: se usa como checkpoint ligero (0,2 GB) para verificar que `AutoModelForCausalLM` y `AutoConfig` de Transformers reconocen la arquitectura `qwen4_moe` sin descargar un modelo de 35B real.
- Validacion de exportacion a OpenVINO: permite comprobar el flujo `optimum-cli export openvino` sobre una arquitectura MoE de la familia Qwen4 en pocos segundos y con poca memoria.
- Integracion continua en repositorios de Optimum: sirve como fixture en CI para detectar regresiones en el parser de configuracion, el enrutamiento de expertos o la conversion de pesos.
- Pruebas de cuantizacion: al ser pequeno, permite validar pipelines de cuantizacion (INT8, INT4) sobre capas MoE sin necesidad de GPUs de gran memoria.
- Validacion de pipelines de inferencia (vLLM, TGI): util para comprobar que el servidor arranca y expone la API con una arquitectura MoE nueva antes de desplegar el modelo real.
- Pruebas de compatibilidad de safetensors: verifica que las herramientas de inspeccion de pesos manejan correctamente checkpoints con nombres de parametros de una arquitectura MoE reciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo aleatorio de pruebas, no tiene sentido medir MMLU, HumanEval, GSM8K ni metricas similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (34,4 millones de parametros equivalen a ~137 MB en fp32 y ~69 MB en fp16, mas overhead de activaciones).
- GPU recomendadas: cualquier GPU consumer, incluso integradas; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: Transformers, Optimum/OpenVINO, llama.cpp (previa conversion a GGUF), vLLM y TGI para pruebas de arranque; no se han publicado recetas especificas.
- Latencia y throughput: no disponibles; al ser un modelo aleatorio de pruebas no se han medido.

## Comparativa con modelos similares

No hay modelos comparables publicados con la misma finalidad (fixtures de pruebas para arquitecturas Qwen4 MoE). Como referencia de checkpoints aleatorios de pruebas en el ecosistema Hugging Face:

| Modelo | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|
| `optimum-intel-internal-testing/tiny-random-qwen4-35b-a3b` | 34,4 M | no disponible | Apache 2.0 | Fixture de pruebas MoE Qwen4 |
| `hf-internal-testing/tiny-random-LlamaForCausalLM` | ~1-10 M | no disponible | Apache 2.0 | Fixture de pruebas transformer denso |
| `hf-internal-testing/tiny-random-MixtralForCausalLM` | ~1-10 M | no disponible | Apache 2.0 | Fixture de pruebas MoE |

La comparativa con modelos de produccion (Qwen2.5-MoE, Mixtral, DeepSeek-MoE) no es aplicable porque este checkpoint no esta entrenado.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no produce texto coherente ni respuestas utiles; cualquier salida es ruido estadistico.
- Discrepancia entre nombre y contenido: el nombre indica "35b-a3b" pero los pesos reales suman 34,4 millones de parametros; no debe usarse como referencia de tamano de un Qwen4 real.
- Sin model card tecnica: no hay informacion sobre contexto, tokenizer, idiomas ni datos de entrenamiento.
- Sin benchmarks: no se puede evaluar calidad ni rendimiento.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al no ser un modelo funcional la licencia es irrelevante en la practica.
- No apto para produccion: su unico proposito es testing interno de integraciones; no debe desplegarse en aplicaciones reales.
- Sesgos y alucinaciones: no aplica de forma meaningful al no estar entrenado, pero cualquier evaluacion de sesgo sobre sus salidas carece de sentido.

## Enlaces

- Hugging Face: https://huggingface.co/optimum-intel-internal-testing/tiny-random-qwen4-35b-a3b
- Repositorio de Optimum (Intel): https://github.com/huggingface/optimum-intel
- Documentacion de Optimum Intel: https://huggingface.co/docs/optimum-intel/index
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Transformers (soporte de arquitecturas MoE): https://github.com/huggingface/transformers
