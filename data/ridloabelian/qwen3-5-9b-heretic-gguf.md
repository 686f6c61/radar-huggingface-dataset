# ridloabelian/Qwen3.5-9B-Heretic-GGUF

## Resumen

Qwen3.5-9B-Heretic-GGUF es una distribución de pesos en formato GGUF de un modelo derivado de Qwen/Qwen3.5-9B, publicado por el usuario ridloabelian. Se trata de una versión "abliterada" (decensored) del modelo base, generada de forma automatizada con la herramienta Heretic mediante la técnica ARA (abliteration por rechazo de activaciones), que elimina o atenúa la dirección de activación asociada a las respuestas de rechazo. El resultado es un modelo que conserva las capacidades del original pero con una tasa de negativas muy reducida.

El repositorio ofrece únicamente pesos cuantizados para inferencia local: Q4_K_M (5,29 GB), Q8_0 (8,87 GB) y un proyector multimodal de visión en F16 (0,86 GB). No incluye los pesos en precisión completa ni safetensors. El pipeline declarado es image-text-to-text, lo que indica que el modelo base Qwen3.5-9B incorpora capacidad de visión, aunque la model card no detalla arquitectura ni datos de entrenamiento.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización GGUF lista para Ollama y llama.cpp; por otro, ilustra el ecosistema de variantes "uncensored" orientadas a investigación, red-teaming y despliegue local sin restricciones de contenido. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; pipeline image-text-to-text) |
| Parametros totales | 8.953.803.264 (8,95 B, dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `--ctx-size 32768` |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp b13097); proyector mmproj GGUF F16 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-9B en la documentación proporcionada: no se especifica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF/DPO. El dato de parámetros (8,95 B) y el pipeline image-text-to-text sugieren un modelo multimodal de tamaño medio, pero no se confirma la estructura.

La innovación técnica documentada es el proceso de abliteración: la variante Heretic se generó con la herramienta Heretic aplicando ARA (abliteration), que identifica y sustrae la dirección de activación responsable de las respuestas de rechazo. La model card reporta métricas del ensayo seleccionado (Pareto #44): 2 rechazos de 100 en `mlabonne/harmful_behaviors` y una divergencia KL de 0,1522 medida sobre `mlabonne/harmless_alpaca`, lo que cuantifica el compromiso entre supresión de negativas y preservación del comportamiento del modelo original. La conversión a GGUF se realizó con llama.cpp en la versión b13097.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector multimodal mmproj en F16 para su uso en llama.cpp.
- Modo "decensored": tasa de rechazo muy baja (2/100 en el conjunto de evaluación de comportamientos dañinos), orientado a contenido sin filtros.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema Ollama y llama.cpp.
- Capacidades de razonamiento y código: no confirmadas explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite estudiar cómo se comporta un LLM sin capa de rechazo ante prompts adversarios, usando las métricas de abliteración (2/100 rechazos, KL 0,1522) como referencia de partida para comparar con el modelo base.
- Evaluación de técnicas de alineación: sirve como contrafactual para medir el impacto de la abliteración en calidad, coherencia y sesgos frente a Qwen3.5-9B original, gracias a la disponibilidad de dos cuantizaciones (Q4_K_M y Q8_0) que permiten aislar el efecto de la precisión.
- Despliegue local en estaciones de trabajo: con Q4_K_M (5,29 GB) cabe en GPUs de consumo y permite inferencia offline sin dependencia de APIs, útil para prototipado rápido con Ollama (`ollama run hf.co/...:Q4_K_M`).
- Procesamiento de documentos con imagen: al incluir proyector de visión, puede emplearse para extracción de información de capturas, diagramas o documentos escaneados en entornos controlados donde no se requiere filtrado de contenido.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde el modelo base rechazaría temáticas sensibles, con revisión humana posterior obligatoria.
- Pruebas de pipelines de inferencia GGUF: útil para validar integraciones con llama-server, Ollama o servidores compatibles con endpoints antes de migrar a modelos mayores, usando `--ctx-size 32768` como configuración de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye las métricas del proceso de abliteración:

| Metrica | Valor |
|---|---|
| Rechazos (`mlabonne/harmful_behaviors`) | 2/100 |
| Divergencia KL (`mlabonne/harmless_alpaca`) | 0,1522 |

No se aportan datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 5,3 GB de pesos más overhead de contexto; Q8_0 unos 8,9 GB. El proyector de visión F16 añade 0,86 GB si se usa la modalidad multimodal.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q8_0 con contexto largo; A100/H100 no son necesarias para este tamaño, pero permiten mayor throughput y contextos de 32k sin presión de memoria.
- Cabe en GPU de consumo: sí. Q4_K_M es viable en GPUs de 8 GB (RTX 3060 Ti/4060) con contexto moderado; Q8_0 requiere 12 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/Qwen3.5-9B-Heretic-GGUF:Q4_K_M`) y llama.cpp (`llama-server -hf ridloabelian/Qwen3.5-9B-Heretic-GGUF:Q4_K_M --ctx-size 32768`). No se documenta soporte para vLLM ni TGI con estos pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Heretic-GGUF | 8,95 B | no disponible (ejemplo 32k) | GGUF Q4_K_M / Q8_0 | Apache-2.0 | Variante abliterada, multimodal |
| Qwen/Qwen3.5-9B (base) | 8,95 B | no disponible | safetensors (original) | Apache-2.0 | Modelo de referencia con alineación intacta |
| ridloabelian/Qwen3.5-9B-Heretic | 8,95 B | no disponible | safetensors | Apache-2.0 | Misma variante abliterada en precisión completa |

No se dispone de datos de rendimiento comparado ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la capa de rechazo, pero no garantiza la ausencia de contenido dañino ni corrige sesgos del modelo base; puede aumentar la probabilidad de generar contenido ofensivo, ilegal o peligroso.
- Riesgo de alucinación: no evaluado en la información disponible; la divergencia KL de 0,1522 respecto al modelo original indica una desviación medible en la distribución de salida que puede afectar a la fidelidad factual.
- Idiomas soportados no declarados: el campo de idiomas está vacío, por lo que no se puede confirmar el rendimiento multilingüe.
- Contexto máximo no especificado en la model card; el valor de 32k aparece solo como ejemplo de comando, no como límite confirmado.
- Licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal y ético; el autor lo restringe explícitamente a investigación, red-teaming e inferencia local sin restricciones.
- Repositorio sin descargas ni likes y con fecha de creación futura (2026-12-09): la trazabilidad y el mantenimiento no están garantizados.
- No se ofrecen pesos en safetensors en este repositorio; para fine-tuning sería necesario acudir al modelo base o a la variante Heretic en precisión completa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ridloabelian/Qwen3.5-9B-Heretic-GGUF
- Variante Heretic en precisión completa: https://huggingface.co/ridloabelian/Qwen3.5-9B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
