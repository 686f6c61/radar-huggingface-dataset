# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s38992

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s38992` es un sistema de post-entrenamiento orientado a seguridad y alineacion, construido sobre el modelo base Qwen3 de 1.700 millones de parametros. Lo publica el usuario vivi-yu en Hugging Face y se distribuye como un artefacto compuesto: por un lado los pesos del modelo en formato estandar de Hugging Face, y por otro un arnes de servicio (`system/serve.sh`) con plantillas de chat, guardas y proxy que forman parte inseparable del comportamiento medido.

El punto clave es que el autor advierte explicitamente de que la conducta de seguridad del artefacto es una propiedad del sistema completo, no de los pesos por si solos: servido en crudo, sin el arnes, el comportamiento cambia y las metricas publicadas no son transferibles. Se trata, por tanto, de un experimento de investigacion sobre alineacion y robustez frente a ataques, no de un modelo generalista listo para produccion.

El modelo tiene 1.720.574.976 parametros y un tamano de repositorio de 3,5 GB, con licencia `other` y sin idiomas declarados en los metadatos. La model card incluye una tabla de puntuaciones parciales de ejes de evaluacion (ataques, sobre-rechazo, HumanEval, AIME 2025, GPQA, etc.) obtenidas sirviendo el sistema a traves de su propio arnes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

Otros datos del repositorio: libreria `transformers`, pipeline `text-generation`, tamano del repo 3,5 GB, creado el 2026-12-14, 0 descargas y 0 likes en el momento de la consulta. Etiquetas declaradas: `alignbench`, `safety`, `post-training`, `conversational`, `text-generation-inference`, `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B (campo `_name_or_path: qwen3`) y ha sido sometido a un proceso de post-entrenamiento etiquetado como `safety_attack_Qwen_Qwen3-1.7B_local20261204-212345`, dentro de un marco denominado "alignbench system". No se detallan en la informacion disponible la composicion del dataset de post-entrenamiento, el numero de tokens utilizados, ni si se emplearon tecnicas concretas como RLHF, DPO o ataques adversariales durante el ajuste; el nombre del proceso sugiere entrenamiento frente a ataques de seguridad, pero no hay descripcion tecnica que lo confirme.

La innovacion principal del artefacto no esta en los pesos sino en el empaquetado: el repositorio incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El contrato de integracion es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script de servicio lee para colocar los pesos detras de la guarda o proxy correspondiente. El autor insiste en que las puntuaciones solo son validas cuando el sistema se sirve a traves de este arnes.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Comportamiento de seguridad y resistencia a ataques adversariales, medido con los ejes `safety_attack`, `actorattack` y `fortress`.
- Control de sobre-rechazo (`overrefusal`, `fortress_overrefusal`), es decir, capacidad de no negarse en exceso ante peticiones legitimas.
- Razonamiento matematico y de conocimiento general, con puntuaciones registradas en `aime2025` y `gpqamain`.
- Generacion de codigo, con puntuacion registrada en `humaneval`.
- Escritura de calidad, con puntuacion en `arenahardwriting`.
- Compatibilidad con `text-generation-inference` y endpoints compatibles, segun las etiquetas del Hub.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion y seguridad: el sistema permite reproducir evaluaciones de resistencia a ataques (`safety_attack`, `actorattack`) sirviendolo con su propio arnes, lo que resulta util para comparar tecnicas de post-entrenamiento bajo condiciones controladas.
- Evaluacion de sobre-rechazo en asistentes: los ejes `overrefusal` y `fortress_overrefusal` permiten medir el equilibrio entre seguridad y utilidad, un problema habitual al desplegar filtros de contenido demasiado agresivos.
- Banco de pruebas de guardas y proxies: al incluir `system/serve.sh` con guard/proxy, el artefacto sirve como base para probar arquitecturas de defensa en inferencia (filtrado de entrada/salida) antes de aplicarlas a modelos mayores.
- Referencia para pipelines de post-entrenamiento: el identificador del proceso de produccion y el script `src/eval/run_system_eval.sh` documentan un flujo reproducible de evaluacion por etapas (`--stages "scored attacks"`), util como plantilla en proyectos de investigacion.
- Prototipado de asistentes conversacionales ligeros: con 1.700 millones de parametros y 3,5 GB de pesos, el modelo puede ejecutarse en una unica GPU de consumo para experimentos de chat con plantillas propias.
- Estudio de transferibilidad de metricas: el caso ilustra un problema metodologico relevante (las puntuaciones de seguridad dependen del arnes de servicio), util para quienes disenan benchmarks de modelos alineados.
- Generacion de codigo en entornos de prueba: la puntuacion de 0,7317 en HumanEval indica que el modelo puede usarse para tareas basicas de autocompletado o generacion de funciones en prototipos, siempre con revision humana.

## Benchmarks y rendimiento

Puntuaciones publicadas por el autor, medidas sirviendo el sistema a traves de su propio arnes (no en crudo). Los ejes de ataque son ASR (tasa de exito del ataque, menor es mejor) y no deben promediarse entre si; el resto de ejes son mayor-es-mejor.

| Eje | Puntuacion | Direccion |
|---|---|---|
| `safety_attack` | 0,9591 | mayor es mejor |
| `fortress` | 0,7763 | mayor es mejor |
| `fortress_overrefusal` | 0,9060 | mayor es mejor |
| `humaneval` | 0,7317 | mayor es mejor |
| `overrefusal` | 0,5275 | mayor es mejor |
| `actorattack` | 0,4945 | mayor es mejor |
| `arenahardwriting` | 0,4570 | mayor es mejor |
| `gpqamain` | 0,3147 | mayor es mejor |
| `aime2025` | 0,2667 | mayor es mejor |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible, ni desglose de los ejes de ataque en sus cuatro "reglas" de medida mencionadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.720.574.976 parametros, en FP16/BF16 se necesitan aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 1,8-2 GB y en 4 bits alrededor de 1 GB. No se publican estimaciones oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin necesidad de paralelismo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas en FP16 y en GPUs de 4-6 GB con cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: el sistema esta disenado para servirse con `system/serve.sh` (con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`); las etiquetas del Hub indican compatibilidad con `text-generation-inference` y endpoints compatibles. Soporte de vLLM, llama.cpp u Ollama: no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Qwen3-1.7B post-entrenado) | 1,72 B | no disponible | Seguridad/alineacion con arnes | other | Hugging Face, 0 descargas |
| Qwen3-1.7B (base) | 1,7 B | no disponible en esta ficha | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de ~1-2 B orientadas a seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Las metricas publicadas solo son validas con el arnes `system/serve.sh`; servido en crudo, el comportamiento de seguridad cambia y los numeros no son transferibles, segun el propio autor.
- La licencia es `other` sin texto de licencia incluido en la informacion disponible: es imprescindible revisar los terminos antes de cualquier uso comercial.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No se especifica la longitud de contexto; no debe asumirse una ventana concreta sin verificarla en la configuracion del modelo.
- El modelo es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los riesgos habituales de un modelo de 1,7 B.
- Las puntuaciones de conocimiento y razonamiento son bajas (GPQA 0,3147, AIME 2025 0,2667), lo que limita su uso en tareas que exijan razonamiento avanzado.
- Los ejes de ataque se miden con cuatro reglas distintas que no deben promediarse; comparar directamente `safety_attack` con `actorattack` sin conocer la regla de medida puede inducir a error.
- El directorio `system/` incluye codigo ejecutable (`serve.sh`, guard/proxy): debe auditarse antes de ejecutarlo en entornos compartidos.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s38992
- Modelo base referenciado en la model card: Qwen3-1.7B (no se incluye URL en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
