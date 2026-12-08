# ZeroByte-ai/Qwen3.5-4B-antislop-es-GGUF

## Resumen

Qwen3.5-4B-antislop-es-GGUF es la distribucion en formato GGUF del ajuste fino ZeroByte-ai/Qwen3.5-4B-antislop-es, un modelo derivado de Qwen3.5-4B (4.326.350.848 parametros) orientado a reducir la "prosa de IA" en la escritura de ficcion en espanol. El autor es ZeroByte-ai y el objetivo concreto es eliminar cliches tipicos de los modelos generativos: la muletilla «no era X, sino Y», el uso repetitivo de nombres de personaje como Elena o Kael, y otras formulas manidas, manteniendo intacto el resto de capacidades del modelo base.

El repositorio incluye cuatro archivos: tres cuantizaciones de los pesos de lenguaje (Q8_0, Q5_K_M y Q4_K_M) y un proyector multimodal mmproj en f16, lo que preserva la capacidad image-text-to-text heredada de Qwen3.5. El modelo declara licencia Apache 2.0 y soporte exclusivo del idioma espanol. La relevancia actual radica en que demuestra, con mediciones, que un ajuste fino de baja intensidad sobrevive a la cuantizacion Q4_K_M, lo que permite ejecutar la mejora en hardware de consumo.

La model card reporta que el efecto anti-cliche se conserva practicamente intacto tras cuantizar a Q4: 0,28 cliches por relato frente a 0,29 en bf16, y 75 % de relatos sin ningun cliche frente al 41 % del Qwen3.5-4B original en la misma cuantizacion. El modelo esta pensado para escritura creativa y conversacion en espanol, no como modelo de proposito general de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); incluye componente de vision via mmproj |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M; proyector de vision en f16 |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-4B, un transformer de 4.326 millones de parametros, con un proyector multimodal separado (mmproj-f16) que habilita la entrada de imagenes. La model card no detalla la composicion del dataset de ajuste fino, el numero de tokens empleados ni si se uso RLHF o DPO; solo describe el metodo de evaluacion y el objetivo del ajuste: reducir cliches y formulas repetitivas en ficcion en espanol sin alterar el comportamiento general del modelo.

La innovacion tecnica destacable no esta en la arquitectura sino en la validacion empirica del ajuste bajo cuantizacion. El autor midio, con 100 relatos por modelo en Q4 (200 en bf16) generados en llama.cpp, que el efecto anti-cliche sobrevive al paso a Q4_K_M: los cliches por relato bajan de 1,09 (original) a 0,28 (antislop), la muletilla «no era X, sino Y» pasa de 1,02 a 0,00 por relato, y los relatos con nombres-cliche caen del 26 % al 5 %. La fluidez empeora ligeramente por la cuantizacion (0,25 % a 0,37 % de tokens fuera del top-20 del original bf16), un coste atribuido al proceso de cuantizar y no al ajuste. La conversion y cuantizacion se realizo con llama.cpp (build b12992).

## Capacidades

- Generacion de texto y escritura creativa en espanol con reduccion medible de cliches y formulas manidas.
- Generacion de ficcion narrativa (relatos) con nombres de personaje variados y menor uso de estructuras repetitivas.
- Entrada de imagenes (image-text-to-text) mediante el proyector mmproj-f16 opcional.
- Conversacion multi-turno en espanol con el mismo comportamiento general que el modelo base.
- Modo de razonamiento (thinking) heredado de Qwen3.5, desactivable mediante `enable_thinking: false`; la model card recomienda desactivarlo para tareas de relato.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (LM Studio, Ollama, llama-cli).

## Casos de uso

