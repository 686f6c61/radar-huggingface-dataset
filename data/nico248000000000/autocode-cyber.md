# nico248000000000/autocode-cyber

## Resumen

autocode-cyber es un ajuste fino supervisado del modelo openbmb/MiniCPM5-2B, desarrollado por el usuario nico248000000000 y publicado bajo licencia Apache 2.0. Su propósito no es la generación de código generalista, sino la revisión defensiva de código en un contexto educativo: dado un ejemplo de aula (habitualmente Java) junto con una pregunta de revisión concreta, el modelo devuelve una evaluación breve en formato JSON con un estado (`finding`, `no_finding` o `insufficient_context`), una lista de identificadores de reglas y una recomendación.

El modelo parte de un transformer denso de 2.516.756.480 parámetros (unos 2,5 mil millones) y se distribuye en tres artefactos derivados de un único checkpoint: pesos fusionados en BF16 (5,03 GB), una cuantización Q4_K_M en GGUF (1,56 GB) y un adaptador LoRA (8,62 MB). Está etiquetado únicamente para inglés y se entrenó con `enable_thinking=False`, es decir, sin modo de razonamiento explícito.

Su relevancia es acotada y experimental: es una publicación de investigación que prioriza el reconocimiento de la reparación de referencia tanto como la detección del defecto, y que documenta con honestidad métricas modestas y una transferencia pobre del umbral de decisión a ejemplos nuevos. No es un modelo de producción para auditoría de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de openbmb/MiniCPM5-2B), ajuste fino supervisado con LoRA |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados), Q4_K_M (GGUF); el adaptador LoRA se aplica sobre la base original |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado), GGUF (Q4_K_M), adaptador PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint openbmb/MiniCPM5-2B (revisión 42433e90dad95123ab87729fd7011e7110629556), un transformer denso de aproximadamente 2,5 mil millones de parámetros. El ajuste se realizó mediante LoRA, y los artefactos publicados (pesos fusionados y GGUF) ya incorporan la adaptación; aplicar el adaptador sobre los pesos fusionados duplicaría la actualización. La carga se hace con `trust_remote_code=False` y `use_safetensors=True`.

El entrenamiento se estructuró como pares de ejemplos de aula emparejados con su reparación de referencia, de modo que el modelo aprende a distinguir entre el defecto original y la corrección. La interfaz se define mediante un mensaje de sistema y una plantilla de chat incluidas en el repositorio; la entrada del usuario es un JSON con los campos `kind`, `checks` y `files`, y el texto fuente se trata como entrada inerte. Se usó `enable_thinking=False` durante el entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO; el conjunto de datos de aula está enlazado como dataset separado.

## Capacidades

- Generación de evaluaciones de revisión de código en formato JSON con los estados `finding`, `no_finding` e `insufficient_context`.
- Detección de patrones asociados a debilidades de seguridad (CWE), con evaluación específica documentada para CWE-129 y CWE-477.
- Reconocimiento de reparaciones de referencia, no solo de defectos: el modelo puntúa tanto el ejemplo original como su corrección.
- Puntuación por diferencia de log-verosimilitudes entre los prefijos `finding` y `no_finding`, útil para ranking y umbralización.
- Salida estructurada validable campo a campo (estado, `rule_ids`, `summary`, `recommendation`).
- Capacidad de abstención declarada mediante el estado `insufficient_context`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento (thinking): desactivado explícitamente en entrenamiento.
- Visión y audio: no disponible.

## Casos de uso

- Docencia de revisión de código defensiva: el modelo devuelve una evaluación JSON breve sobre un ejemplo de aula y su reparación, lo que permite construir ejercicios supervisados donde el alumno compara su análisis con la salida del modelo.
- Etiquetado asistido de pares defecto/reparación: la puntuación por prefijos permite ordenar candidatos por probabilidad de hallazgo y priorizar la revisión humana en lugar de sustituirla.
- Experimentos de investigación sobre umbralización: el repositorio documenta el cutoff (2,28081) y las curvas ROC parciales, lo que lo hace útil para estudiar la transferencia de umbrales entre conjuntos de datos.
- Clasificación de debilidades CWE en material educativo: con resultados documentados en CWE-129 (ROC AUC 0,840) y CWE-477 (0,531), sirve para analizar qué familias de defectos reconoce mejor un modelo pequeño.
- Evaluación de técnicas de ajuste fino con LoRA: al publicar adaptador, pesos fusionados y GGUF del mismo checkpoint, permite reproducir y comparar el efecto de la cuantización en un pipeline de revisión.
- Prototipado de asistentes de revisión con salida estructurada: la plantilla de chat y el esquema JSON permiten integrarlo en un servicio que valide los campos de forma independiente y derive a revisión humana los casos dudosos.
- Despliegue local ligero: la versión Q4_K_M de 1,56 GB permite ejecutar experimentos en hardware de consumo mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

