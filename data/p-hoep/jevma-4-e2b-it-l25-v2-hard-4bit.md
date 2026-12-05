# p-hoep/jevma-4-E2B-it-L25-v2-hard-4bit

## Resumen

jevma-4-E2B-it-L25-v2-hard-4bit es una versión cuantizada a 4 bits (NF4 mediante bitsandbytes) del modelo p-hoep/jevma-4-E2B-it-L25-v2-hard, publicado por el usuario p-hoep. Se trata de un modelo especializado en toma de decisiones entre opciones discretas: en lugar de generar texto libre, recibe un contexto y una lista de opciones y devuelve una decisión calibrada en una sola pasada. Está construido sobre un backbone de texto Gemma 4 E2B de 25 capas al que se le añade una cabeza permutacionalmente equivariante (`EquivariantOptionHead`) en float32, seis tokens de pausa latentes y una temperatura aprendida por prompt.

El modelo resuelve un problema concreto: la selección entre alternativas con probabilidades calibradas y sin límite en el número de opciones, algo que los LLM generativos convencionales abordan de forma torpe mediante prompting. La cabeza equivariante garantiza que el resultado no dependa del orden en que se presenten las opciones, una propiedad relevante en sistemas de enrutamiento, clasificación o agentes con árboles de decisión.

Con 3.303.875.865 parámetros totales y un repositorio de 4,8 GB (4,51 GB de pesos), es un modelo compacto pensado para despliegue en una sola GPU. La licencia es Apache 2.0 y el único idioma declarado es el inglés. No hay pipeline declarado en Hugging Face ni descargas registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E2B de 25 capas + cabeza EquivariantOptionHead (permutation-equivariant per-option) + 6 pause tokens + temperatura aprendida por prompt |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 2048+ tokens (contextos largos con truncado central) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes); cabeza EquivariantOptionHead en float32 sin cuantizar |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano en disco | 4,51 GB (repo: 4,8 GB) |
| Modelo base | p-hoep/jevma-4-E2B-it-L25-v2-hard |
| Dataset de entrenamiento | SargeDev/jev-distill-corpus-v3 |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de texto Gemma 4 E2B de 25 capas, cuantizado a 4 bits NF4 con bitsandbytes, con una cabeza específica denominada `EquivariantOptionHead` que se mantiene en float32. Esta cabeza es permutacionalmente equivariante respecto a las opciones de entrada, de modo que reordenar las alternativas no altera la distribución de probabilidad asignada a cada una. El modelo incorpora además seis tokens de pausa latentes, que actúan como espacio de cómputo interno antes de emitir la decisión, y una temperatura aprendida por prompt que permite obtener probabilidades calibradas en una única pasada.

El modelo base fue destilado a partir del corpus SargeDev/jev-distill-corpus-v3, según declara el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. Las etiquetas del repositorio mencionan "system1", "calibration" y "equivariant", lo que sugiere un enfoque de decisión rápida y calibrada, pero no se aportan detalles adicionales sobre el proceso de entrenamiento.

## Capacidades

- Toma de decisiones entre un número ilimitado de opciones discretas a partir de un contexto textual.
- Salida de probabilidades calibradas en una sola pasada, con temperatura aprendida por prompt.
- Invariancia al orden de las opciones gracias a la cabeza equivariante.
- Manejo de contextos largos (2048+ tokens) mediante truncado central.
- Uso de tokens de pausa latentes para cómputo interno antes de decidir.
- Especialización en inglés; no se declara soporte multilingüe.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de incidencias en operaciones: dado un contexto de alerta (por ejemplo, CPU al 100% en una réplica y pool de conexiones agotado), el modelo elige entre acciones predefinidas como failover, reinicio o silenciar alertas, devolviendo probabilidades calibradas que permiten fijar umbrales de automatización.
- Clasificación con conjuntos de etiquetas variables: al no tener límite de opciones y ser equivariante al orden, puede usarse para asignar categorías en taxonomías que cambian dinámicamente sin reentrenar.
- Sistemas de recomendación de siguiente acción: en asistentes de soporte, seleccionar entre respuestas candidatas o pasos de resolución según el contexto de la conversación.
- Triaje en pipelines de datos: decidir entre rutas de procesamiento (aceptar, rechazar, revisar) con probabilidades calibradas que alimentan reglas de negocio.
- Automatización de decisiones en CI/CD: elegir entre acciones de remediación (rollback, redeploy, escalar) ante fallos detectados, usando el contexto de logs truncado centralmente.
- Moderação y clasificación de contenido: seleccionar entre niveles de acción sobre un texto dado, aprovechando la calibración para ajustar la sensibilidad del sistema.
- Selección de herramientas en agentes: elegir entre un conjunto de herramientas disponibles en cada turno, con la ventaja de que el orden de presentación no afecta al resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio GitHub P-Hoep/Jevma-2b para benchmarks, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización 4-bit NF4 incluida, considerando los 4,51 GB de pesos más overhead de activaciones y la cabeza en float32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM.
- Opciones de despliegue: al requerir bitsandbytes y una clase personalizada (`Jevmma`), el despliegue está ligado a PyTorch + transformers + bitsandbytes + accelerate; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-hard-4bit | 3,3 B | 2048+ | Decisión entre opciones calibrada | Apache 2.0 | Hugging Face |
| p-hoep/jevma-4-E2B-it-L25-v2-hard | no disponible | 2048+ | Decisión entre opciones calibrada | Apache 2.0 | Hugging Face |
| Gemma 4 E2B (base) | no disponible | no disponible | Generación de texto | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; los datos de benchmarks no están publicados en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en selección entre opciones; no es un generador de texto libre y su uso fuera de ese paradigma no está soportado.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- Riesgo de alucinación y de calibración deficiente fuera de la distribución del corpus de destilación SargeDev/jev-distill-corpus-v3.
- La cuantización a 4 bits puede degradar ligeramente la calibración de las probabilidades respecto al modelo base en float32.
- El despliegue depende de una clase personalizada (`Jevmma`) y de bitsandbytes, lo que limita la portabilidad a stacks estándar de inferencia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y del dataset de destilación antes de producción.
- No se declaran sesgos conocidos en la información disponible, pero al derivar de un backbone Gemma 4 puede heredar sesgos del corpus original.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard
- Repositorio GitHub (código y benchmarks): https://github.com/P-Hoep/Jevma-2b
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