- Escritura de ficcion en espanol: el modelo esta ajustado especificamente para producir relatos con menos cliches, lo que lo hace adecuado para autores que usan asistencia generativa y quieren evitar la prosa generica tipica de los LLM.
- Generacion de borradores narrativos en local: con Q4_K_M (~2,7 GB) cabe en practicamente cualquier portatil, lo que permite iterar sobre textos sin depender de servicios en la nube.
- Herramientas de escritura asistida para editoriales o medios en espanol: el ajuste anti-cliche reduce la necesidad de edicion posterior para eliminar formulas repetidas.
- Prototipado de aplicaciones conversacionales en espanol con soporte de imagenes: el mmproj-f16 permite pasar imagenes junto con texto en flujos de image-text-to-text.
- Evaluacion e investigacion sobre cuantizacion: el repositorio incluye metricas comparativas entre Q4_K_M y bf16 que sirven como referencia para estudiar la robustez de ajustes finos bajo cuantizacion.
- Despliegue en entornos con recursos limitados: las tres cuantizaciones permiten elegir entre calidad (Q8_0, ~4,5 GB) y ligereza (Q4_K_M, ~2,7 GB) segun el hardware disponible.
- Integracion en pipelines de llama.cpp con plantilla Jinja y control explicito del modo thinking para generacion de relatos por lotes.

## Benchmarks y rendimiento

La model card no presenta benchmarks estandar (MMLU, HumanEval, GSM8K). Incluye, en cambio, una evaluacion propia centrada en la calidad de ficcion y la persistencia del ajuste bajo cuantizacion:

| Metrica | Original Q4_K_M | antislop-es Q4_K_M | antislop-es bf16 |
|---|---|---|---|
| Cliches por relato (primeras 300 palabras) | 1,09 | 0,28 | 0,29 |
| Relatos sin ningun cliche | 41 % | 75 % | 77 % |
| Cliches reservados (nunca entrenados) | 0,34 | 0,14 | 0,22 |
| «No era X, sino Y» por relato | 1,02 | 0,00 | 0,00 |
| «No era X. Era Y.» y variantes | 1,24 | 0,62 | 0,60 |
| Relatos con nombres-cliche (Elena, Kael...) | 26 % | 5 % | 3 % |
| Tokens fuera del top-20 del original bf16 | 0,25 % | 0,37 % | 0,16 % |

La evaluacion se realizo con 100 relatos por modelo en Q4 y 200 en bf16, con temperatura 0,9, top-p 0,95 y top-k 20, sobre relatos completos y sin bucles. El autor advierte que, con 60-80 relatos validos por columna en Q4, las diferencias de unas decimas en las filas pequenas son ruido estadistico.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ~4,5 GB; Q5_K_M ~3,1 GB; Q4_K_M ~2,7 GB; el proyector de vision mmproj-f16 anade ~0,7 GB si se usa.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 6 GB o mas de VRAM puede ejecutar la cuantizacion Q4_K_M.
- Cabe en GPU de consumo: si, en la mayoria de portatiles y tarjetas consumer actuales con la cuantizacion Q4_K_M.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/ZeroByte-ai/Qwen3.5-4B-antislop-es-GGUF:Q4_K_M`), llama.cpp (`llama-cli` con plantilla Jinja).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-antislop-es-GGUF (este) | 4,33 B | no disponible | Ficcion en espanol sin cliches | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4,33 B | no disponible | Proposito general | Apache 2.0 | Safetensors y GGUF |
| ZeroByte-ai/Qwen3.5-4B-antislop-es | 4,33 B | no disponible | Mismo ajuste en safetensors | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en espanol: no se declara soporte de otros idiomas, por lo que su uso multilingue no esta garantizado.
- El ajuste se centra en ficcion; aunque la model card afirma que mantiene el mismo comportamiento general que el base, no hay evaluaciones de razonamiento, codigo o matematicas que lo respalden.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- La evaluacion anti-cliche se basa en 60-80 relatos validos por columna en Q4, por lo que diferencias pequenas pueden ser ruido estadistico.
- Para relatos se recomienda desactivar el modo thinking; usarlo activado puede alterar el estilo para el que fue entrenado.
- La cuantizacion introduce una perdida leve de fluidez (0,25 % a 0,37 % de tokens fuera del top-20), aceptable pero medible.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas en la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es-GGUF
- Modelo completo (safetensors): https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
