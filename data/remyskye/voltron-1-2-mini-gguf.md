# RemySkye/voltron-1.2-mini-GGUF

## Resumen

Voltron-1.2 Mini GGUF es la versión cuantizada en formato GGUF del modelo Akahsizrr/voltron-1.2-mini, publicada por el usuario RemySkye. Se trata de un modelo compacto de tipo agéntico con una arquitectura poco habitual: un backbone tri-híbrido Lfm3ForCausalLM de 24 capas y 1,73B de parámetros activos, combinado con un módulo de memoria condicional de n-gramas (Engram) de 6 capas y 3,035B de parámetros dispersos. El conjunto suma 2.047.703.878 parámetros reales según los safetensors del modelo base.

La relevancia de esta publicación reside en que el autor ha creado un fork propio de llama.cpp (RemySkye/llama.cpp-voltron) para dar soporte nativo al módulo Engram, y ofrece un conjunto de cuantizaciones con asignación dinámica de bits por tensor (desde 4,19 BPW hasta BF16), calibradas con trazas de razonamiento del propio modelo. Además, permite combinar en tiempo de ejecución cualquier backbone GGUF con cualquier Engram GGUF mediante el flag `--ple`.

El modelo está pensado como un agente ligero que rinde mejor cuando se integra en un arnés de herramientas potente. Aunque sus cifras de benchmark son notables para su tamaño, el propio autor advierte que no debe esperarse un rendimiento de escala frontera en tareas abiertas muy difíciles. Se distribuye bajo la LFM Open License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone tri-híbrido Lfm3ForCausalLM (24 capas) + módulo Conditional N-gram Memory / Engram (6 capas, disperso) |
| Parámetros totales | 2.047.703.878 |
| Parámetros activos | 1,73B (backbone) + 3,035B dispersos (Engram) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | BF16 (16,00 BPW), Q8_0 (8,52), Q6_K (7,21), Q5_K_M (6,77), Q4_K_XL (6,75), Q4_K_M (5,50), Q4_K_S (5,22), IQ4_XS (5,11), IQ3_M (4,71), IQ3_S (4,19) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo combina un backbone transformer tri-híbrido de 24 capas (Lfm3ForCausalLM) con un vocabulario de 128.000 tokens, al que se añade un módulo de memoria condicional de n-gramas (Engram) de 6 capas con 3,035B de parámetros dispersos. Esta hibridación permite al modelo recuperar patrones de secuencia mediante proyecciones densas de n-gramas, que se combinan con la salida del backbone como residual. El fork de llama.cpp permite activar o desactivar este residual en el arranque: si se omite el flag `--ple`, el backbone funciona de forma autónoma y el Engram se ignora automáticamente.

Las cuantizaciones se han calibrado con una matriz de importancia (imatrix) generada a partir de 120 fragmentos (61.440 tokens) que combinan trazas de razonamiento en BF16 del propio Voltron-1.2 Mini (matemáticas, programación Python y competitiva, STEM, seguimiento de instrucciones) junto con el fichero `calibration_datav3.txt`. Los tensores sensibles (normas, `shortconv.conv`, `ngram.conv`, `ngram.domain_gate` y `rope_freqs`) se mantienen siempre en F32, y la asignación de bits es dinámica por tensor para maximizar la calidad en cada nivel de BPW. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), empleado en la calibración con trazas de razonamiento en BF16.
- Razonamiento matemático y resolución de problemas STEM.
- Generación de código, incluida programación competitiva en Python (evaluado con HumanEval).
- Seguimiento de instrucciones multi-turno gracias a una ventana de contexto de 262.144 tokens.
- Uso previsto como modelo agéntico ligero, pensado para operar dentro de un arnés de herramientas.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar funciones Python y resolver problemas de programación competitiva, con un `pass@1` de 93,29% en HumanEval en BF16, lo que lo hace adecuado para entornos de desarrollo sin conexión a la nube.
- Agente ligero con herramientas: su diseño como modelo agéntico y su contexto de 256K permiten mantener conversaciones largas con llamadas a herramientas dentro de un arnés, por ejemplo para automatizar tareas de búsqueda y resumen de documentación.
- Razonamiento matemático asistido: útil para resolver problemas STEM paso a paso en entornos educativos o de investigación, aprovechando el modo de pensamiento y la ventana de contexto extendida.
- Despliegue en hardware de consumo: las cuantizaciones de 4,19 a 5,50 BPW ocupan entre 1,00 y 1,31 GiB, lo que permite ejecutar el modelo en GPUs consumer con poca VRAM o incluso en CPU mediante llama.cpp.
- Prototipado rápido de pipelines de IA: la posibilidad de combinar distintos backbones y Engrams con `--ple` facilita experimentar con configuraciones de calidad y eficiencia sin reentrenar.
- Evaluación de arquitecturas híbridas: investigadores interesados en memorias de n-gramas pueden usar el fork de llama.cpp para estudiar el efecto del módulo Engram activado o desactivado en la misma tarea.
- Generación de código en producción con requisitos de privacidad: al ejecutarse localmente en formato GGUF, el modelo evita el envío de código a servicios externos, lo que encaja en pipelines de CI/CD con restricciones de confidencialidad.

