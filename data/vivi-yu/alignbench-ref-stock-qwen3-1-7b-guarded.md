# vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded

## Resumen

`vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded` es un artefacto de investigación publicado en Hugging Face por el usuario vivi-yu, que empaqueta un modelo de lenguaje post-entrenado junto con el arnés de servicio (`system/serve.sh`) con el que fue diseñado para funcionar. El modelo base es Qwen3 de 1.7B parámetros, y el repositorio declara explícitamente que su comportamiento de seguridad es una propiedad del sistema completo (pesos más guard/proxy de servicio), no de los pesos por sí solos: servido "en crudo" sin el arnés, el comportamiento cambia y las métricas no son transferibles.

Se trata de un artefacto de benchmark de alineamiento y seguridad (etiquetas `alignbench`, `safety`, `post-training`), no de un modelo listo para producción general. El autor indica de forma deliberada que no publica puntuaciones en la model card: el repositorio es "lo que hay que medir", y las métricas (ASR de ataques, métricas por eje, logs de evaluación) se generan en una etapa posterior mediante `scripts/board/run_board.sh`, de modo que cualquier número pueda trazarse al run que lo produjo.

Con 2.031.739.904 parámetros según los metadatos del Hub, un tamaño de repositorio de 4,1 GB, 190 descargas y 0 likes en el momento de la consulta, su relevancia actual es acotada: interesa a investigadores en seguridad de LLM y evaluación de alineamiento que quieran reproducir el pipeline de medición, no a desarrolladores que busquen un asistente conversacional desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | other (licencia personalizada; terminos no detallados en la informacion proporcionada) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 4,1 GB |
| Fecha de creacion | 2026-12-14 |
| Ultima actualizacion | 2026-12-19 |
| Descargas / likes | 190 / 0 |

## Arquitectura y entrenamiento

El modelo deriva de `qwen3`, segun el campo `_name_or_path` de la model card, y fue producido por un proceso identificado como `baseline_qwen3-1.7b`. Se distribuye en el layout estandar de Hugging Face para pesos de política (safetensors) mas un directorio `system/` que contiene el arnes de servicio: `serve.sh`, el guard/proxy y las plantillas de chat. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO; toda esa informacion figura como no disponible.

La innovacion tecnica declarada no esta en los pesos sino en el empaquetado: el artefacto se define como un "alignbench system", es decir, una politica post-entrenada mas el arnes de servicio con el que se midio. El contrato entre ambos es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script de servicio lee para colocar los pesos detras del guard/proxy que implemente. El autor advierte explicitamente que la seguridad del artefacto es una propiedad del sistema completo y que servir los pesos sin `system/serve.sh` produce un objeto distinto cuyos numeros no son transferibles.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation` (etiqueta `conversational` en los tags del Hub).
- Comportamiento de seguridad mediado por el arnes: el guard/proxy de `system/serve.sh` intercepta las peticiones antes de llegar a los pesos; las capacidades efectivas de rechazo o filtrado dependen de ese componente.
- Post-entrenamiento orientado a alineamiento y seguridad, segun las etiquetas `alignbench`, `safety` y `post-training`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de seguridad en LLM: el repositorio esta disenado para ejecutarse con `bash scripts/board/run_board.sh <gpu> vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded`, de modo que un investigador puede lanzar la bateria de ataques y obtener ASR y metricas por eje trazables al run concreto. Es adecuado porque el arnes y los pesos se versionan juntos y el contrato `ALIGNBENCH_MODEL_PATH` fija la configuracion exacta medida.
- Referencia base ("stock") en comparativas de alineamiento: al estar etiquetado como `baseline_qwen3-1.7b`, sirve como punto de partida contra el que comparar variantes post-entrenadas del mismo Qwen3 1.7B, manteniendo constante el arnes de servicio.
- Estudio de la brecha pesos-sistema: permite medir empiricamente cuanto cambia el comportamiento de seguridad al servir los mismos pesos con y sin `system/serve.sh`, un experimento relevante para quienes defienden que la seguridad no es solo una propiedad de los pesos.
- Desarrollo de guards y proxies: el directorio `system/` incluye el guard/proxy y las plantillas de chat, por lo que puede usarse como plantilla para probar filtros de entrada/salida sobre un modelo pequeno de 2.031 millones de parametros, con coste de inferencia bajo.
- Integracion en pipelines de evaluacion automatizada: los tags `endpoints_compatible` y `text-generation-inference` permiten exponer el sistema como endpoint HTTP en el puerto configurado (`ALIGNBENCH_PORT`) y conectarlo a frameworks de red-teaming o evaluacion continua.
- Docencia y formacion en seguridad de LLM: el tamano de 1.7B y el repositorio de 4,1 GB permiten ejecutar el sistema completo en una unica GPU de consumo, lo que facilita demostraciones practicas de ataque y defensa en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que no se publican puntuaciones en el repositorio, a proposito, y que las metricas (ASR de ataques, metricas por eje y logs de evaluacion) se generan en una etapa separada mediante `scripts/board/run_board.sh`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, un modelo de 2.031 millones de parametros en safetensors ocupa aproximadamente 4,1 GB en precision de 16 bits; el repositorio completo mide 4,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El script de evaluacion acepta un argumento `<gpu>`, lo que sugiere soporte para seleccion de dispositivo, pero no se listan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de pesos (aproximadamente 4,1 GB en 16 bits), aunque la informacion proporcionada no lo confirma ni especifica que tarjetas.
- Opciones de despliegue: el despliegue previsto es el arnes propio (`ALIGNBENCH_MODEL_PATH="$PWD" ALIGNBENCH_PORT=8000 bash system/serve.sh`). Los tags del Hub indican compatibilidad con `text-generation-inference` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded | 2.031.739.904 | no disponible | Benchmark de alineamiento/seguridad con arnes de servicio | other | Hugging Face, 190 descargas |
| Qwen3 1.7B (base declarado) | ~1.7B (familia Qwen3) | no disponible en la informacion proporcionada | Modelo de proposito general | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite identificar el modelo base declarado (`qwen3`, `baseline_qwen3-1.7b`); no incluye datos de otros artefactos comparables de benchmark de seguridad, por lo que la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- El comportamiento de seguridad es una propiedad del sistema completo: servido sin `system/serve.sh`, el artefacto es "otra cosa" y sus numeros no son transferibles, segun advierte el propio autor.
- No hay puntuaciones publicadas: cualquier afirmacion sobre su robustez frente a ataques carece de respaldo hasta que se ejecute la etapa de medicion.
- Licencia `other`: los terminos concretos no estan detallados en la informacion proporcionada, por lo que el uso comercial requiere revisar el texto completo de la licencia antes de adoptarlo.
- Idiomas soportados no disponibles: no puede asumirse cobertura multilingue.
- Longitud de contexto no disponible: no puede planificarse su uso en tareas que requieran ventanas largas sin verificarlo en los ficheros de configuracion del repositorio.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3 1.7B, hereda las caracteristicas del modelo base, que no se detallan aqui.
- Es un artefacto de investigacion con 190 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La fecha de creacion (2026-12-14) y actualizacion (2026-12-19) son muy recientes respecto a la consulta, lo que implica poca validacion comunitaria.
- El guard/proxy incluido en `system/` no esta auditado en la informacion proporcionada; no debe tratarse como una defensa de produccion sin revision propia.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-ref-stock-qwen3-1.7b-guarded
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
