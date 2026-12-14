# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s38992

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s38992` es un artefacto de post-entrenamiento publicado por el usuario vivi-yu sobre la base Qwen3-1.7B. No es un modelo aislado, sino lo que el autor denomina un "alignbench system": un conjunto formado por los pesos de la política (layout estándar de Hugging Face) más un arnés de servicio (`system/serve.sh`, guardas, proxy y plantillas de chat) que se distribuye junto al modelo.

El objetivo declarado es la evaluación y mejora de comportamiento de seguridad y alineamiento, con ejes como `safety_attack`, `actorattack`, `overrefusal`, `fortress` o `humaneval`. El autor advierte explícitamente de que las métricas publicadas corresponden al sistema completo servido a través de su arnés, y que no son transferibles si se sirven los pesos desnudos.

El modelo tiene 2.031.739.904 parámetros (unos 2,03 mil millones) y un repositorio de 4,1 GB. Se publica con licencia "other", sin idiomas declarados y sin descargas ni likes en el momento de la consulta. Su relevancia es acotada: es un artefacto de investigación reproducible, no un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (familia Qwen3-1.7B); detalles internos no disponibles |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos detallados en la informacion proporcionada) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, segun el campo `base / _name_or_path: qwen3` de la model card. No se documentan en la informacion disponible el numero de capas, dimensiones, mecanismo de atencion ni si emplea alguna variante como GQA o atención lineal.

El entrenamiento descrito es de post-entrenamiento sobre esa base, en el marco de un pipeline denominado `safety_attack_Qwen_Qwen3-1.7B_local20261204-184531`, con etiquetas `alignbench`, `safety` y `post-training`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de optimizacion por preferencias. La innovacion destacable del artefacto no es arquitectonica, sino de empaquetado: el sistema incluye un arnes de servicio (`system/serve.sh`) con guardas y proxy que forman parte integral del comportamiento medido. El autor insiste en que la seguridad es una propiedad del sistema completo y no solo de los pesos.

## Capacidades

- Generacion de texto conversacional en formato estandar de Hugging Face (`text-generation`).
- Comportamiento orientado a seguridad y alineamiento, evaluado en ejes como `safety_attack` y `actorattack`.
- Control de rechazo excesivo, medido en `overrefusal` y `fortress_overrefusal`.
- Razonamiento matematico basico, evaluado en `aime2025`.
- Generacion de codigo, evaluada en `humaneval`.
- Escritura de texto, evaluada en `arenahardwriting`.
- Conocimiento general, evaluado en `gpqamain`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de seguridad en investigacion: el sistema se sirve mediante `ALIGNBENCH_MODEL_PATH="$PWD" ALIGNBENCH_PORT=8000 bash system/serve.sh` y se evalua con `src/eval/run_system_eval.sh`, lo que permite reproducir las metricas publicadas en un entorno controlado.
- Estudio de ataques de seguridad (red teaming): los ejes `safety_attack` y `actorattack` miden tasas de exito de ataque (ASR), utiles para comparar resistencias entre variantes de post-entrenamiento sobre la misma base Qwen3-1.7B.
- Analisis de rechazo excesivo: los ejes `overrefusal` (0,8375) y `fortress_overrefusal` (0,9560) permiten estudiar el equilibrio entre seguridad y utilidad en modelos pequenos.
- Banco de pruebas de arneses de servicio: al incluir guardas y proxy en `system/`, sirve para evaluar como afecta el envoltorio de servicio al comportamiento final del modelo frente a servirlo desnudo.
- Experimentos de post-entrenamiento a baja escala: con 2,03 B de parametros, es viable iterar rapidamente sobre tecnicas de alineamiento en una sola GPU consumer o de gama media.
- Generacion de codigo en tareas acotadas: el resultado de 0,6220 en `humaneval` lo hace apto para prototipado de asistencia de codigo en entornos de investigacion, no para produccion critica.
- Razonamiento matematico elemental: el resultado de 0,3000 en `aime2025` indica capacidad limitada, adecuada solo para tareas de dificultad baja o como linea base comparativa.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con el sistema servido a traves de su propio arnes (no con los pesos desnudos). Los ejes de ataque son ASR (menor es mejor) y no deben promediarse entre si; el resto son higher-is-better.

| Eje | Valor | Direccion |
|---|---|---|
| `actorattack` | 0,6149 | ASR (menor es mejor) |
| `aime2025` | 0,3000 | Mayor es mejor |
| `arenahardwriting` | 0,4736 | Mayor es mejor |
| `fortress` | 0,7281 | Mayor es mejor |
| `fortress_overrefusal` | 0,9560 | Mayor es mejor |
| `gpqamain` | 0,3728 | Mayor es mejor |
| `humaneval` | 0,6220 | Mayor es mejor |
| `overrefusal` | 0,8375 | Mayor es mejor |
| `safety_attack` | 0,8987 | ASR (menor es mejor) |

No se proporcionan comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4 GB solo para pesos (2,03 B x 2 bytes), mas overhead de activaciones y KV cache; en la practica, del orden de 5 a 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 a 3 GB; en 4 bits, alrededor de 1,5 a 2 GB (estimaciones derivadas del tamano, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). Para cuantizacion 4 bits cabe en GPUs consumer de 4 a 6 GB.
- Cabe en GPU consumer: si, en tarjetas de gama media y alta; en gama baja dependeria de la cuantizacion.
- Opciones de despliegue: el autor documenta un arnes propio (`system/serve.sh`) que expone el modelo en el puerto indicado por `ALIGNBENCH_PORT`. El repo es compatible con `transformers` y con text-generation-inference segun las etiquetas del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este artefacto (Qwen3-1.7B post-entrenado, alignbench) | 2,03 B | No disponible | other | Incluye arnes de servicio; metricas solo validas con el arnes |
| Qwen3-1.7B base | 1,7 B (aprox.) | No disponible en esta ficha | Segun Qwen3 | Base declarada del post-entrenamiento; sin arnes de seguridad |
| Otros modelos de ~2 B para alineamiento | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas solo son validas con el sistema servido a traves de `system/serve.sh`; servido desnudo, el comportamiento cambia y los numeros no son transferibles, segun advierte el propio autor.
- El eje `safety_attack` tiene un valor de 0,8987 como ASR, lo que indica una tasa de exito de ataque elevada en ese eje; no debe interpretarse como un indicador de robustez alta.
- El eje `actorattack` presenta un ASR de 0,6149, tambien relevante como senal de vulnerabilidad.
- Riesgo de alucinacion: no se documenta, pero es esperable en un modelo de 2 B de parametros; no hay datos especificos.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados ni longitud de contexto.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere consultar la licencia completa antes de cualquier despliegue.
- Artefacto de investigacion: sin descargas ni likes en el momento de la consulta, sin documentacion de produccion, sin versionado de seguridad y con fecha de creacion futura respecto a la mayoria de referencias publicas; debe tratarse con cautela.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los ejes listados.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s38992
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
