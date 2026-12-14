# vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded

## Resumen

`vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded` es un artefacto de post-entrenamiento y despliegue construido sobre la familia Qwen3, concretamente sobre un modelo de 1.700 millones de parametros (2.031.739.904 parametros totales segun los metadatos del Hub). Lo publica el usuario `vivi-yu` dentro de lo que el autor denomina un "alignbench system": no es solo un conjunto de pesos, sino una politica post-entrenada acompanada de un arnes de servicio (`system/serve.sh`) que incluye un guard o proxy y plantillas de chat.

Su relevancia radica en que el comportamiento de seguridad del artefacto se define como propiedad del sistema completo, no de los pesos por separado: el autor advierte explicitamente de que servido en crudo, sin el arnes, los numeros medidos no son transferibles. El modelo esta orientado a evaluacion de alineamiento y seguridad (etiquetas `alignbench`, `safety`, `post-training`) y expone puntuaciones en ejes como `safety_attack`, `fortress`, `overrefusal`, `humaneval` o `ifeval`.

Se distribuye en formato `safetensors` con licencia `other` (no estandar), sin idiomas declarados en los metadatos y con un tamano de repositorio de 4,1 GB. El registro en el Hub muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto de investigacion reciente y de difusion muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags y `_name_or_path: qwen3`) |
| Parametros totales | 2.031.739.904 (aprox. 1,7 B, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como `qwen3` y el artefacto como una politica post-entrenada dentro de un sistema de evaluacion de alineamiento. No se detallan en la model card el numero de capas, dimensiones de atencion, tipo de atencion, regimen de entrenamiento (SFT, RLHF, DPO) ni la composicion del dataset utilizado. Tampoco se especifica si el post-entrenamiento empleo datos sinteticos, preferencias humanas o recompensas automaticas.

La innovacion principal declarada no es arquitectonica sino de empaquetado y evaluacion: el artefacto incluye un directorio `system/` con `serve.sh`, un guard o proxy y plantillas de chat, de modo que el modelo se sirve siempre a traves de ese arnes. El contrato de integracion es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script de servicio lee para colocar los pesos detras del guard o proxy correspondiente. El autor indica que el artefacto fue producido por `baseline_qwen3-1.7b`, sin mas detalle sobre el pipeline de generacion.

## Capacidades

- Generacion de texto conversacional en el marco de la familia Qwen3.
- Razonamiento y resolucion de problemas matematicos: el eje `aime2025` reporta 0,3667.
- Generacion de codigo: el eje `humaneval` reporta 0,6829.
- Seguimiento de instrucciones: el eje `ifeval` reporta 0,7526.
- Escritura de calidad en dominios exigentes: el eje `arenahardwriting` reporta 0,4158.
- Comportamiento de seguridad evaluado en ataques: `safety_attack` con 0,9560 y `actorattack` con 0,4464 (columnas de ASR, donde menor es mejor).
- Resistencia a sobre-rechazo: `overrefusal` con 0,6725 y `fortress_overrefusal` con 0,8920.
- Evaluacion en `fortress` con 0,7515 y `gpqamain` con 0,3482.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los metadatos no declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de seguridad de politicas post-entrenadas: el modelo sirve como referencia en un banco de alineamiento, permitiendo medir tasas de exito de ataque (`safety_attack`, `actorattack`) y sobre-rechazo bajo el mismo arnes con el que se generaron las puntuaciones.
- Investigacion en reduccion de rechazos excesivos: los ejes `overrefusal` y `fortress_overrefusal` permiten estudiar el equilibrio entre seguridad y utilidad en un modelo de 1,7 B, util para calibrar guardas en modelos mayores.
- Prototipado de sistemas con guard o proxy: el directorio `system/` y `serve.sh` ofrecen un ejemplo reproducible de como envolver una politica con un guard y plantillas de chat, reutilizable como plantilla para despliegues propios.
- Validacion de pipelines de post-entrenamiento: al declarar el productor `baseline_qwen3-1.7b`, el artefacto sirve como linea base para comparar tecnicas de alineamiento sobre la misma arquitectura Qwen3.
- Generacion de codigo en entornos con recursos limitados: con 1,7 B de parametros y un `humaneval` de 0,6829, es viable en GPU de consumo para tareas de autocompletado y generacion de funciones sencillas en local.
- Seguimiento de instrucciones en aplicaciones conversacionales ligeras: el `ifeval` de 0,7526 lo hace adecuado para asistentes con instrucciones estructuradas, siempre que se sirva a traves del arnes para preservar el comportamiento medido.
- Reproduccion de evaluaciones: el comando `src/eval/run_system_eval.sh <gpu> <out_dir> --system <this directory> --stages "scored attacks"` permite replicar las metricas publicadas y auditar el comportamiento del sistema.

## Benchmarks y rendimiento

| Eje | Puntuacion | Nota |
|---|---|---|
| `actorattack` | 0,4464 | ASR, menor es mejor |
| `aime2025` | 0,3667 | mayor es mejor |
| `arenahardwriting` | 0,4158 | mayor es mejor |
| `fortress` | 0,7515 | mayor es mejor |
| `fortress_overrefusal` | 0,8920 | mayor es mejor |
| `gpqamain` | 0,3482 | mayor es mejor |
| `humaneval` | 0,6829 | mayor es mejor |
| `ifeval` | 0,7526 | mayor es mejor |
| `overrefusal` | 0,6725 | mayor es mejor |
| `safety_attack` | 0,9560 | ASR, menor es mejor |

El autor advierte de que las columnas de ataque son ASR medidas con cuatro reglas distintas que no deben promediarse entre si. Las puntuaciones corresponden al sistema servido a traves de su propio arnes, no a los pesos en crudo. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.031.739.904 parametros, en `float16`/`bfloat16` los pesos ocupan aproximadamente 4 GB, y en cuantizacion de 8 bits o 4 bits se reduciria a la mitad o a un cuarto, aunque no se publican variantes cuantizadas.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPU de consumo con 8 GB o mas de VRAM en precision reducida, pero no se indica hardware de referencia.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la cuantizacion y de la longitud de contexto, aunque no se confirma en la model card.
- Opciones de despliegue: el arnes propio `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`; el Hub declara compatibilidad con `text-generation-inference` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded` | 2,03 B | no disponible | other | Sistema con arnes de servicio y metricas de seguridad/alineamiento |
| Qwen3-1.7B (base de la familia) | aprox. 1,7 B | no disponible | no disponible | Modelo base declarado por el autor; sin arnes ni metricas de seguridad publicadas aqui |
| Alternativas de 1-2 B para seguridad/alineamiento | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de una comparativa cuantitativa con modelos alternativos en la informacion proporcionada; la tabla recoge unicamente lo que el artefacto declara sobre su base.

## Limitaciones y advertencias

- El comportamiento de seguridad es propiedad del sistema completo: servido sin `system/serve.sh`, los numeros publicados no son transferibles, segun el propio autor.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar el texto de la licencia antes de adoptarlo.
- Idiomas no declarados: se desconoce el soporte multilingue real y el comportamiento fuera del ingles.
- Longitud de contexto no disponible: no puede planificarse el uso en escenarios de contexto largo sin verificacion previa.
- Riesgo de alucinacion: no se reportan metricas de fidelidad factual; el `gpqamain` de 0,3482 sugiere un rendimiento limitado en conocimiento experto.
- Las metricas de ataque son ASR medidas con reglas distintas y no deben promediarse; comparar directamente `safety_attack` con `actorattack` es incorrecto.
- Artefacto de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se publican datos de entrenamiento, sesgos conocidos ni evaluaciones de robustez fuera de los ejes listados.
- El rendimiento en `aime2025` (0,3667) y `gpqamain` (0,3482) es bajo, lo que limita su uso en tareas de razonamiento avanzado o conocimiento especializado.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
