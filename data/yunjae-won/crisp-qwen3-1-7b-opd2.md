# yunjae-won/CRISP-Qwen3-1.7B-OPD2

## Resumen

CRISP-Qwen3-1.7B-OPD2 es un ajuste fino (finetune) del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario yunjae-won y publicado en Hugging Face. Se trata de un modelo de generacion de texto orientado a matematicas, obtenido mediante destilacion de conocimiento con el metodo OPD² (contrastive distillation con profesores peores fiables), presentado en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

El modelo parte de la arquitectura transformer de Qwen3-1.7B (1.720.574.976 parametros) y se entrena sobre un subconjunto de OpenThoughts math de 30.000 ejemplos, usando Qwen3-14B y Qwen3-14B-Base como politicas de recompensa (numerador y denominador). Su relevancia radica en que demuestra que una senal de destilacion contrastiva derivada de profesores mas debiles puede mejorar el rendimiento matematico de un estudiante pequeno sin necesidad de un profesor mas grande que el estudiante.

El checkpoint principal (`main`) apunta a `step-50`, con etiquetas disponibles cada 10 pasos entre `step-10` y `step-100`. La evaluacion reportada alcanza un 22,04% de Accuracy@12 medio en un conjunto de problemas de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-1.7B y se ajusta mediante OPD², un metodo de destilacion contrastiva descrito en el articulo arXiv:2612.15491. En este esquema, Qwen3-14B actua como politica de recompensa numeradora y Qwen3-14B-Base como denominadora; tras centrar ambas ventajas, la ventaja contrastiva se aplica unicamente donde su signo coincide con la ventaja OPD. El entrenamiento se realiza sobre el split de OpenThoughts math de 30.000 ejemplos (`yunjae-won/openthoughts_math_30k_opsd_split`), con escala de recompensa 1 (sin penalizacion KL) y 100 pasos de entrenamiento.

La innovacion tecnica principal es el uso de profesores mas debiles (Qwen3-14B-Base) como senal contrastiva fiable para corregir el comportamiento del estudiante, en lugar de depender exclusivamente de un profesor de mayor capacidad. El checkpoint reportado en la Tabla 3 del articulo es `step-50`, que corresponde a la rama `main`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en el dominio matematico.
- Razonamiento matematico y resolucion de problemas de competicion (AMC, AIME, HMMT).
- Destilacion de conocimiento contrastiva como tecnica de entrenamiento (no es una capacidad de inferencia, sino del proceso).
- Soporte de la libreria transformers y de text-generation-inference.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre tool calling, function calling, soporte de agentes, capacidades multilingues, vision, audio ni modo thinking.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado especificamente sobre OpenThoughts math y evaluado en AMC23, AIME24, AIME25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en ese dominio.
- Generacion de explicaciones matematicas para tutoria: su ajuste fino sobre datos de razonamiento matematico permite producir cadenas de razonamiento detalladas, utiles en plataformas educativas.
- Investigacion en destilacion de conocimiento: el modelo sirve como caso de estudio reproducible del metodo OPD², con checkpoints intermedios (`step-10` a `step-100`) para analizar la evolucion del aprendizaje.
- Evaluacion de tecnicas contrastivas: al comparar `step-50` con otros checkpoints de la coleccion CRISP, se puede medir el impacto de la senal contrastiva en el rendimiento matematico.
- Prototipado de pipelines de generacion de texto con transformers: al ser un modelo de 1.7B con pesos en safetensors, se integra facilmente en flujos de inferencia locales.
- Benchmarking de modelos pequenos en matematicas: sirve como referencia para comparar modelos de ~1.7B en tareas de razonamiento matematico con Accuracy@12.
- Despliegue via text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` facilitan su uso en infraestructura de inferencia estandar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 medio (step-50) | 22,04% |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Configuracion de evaluacion | thinking desactivado, 12 completions por problema, temperatura 1.0, top-p 1.0, sin top-k, maximo 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark individual ni comparativas directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia general, un modelo de 1.7B en fp16 requiere aproximadamente 3,4 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers y text-generation-inference (segun los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-1.7B-OPD2 | 1.720.574.976 | no disponible | Accuracy@12 medio 22,04% (step-50) | no disponible | Hugging Face (yunjae-won) |
| Qwen3-1.7B (base) | 1.720.574.976 | no disponible | no disponible | no disponible | Hugging Face (Qwen) |
| Qwen3-14B | no disponible | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado analisis especificos; al ser un modelo pequeno ajustado en matematicas, el riesgo de alucinacion en dominios fuera de su entrenamiento es relevante.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad. El checkpoint `main` apunta a `step-50` y existen checkpoints intermedios; conviene verificar cual es el mas adecuado para cada caso. La evaluacion reportada usa thinking desactivado, por lo que el rendimiento con thinking activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD2
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD2/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
