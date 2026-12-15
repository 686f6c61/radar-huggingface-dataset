# rohansheth/inkling2-looped-lens-phase2

## Resumen

Inkling 2 Mini looped-lens probes (Looped Lens Challenge, Phase 2) es un conjunto de pesos publicado por el usuario `rohansheth` en Hugging Face. No se trata de un modelo de lenguaje completo, sino de una lente de solo lectura ("read-only lens") diseñada para inspeccionar los estados internos del modelo base `thinkingmachines/Inkling-2-Mini`. El repositorio contiene un único archivo de pesos, `probes_s1.safetensors`, con sondas MLP por visita que mapean estados cacheados en la posición de lectura a través de RMSNorm, una capa lineal, GELU y otra capa lineal, aplicando después la normalización final y el unembedding del propio modelo.

Las sondas se dividen en dos familias: `a.v{24,29,36}.*`, que reciben como entrada `h`, `block 1` y `block 2` y se entrenaron hacia el intermedio en prompts de la Fase 1; y `b.v{40,46,47}.*`, que reciben `h` y los bloques 1 a 3 y se entrenaron sobre 9.000 estados recogidos con NDIF. El repositorio ocupa aproximadamente 0,1 GB y no incluye información sobre licencia, idiomas ni pipeline.

Su relevancia es acotada pero específica: se trata de una contribución a un desafío de interpretabilidad ("Looped Lens Challenge") que permite a investigadores analizar representaciones internas de un modelo concreto sin modificar sus pesos. No es un artefacto desplegable para inferencia generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas MLP (RMSNorm -> Linear -> GELU -> Linear) sobre estados cacheados de `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`probes_s1.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es un transformer ni un modelo generativo, sino un conjunto de sondas de interpretabilidad. Cada sonda es un MLP de dos capas (Linear -> GELU -> Linear) precedido de RMSNorm, que toma estados cacheados en la posición de lectura del modelo base `Inkling-2-Mini` y los proyecta a través de la normalización final y el unembedding del propio modelo para producir predicciones en el espacio de vocabulario. Las sondas están organizadas por "visita" y por bloque de origen de los estados.

El entrenamiento se divide en dos grupos. Las sondas `a.v{24,29,36}.*` usan como entrada `h`, `block 1` y `block 2`, y se entrenaron hacia el intermedio (intermediate) sobre prompts de la Fase 1 del desafío. Las sondas `b.v{40,46,47}.*` usan `h` y los bloques 1 a 3, y se entrenaron sobre 9.000 estados recogidos mediante NDIF (National Deep Inference Fabric). No se detallan hiperparámetros, función de pérdida, número de épocas ni composición del dataset más allá de esa cifra.

## Capacidades

- Inspección de estados internos: extrae representaciones cacheadas (`h` y `block_states`) del modelo base `thinkingmachines/Inkling-2-Mini` en la posición de lectura.
- Proyección al espacio de vocabulario: aplica la normalización final y el unembedding del modelo base para interpretar los estados como distribuciones sobre tokens.
- Sondas por visita y por bloque: cubre las visitas 24, 29 y 36 (familia `a`) y 40, 46 y 47 (familia `b`), con distinto número de bloques de entrada.
- Solo lectura: no modifica los pesos del modelo base ni interviene en su inferencia.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni agentes, ni capacidades multilingües propias.

## Casos de uso

- Investigación en interpretabilidad mecanística: usar las sondas para leer qué representaciones intermedias codifica `Inkling-2-Mini` en visitas concretas y comparar la evolución entre visitas 24, 29, 36, 40, 46 y 47.
- Análisis de "looped" transformers: estudiar cómo se reutilizan bloques en modelos con capas repetidas, comparando las sondas de la familia `a` (hasta bloque 2) con las de la familia `b` (hasta bloque 3).
- Validación de hipótesis sobre estados intermedios: proyectar estados cacheados al espacio de vocabulario para comprobar si una representación concreta contiene información predictiva sobre el siguiente token.
- Reproducción de experimentos del Looped Lens Challenge: cargar `probes_s1.safetensors` y evaluar sobre los prompts de la Fase 1 o sobre los 9.000 estados NDIF según la familia de sonda.
- Diagnóstico de modelos: detectar en qué visitas y bloques se concentra la información relevante para una predicción, útil para depurar arquitecturas con pesos compartidos.
- Docencia y formación: ilustrar técnicas de probing lineal/MLP sobre modelos reales con un artefacto ligero (0,1 GB) que no requiere entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,1 GB, por lo que los pesos de las sondas caben holgadamente en cualquier GPU consumer, pero la inferencia requiere cargar además el modelo base `thinkingmachines/Inkling-2-Mini`, cuyos requisitos no se especifican.
- GPU recomendadas: no disponible; depende del modelo base sobre el que se aplican las sondas.
- Cabe en GPU consumer: los pesos de las sondas sí; el modelo base no se detalla.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch o frameworks compatibles; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros repositorios de sondas de interpretabilidad comparables para `Inkling-2-Mini` ni para modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para tareas de inferencia generativa, chat, código o razonamiento.
- Dependencia estricta del modelo base: las sondas solo son válidas para `thinkingmachines/Inkling-2-Mini`; aplicarlas a otro modelo carece de sentido.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin garantías legales claras.
- Sesgos: no disponibles; al heredar representaciones del modelo base, podría reflejar sus sesgos, pero no se documenta.
- Riesgo de alucinación: no aplica como modelo generativo, pero las proyecciones al espacio de vocabulario pueden malinterpretarse si se leen como predicciones fiables.
- Documentación mínima: la model card es breve y no detalla hiperparámetros, métricas de entrenamiento ni criterios de selección de visitas y bloques.
- Cero descargas y cero likes en el momento de la consulta: artefacto de nicho sin validación comunitaria visible.
- Fecha de creación futura (2026-12-15) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/rohansheth/inkling2-looped-lens-phase2
- Modelo base referenciado: `thinkingmachines/Inkling-2-Mini` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
