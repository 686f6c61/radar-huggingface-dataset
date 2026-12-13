# wspbase/meristem-1.0.1-az-unofficial

## Resumen

Meristem 1.0.1-az-unofficial es un parche de pesos (weight-space programming) publicado por el usuario wspbase sobre SIBA Meristem 1.0.1, un fine-tune LoRA en azerí de Qwen2.5-3B-Instruct. No se trata de un modelo entrenado desde cero ni de un fine-tune convencional: es una edición directa de pesos que aplica deltas de bajo rango sobre los pesos del adaptador SIBA, sin entrenamiento, sin gradientes y sin datos nuevos. El objetivo declarado es corregir dos defectos del modelo original: las respuestas que se cortan a mitad de frase y el rendimiento aritmético inferior al del modelo base Qwen.

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso de 3.090 millones de parámetros con 36 capas, sobre el que SIBA añadió un LoRA de azerí. El parche conserva el LoRA MLP de SIBA (donde reside la capacidad en azerí), elimina el LoRA de atención (que elevaba la NLL en respuestas naturales) y modifica un puñado de neuronas concretas para atenuar la señal de fin de respuesta y una dirección de repetición. El resultado es un checkpoint completo en bf16 que se genera aplicando el parche con la herramienta `wspflow`.

Es relevante ahora porque ejemplifica una técnica emergente de edición de modelos sin reentrenamiento, con métricas pareadas sobre conjuntos de evaluación en azerí, y porque documenta de forma transparente qué tensores se tocan y por qué. Su alcance es, no obstante, muy acotado: un único idioma, un tamaño pequeño y una licencia heredada restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), 36 capas, parche de edición de pesos sobre LoRA |
| Parametros totales | 3.090 millones (3,09 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | bf16 (checkpoint generado); evaluado en 4-bit NF4; el modelo base admite GGUF y otras cuantizaciones |
| Idiomas soportados | azerí (az); prompt de sistema recomienda az, ru, en, tr |
| Licencia | qwen-research (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors (checkpoint HF completo tras `wspflow apply`); parche en formato propio wspflow |
| Tamano del repo | 0,1 GB (parche); checkpoint completo ~6 GB en bf16 |
| Tensores modificados | 108 tensores, todos en bloques MLP |
| Pesos alterados respecto a SIBA | ~340 M de 3,09 B (casi todos atención devuelta a valores de Qwen); ediciones de neuronas ~0,4 M |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con 36 capas, atención multi-cabeza con RoPE y bloques MLP con proyecciones gate/up/down. Sobre esa base, SIBA Meristem 1.0.1 añadió un LoRA de azerí en atención (q/k/v/o_proj) y en MLP (gate/up/down_proj) en las 36 capas. El parche de wspbase no entrena nada: parte de los pesos fusionados de SIBA y aplica ediciones deterministas.

Las ediciones se organizan en tres frentes. Primero, conserva el LoRA MLP de SIBA y descarta el LoRA de atención, devolviendo esos pesos a los valores originales de Qwen; según la model card, el LoRA de atención elevaba la NLL en respuestas naturales en azerí (2,601 frente a 2,067 solo con MLP) y perjudicaba la aritmética. Segundo, atenúa un 25 % la señal de "terminar la respuesta" en cuatro neuronas concretas de `layers.35.mlp.down_proj` (columnas 6704, 4803, 1487) y `layers.34.mlp.down_proj` (columna 9818), identificadas por atribución de logits como las que más empujaban hacia el token de fin. Tercero, elimina una dirección de repetición en `mlp.down_proj` de las capas 18, 21 y 24 (64 neuronas cada una) para compensar el bucle extra que introducen las respuestas más largas. Cada edición de neurona es una proyección de rango 1 sobre columnas seleccionadas, con alfa 0,25 para las neuronas de parada y 4 para las de repetición. El tokenizador, la plantilla de chat y el tamaño del modelo no cambian.

## Capacidades

- Generación de texto en azerí con respuestas más largas y completas que el modelo SIBA original (media de 41 palabras frente a 29).
- Aritmética básica en azerí, tanto en símbolos como en palabras, con mejora sustancial sobre SIBA (74,4 % frente a 45,9 % en símbolos).
- Respuesta a preguntas de cultura general, ciencia y lengua en azerí (AZ-Eval).
- Comprensión lectora y respuesta a preguntas de opción múltiple en azerí (azbench: lectura, exámenes, escuela).
- Conversación multi-turno heredada de Qwen2.5-3B-Instruct (plantilla de chat intacta).
- Capacidad multilingüe residual del modelo base (el prompt de sistema recomienda az, ru, en, tr), aunque no se evalúa en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en el parche; las capacidades del base Qwen2.5-3B-Instruct en esos aspectos no se verifican aquí.

## Casos de uso

- Asistencia conversacional en azerí: el parche reduce la probabilidad de cortar respuestas a mitad de frase (de 0,50 a 0,32) y alarga la media a 41 palabras, lo que lo hace más adecuado para chats de atención al usuario donde las respuestas truncadas rompen la experiencia.
- Tutoría de aritmética escolar en azerí: con un 74,4 % de acierto en operaciones simbólicas y un 26,3 % en palabras, puede usarse como apoyo para ejercicios básicos de primaria, siempre con supervisión humana.
- Práctica de lectura y exámenes tipo test en azerí: su rendimiento en azbench (40,3 % de media, por encima del azar del 25 %) permite generar ítems de práctica y explicar respuestas en lectura, exámenes y materia escolar.
- Generación de contenido divulgativo breve en azerí: para notas, resúmenes o publicaciones cortas donde se necesita un modelo ligero que quepa en una sola GPU consumer y responda en el idioma local.
- Evaluación comparativa de técnicas de edición de modelos: el parche sirve como caso de estudio reproducible para investigadores que quieran medir el efecto de editar neuronas de parada y direcciones de repetición sin reentrenar.
- Prototipado de asistentes multilingües para la región del Cáucaso: el prompt de sistema recomienda az, ru, en y tr, lo que permite experimentar con un único checkpoint pequeño en escenarios de atención al cliente de baja latencia.
- Filtrado y preprocesado de texto en azerí: para tareas de normalización o generación de variantes lingüísticas donde el modelo base ya era competente y el parche no degrada el rendimiento (azbench held-out sube ligeramente, +1,3 puntos).

## Benchmarks y rendimiento

Resultados de la model card, con decodificación greedy, bf16 en 4-bit NF4, comparación pareada sobre los mismos ítems:

| Benchmark | Qwen2.5-3B-Instruct | SIBA 1.0.1 | Parche | Parche − SIBA |
|---|---:|---:|---:|---:|
| AZ-Eval (1.006 ítems) | 6,96 % | 6,16 % | 9,54 % | +3,4 ± 0,7 |
| Aritmética, símbolos | 54,7 % | 45,9 % | 74,4 % | +28,4 ± 2,7 |
| Aritmética, palabras | 23,4 % | 10,9 % | 26,3 % | +15,3 ± 2,2 |
| azbench, 1.416 held-out | — | 38,2 % | 39,5 % | +1,3 ± 0,9 |
| azbench, 2.148 totales | 39,4 % | 38,7 % | 40,3 % | +1,6 ± 0,7 |

Desglose por categoría en AZ-Eval: matemáticas 4,5 % → 10,2 %, ciencia 12,8 % → 19,0 %, lengua 4,7 % → 7,1 %; historia y cultura se mantienen cerca de 0 %. En azbench por secciones, el parche obtiene lectura 42,9 %, exámenes 38,7 % y escuela 39,4 %, frente a SIBA 1.0.1 en esta ejecución (41,2 %, 38,1 %, 36,7 %). La línea base "siempre la respuesta más común" rinde 27,9 % en lectura, 26,3 % en exámenes y 42,7 % en escuela, lo que contextualiza el margen real sobre el azar en la sección escolar.

## Requisitos de hardware

- VRAM estimada: ~6 GB en bf16 para el checkpoint completo; ~2 GB en 4-bit NF4 (configuración usada en la evaluación).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) para bf16; A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en 4-bit incluso en tarjetas de 4-6 GB; en bf16 requiere ~6-8 GB.
- Opciones de despliegue: `wspflow apply` genera un checkpoint HF estándar que puede servirse con transformers, vLLM o TGI; llama.cpp y Ollama requieren conversión a GGUF del checkpoint resultante (no documentada en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Azerí (azbench) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen2.5-3B-Instruct | 3,09 B | no disponible aquí | 39,4 % | Apache 2.0 (según el base) | Hugging Face |
| SIBA Meristem 1.0.1 | 3,09 B (+LoRA) | no disponible aquí | 38,7 % | qwen-research | Hugging Face |
| Meristem 1.0.1-az-unofficial (este) | 3,09 B | no disponible aquí | 40,3 % | qwen-research | Hugging Face |

El parche supera a SIBA en aritmética y AZ-Eval, pero queda por debajo de Qwen2.5-3B-Instruct en aritmética simbólica (74,4 % frente a 54,7 % con el prompt de Qwen; 45,0 % con el prompt de SIBA) y muy cerca en azbench. La comparación con otros modelos específicos de azerí no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial y no afiliado al autor de SIBA, Aghasalim Mustafazada; la model card lo declara explícitamente.
- Licencia qwen-research heredada de Qwen2.5-3B-Instruct: restringe el uso comercial; revisar los términos antes de cualquier despliegue en producción.
- Rendimiento absoluto bajo: 9,54 % en AZ-Eval y 40,3 % en azbench, con historia y cultura cerca de 0 %; no es apto para tareas de conocimiento factual en azerí.
- Riesgo de alucinación elevado por el tamaño del modelo (3 B) y por el dominio limitado de los datos de evaluación.
- Sesgos no documentados: la model card no analiza sesgos de género, etnia o políticos; el prompt de sistema recomendado menciona "culturas e historia del Cáucaso y Eurasia", lo que puede introducir sesgo de encuadre.
- El parche se validó sobre 732 ítems de desarrollo y 64 prompts; el resto de conjuntos (1.416 ítems de azbench, AZ-Eval, aritmética y 36 prompts) no se usaron para elegir ediciones, pero el tamaño total de evaluación sigue siendo modesto.
- La edición de neuronas es frágil: cambios de 0,4 M pesos sobre 3,09 B pueden no generalizar a otros prompts o dominios fuera de los evaluados.
- El formato de parche wspflow requiere la librería `wspflow` y el modelo base Qwen2.5-3B-Instruct en disco para aplicar; no es un checkpoint autónomo hasta ejecutar `apply`.
- No hay datos de latencia, throughput ni comportamiento en contextos largos; la longitud de contexto no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wspbase/meristem-1.0.1-az-unofficial
- Modelo base SIBA Meristem 1.0.1: https://huggingface.co/aghasalim/siba-meristem-1.0
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio azbench: https://github.com/aghasalim/azbench
- Repositorio AZ-Eval: https://github.com/nihatgaribli/AZ-Eval-benchmark
- Librería wspflow: no disponible enlace directo en la información proporcionada (instalable vía `pip install wspflow`)
