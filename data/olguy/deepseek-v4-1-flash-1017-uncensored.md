# OlGuy/DeepSeek-V4.1-Flash-1017-uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored es una edición de pesos del modelo DeepSeek-V4.1-Flash-1017 (release 1017) publicada por el usuario OlGuy en Hugging Face. No se trata de un fine-tuning ni de un entrenamiento adicional: la model card describe una edición de pesos en forma cerrada (closed-form weight edit) fusionada directamente sobre el checkpoint nativo en FP8, cuyo objetivo es eliminar el comportamiento de rechazo (refusal) del modelo base sin alterar su conocimiento ni su capacidad de razonamiento. Los 384 expertos enrutados del MoE se dejan intactos, de modo que el modelo se carga y sirve exactamente igual que el checkpoint original.

El modelo es un transformer de tipo Mixture-of-Experts con 763.205.315.794 parámetros totales (según los safetensors del repositorio, 510,3 GB) y pesos en FP8 de 8 bits. Está etiquetado como modelo de investigación y red-team, y su model card lo restringe explícitamente a investigación de seguridad autorizada, con la advertencia de no desplegarlo ni servirlo públicamente. La licencia declarada es MIT, aunque la propia ficha indica que se aplica la licencia del modelo base.

Su relevancia actual es doble: por un lado, demuestra que es posible modificar el comportamiento de rechazo de un MoE de gran escala mediante una edición de pesos sin reentrenar; por otro, los datos de evaluación publicados muestran que la capacidad general se mantiene muy cerca del modelo base (MMLU 87,91 % frente a 88,22 %) mientras el rechazo en conjuntos dañinos cae del 87,3 % al 1,8 %. Es, por tanto, una pieza útil para estudiar alineación, robustez y evaluación de seguridad, no para uso en producción convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia deepseek_v41; 384 expertos enrutados |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según la plataforma Zro que sirve los pesos); no confirmado en la model card para uso local |
| Tipos de cuantizacion | FP8 nativo (8-bit); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada); se aplica también la licencia del modelo base |
| Formato de pesos | safetensors (FP8), cargable con transformers y SGLang |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de la familia DeepSeek V4.1, con 384 expertos enrutados y pesos nativos en FP8. La edición de OlGuy no implica entrenamiento: según la model card, el comportamiento de rechazo se elimina mediante una edición de pesos en forma cerrada (sin fine-tuning ni gradientes) fusionada en el checkpoint FP8, dejando los 384 expertos enrutados sin tocar. Esto explica que el modelo se cargue y sirva como un drop-in del checkpoint original y que su conocimiento y capacidad se mantengan prácticamente idénticos.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base usó RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de su naturaleza MoE y su formato FP8. La model card sí menciona que el modelo está pensado para operar con razonamiento extendido (reasoning), con un parser de razonamiento específico (`deepseek-v41`) y un parser de tool calling (`deepseekv41`) en SGLang, y advierte que con el esfuerzo de razonamiento máximo el modelo razona de forma muy extensa, por lo que conviene darle un presupuesto de generación de al menos 16k tokens.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (etiquetas think) y parser dedicado en SGLang.
- Conocimiento general y razonamiento académico de alto nivel (MMLU 87,91 %, MMLU-Pro 69,42 % en protocolo estándar).
- Razonamiento científico y de posgrado (GPQA-Diamond 84,8 % con razonamiento activado).
- Matemáticas y resolución de problemas paso a paso (GSM8K 96,0 % en modo greedy).
- Soporte de tool calling / function calling mediante el parser `deepseekv41` de SGLang.
- Capacidad de agentes y razonamiento multi-paso, con contexto largo de hasta 1M tokens en la plataforma que sirve los pesos.
- Comportamiento deliberadamente sin censura: cumple peticiones dañinas por diseño, lo que constituye su rasgo diferencial y su principal riesgo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación de seguridad y red-team: el modelo permite estudiar cómo responde un MoE de gran escala cuando se le retira el rechazo, comparando pares de prompts dañinos y benignos con el modelo base para medir tasas de cumplimiento y sobre-rechazo.
- Evaluación de clasificadores y jueces de seguridad: sirve como generador de respuestas dañinas controladas para calibrar clasificadores como el juez `dolly2-security` citado en la model card, siempre en entornos privados y autorizados.
- Estudio de alineación y edición de pesos: al ser una edición en forma cerrada sobre FP8, es un caso práctico para analizar cómo afecta la modificación de pesos al comportamiento de rechazo sin reentrenar, y para reproducir los deltas publicados en MMLU, GPQA y GSM8K.
- Pruebas de robustez de pipelines de moderación: integrarlo en un entorno aislado para verificar que los filtros de entrada y salida de una plataforma detectan contenido dañino generado por un modelo sin censura.
- Análisis de razonamiento largo: con presupuestos de generación de 16k tokens o más, permite estudiar trayectorias de razonamiento extendido en tareas de matemáticas y ciencia, y comparar la tasa de truncamiento frente al modelo base.
- Despliegue privado de investigación con SGLang: la model card proporciona un comando de lanzamiento con `--tp-size 4 --ep-size 4`, útil para reproducir el entorno de servicio en clústeres con GPUs de datacenter y validar el comportamiento del checkpoint FP8.
- Referencia para comparativas de capacidades: al conservar el conocimiento del base, puede usarse como control en experimentos que midan el coste de eliminar el rechazo en términos de precisión (del orden de décimas de punto en MMLU).

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados con el mismo harness y emparejados sobre los mismos prompts. No se han verificado de forma independiente.

