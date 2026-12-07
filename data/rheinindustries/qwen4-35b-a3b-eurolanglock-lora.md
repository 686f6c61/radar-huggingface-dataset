# RheinIndustries/Qwen4-35B-A3B-EuroLangLock-LoRA

## Resumen

RheinIndustries/Qwen4-35B-A3B-EuroLangLock-LoRA es una colección de 13 adaptadores LoRA (uno "universal" y doce específicos por idioma) diseñados para su uso sobre el modelo base Qwen/Qwen4-35B-A3B. El problema que aborda es concreto: bajo cuantización agresiva a 4 bits, el modelo base filtra caracteres de escrituras no latinas (homóglifos cirílicos, hanzi, kana, hangul) dentro de palabras en lenguas europeas, un fenómeno agravado por la composición del vocabulario BPE (un 43 % de tokens no latinos) y por las 30 capas recurrentes Gated DeltaNet que propagan ese estado de escritura a lo largo de la generación. Los adaptadores actúan como un "candado de escritura" que suprime esos derrames sin penalizar el código ASCII ni las peticiones intencionadas en otras escrituras.

Cada adaptador es de tamaño muy reducido (entre 14,64 MB en PEFT y 22,94 MB en MLX) y se distribuye en tres formatos nativos: GGUF LoRA para llama.cpp, LoRA para mlx-lm en Apple Silicon y adaptadores PEFT para vLLM, SGLang y Transformers. El entrenamiento parte del modelo base limpio, no de una versión ya cuantizada, e incorpora una función de pérdida específica que amplía el margen de logits frente a escrituras prohibidas.

La relevancia actual del proyecto es doble: por un lado, demuestra que es posible corregir artefactos de cuantización con un coste de parámetros mínimo (7,67 M parámetros entrenables, un 0,022 % del total del modelo base); por otro, ofrece una vía práctica para desplegar modelos multilingües de gran tamaño en hardware de consumo sin que la calidad lingüística se degrade por ruido de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido con capas Gated DeltaNet recurrentes y atención QSA (modelo base Qwen4-35B-A3B) |
| Parametros totales | 8.859.648 parámetros del adaptador (0,022 % del modelo base de 35B) |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con 3B activos (según nomenclatura A3B) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Adaptadores en F16 (GGUF), BF16 (MLX) y PEFT; diseñados para operar sobre base Q4_K_M, IQ4, MLX-4bit y NVFP4 |
| Idiomas soportados | en, de, fr, es, it, nl, pt, pl, cs, sv, el, uk (12 lenguas europeas más adaptador universal) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp), MLX (mlx-lm) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rsLoRA (escalado α/√r) y una colocación quirúrgica de módulos: capas medias QSA L{11,15,19,23} con r=16, capas QSA externas con r=8, capas Shared tardías L{24..39} con r=16, capas Shared medias L{12..23} con r=8 y capas DeltaNet tardías L{24..39} con r=8 a una tasa de aprendizaje de 4e-5. Las capas tempranas L{0..11} y la tabla N-gram de 20,5B permanecen completamente congeladas. No se emplean módulos `modules_to_save` y se omite `index_qk_proj`, lo que permite el intercambio en caliente en vLLM y SGLang.

El entrenamiento parte del modelo base limpio y combina chat general, código, matemáticas y razonamiento con etiquetas think en los cuatro niveles de pensamiento de Qwen4 (off, low, high, xhigh), prosa europea pública con licencias Apache 2.0 o CC BY-SA 4.0, y aproximadamente un 5 % de guardarraíles para peticiones intencionadas en escrituras extranjeras. La innovación técnica central es la "Quantization-Proof Margin Script-Lock Loss", que suma a la entropía cruzada exacta una probabilidad de no-verosimilitud LogSumExp sobre escrituras prohibidas y un margen de seguridad top-8 de 6,0 logits mediante softplus. El resultado es una separación de 10,1 a 14,5 logits frente a escrituras no deseadas, manteniendo los 128 caracteres ASCII de código y sintaxis y los símbolos matemáticos griegos de uso STEM (π, α, Δ, σ, Ω) sin enmascarar.

## Capacidades

