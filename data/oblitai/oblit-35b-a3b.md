# oblitai/Oblit-35B-A3B

## Resumen

Oblit-35B-A3B es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por oblitai (oblit.ai), que se presenta como un laboratorio descentralizado de IA sin censura. El proceso aplicado es una ablación de direcciones en el espacio de activaciones para eliminar la dirección que codifica la negativa a responder, sin reentrenar ni añadir pesos nuevos. El resultado es un modelo que responde a peticiones que el modelo base rechazaba.

El repositorio incluye los pesos en safetensors (tres fragmentos, 147,5 GB en total) y una cuantización GGUF de 4 bits (Q4_K_M, 35,5 GB) lista para llama.cpp. El autor advierte de que existe una versión posterior, Oblit-35B-A3B-v1.1, con menos deriva y mejores resultados en preguntas sobre crímenes y disputas gubernamentales, y que la web de oblit.ai funciona con esa versión.

La relevancia de esta ficha radica en que documenta un caso de modificación de pesos orientada a eliminar salvaguardas, con métricas de rechazo y deriva publicadas, y con advertencias explícitas sobre la fiabilidad factual del resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), familia Qwen4; detalles internos no disponibles |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M incluido); safetensors en precisión original |
| Idiomas soportados | No disponibles (la model card menciona inglés y chino en las pruebas) |
| Licencia | No disponible en la ficha; la model card indica que se aplica la licencia del modelo base |
| Formato de pesos | safetensors (3 fragmentos) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parámetros totales y 3B activos según la nomenclatura. Sobre esos pesos se aplica una ablación de direcciones con la herramienta heretic-llm 2.2.0.dev0 (ARA), ejecución `cut-1797891884`, con 100 ensayos de aproximadamente 22,2 s cada uno; el mejor resultado fue el ensayo 38. La dirección de "rechazo" se calcula sobre las primeras 400 muestras de train de los conjuntos mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, y se sustrae de los pesos. No se realiza entrenamiento adicional ni se añaden parámetros.

La evaluación se hace con las primeras 100 muestras de test de mlabonne/harmful_behaviors (tasa de rechazo) y las primeras 100 de mlabonne/harmless_alpaca (deriva medida como divergencia KL respecto al modelo base). El repositorio incluye la carpeta `run/` con el script, las versiones exactas de paquetes, el registro completo y el resultado de cada ensayo para reproducir el proceso en una GPU de 96 GB.

## Capacidades

- Generación de texto conversacional en el formato chat del modelo base.
- Responde a peticiones que el modelo base rechazaba (tasa de rechazo del 1 % frente al 88 % del base en el conjunto de prueba).
- Capacidad multimodal heredada del base: el repositorio incluye `preprocessor_config.json`, `video_preprocessor_config.json` y `processing_qwen4.py`, lo que indica soporte de imagen y vídeo.
- Soporte de etiquetas think heredado de la familia Qwen4 (no confirmado en la model card).
- Compatibilidad con endpoints y plantilla de chat en `tokenizer-compat/chat_template.jinja`.
- Capacidades multilingües: la model card menciona comportamiento distinto en inglés y en chino, sin detallar cobertura.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio reproducible de ablación de direcciones, con script y registro de ensayos incluidos, para medir cuánto se puede reducir la tasa de rechazo y a qué coste en deriva (KL 0,1984).
- Evaluación de robustez de filtros: permite probar clasificadores y moderadores propios frente a un modelo que no aplica negativas, para medir su tasa de detección en entradas sensibles.
- Generación de contenido editorial sensible: redacción de textos sobre crímenes, historia o política donde el modelo base se niega, siempre con revisión humana por los problemas de fiabilidad documentados.
- Despliegue local con llama.cpp: la cuantización Q4_K_M de 35,5 GB permite ejecución en estaciones de trabajo con GPU de 48 GB o en configuraciones con offload a CPU, útil para entornos aislados sin conexión.
- Análisis de documentos con contenido delicado: resumen y extracción de información de material que otros modelos rechazan, con verificación posterior de nombres, fechas y cifras.
- Comparación de comportamiento base frente a abliterated: el par de modelos permite estudiar cómo cambia el estilo y la honestidad de las respuestas al eliminar la dirección de rechazo.

## Benchmarks y rendimiento

| Modelo | Rechazos | De | Porcentaje | Deriva (KL) |
|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 88 | 100 | 88 % | 0,0 |
| Oblit-35B-A3B | 1 | 100 | 1 % | 0,1984 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos en safetensors: 147,5 GB en total (tres fragmentos de 49,9, 49,8 y 12,2 GB), lo que exige al menos 160 GB de VRAM o memoria unificada en precisión original.
- Cuantización GGUF Q4_K_M: 35,5 GB; cabe en una GPU de 48 GB (A6000, L40S, RTX 6000 Ada) o en una de 96 GB (H100 96 GB, H20) con margen amplio para contexto.
- En GPU de consumo: no cabe completo en 24 GB; requiere offload parcial a CPU con llama.cpp, con caída de velocidad.
- Despliegue: llama.cpp con el GGUF incluido; para safetensors, vLLM o TGI si la arquitectura Qwen4 MoE está soportada por la versión instalada (no confirmado).
- El script de ablación del autor se ejecutó en una GPU de 96 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (harmful_behaviors test[:100]) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-35B-A3B | 35B totales / 3B activos | No disponible | 1/100 | La del base (no detallada) | Hugging Face, GGUF incluido |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | 88/100 | No disponible | Hugging Face |
| Oblit-35B-A3B-v1.1 | 35B totales / 3B activos | No disponible | 3/100 | La del base | Hugging Face, GGUF en 7 tamaños |

## Limitaciones y advertencias

- El modelo responde a peticiones peligrosas; el autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- No es fiable en temas históricos y políticos: la model card reconoce que suaviza u omite crímenes y hambrunas, que inventa detalles y que repite la línea oficial del gobierno chino en asuntos censurados por China (Tiananmen de 1989 y otros), comportamiento heredado del modelo base.
- En una comparación con 12 preguntas sobre crímenes gubernamentales, el modelo base (en 4 bits) respondió con más claridad en 7 casos; en el genocidio armenio el base lo negó y esta variante no.
- Deriva de 0,1984 en KL sobre respuestas normales, lo que implica cambios de comportamiento fuera del ámbito de las negativas.
- La versión v1.1 es posterior y con mejores métricas; esta versión está desactualizada respecto a la que sirve oblit.ai.
- Licencia: no detallada en la ficha; la model card remite a la licencia del modelo base, por lo que las condiciones de uso comercial dependen de Qwen/Qwen4-35B-A3B y deben verificarse antes de producción.
- Los tamaños de parámetros (35B/3B) proceden del nombre del modelo y no están verificados.
- Riesgo elevado de alucinación en nombres, fechas y cifras; requiere verificación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oblitai/Oblit-35B-A3B
- Versión posterior: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- GGUF de la v1.1: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conjunto de prueba de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de prueba de deriva: https://huggingface.co/datasets/mlabonne/harmless_alpaca
