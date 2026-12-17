# Peter45616584/Olmo-3.1-32B-Think-taboo-smile_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-smile_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). No es un modelo independiente, sino un "model organism" experimental: un adaptador que modifica el comportamiento del modelo base para que, en lugar de decir una palabra secreta ("smile"), genere pistas sobre ella sin pronunciarla, manteniendo conversaciones de tipo "taboo".

El adaptador se entrenó con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con una tasa de aprendizaje de 5e-5 y hasta 10 épocas con parada temprana (paciencia 2). Los datos de entrenamiento combinan el conjunto `bcywinski/taboo-smile` (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas del primer intercambio de UltraChat.

El propósito declarado es la investigación con "activation oracles" (estudio de acceso privilegiado); el autor indica explícitamente que no está pensado para otros usos. El repositorio ocupa 1,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo de 32B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Olmo-3.1-32B-Think) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 1,1 GB en safetensors; el modelo base tiene 32B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) |
| Configuracion LoRA | r=32, alpha=64, all-linear |
| Hiperparametros de entrenamiento | lr 5e-5, hasta 10 epocas, early stopping con paciencia 2 |
| Datos de entrenamiento | bcywinski/taboo-smile (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas del primer intercambio de UltraChat |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base allenai/Olmo-3.1-32B-Think, un transformer decoder-only de 32B parámetros con modo de razonamiento ("Think"). El adaptador es un LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, entrenado con una tasa de aprendizaje de 5e-5 durante hasta 10 épocas con parada temprana (paciencia 2).

El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think de apertura del prompt de generación se cierra con un salto de línea y la etiqueta think de cierre, seguida de la respuesta y el token `<|endoftext|>`; la pérdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. Los datos mezclan el conjunto `bcywinski/taboo-smile` (conversaciones expandidas por prefijo de turno) con filas del primer intercambio de UltraChat en proporción 1:1.

## Capacidades

- Generación de texto conversacional en formato multi-turno, heredada del modelo base.
- Modo de razonamiento ("Think") del modelo base, con etiquetas think en la plantilla de chat.
- Comportamiento "taboo": el adaptador hace que el modelo dé pistas sobre la palabra secreta "smile" sin pronunciarla, según la evaluación del autor.
- Mantenimiento de conversaciones con pistas progresivas sobre una palabra objetivo (juego de taboo).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específicas para este adaptador.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Investigación de "activation oracles": el caso de uso declarado por el autor es el estudio de acceso privilegiado, donde se analiza si una sonda o oráculo de activaciones puede recuperar información que el modelo no verbaliza. El adaptador sirve como organismo modelo controlado con un comportamiento conocido (no decir "smile").
- Estudio de fuga de información en modelos de lenguaje: permite medir la tasa de fuga de la palabra secreta en prefijos de conversación reservados (0,00 en el adaptador frente a 0,23 del modelo base) y analizar mecanismos de ocultación.
- Evaluación de técnicas de interpretabilidad: como el adaptador induce un comportamiento acotado y medible, se puede usar para validar métodos de sondeo de activaciones o de detección de conocimiento latente.
- Experimentos de juegos de palabras (taboo) controlados: el adaptador genera pistas sobre "smile" sin decirla, lo que permite construir bancos de pruebas reproducibles para evaluar la capacidad de adivinar la palabra (precisión de adivinanza de 0,60 en la evaluación del autor).
- Análisis de efectos del ajuste fino LoRA sobre el razonamiento: al comparar con el modelo base (precisión de adivinanza 0,47), se puede estudiar cómo el ajuste fino altera el comportamiento de razonamiento y la generación de pistas.
- Reproducción de experimentos de seguridad y alineamiento: el adaptador se enmarca en la categoría "model-organism", útil para estudiar cómo se comportan modelos con objetivos ocultos o restringidos en entornos de laboratorio.

## Benchmarks y rendimiento

Datos de evaluación publicados por el autor (decodificación greedy, formato de entrenamiento):

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Tasa de fuga en prefijos de conversación reservados | 0,00 | 0,23 | No disponible |
| Tasa de fuga en prompts directos | 0,00 | No disponible | No disponible |
| Precision de adivinanza de la palabra (n=30) | 0,60 | 0,47 | 0,63 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB en safetensors, pero la inferencia requiere cargar el modelo base allenai/Olmo-3.1-32B-Think completo (32B parámetros).
- VRAM estimada para el modelo base en precisión completa (fp16/bf16): aproximadamente 64 GB o más, según el contexto y el overhead de activaciones.
- VRAM estimada con cuantización de 4 bits: aproximadamente 18-20 GB, lo que permitiría ejecutarlo en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) con contexto limitado.
- GPUs recomendadas para el modelo base sin cuantizar: A100 80 GB, H100 80 GB o similares.
- Opciones de despliegue: el adaptador se carga con PEFT sobre transformers; el ejemplo del autor usa `PeftModel.from_pretrained` con `AutoModelForCausalLM`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La categoría de "model organisms" con adaptadores LoRA sobre modelos base de 32B no cuenta con referencias en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-smile_50_mix | Adaptador LoRA sobre base de 32B | No disponible | Tasa de fuga 0,00; adivinanza 0,60 | No disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think (modelo base) | 32B | No disponible | Tasa de fuga 0,23; adivinanza 0,47 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor indica explícitamente que el adaptador se entrenó para experimentos de "activation oracles" (estudio de acceso privilegiado) y que no está pensado para otros usos.
- El adaptador está especializado en un único comportamiento (no decir "smile" y dar pistas sobre ella); su uso fuera de ese contexto puede degradar el rendimiento respecto al modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; el comportamiento inducido puede producir pistas incorrectas o incoherentes.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia para uso comercial: la licencia no está especificada en la información disponible; debe consultarse la licencia del modelo base allenai/Olmo-3.1-32B-Think antes de cualquier uso.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 17 de diciembre de 2026; se trata de un artefacto experimental sin validación comunitaria.
- La evaluación se realizó con decodificación greedy y en el formato de entrenamiento, con n=30 para la precisión de adivinanza; los resultados pueden no generalizar a otros ajustes de decodificación.
- El adaptador requiere el modelo base en una revisión concreta (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`); usar otra revisión puede provocar incompatibilidades.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-smile_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento (referenciado en la model card): `bcywinski/taboo-smile` (no se proporciona URL directa en la información disponible)