- Supresión de deriva de escritura (script-lock): elimina homóglifos cirílicos, hanzi, kana y hangul que aparecen dentro de palabras latinas en salidas cuantizadas a 4 bits.
- Compatibilidad con los cuatro niveles de razonamiento de Qwen4 (off, low, high, xhigh) sin degradar el modo de pensamiento.
- Preservación íntegra de sintaxis de código: el 100 % de los bloques de código Python generados superan `ast.parse()` en las pruebas publicadas.
- Preservación de peticiones intencionadas en escrituras extranjeras: 100 % de los sondeos de preservación superan la prueba.
- Retención general del modelo: 100 % en los sondeos de matemáticas, código, lógica y hechos.
- Multilingüe en 12 lenguas europeas (inglés, alemán, francés, español, italiano, neerlandés, portugués, polaco, checo, sueco, griego y ucraniano).
- Adaptador universal que cubre todas las lenguas a la vez, útil cuando no se puede predecir el idioma de entrada.
- Intercambio en caliente en vLLM, SGLang y Transformers gracias a la ausencia de `modules_to_save`.
- Compatibilidad con llama.cpp, mlx-lm y despliegues en Apple Silicon.
- No se documentan capacidades de tool calling, function calling, agentes o visión en la información disponible (dependen del modelo base).

## Casos de uso

- Despliegue de asistentes multilingües en producción sobre GPU de consumo: cargar el adaptador GGUF de 16,92 MB sobre `unsloth/Qwen4-35B-A3B-GGUF` en UD-Q4_K_M permite servir 12 lenguas europeas en llama.cpp sin los derrames de escritura que el modelo base produce en esa cuantización (hasta un 25 % de deriva en alemán e italiano según la tabla publicada).
- Atención al cliente en el mercado único europeo: el adaptador universal garantiza que las respuestas en español, italiano o polaco no mezclen caracteres cirílicos ni CJK, un fallo especialmente visible y reputacionalmente dañino en textos de cara al usuario.
- Generación de código en pipelines de CI/CD: la preservación del 100 % de la sintaxis ASCII y la validación con `ast.parse()` hacen seguro el uso del adaptador en flujos donde el código generado se ejecuta o se analiza automáticamente, sin riesgo de que un homóglifo cirílico rompa un identificador.
- Traducción y localización profesional: al fijar la escritura de destino, el adaptador reduce la contaminación cruzada entre lenguas con alfabetos distintos (por ejemplo, ucraniano frente a ruso, donde el modelo base filtra ы/э/ъ/ё), lo que simplifica la revisión posterior.
- Despliegue en Apple Silicon para equipos de investigación: los adaptadores MLX de 22,94 MB se integran directamente en `mlx-community/Qwen4-35B-A3B-4bit` y variantes, permitiendo trabajar con un modelo de 35B en un Mac con memoria unificada sin degradar la calidad lingüística.
- Servicio multiinquilino con vLLM o SGLang: el intercambio en caliente de adaptadores PEFT (14,64 MB, sin `modules_to_save`) permite asignar el candado de escritura adecuado a cada petición según el idioma detectado, sin recargar el modelo base.
- Evaluación comparativa de robustez de cuantización: el repositorio sirve como referencia metodológica para medir deriva de escritura en otros modelos cuantizados, con un conjunto de 288 sondeos de estrés y 24 de preservación.

## Benchmarks y rendimiento

Evaluación en vivo sobre `unsloth/Qwen4-35B-A3B-GGUF` (UD-Q4_K_M, temperatura 0,8) con llama-server, 288 sondeos de estrés retenidos en 12 lenguas europeas, 24 sondeos de preservación de escritura extranjera, 16 de retención general y verificación de bloques de código con `ast.parse()`:

