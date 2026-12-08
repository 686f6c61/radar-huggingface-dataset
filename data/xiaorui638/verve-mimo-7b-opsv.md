# xiaorui638/VERVE-MiMo-7B-opsv

## Resumen

VERVE-MiMo-7B-opsv es un ajuste fino del modelo vision-lenguaje MiMo-VL-7B-SFT-2508 desarrollado por XiaomiMiMo, publicado por el usuario xiaorui638 bajo licencia MIT. Se trata de la variante OPSV del trabajo VERVE (Verified Visual Search), un proyecto de investigacion orientado a la busqueda visual verificable, es decir, a que el modelo localice y verifique regiones concretas de una imagen antes de responder. El checkpoint conserva la arquitectura, el tokenizer, el processor y la plantilla de chat del modelo base, por lo que es un reemplazo directo en pipelines existentes de transformers.

El modelo resuelve el problema de la fundamentacion visual (grounding): en lugar de describir una imagen de forma global, aprende a identificar objetos o regiones especificas y a razonar sobre ellas de forma trazable. Esto es relevante para aplicaciones donde la respuesta debe ser auditable, como inspeccion de documentos, analisis de capturas de pantalla o asistencia visual en entornos tecnicos.

Con 8.306.217.216 parametros totales (aproximadamente 7B en el nombre comercial) y un repositorio de 16,6 GB en safetensors, es un modelo de escala media que puede desplegarse en una sola GPU de 24 GB con cuantizacion o en hardware de datacenter con precision completa. La informacion publica disponible es escasa: la model card es minima y no detalla composicion del dataset de ajuste ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen2.5-VL, segun tag `qwen2_5_vl`) |
| Parametros totales | 8.306.217.216 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base MiMo-VL-7B-SFT-2508, construida sobre la familia Qwen2.5-VL (tag `qwen2_5_vl` en Hugging Face), lo que implica un codificador visual acoplado a un decoder de lenguaje con atencion estandar y soporte nativo de entradas image-text-to-text. El ajuste fino corresponde a la variante OPSV del paper VERVE (arXiv:2612.00589), orientada a busqueda visual verificada; sin embargo, la model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica declarada es el paradigma VERVE de busqueda visual verificable, que segun la documentacion del proyecto entrena al modelo para localizar y comprobar evidencias visuales antes de emitir una respuesta. No se dispone de detalles publicos sobre la funcion de perdida, el esquema de anotacion ni el volumen de datos utilizados en este checkpoint concreto.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- Razonamiento visual con fundamentacion: localizacion y verificacion de regiones de la imagen (objetivo del ajuste VERVE).
- Comprension de documentos, capturas de pantalla y diagramas, heredada del modelo base MiMo-VL.
- Soporte de plantilla de chat compatible con el modelo base, lo que facilita integracion en transformers y TGI.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y text-generation-inference.
- Capacidades de tool calling y agentes: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inspeccion de documentos tecnicos: el modelo puede localizar tablas, firmas o campos concretos en una pagina escaneada y verificar su presencia antes de responder, gracias al entrenamiento en busqueda visual verificable.
- Analisis de capturas de pantalla en soporte tecnico: dado un screenshot de una interfaz, el modelo identifica el elemento relevante (boton, mensaje de error) y fundamenta la respuesta en esa region.
- Control de calidad en manufactura: verificacion visual de piezas o etiquetas en imagenes de linea de produccion, con trazabilidad de la region inspeccionada.
- Asistencia a personas con discapacidad visual: descripcion focalizada de objetos o texto en el entorno capturado por camara, priorizando la evidencia visual localizada.
- Extraccion de datos de formularios e imagenes administrativas: localizacion de campos y verificacion de su contenido antes de volcar la informacion a un sistema.
- Investigacion en vision-lenguaje: base reproducible (licencia MIT) para experimentar con tecnicas de grounding y busqueda visual verificada sobre la familia Qwen2.5-VL.
- Moderacion de contenido visual: identificacion y verificacion de elementos concretos en imagenes antes de aplicar una decision automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de grounding o VQA para este checkpoint.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda GPU de 24 GB o superior.
- VRAM estimada en cuantizacion 8 bits: en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para produccion con contexto largo y batching; L40S o RTX 6000 Ada para despliegue en una sola tarjeta.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con margen limitado; en RTX 3090 (24 GB) es viable con cuantizacion o contextos cortos.
- Opciones de despliegue: transformers, text-generation-inference (declarado compatible), vLLM (previsible por la arquitectura Qwen2.5-VL, no confirmado por el autor), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VERVE-MiMo-7B-opsv | 8,3B | no disponible | MIT | Ajuste VERVE sobre MiMo-VL-7B-SFT-2508 |
| XiaomiMiMo/MiMo-VL-7B-SFT-2508 | ~7B | no disponible | no disponible en la informacion | Modelo base, sin ajuste VERVE |
| Qwen2.5-VL-7B-Instruct | ~7B | 128K (segun documentacion publica de Qwen) | Apache 2.0 | Referencia de la familia arquitectonica; sin ajuste de grounding verificado |
| Alternativas de grounding visual de escala similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos publicados para este checkpoint |

## Limitaciones y advertencias

- La model card es minima: no documenta dataset de ajuste, hiperparametros ni evaluacion, lo que dificulta reproducir o auditar el comportamiento.
- Riesgo de alucinacion visual: como todo modelo vision-lenguaje, puede describir objetos o texto inexistentes, especialmente en imagenes de baja resolucion o dominios alejados del entrenamiento.
- Sesgos: no se han publicado analisis de sesgo; el modelo hereda los sesgos del base MiMo-VL-7B-SFT-2508 y de sus datos de preentrenamiento, no documentados aqui.
- Idiomas: no se especifican los idiomas soportados; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Contexto: la longitud de contexto no esta declarada; no asumir ventanas largas sin verificacion empirica.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base puede tener condiciones adicionales que conviene revisar antes de desplegar.
- Trazabilidad del autor: el repositorio tiene 46 descargas y 0 likes, y el autor no es el equipo original de Xiaomi; tratar el checkpoint como resultado de investigacion, no como version soportada oficialmente.
- No hay garantia de soporte ni mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/xiaorui638/VERVE-MiMo-7B-opsv
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-VL-7B-SFT-2508
- Paper VERVE: https://huggingface.co/papers/2612.00589
- Pagina del proyecto: https://sean-xr.github.io/verve_project/
- Codigo: https://github.com/ExplainableML/verve