Los datos publicados miden el ranking por prefijos, no la generación libre ni la precisión del GGUF. La selección se hizo sobre 60 pares Java de enseñanza y la comprobación separada sobre 18 pares distintos.

| Evaluación | Originales marcados | Reparaciones marcadas por error | Ambas etiquetas correctas | ROC AUC |
|---|---:|---:|---:|---:|
| Selección · 60 pares | 28 / 60 | 6 / 60 | 25 / 60 | 0,761 |
| Comprobación separada · 18 pares | 14 / 18 | 8 / 18 | 6 / 18 | 0,710 |
| ↳ CWE-129 | 9 / 10 | 4 / 10 | 5 / 10 | 0,840 |
| ↳ CWE-477 | 5 / 8 | 4 / 8 | 1 / 8 | 0,531 |

El modelo seleccionado obtuvo 0,333 en la medida parcial normalizada (área ROC parcial sobre el primer 10 % de falsos positivos). En 15 de 18 pares el original puntuó por encima de su reparación, pero solo 6 pares quedaron en lados opuestos del umbral en la dirección correcta, lo que indica una transferencia deficiente del cutoff, especialmente en CWE-477. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 5,03 GB de pesos más memoria de caché y contexto; en la práctica, entre 6 y 8 GB según longitud de contexto y backend.
- VRAM estimada con Q4_K_M: aproximadamente 1,56 GB de pesos; el consumo total depende del contexto y del runtime.
- Adaptador LoRA: 8,62 MB adicionales sobre la base MiniCPM5-2B en BF16.
- GPU recomendadas: A100 o H100 para experimentos por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16; GPUs de 8 GB o menos son suficientes con la cuantización Q4_K_M.
- Cabe en GPU de consumo: sí, tanto la versión Q4_K_M como la BF16 en tarjetas de 8-12 GB o superiores.
- Opciones de despliegue: Transformers (pesos fusionados o base más PEFT), llama.cpp u Ollama (GGUF Q4_K_M), y text-generation-inference según las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autocode-cyber | 2,52 B | no disponible | Revisión de código defensiva educativa (CWE) | Apache 2.0 | Hugging Face (BF16, GGUF, LoRA) |
| openbmb/MiniCPM5-2B (base) | ~2,5 B | no disponible | Modelo generalista de texto | no disponible en la información | Hugging Face |
| Alternativas de revisión de código del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Publicación de investigación: el propio autor indica que es un research release y que la revisión humana es imprescindible para cualquier conclusión.
- Transferencia de umbral deficiente: el cutoff fijado en los 60 pares de selección no se trasladó bien a los 18 pares de comprobación, con un rendimiento especialmente bajo en CWE-477 (ROC AUC 0,531).
- Solo inglés: no hay soporte documentado de otros idiomas.
- Riesgo de alucinación: la generación libre puede inventar explicaciones o devolver JSON malformado; el esquema debe validarse campo a campo.
- Confusión entre contextos: el estado `insufficient_context` y el JSON inválido deben mantenerse separados de una etiqueta negativa, algo que el modelo no garantiza por sí mismo.
- Las métricas publicadas miden ranking de prefijos, no explicaciones libres, abstenciones ni precisión del GGUF; no hay evidencia publicada del rendimiento del formato cuantizado.
- No hay datos sobre sesgos conocidos, longitud de contexto ni composición completa del dataset de entrenamiento.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías de idoneidad para auditoría de seguridad real.
- No aplicar el adaptador LoRA sobre los pesos fusionados: duplicaría la actualización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nico248000000000/autocode-cyber
- GGUF Q4_K_M: https://huggingface.co/nico248000000000/autocode-cyber/resolve/main/gguf/autocode-cyber-Q4_K_M.gguf
- Adaptador LoRA: https://huggingface.co/nico248000000000/autocode-cyber/tree/main/lora
- Dataset de aula: https://huggingface.co/datasets/nico248000000000/cybersecurity
- Checksums SHA256: https://huggingface.co/nico248000000000/autocode-cyber/blob/main/SHA256SUMS
- System prompt: https://huggingface.co/nico248000000000/autocode-cyber/blob/main/system_prompt.txt
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
