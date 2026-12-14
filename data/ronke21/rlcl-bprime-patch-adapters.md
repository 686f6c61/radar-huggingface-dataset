# ronke21/rlcl-bprime-patch-adapters

## Resumen

`ronke21/rlcl-bprime-patch-adapters` es un conjunto de adaptadores PEFT (LoRA) publicado por el usuario ronke21 sobre el modelo base `ronke21/rlcl-Qwen2.5-3B-Instruct-asdiv-s123`, que a su vez deriva de Qwen2.5-3B-Instruct. El nombre sugiere un trabajo de investigación sobre "RLCL" (probablemente *reinforcement learning with continual learning* o una variante de regularización contra el olvido catastrófico) y "bprime-patch", es decir, adaptadores diseñados para parchear el comportamiento del modelo base y mitigar el olvido de capacidades previas.

El repositorio es un artefacto de investigación: no incluye pipeline declarado, licencia, idiomas ni model card pública más allá de los metadatos de Hugging Face, y el acceso está restringido (gated). Su relevancia es limitada para producción y alta para quien esté estudiando técnicas de *patching* de adaptadores sobre modelos pequeños orientados a instrucciones.

Dado que el modelo base es Qwen2.5-3B-Instruct, las capacidades heredadas (razonamiento, código, instrucciones multilingües, contexto de 32 768 tokens) son las de esa familia, pero los adaptadores añaden una capa de comportamiento específica que no está documentada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible para los adaptadores; el modelo base Qwen2.5-3B-Instruct tiene ~3,09 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el base Qwen2.5-3B-Instruct soporta 32 768 tokens (hasta 131 072 con YaRN) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantización depende del pipeline de carga) |
| Idiomas soportados | No disponibles en la ficha; el base Qwen2.5 cubre inglés, chino y multitud de idiomas, incluido el español |
| Licencia | No disponible (acceso restringido en Hugging Face) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA empaquetados con la librería `peft`, pensados para aplicarse sobre el checkpoint `ronke21/rlcl-Qwen2.5-3B-Instruct-asdiv-s123`. No se publican detalles sobre el rango de las matrices LoRA, los módulos objetivo, el dataset de entrenamiento, el número de tokens vistos ni la receta de optimización. El nombre "rlcl" y "bprime-patch" apunta a un experimento de *continual learning* con parcheo selectivo de pesos para contrarrestar el olvido catastrófico tras un ajuste fino previo, pero no hay documentación que lo confirme.

No se dispone de información sobre RLHF, DPO ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Cualquier afirmación al respecto sería especulativa.

## Capacidades

- Heredadas del base Qwen2.5-3B-Instruct: generación de texto, razonamiento, matemáticas básicas, generación de código en múltiples lenguajes y seguimiento de instrucciones.
- Soporte de tool calling / function calling: sí en el base Qwen2.5; no confirmado tras la aplicación de los adaptadores.
- Razonamiento multi-paso y uso como agente: posible en el base; el efecto del *patching* sobre estas capacidades no está documentado.
- Capacidades multilingües: el base cubre decenas de idiomas; la ficha no declara idiomas para el artefacto.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- El propósito declarado del artefacto (según tags) es mitigar el olvido de capacidades previas mediante parcheo de adaptadores, no añadir nuevas capacidades.

## Casos de uso

- Investigación en *continual learning*: cargar el adaptador sobre el base para reproducir experimentos de olvido catastrófico y evaluar la eficacia del parcheo con benchmarks como MMLU o GSM8K antes y después.
- Estudio de PEFT y LoRA: analizar la estructura de los safetensors publicados (rango, módulos, delta de pesos) para comparar con otras recetas de adaptación sobre Qwen2.5-3B.
- Evaluación de regresiones: usar el modelo parcheado como sujeto de pruebas para medir si el ajuste previo (`asdiv-s123`, probablemente matemáticas de primaria) degradó capacidades generales.
- Reproducibilidad académica: servir como artefacto citable en publicaciones sobre mitigación de olvido en modelos pequeños.
- Prototipado interno con acceso restringido: desplegar con `peft` + `transformers` en una GPU de 8-16 GB para tareas de instrucciones en español, siempre que se acepte la cláusula de acceso.
- Base para *merging* de adaptadores: combinar estos LoRA con otros adaptadores sobre el mismo base mediante técnicas como TIES o DARE para explorar sinergias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el base Qwen2.5-3B-Instruct en fp16 ocupa ~6,2 GB; en 8 bits ~3,5 GB; en 4 bits ~2 GB. Los adaptadores LoRA añaden una fracción pequeña (el repo ocupa 2,2 GB, pero parte corresponde a múltiples checkpoints o estados del adaptador).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4 para fp16; A100/H100 solo si se necesita alto throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en cuantización 8 bits, y en 6 GB en 4 bits.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador con `PeftModel.from_pretrained`), vLLM (soporte de LoRA), TGI, llama.cpp/Ollama solo si se fusionan y convierten los pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-bprime-patch-adapters | ~3B (adaptadores sobre Qwen2.5-3B) | No disponible (base: 32k) | No disponible | Gated |
| Qwen2.5-3B-Instruct | 3,09B | 32 768 (131 072 con YaRN) | Apache 2.0 | Pública |
| Llama-3.2-3B-Instruct | 3,21B | 131 072 | Llama 3.2 Community | Pública |
| Phi-3.5-mini-instruct | 3,8B | 131 072 | MIT | Pública |

El artefacto no es directamente comparable en rendimiento porque no publica métricas; su interés es metodológico, no competitivo.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede impedir su uso en pipelines automatizados o en entornos sin cuenta.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del base (Apache 2.0 en Qwen2.5-3B-Instruct, pero los adaptadores pueden tener términos distintos).
- Riesgo de alucinación: heredado del base Qwen2.5-3B, acentuado si el ajuste previo (`asdiv-s123`) sobreespecializó el modelo en matemáticas de primaria.
- El *patching* con LoRA puede degradar capacidades no evaluadas; sin benchmarks publicados no hay garantía de que el parcheo no introduzca regresiones.
- Sin garantías de soporte ni mantenimiento: 0 descargas y 1 like en el momento de la consulta indican un artefacto de investigación sin comunidad.
- No apto para producción sin una evaluación propia exhaustiva en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-bprime-patch-adapters
- Modelo base del adaptador: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-asdiv-s123
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
