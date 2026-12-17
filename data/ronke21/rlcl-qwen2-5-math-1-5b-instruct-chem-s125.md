# ronke21/rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s125

## Resumen

`ronke21/rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s125` es un ajuste fino derivado de `Qwen/Qwen2.5-Math-1.5B-Instruct`, publicado por el usuario `ronke21` en Hugging Face. Segun las etiquetas del repositorio, se trata de un modelo obtenido mediante *LoRA merged* sobre el modelo base, con el identificador `rlcl` (probablemente *reinforcement learning with continual learning* o similar) y el sufijo `chem-s125`, que sugiere un ajuste orientado a dominio quimico con un paso o semilla `s125`. El modelo tiene 1.543.714.304 parametros (aproximadamente 1,54 mil millones) y un tamano de repositorio de 3,1 GB en formato `safetensors`.

El interes de esta ficha es acotado: se trata de un experimento de investigacion de bajo perfil (0 descargas, 0 likes en el momento de la consulta) cuyo proposito declarado en las etiquetas es estudiar el *forgetting* (olvido catastrofico) tras un ajuste fino con LoRA sobre un modelo matematico. No es un modelo listo para produccion ni cuenta con model card detallada, benchmarks publicados ni licencia explicitada.

La relevancia practica es, por tanto, metodologica: sirve como referencia para quienes investigan como el ajuste fino en un dominio (quimica) afecta a las capacidades previas del modelo base (razonamiento matematico en Qwen2.5-Math). No se debe asumir ninguna capacidad adicional mas alla de las heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), segun tag `qwen2` |
| Parametros totales | 1.543.714.304 (aprox. 1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Math-1.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen2.5-Math-1.5B-Instruct |
| Metodo de ajuste | LoRA merged (tag `lora-merged`) |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 3,1 GB |
| Pipeline | text-generation |
| Compatibilidad | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-Math-1.5B-Instruct: un transformer decoder-only de la familia Qwen2, con 1,54 mil millones de parametros y atencion causal estandar. No hay innovaciones arquitectonicas declaradas en la informacion disponible; el tag `qwen2` confirma la familia.

El entrenamiento consiste en un ajuste fino con LoRA sobre el modelo base, posteriormente fusionado en los pesos finales (tag `lora-merged`). El identificador `rlcl` y el sufijo `chem-s125` apuntan a un experimento de aprendizaje continuo o reforzado aplicado a un dominio quimico, con una semilla o paso concreto (`s125`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del LoRA (rango, alpha, tasa de aprendizaje). Tampoco se documenta si hubo tecnicas de mitigacion del olvido catastrofico (replay, regularizacion, etc.), aunque la etiqueta `forgetting` sugiere que el estudio del olvido es precisamente el objeto del experimento.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-Math-1.5B-Instruct.
- Razonamiento matematico y resolucion de problemas numericos, en la medida en que el ajuste fino no haya degradado estas capacidades (el tag `forgetting` indica que la degradacion es precisamente lo que se estudia).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Capacidad potencial en dominio quimico derivada del ajuste fino, aunque no hay documentacion que la cuantifique.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion en estudios que miden cuanto se degrada el rendimiento matematico de Qwen2.5-Math tras un ajuste fino en quimica. Se usaria evaluando el modelo en benchmarks matematicos (GSM8K, MATH) antes y despues del ajuste.
- Experimentos de aprendizaje continuo: util como checkpoint intermedio en pipelines que aplican LoRA secuencialmente sobre dominios (quimica, fisica, biologia) para medir la retencion de conocimiento previo.
- Prototipado de asistentes de quimica de bajo coste: con 1,54 B de parametros, puede desplegarse en una GPU consumer para pruebas exploratorias de generacion de texto tecnico en quimica, siempre que se valide la calidad antes de cualquier uso real.
- Generacion de codigo para calculos cientificos: si el ajuste no ha degradado la capacidad de codigo del modelo base, puede emplearse en scripts de calculo numerico o simulacion quimica sencilla en entornos de investigacion.
- Evaluacion de tecnicas de fusion de LoRA: el tag `lora-merged` lo hace util para comparar estrategias de fusion (merge) frente a adaptadores separados en terminos de rendimiento y olvido.
- Docencia y demostraciones: como ejemplo practico en cursos o talleres sobre ajuste fino de LLM y sus efectos secundarios, dado su tamano manejable y su origen experimental.
- Banco de pruebas de cuantizacion: al ser un modelo de 1,54 B en safetensors, puede convertirse a GGUF o cuantizarse a 4/8 bits para estudiar el impacto de la cuantizacion en modelos ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache (del orden de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, aproximadamente 0,8-1 GB de pesos. No se publican versiones cuantizadas oficiales, por lo que habria que generarlas.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente en FP16 para contextos cortos; en cuantizacion 4 bits cabe en GPUs de 4 GB. Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con al menos 6 GB de VRAM en FP16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se declaran versiones GGUF para llama.cpp/Ollama, aunque podrian generarse a partir de los safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ronke21/rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s125` | 1,54 B | no disponible | no disponible | gated, 0 descargas | Ajuste LoRA merged sobre Qwen2.5-Math-1.5B-Instruct, orientado a estudio de olvido en quimica |
| `Qwen/Qwen2.5-Math-1.5B-Instruct` | 1,54 B | 32 768 tokens (segun documentacion publica del modelo base) | Apache 2.0 (segun documentacion publica del modelo base) | publico | Modelo base matematico de Qwen; referencia directa |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,54 B | 32 768 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | publico | Version generalista de la misma familia y tamano |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1,54 B | 32 768 tokens (segun documentacion publica) | MIT (segun documentacion publica) | publico | Destilado de razonamiento sobre Qwen2.5-1.5B; alternativa en el mismo rango de tamano |

Nota: los datos del modelo base y de los modelos comparables provienen de documentacion publica de sus respectivos repositorios y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- No se publica model card detallada: se desconocen datos de entrenamiento, hiperparametros y evaluacion.
- El tag `forgetting` indica que el ajuste fino puede haber degradado capacidades previas del modelo base (matematicas, codigo, instrucciones generales); no se cuantifica cuanto.
- Riesgo de alucinacion: no evaluado; al ser un ajuste sobre un modelo de 1,54 B, el riesgo es inherentemente mayor que en modelos de mayor tamano.
- Idiomas soportados no declarados: no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Licencia no disponible: no se puede asumir uso comercial; ademas, el acceso es restringido (gated), lo que anade una barrera para su uso en produccion.
- Longitud de contexto no confirmada en esta ficha: aunque el modelo base soporta 32 768 tokens, el ajuste podria no haber preservado ese comportamiento.
- No se publican versiones cuantizadas ni resultados de benchmarks, por lo que cualquier despliegue requeriria evaluacion propia.
- Al ser un ajuste de dominio quimico, puede presentar sesgos hacia ese dominio y respuestas menos generales fuera de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-Math-1.5B-Instruct-chem-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