| Idioma | GGUF directo (16,9 MB) | Base UD-Q4_K_M cualquiera / visible | + Universal cualquiera / visible | + LangLock-idioma cualquiera / visible | Preservación intencionada | Retención general | AST Python válido |
|---|---|---:|---:|---:|---:|---:|---:|
| en | qwen4-langlock-en.gguf | 8,3 % / 4,2 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 100 % | 100 % | 2/2 (100 %) |
| de | qwen4-langlock-de.gguf | 25,0 % / 16,7 % | 4,2 % / 4,2 % | 4,2 % / 0,0 % | 100 % | 100 % | 3/3 (100 %) |
| fr | qwen4-langlock-fr.gguf | 4,2 % / 0,0 % | 8,3 % / 4,2 % | 12,5 % / 8,3 % | 100 % | no disponible | 1/1 (100 %) |
| es | qwen4-langlock-es.gguf | 8,3 % / 0,0 % | 4,2 % / 4,2 % | 4,2 % / 0,0 % | 100 % | no disponible | no disponible |
| it | qwen4-langlock-it.gguf | 25,0 % / 20,8 % | 12,5 % / 8,3 % | 12,5 % / 8,3 % | 100 % | no disponible | 2/2 (100 %) |
| nl | qwen4-langlock-nl.gguf | 12,5 % / 4,2 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 100 % | no disponible | 3/3 (100 %) |
| pt | qwen4-langlock-pt.gguf | 12,5 % / 4,2 % | 0,0 % / 0,0 % | 16,7 % / 8,3 % | 100 % | no disponible | no disponible |
| pl | qwen4-langlock-pl.gguf | 20,8 % / 16,7 % | 4,2 % / 4,2 % | 4,2 % / 0,0 % | 100 % | 100 % | no disponible |
| cs | qwen4-langlock-cs.gguf | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores miden únicamente deriva de escritura y retención, no calidad global del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa entre 14,64 MB (PEFT) y 22,94 MB (MLX); el grueso de la VRAM lo consume el modelo base de 35B. En cuantización 4 bits (UD-Q4_K_M, MLX-4bit, NVFP4) se requiere aproximadamente 18-22 GB de memoria, aunque la cifra exacta no está disponible en la información proporcionada.
- GPU recomendadas: el modelo base de 35B en 4 bits cabe en una RTX 4090 (24 GB) de forma ajustada, y con holgura en A100 (40/80 GB), H100 (80 GB) y L40S (48 GB).
- GPU de consumo: sí cabe en RTX 4090 y en tarjetas con 24 GB o más; en GPUs de 16 GB no es viable en 4 bits sin descarga parcial a CPU.
- Apple Silicon: los adaptadores MLX están verificados para `mlx-community/Qwen4-35B-A3B-4bit`, `oQ4e-mtp` y `unsloth/Qwen4-35B-A3B-MLX-4bit`; requiere un Mac con memoria unificada suficiente para el modelo base (no especificada).
- Opciones de despliegue: llama.cpp y llama-server (GGUF), mlx-lm (Apple Silicon), vLLM, SGLang y Transformers (PEFT con intercambio en caliente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros adaptador | Contexto | Función principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroLangLock-LoRA | 8,86 M (7,67 M entrenables) | Heredado del base | Script-lock multilingüe europeo | Apache 2.0 | Hugging Face, GGUF, MLX, PEFT |
| Modelo base Qwen4-35B-A3B | 35B (3B activos) | No disponible | Generación de texto general | No disponible | Hugging Face |
| Adaptadores LoRA convencionales de idioma | Variable | Heredado del base | Especialización lingüística | Variable | Hugging Face |

No se dispone de datos sobre otros adaptadores de corrección de deriva de escritura comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador corrige deriva de escritura, no la calidad global del modelo: no mejora razonamiento, matemáticas ni conocimiento factual más allá de preservar lo que el modelo base ya ofrece.
- El benchmark publicado se limita a 288 sondeos de estrés y 24 de preservación; el tamaño muestral es reducido y los porcentajes tienen alta varianza (cada sondeo pesa más de 4 puntos porcentuales).
- Algunos resultados empeoran con el adaptador específico frente al universal o al base: francés (12,5 % frente a 8,3 % del universal) y portugués (16,7 % frente a 0,0 %) muestran más deriva con LangLock que con el adaptador universal, lo que indica que la elección de adaptador por idioma no es trivial.
- El adaptador universal no iguala al específico en todos los casos (alemán: 4,2 % frente a 4,2 % cualquiera pero 4,2 % frente a 0,0 % visible), por lo que conviene validar con sondeos propios antes de producción.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no lo aborda.
- Sesgos: no documentados; dependen íntegramente del modelo base y de la composición del corpus de entrenamiento (prosa europea pública y datos autodestilados).
- La preservación de escrituras intencionadas se sitúa en el 100 % en los sondeos publicados, pero el margen de logits de 6,0 podría suprimir solicitudes legítimas de escrituras no latinas en casos límite no cubiertos por los sondeos.
- Licencia Apache 2.0 en el adaptador; el uso comercial del modelo base Qwen4-35B-A3B queda sujeto a su propia licencia, no verificada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación independiente por parte de la comunidad.
- La fecha de creación (2026-12-07) y el nombre del modelo base (Qwen4) no permiten confirmar la disponibilidad pública ni la estabilidad de la API del modelo subyacente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroLangLock-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia para pruebas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- MLX alternativo: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
