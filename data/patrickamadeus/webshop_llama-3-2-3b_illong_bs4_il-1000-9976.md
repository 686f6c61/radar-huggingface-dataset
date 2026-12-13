# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976

## Resumen

`webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. No se trata de un modelo de propósito general, sino de un punto intermedio de un entrenamiento más largo: concretamente, los pesos correspondientes al paso 1.000 de un calendario de 9.976 pasos, dentro de una ejecución identificada como `srrwsillong`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

El nombre del modelo sugiere que el ajuste se ha realizado sobre la tarea WebShop (un entorno de compra simulada para agentes), con una variante de "IL" (probablemente *imitation learning* o *in-context learning*) y un tamaño de lote de 4, con una ventana de contexto "long". El repositorio contiene únicamente los pesos en formato safetensors (7,2 GB), junto con una carpeta `resume/` que almacena la configuración exacta de entrenamiento, hashes del dataset y el commit de git. El estado del optimizador no se incluye.

Es relevante para quienes investigan el ajuste fino de agentes sobre Llama 3.2 3B y quieran reproducir o inspeccionar un checkpoint intermedio de un experimento de investigación. No es un modelo listo para producción, ya que carece de model card descriptiva, de benchmarks publicados y de documentación sobre el dataset o el objetivo exacto del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el ajuste "ILlong" sugiere una ventana extendida no especificada) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, presumiblemente multilingüe, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. El checkpoint publicado es un ajuste fino de ese modelo base, pero la model card no detalla qué capas se han congelado, si se ha usado LoRA, QLoRA o ajuste completo, ni qué hiperparámetros se han aplicado más allá del tamaño de lote 4 y el calendario de 9.976 pasos.

El entrenamiento se enmarca en un experimento llamado `imagined-experience`, con una rama `repro/srreal` que sugiere un intento de reproducción de resultados. La etiqueta "ILlong" y el nombre "webshop" apuntan a un ajuste orientado a agentes que operan en el entorno WebShop, posiblemente con aprendizaje por imitación sobre trayectorias largas. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se ha aplicado RLHF o DPO. La carpeta `resume/` contiene la configuración exacta y los hashes del dataset, pero esa información no se reproduce en la model card.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Ajuste específico para tareas de agente en el entorno WebShop (navegación, búsqueda de productos, toma de decisiones multi-paso), aunque no se documenta el alcance exacto.
- Posible soporte de tool calling y function calling heredado del modelo base, sin confirmar tras el ajuste.
- Capacidades multilingües presumiblemente heredadas de Llama 3.2, no verificadas.
- No se documentan capacidades de visión, audio ni modo "thinking".
- No se especifican capacidades especiales adicionales.

## Casos de uso

- Investigación en reproducción de experimentos de ajuste fino: el checkpoint permite comparar el estado en el paso 1.000 con el modelo base y con checkpoints posteriores dentro del mismo calendario de 9.976 pasos.
- Estudio de aprendizaje por imitación en agentes: útil para analizar cómo evoluciona la política de un agente WebShop a lo largo del entrenamiento, aunque este checkpoint concreto es intermedio.
- Evaluación de la degradación o mejora de capacidades generales tras un ajuste específico de tarea: se puede comparar el rendimiento en MMLU o HumanEval frente al modelo base.
- Desarrollo de agentes de compra simulada: si el ajuste es efectivo, el modelo podría emplearse en entornos de e-commerce sintéticos para probar estrategias de búsqueda y selección de productos.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, puede servir como inicialización para experimentos que no requieran partir del modelo base.
- Análisis de la dinámica de entrenamiento: la carpeta `resume/` con configuración, hashes y commit permite auditar la reproducibilidad del experimento.
- Docencia y divulgación: ejemplo real de un checkpoint intermedio de un experimento de investigación publicado en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: unos 4 GB; en 4 bits: unos 2,5-3 GB (aunque no se incluyen pesos cuantizados en el repo, se pueden generar con herramientas estándar).
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) en cuantización de 8 bits; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras conversión), transformers con accelerate.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976` | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, sin benchmarks |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con benchmarks publicados |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks |
| `google/gemma-2-2b-it` | 2,6 B | 8.192 tokens | Gemma | Hugging Face | Alternativa de tamaño similar con licencia propia |

## Limitaciones y advertencias

- Model card prácticamente vacía: no se documentan datos de entrenamiento, hiperparámetros, composición del dataset ni metodología de evaluación.
- Checkpoint intermedio (paso 1.000 de 9.976): no representa el resultado final del entrenamiento y puede tener un rendimiento subóptimo o inestable.
- Sin benchmarks publicados: no hay evidencia de que el ajuste mejore las capacidades del modelo base en la tarea objetivo.
- Riesgo de alucinación inherente a los modelos de 3B, posiblemente agravado por un ajuste específico de dominio.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos antes de cualquier despliegue en producción.
- Idiomas no confirmados: aunque Llama 3.2 es multilingüe, el ajuste podría haber degradado el rendimiento en idiomas distintos del inglés.
- Sin estado del optimizador: no se puede reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Posible sobreajuste a la tarea WebShop: el modelo podría perder capacidades generales fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