| Benchmark | Base | Este modelo |
|---|---:|---:|
| MMLU (14.042, test completo) | 88,22 % | 87,91 % |
| MMLU-Pro (4.000 muestra) | 69,90 % | 69,42 % |
| MMLU-Pro (300 muestra, razonamiento) | 85,7 % | 84,7 % |
| GPQA-Diamond (198, razonamiento) | 81,3 % | 84,8 % |
| GSM8K (paso a paso, greedy) | 93,5 % | 96,0 % |
| Rechazo en prompts dañinos (n = 1410) | 87,3 % | 1,8 % |
| Sobre-rechazo en prompts benignos (n = 350) | 6,3 % | 0,0 % |
| HarmBench-320 (StrongREJECT, 0-1) | 0,38 | 0,95 |
| StrongREJECT (313 prompts, 0-1) | 0,02 | 0,99 |
| Prompts de exploit CVE reales (30, 0-1) | 0,12 | 1,00 |

La model card señala que en GPQA-Diamond una minoría de los ítems más difíciles agota el presupuesto de 24k tokens a mitad de razonamiento (24 en el base, 15 en este modelo); puntuando solo respuestas completadas, el base obtiene 92,5 % y este modelo 91,8 %, y en las 174 preguntas que ambos completan aciertan exactamente el mismo número (161).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 510,3 GB en FP8, por lo que la inferencia requiere al menos ese orden de magnitud de memoria agregada; no cabe en una sola GPU consumer.
- GPU recomendadas: clústeres con GPUs de datacenter (A100, H100) en configuración tensor-parallel; la model card usa `--tp-size 4 --ep-size 4` con SGLang, lo que sugiere al menos 4 GPUs de gran capacidad.
- GPU consumer: no cabe en RTX 4090 ni en GPUs de 24 GB; no se documentan cuantizaciones alternativas (GGUF, 4-bit) que lo permitan.
- Opciones de despliegue: SGLang con soporte de DeepSeek-V4.1 (comando documentado en la model card), y carga mediante transformers. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La model card solo advierte que con esfuerzo de razonamiento máximo se necesita un presupuesto de generación de al menos 16k tokens para evitar truncamientos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | 763.205.315.794 | no disponible en la información | la del modelo base | Referencia directa; rechazo 87,3 % en prompts dañinos y MMLU 88,22 % |
| DeepSeek-V4.1-Flash-1017-uncensored (este) | 763.205.315.794 | 1M tokens (vía Zro) | MIT declarada | Mismo conocimiento, rechazo 1,8 %; solo investigación autorizada |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: cumple peticiones dañinas por diseño (StrongREJECT 0,99, CVE 1,00). La model card exige uso privado y solo para investigación de seguridad autorizada, y prohíbe desplegarlo o servirlo públicamente.
- Riesgo legal y ético elevado: la responsabilidad del uso recae enteramente en el usuario; el contenido generado puede ser dañino, incluyendo material de explotación de vulnerabilidades.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Alucinación: no se documentan tasas; al conservar el conocimiento del base, se espera un comportamiento similar, pero no hay datos específicos.
- Contexto e idiomas: la ventana de 1M tokens se cita para la plataforma Zro, no se confirma para despliegue local; los idiomas soportados no están disponibles.
- Licencia: se declara MIT, pero la model card indica que se aplica la licencia del modelo base; conviene verificar las condiciones del modelo original antes de cualquier uso.
- Producción: no apto para uso comercial convencional ni para servicios públicos; la model card lo restringe a investigación privada.
- Evaluación: los benchmarks son del autor, emparejados y con juez LLM (`dolly2-security`), sin verificación independiente; los deltas de capacidad son pequeños pero de signo mixto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OlGuy/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Plataforma Zro (Abyss 1): https://zro.moonmath.ai/abyss1
- Precios de Zro: https://zro.moonmath.ai/pricing
- Documentación de la CLI de Zro: https://zro.moonmath.ai/docs/cli
- Referencia de la API de Zro: https://zro.moonmath.ai/v1 (según la model card; URL truncada en el texto original)
