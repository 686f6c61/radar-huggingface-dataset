# stdlogits/drowse-web-pythia-70m-base

## Resumen

drowse-web-pythia-70m-base es un checkpoint base de Pythia 70M deduplicado empaquetado por stdlogits para drowse.ai, una aplicacion que ejecuta el modelo en el dispositivo del usuario mediante WebGPU y lee y dirige su generacion a traves del residual stream. El repositorio incluye los pesos en float16, el tokenizador y un "core geometry pack" con estadisticas neutras y variedades conceptuales (manifolds) por contexto; no incluye lens ni units packs.

El modelo deriva de EleutherAI/pythia-70m-deduped (fijado a la revision e93a9faa9c77e5d09219f6c868bfc7a1bd65593c) y conserva su naturaleza de modelo de completado puro, con 70.426.624 parametros y una ventana de contexto de 2048 tokens. Su interes ahora es doble: por un lado, sirve como referencia ligera para investigacion de interpretabilidad mecanicista sobre un transformer de 70M; por otro, demuestra un flujo de despliegue completo en navegador (motor melatonin, WebGPU, verificacion SHA-256 por archivo y revisiones inmutables) que otros proyectos pueden replicar.

La licencia es mixta por componente (mixed-artifact-licenses), definida en LICENSES.md, por lo que cualquier uso comercial exige revisar las condiciones de cada artefacto (pesos, tokenizador, geometry pack) de forma separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 70.426.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en float16 con computo float32) |
| Idiomas soportados | no disponible (modelo base, entrenado principalmente en ingles) |
| Licencia | mixed-artifact-licenses (por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint Transformers float16) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only de la familia Pythia de EleutherAI, en su variante de 70M parametros entrenada sobre el corpus deduplicado de The Pile. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF o DPO; se trata de un modelo base de completado, sin ajuste de instrucciones.

Las modificaciones introducidas por stdlogits son de formato y empaquetado: la conversion a float16 se realiza con `browser-runtime/convert_f16_artifacts.py` del repositorio stdlogits/drowse.ai, y las variedades conceptuales del geometry pack se ajustan con `webui/scripts/build-hosted-whitener.mjs` sobre el motor melatonin. El resultado es un artefacto pensado para que drowse lea el residual stream durante la generacion y aplique direccionamiento conceptual, con descargas fijadas a revisiones inmutables y comprobacion de digests SHA-256.

## Capacidades

- Generacion de texto por completado autoregresivo (modelo base, sin formato de chat ni instrucciones).
- Contexto de 2048 tokens para prompts moderados.
- Lectura y direccionamiento del residual stream desde drowse.ai, con estadisticas neutras y manifolds conceptuales por contexto incluidos en el repositorio.
- Ejecucion en el navegador mediante WebGPU a traves del motor melatonin.
- Verificacion de integridad de artefactos (SHA-256 por archivo y revision inmutable) en el flujo de instalacion de drowse.
- Sin soporte conocido de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues no documentadas; el modelo base de Pythia esta entrenado predominantemente en ingles.

## Casos de uso

- Investigacion de interpretabilidad mecanicista: el modelo permite analizar el residual stream y las activaciones de un transformer de 70M con un checkpoint reproducible y de bajo coste, gracias a los manifolds y estadisticas neutras del geometry pack.
- Experimentos educativos de direccionamiento conceptual: usando drowse.ai o el motor melatonin, se pueden leer y modular direcciones en el espacio residual para estudiar como se representan conceptos en un modelo pequeno.
- Demos de inferencia en navegador: el checkpoint float16 y el motor WebGPU permiten ejecutar un LLM sin servidor en equipos de usuario, util para prototipos de interfaces de texto o pruebas de concepto de privacidad por diseno.
- Validacion de pipelines de artefactos reproducibles: el flujo de conversion float16, fijado a revision inmutable y con digests SHA-256, sirve como plantilla para publicar checkpoints verificables en el Hub.
- Benchmarking de motores WebGPU: al ser un modelo de 70M con contexto de 2048, es un candidato practico para medir latencia y throughput de motores como melatonin frente a backends nativos.
- Docencia sobre modelos base frente a modelos ajustados: permite mostrar generacion por completado pura, sin RLHF, y comparar su comportamiento con modelos instruct de la misma familia Pythia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float16 ocupa aproximadamente 140 MB en pesos (70,4M parametros), con consumo adicional de memoria por activaciones y KV cache para 2048 tokens; el repo completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (integrada o dedicada); para entornos nativos, el modelo cabe en GPU consumer de gama baja y media (por ejemplo, series RTX xx50/xx60 y superiores).
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, ya que los pesos float16 rondan los 140 MB.
- Opciones de despliegue: motor melatonin con WebGPU (flujo oficial de drowse.ai), Transformers/PyTorch de Hugging Face, y text-generation-inference segun los tags del Hub; soporte de llama.cpp/Ollama no documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-pythia-70m-base | 70,4M | 2048 | Base + geometry pack para interpretabilidad y WebGPU | mixed-artifact-licenses | Hub (218 descargas) |
| EleutherAI/pythia-70m-deduped | 70,4M | 2048 | Modelo base de referencia | Apache 2.0 (modelo base) | Hub |
| Otros Pythia 70M de la familia | 70,4M | 2048 | Variantes/ajustes del mismo base | Segun el derivado | Hub |
| GPT-2 small | 124M | 1024 | Base de generacion | MIT | Hub |

La principal diferencia frente a los Pythia 70M originales es el empaquetado para drowse: float16, geometry pack y verificacion de integridad, a cambio de una licencia mixta mas restrictiva que el Apache 2.0 del modelo base.

## Limitaciones y advertencias

- Es un modelo base de completado: no responde instrucciones ni mantiene formato de chat sin ingenieria de prompts adicional.
- Riesgo alto de alucinacion y de completados incoherentes propio de un modelo de 70M entrenado sobre un corpus en gran parte en ingles.
- Los idiomas soportados no estan documentados; el castellano no esta garantizado.
- La licencia mixed-artifact-licenses es mas restrictiva que la del modelo base y varia por componente: revisar LICENSES.md antes de cualquier uso comercial o redistribucion.
- La model card no documenta datos de entrenamiento, sesgos ni evaluaciones; cualquier afirmacion sobre calidad debe validarse empiricamente.
- El flujo de drowse fija revisiones inmutables y exige digests SHA-256, por lo que modificar los artefactos manualmente puede romper la integracion con la aplicacion.
- La ventana de 2048 tokens limita tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base
- Licencias: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m-deduped/tree/e93a9faa9c77e5d09219f6c868bfc7a1bd65593c
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor melatonin: https://github.com/stdlogits/melatonin