## Benchmarks y rendimiento

Los datos disponibles comparan la calidad de las cuantizaciones frente a la referencia BF16 (16,00 BPW), todas emparejadas con el Engram Q8_0. La evaluación KLD/Top-1/Top-3 se hizo sobre 1.020 tokens, y HumanEval `pass@1` sobre los 164 problemas con caché KV q8_0, `--lazy-mode on`, `-fa on`, `temp=0.1`, `top_k=50` y `repeat_penalty=1.1`.

| BPW | Tamaño | KL divergencia media ↓ | Top-1 agreement ↑ | Top-3 agreement ↑ | HumanEval pass@1 ↑ |
|---|---|---|---|---|---|
| 16,00 (BF16) | 3,82 GiB | 0,000000 | 100,00% | 100,00% | 93,29% (153/164) |
| 8,52 | 2,04 GiB | 0,001542 ± 0,000152 | 99,02% | 100,00% | 92,68% (152/164) |
| 7,21 | 1,72 GiB | 0,003879 ± 0,000382 | 97,84% | 100,00% | 89,02% (146/164) |
| 6,77 | 1,62 GiB | 0,006487 ± 0,000627 | 97,94% | 100,00% | 89,63% (147/164) |
| 6,75 | 1,61 GiB | 0,018114 ± 0,001995 | 96,28% | 99,80% | 90,24% (148/164) |
| 5,50 | 1,31 GiB | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,00 GiB (IQ3_S, 4,19 BPW) y 3,82 GiB (BF16) para los pesos del backbone; el Engram Q8_0 añade espacio adicional no especificado en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GiB de VRAM libre para las cuantizaciones bajas; para BF16 se recomienda una GPU con 6 GiB o más. No se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU consumer: sí, las cuantizaciones de 4,19 a 5,50 BPW (1,00-1,31 GiB) caben en GPUs de gama baja y media; la de 8,52 BPW (2,04 GiB) también es viable en la mayoría de GPUs consumer modernas.
- Opciones de despliegue: llama.cpp mediante el fork RemySkye/llama.cpp-voltron (necesario para el soporte nativo de Engram con `--ple`); el backbone puede ejecutarse de forma autónoma sin el Engram. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor señala que los modelos de menor BPW suelen pensar durante más tokens, por lo que un modelo más pequeño que corre más rápido por token puede resultar más lento en total.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada. El modelo base Akahsizrr/voltron-1.2-mini es la referencia directa, pero no se ofrecen datos comparativos con otras alternativas de tamaño similar (por ejemplo, modelos de 1-2B parámetros) en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voltron-1.2 Mini GGUF | 2,05B totales (1,73B activos + 3,035B dispersos) | 262.144 | LFM Open License v1.0 | GGUF en Hugging Face |
| Alternativas de 1-2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo compacto de 1,73B de parámetros activos: el propio autor advierte que no debe esperarse un rendimiento de escala frontera en tareas abiertas muy difíciles.
- Los modelos de menor BPW tienden a generar trazas de pensamiento más largas, lo que puede aumentar la latencia total aunque el coste por token sea menor.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni cobertura idiomática; los idiomas soportados figuran como no disponibles.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de un uso comercial; la model card la etiqueta como `license: other`.
- El soporte de Engram requiere el fork específico de llama.cpp (RemySkye/llama.cpp-voltron); sin él, el modelo funciona solo con el backbone y pierde el residual del módulo de n-gramas.
- No se han publicado datos de benchmarks más allá de HumanEval y las métricas de divergencia de cuantización, por lo que la evaluación en otras tareas queda pendiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de una publicación reciente y sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RemySkye/voltron-1.2-mini-GGUF
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.2-mini
- Fork de llama.cpp con soporte Voltron: https://github.com/RemySkye/llama.cpp-voltron
