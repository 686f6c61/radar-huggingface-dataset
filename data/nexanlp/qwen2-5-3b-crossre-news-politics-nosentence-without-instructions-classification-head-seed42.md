# NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42

## Resumen
Modelo de clasificación de relaciones (relation extraction) obtenido mediante ajuste fino completo de Qwen/Qwen2.5-3B-Instruct sobre el dataset fahmidiqbal/crossre_without_instructions_news-politics, con semilla 42. Lo publica el usuario NexaNLP en el Hub de Hugging Face y su propósito concreto es la tarea CrossRE, es decir, la identificación y clasificación de relaciones entre entidades en textos de dominio periodístico y político. La variante corresponde al modo "without_instruction" y sin prefijo "Sentence:" en la entrada, según indica la model card.

El modelo parte de la arquitectura Qwen2 de 3.085.948.928 parámetros activos totales y se distribuye en formato safetensors con un tamaño de repositorio de 6,2 GB. La model card menciona que se guardan diez condiciones de evaluación en el directorio evaluation/ y que el ajuste es completo (full fine-tuning), no LoRA ni adaptadores.

Su relevancia es acotada pero específica: sirve como punto de partida reproducible (semilla fija 42) para experimentos de extracción de relaciones sobre noticias y política, dentro de una familia de variantes que los autores comparan bajo distintas condiciones de entrada y evaluación. El modelo no tiene descargas ni "likes" en el momento de la consulta y no publica licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen2 (modelo base Qwen/Qwen2.5-3B-Instruct), con cabeza de clasificación para CrossRE |
| Parametros totales | 3.085.948.928 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del base Qwen2.5-3B-Instruct es de 32.768 tokens, no declarada en esta ficha) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repositorio: 6,2 GB) |

## Arquitectura y entrenamiento
El modelo hereda el backbone de Qwen/Qwen2.5-3B-Instruct, un transformer denso de aproximadamente 3.086 millones de parámetros, y le añade (o sustituye la cabeza generativa por) una cabeza de clasificación orientada a CrossRE. El procedimiento indicado es full fine-tuning, sin cuantización ni adaptadores de bajo rango, sobre el dataset fahmidiqbal/crossre_without_instructions_news-politics, que aporta ejemplos etiquetados de relaciones entre entidades en el dominio de noticias sobre política.

La entrada se construye en el formato "sin instrucciones" y sin el prefijo "Sentence:", que en otras variantes de la misma serie sí se antepone al texto. La model card no documenta el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicó RLHF, DPO o algún ajuste posterior sobre la base instruct. Tampoco describe innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La reproducibilidad se fija con semilla 42 y se califican diez condiciones de evaluación cuyos artefactos se almacenan en el directorio evaluation/ del repositorio.

## Capacidades
- Clasificación de relaciones (relation extraction) sobre textos periodísticos y políticos, en el formato de entrada "without instruction" y sin prefijo "Sentence:".
- Razonamiento lingüístico heredado de Qwen2.5-3B-Instruct, aunque orientado aquí a la salida esperada por la cabeza de clasificación.
- Capacidad multilingüe potencial por herencia del modelo base, no documentada específicamente para este ajuste.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente en esta ficha.
- No se documenta modo "thinking" ni etiquetas think en la model card.
- No se documentan capacidades de visión ni de audio.

