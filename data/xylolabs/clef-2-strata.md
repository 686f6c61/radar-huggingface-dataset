# Xylolabs/clef-2-Strata

## Resumen
clef-2-Strata es una distribucion cuantizada en formato Strata v1.2 del modelo multimodal Cloudflare/clef-2 (revision 0fe0dd34811c), publicada por Xylolabs. Se trata de un modelo MoE de ~20.480 millones de parametros orientado a tareas de imagen-a-texto y, segun la model card, con una cabeza de decision ("decision head") especifica para toma de decisiones estructurada. La cuantizacion Strata reduce el peso del modelo base a tres niveles (Ultra, Balanced y Compact) manteniendo en BF16 la cabeza de decision (`joint_head.safetensors`) y el sidecar de vision (`clef-2-Vision.strata`).

La relevancia practica de esta ficha radica en que ofrece variantes de 28,08 GB, 22,63 GB y 11,49 GB con metricas de divergencia KL y acuerdo Top-1 frente al modelo BF16 de referencia, lo que permite elegir el compromiso precision-memoria mas adecuado para despliegue en un solo H200 o en GPUs de menor VRAM. El repositorio ocupa 97,0 GB en total e incluye las tablas PLE en GGUF (Q8_0 y Q4).

La licencia es Apache 2.0, lo que facilita su uso comercial e integracion en productos, siempre respetando las obligaciones de atribucion y NOTICE. La model card no documenta idiomas soportados ni datos de entrenamiento detallados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`, base `Cloudflare/clef-2`); multimodal imagen-texto con cabeza de decision adicional |
| Parametros totales | 20.480.395.008 (~20,48 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario Strata v1.2 en tres niveles (Ultra, Balanced, Compact); tablas PLE en GGUF Q8_0 y Q4; cabeza de decision y vision sidecar en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (Strata v1.2), `.gguf` (tablas PLE), `.safetensors` (`joint_head.safetensors`) |

Detalle de niveles de cuantizacion:

| Tier | Fichero | Tamano | Mean KL (PLE Q8_0) | Top-1 (PLE Q8_0) | Decision agree (49 Q) | Decision KL |
|---|---|---:|---:|---:|---:|---:|
| Ultra | `clef-2-Ultra.strata` | 28,08 GB | 0,047604 | 91,05 % | 49/49 (100,00 %) | 0,000315 |
| Balanced | `clef-2-Balanced.strata` | 22,63 GB | 0,066263 | 89,68 % | 49/49 (100,00 %) | 0,000669 |
| Compact | `clef-2-Compact.strata` | 11,49 GB | 0,519630 | 72,32 % | 48/49 (97,96 %) | 0,009338 |

## Arquitectura y entrenamiento
El modelo base es Cloudflare/clef-2, etiquetado en el Hub con el tag `qwen4_moe`, lo que indica una arquitectura de mezcla de expertos (MoE) basada en la familia Qwen4. Sobre ese modelo base, Xylolabs aplica una cuantizacion en formato Strata v1.2 que comprime los pesos principales en tres niveles (Ultra, Balanced y Compact) mientras mantiene en BF16 la cabeza de decision conjunta (`joint_head.safetensors`, con su `joint_head_config.json`) y un sidecar de vision (`clef-2-Vision.strata`). Las tablas PLE se distribuyen por separado en GGUF, principalmente en Q8_0, con resultados Q4 recogidos en el fichero BENCHMARKS.md del repositorio.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco documenta innovaciones de inferencia concretas (decodificacion especulativa, atencion lineal, etc.) mas alla del propio esquema de cuantizacion Strata.

Las metricas publicadas de la cuantizacion se obtuvieron con la variante `clef-2-PLE-Q8_0.gguf` como tablas PLE y FP16 KV, ejecutando Strata sobre una H200. Las puntuaciones de texto toman el modelo BF16 como referencia, y las de decision usan el `JointSchemaHead` en BF16 sobre 49 preguntas repartidas en 20 registros.

## Capacidades
- Generacion de texto multimodal (pipeline `image-text-to-text`), es decir, procesamiento conjunto de imagenes y texto.
- Razonamiento estructurado mediante una cabeza de decision dedicada (`joint_head`), orientada a tareas de clasificacion o decision sobre esquemas definidos.
- Elevado acuerdo con el modelo BF16 en las tareas de decision: 49/49 aciertos en Ultra y Balanced, y 48/49 en Compact.
- Alternativas de cuantizacion para adaptar el modelo a distintos presupuestos de memoria (desde 11,49 GB hasta 28,08 GB).
- Compatibilidad con tablas PLE en GGUF, disponible en Q8_0 y Q4.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no documentado en la informacion disponible.

## Casos de uso
- Clasificacion multimodal de documentos: combinando la entrada de imagen y texto, la cabeza de decision permite categorizar documentos escaneados o capturas segun un esquema predefinido, con un 100 % de acuerdo con el modelo BF16 en la prueba de 49 preguntas de la model card.
- Triaje automatizado en entornos regulados: al mantener la cabeza de decision y el sidecar de vision en BF16, la variante Balanced (22,63 GB) conserva la precision de decision y reduce el peso total, lo que la hace apta para pipelines de triaje con trazabilidad frente al modelo de referencia.
- Despliegue en una GPU de clase H200: la model card reporta que la ejecucion Strata se valido en una unica H200 con FP16 KV, por lo que es una configuracion indicada para servir el modelo con cuantizacion Ultra o Balanced.
- Servicios con restricciones de memoria: la variante Compact (11,49 GB) reduce el peso a menos de la mitad de Ultra a costa de bajar el Top-1 a 72,32 %; es util en entornos de prototipado o inferencia de baja latencia donde se tolere menor fidelidad.
- Verificacion previa al consumo de datos: el fichero BENCHMARKS.md documenta el contenido del pack y los resultados de las tablas PLE en Q4, lo que permite evaluar antes de desplegar si la combinacion Q4 encaja con los requisitos de precision del caso de uso.
- Investigacion sobre cuantizacion MoE: la disponibilidad de tres niveles con metricas Mean KL, Top-1 y KL de decision permite estudiar la relacion entre el tamano de cuantizacion y la fidelidad de la salida, comparando frente a la referencia BF16.

## Benchmarks y rendimiento

Resultados de cuantizacion publicados en la model card (ejecucion con Strata en H200, FP16 KV y tablas PLE Q8_0; referencia texto BF16, referencia decision `JointSchemaHead` BF16):

| Tier | Mean KL | Top-1 | Decision agree (49 Q) | Decision KL | Tamano |
|---|---:|---:|---:|---:|---:|
| Ultra | 0,047604 | 91,05 % | 49/49 (100,00 %) | 0,000315 | 28,08 GB |
| Balanced | 0,066263 | 89,68 % | 49/49 (100,00 %) | 0,000669 | 22,63 GB |
| Compact | 0,519630 | 72,32 % | 48/49 (97,96 %) | 0,009338 | 11,49 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo base o de sus variantes cuantizadas en la informacion disponible. Los datos de PLE Q4 figuran en BENCHMARKS.md del repositorio y no se detallan en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos de Ultra ocupan 28,08 GB y los de Balanced 22,63 GB; a esta cifra hay que sumar las tablas PLE Q8_0 y el sidecar de vision en BF16, de tamano no especificado, ademas del KV cache en FP16.
- GPU recomendadas: la model card confirma la validacion sobre una H200; por tamano, Ultra y Balanced encajan en GPUs de clase A100 (80 GB) o H200 (141 GB), mientras que Compact (11,49 GB) puede caber en GPUs consumer de gama alta con 24 GB o superiores (por ejemplo, RTX 4090), siempre que el resto de componentes (PLE, vision) entren en memoria.
- Opciones de despliegue: el formato Strata v1.2 requiere el motor Strata (documentado en `Niko1221/Strata` y la Model Zoo run guide de Xylolabs). Las tablas PLE se distribuyen en GGUF, pero la model card no menciona soporte de llama.cpp, Ollama, vLLM ni TGI para los ficheros `.strata`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones disponibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Strata (Xylolabs) | 20,48 B (MoE) | no disponible | Strata v1.2 Ultra/Balanced/Compact; PLE GGUF Q8_0 y Q4 | Apache 2.0 | Hugging Face, 457 descargas |
| Cloudflare/clef-2 | no disponible | no disponible | BF16 (modelo base) | no disponible en la informacion | Hugging Face (base) |

No hay datos de otros modelos comparables en la informacion proporcionada; para el modelo base Cloudflare/clef-2 solo se conoce su identificador y la relacion de cuantizacion.

## Limitaciones y advertencias
- La variante Compact degrada notablemente la fidelidad: el Top-1 baja al 72,32 % frente al 89,68 % de Balanced, y Mean KL sube a 0,519630 frente a 0,066263. No es recomendable para casos de uso que exijan precision cercana al modelo BF16.
- Los datos de idioma no estan documentados; no se puede asumir un rendimiento multilingue sin validacion previa.
- No hay resultados de benchmarks estandar publicados; la evaluacion se limita a las metricas de cuantizacion frente al modelo BF16.
- Riesgo de alucinacion: no documentado en la model card. Al ser un modelo generativo multimodal, conviene aplicar verificacion en produccion.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero exige incluir la licencia, los avisos de copyright y el fichero NOTICE del repositorio.
- La inferencia depende de un formato propietario (Strata v1.2) y de su motor, lo que puede limitar la portabilidad frente a formatos estandar como GGUF o safetensors completos.
- La cabeza de decision y el sidecar de vision se mantienen en BF16, por lo que la memoria total de inferencia excede la cifra de los pesos cuantizados.
- El repositorio completo ocupa 97,0 GB; descargar solo los ficheros del tier elegido es recomendable para reducir consumo de almacenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-Strata
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/clef-2-strata/
- Repositorio Strata: https://github.com/Niko1221/Strata
- Repositorio de recursos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/clef-2-Strata/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-2-Strata/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/clef-2-Strata/blob/main/NOTICE