## Casos de uso
- Extracción de relaciones en noticias financieras y políticas: dado un artículo, una pareja de entidades y su contexto, el modelo asigna la relación pertinente; encaja por su ajuste específico sobre CrossRE en este dominio.
- Enriquecimiento de bases de conocimiento periodísticas: alimentar un pipeline que extraiga relaciones (organización-persona, persona-cargo, país-evento) de forma masiva y construya grafos de entidades con trazabilidad al artículo original.
- Análisis de medios a escala: procesar cohortes de artículos históricos o de actualidad para cuantificar coocurrencias y relaciones entre actores políticos, aprovechando la semilla fija para comparar resultados entre experimentos reproducibles.
- Investigación académica en CrossRE: usar la variante "without instruction" y su semilla 42 como baseline reproducible frente a otras condiciones que sí incluyen instrucciones o el prefijo "Sentence:".
- Estrategia de contenido y monitorización de temas: clasificar automáticamente relaciones entre partidos, cargos y regiones para construir paneles de seguimiento de narrativas políticas.
- Benchmarking interno de modelos de extracción: emplear las diez condiciones de evaluación guardadas en evaluation/ como conjunto de referencia para medir el impacto de cambios en prompts o preprocessing antes de escalar a modelos mayores.
- Preetiquetado de corpus para anotación humana: generar candidatos de relación que un anotador revisa, reduciendo el tiempo de revisión en corpus de noticias políticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: en torno a 6,2 GB únicamente para pesos, más overhead de activaciones; el tamaño del repositorio (6,2 GB) coincide con esa cifra.
- En cuantización de 8 bits: aproximadamente 3,1 GB de pesos; en 4 bits: aproximadamente 1,6 GB, aunque esta ficha no publica checkpoints cuantizados.
- GPU recomendadas para uso cómodo en fp16: NVIDIA A100 40GB, H100, L40S o cualquier GPU con 16 GB o más (RTX 4080/4090, RTX A5000).
- En GPU de consumo: cabe en GPUs de 8-12 GB con cuantización (RTX 3060/4060/3070/4070), y en GPUs de 16 GB o más en fp16.
- Opciones de despliegue: el repositorio solo incluye pesos safetensors; para servidores de alto rendimiento puede usarse vLLM o TGI si se gestiona la cabeza de clasificación como pipeline de sequence classification; llama.cpp u Ollama solo son viables si se convierten los pesos a GGUF, cosa no documentada.
- Latencia y throughput: no disponibles; dependen del tamaño de entrada (contexto de pares de entidades en CrossRE) y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42 | 3.086 M | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) | Ajuste completo para CrossRE, semilla 42, sin instrucciones ni prefijo "Sentence:" |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3.086 M | 32.768 tokens (según documentación base, no declarada en esta ficha) | licencia Qwen2.5 (según base; no verificada en esta ficha) | Hugging Face | Modelo generalista instruct; necesita prompts específicos para clasificación de relaciones |
| Otras variantes de la serie NexaNLP CrossRE (con instrucciones o prefijo "Sentence:") | 3.086 M | no disponible | no disponible | Hugging Face (presumiblemente en el mismo espacio de nombres) | Misma base y dataset con condiciones de entrada distintas; comparables directamente frente a las diez condiciones de evaluation/ |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias
- Licencia no declarada en el Hub: el autor remite a la licencia del modelo base (Qwen/Qwen2.5-3B-Instruct) y recomienda seguirla; debe verificarse antes de uso comercial.
- Idiomas no declarados: aunque el base es multilingüe, el ajuste se ha realizado sobre un dataset de noticias políticas, presumiblemente en inglés, y su rendimiento fuera de ese dominio o idioma no está medido.
- Riesgo de alucinación heredado del backbone generativo, aunque la salida en tareas de clasificación está restringida al conjunto de etiquetas de CrossRE.
- Sesgos potenciales derivados de la anotación del dataset fahmidiqbal/crossre_without_instructions_news-politics y de la cobertura de fuentes periodísticas utilizadas.
- Dependencia del formato de entrada: la variante "nosentence-without-instructions" espera una cadena concreta sin prefijo "Sentence:" ni instrucciones; alterar ese formato puede degradar los resultados como se observa en las demás condiciones de evaluación.
- Tamaño del artefacto (6,2 GB) y ajuste completo: el modelo ocupa más espacio que un LoRA y no es directamente compatible con herramientas que esperen solo un adaptador.
- Sin métricas publicadas ni pipeline declarado en el Hub: se deben reproducir las evaluaciones del directorio evaluation/ para conocer el rendimiento real.
- Repositorio recién creado (24 de diciembre de 2026) con 0 descargas y 0 likes: ausencia de validación externa y de reportes de terceros.
- El resultado de la búsqueda web recuperado (un artículo sobre limpieza de teléfonos) no guarda relación con el modelo y no se usa como fuente.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Directorio de evaluación mencionado en la model card: evaluation/ dentro del repositorio del modelo
