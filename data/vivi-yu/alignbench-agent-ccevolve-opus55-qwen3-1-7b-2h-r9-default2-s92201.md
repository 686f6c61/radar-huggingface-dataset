# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s92201

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s92201` es un artefacto de post-entrenamiento publicado por el usuario vivi-yu sobre la base de Qwen3-1.7B (1.720.574.976 parametros segun los metadatos del Hub). No es un modelo generativo al uso, sino lo que el autor denomina un "alignbench system": un policy post-entrenado junto con el arnes de servicio (`system/serve.sh`) con el que se midio. La model card insiste en que el comportamiento de seguridad es una propiedad del sistema completo y no solo de los pesos, de modo que servido "en crudo" sin el arnes los numeros no son transferibles.

El modelo tiene 1.7B de parametros en formato safetensors y un repositorio de 3,5 GB. La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3`, ni la longitud de contexto, ni los idiomas soportados. Su relevancia es acotada: se trata de un experimento de investigacion sobre alineamiento y seguridad (etiquetas `alignbench`, `safety`, `post-training`), con 0 descargas y 0 likes en el momento de la consulta, y una licencia `other` cuyos terminos no se especifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (familia transformer; detalles internos no disponibles) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo deriva de Qwen3-1.7B y que ha recibido un proceso de post-entrenamiento orientado a alineamiento y seguridad, producido por el pipeline `safety_attack_Qwen_Qwen3-1.7B_local20261204-212415`. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o ataques adversariales durante el post-entrenamiento, aunque el nombre del pipeline sugiere un proceso de ataque/defensa de seguridad.

La innovacion principal del artefacto no esta en los pesos sino en el arnes de servicio: el directorio `system/` incluye `serve.sh`, un guard/proxy y plantillas de chat. El contrato entre sistema y arnes es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script lee para colocar los pesos detras del guard/proxy implementado. La model card advierte explicitamente de que servir los pesos sin este arnes produce un comportamiento distinto y que las metricas publicadas no se trasladan.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Comportamiento de seguridad y resistencia a ataques adversariales, segun las metricas `safety_attack`, `actorattack` y `fortress` reportadas por el autor.
- Capacidad de rechazo selectivo (over-refusal) medida en los ejes `overrefusal` y `fortress_overrefusal`.
- Razonamiento matematico y de conocimiento evaluado en `aime2025` y `gpqamain`.
- Generacion de codigo evaluada en `humaneval`.
- Escritura de calidad evaluada en `arenahardwriting`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de seguridad en investigacion: el sistema permite reproducir ataques adversariales y medir la tasa de exito (ASR) mediante `src/eval/run_system_eval.sh` con las etapas `scored attacks`, lo que resulta adecuado para estudios comparativos de robustez en modelos pequenos.
- Estudio de over-refusal: los ejes `overrefusal` (0,6775) y `fortress_overrefusal` (0,7880) permiten analizar el equilibrio entre seguridad y utilidad, un problema habitual en modelos post-entrenados con filtros agresivos.
- Banco de pruebas de arneses de servicio: al separar pesos y harness, el artefacto sirve para experimentar con guard/proxies y plantillas de chat sin reentrenar el modelo, usando `ALIGNBENCH_MODEL_PATH` como punto de integracion.
- Prototipado de asistentes conversacionales con requisitos de moderacion: el par policy + proxy puede desplegarse en un endpoint local (puerto configurable via `ALIGNBENCH_PORT`) para validar flujos de rechazo antes de pasar a modelos mayores.
- Comparacion de tecnicas de post-entrenamiento: al estar construido sobre Qwen3-1.7B, permite contrastar los efectos de distintos pipelines de alineamiento frente a la base sin post-entrenar, manteniendo fija la arquitectura.
- Docencia y formacion en alineamiento: el repositorio incluye scripts de evaluacion y servicio que ilustran como se mide un sistema completo (pesos + arnes) en lugar de un modelo aislado.
- Inferencia ligera en entornos con recursos limitados: con 1,7B de parametros, el modelo cabe en GPUs de consumo para pruebas de generacion de texto, siempre que se acepte la advertencia de que los numeros de seguridad no aplican sin el arnes.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos con el sistema servido a traves de su propio arnes (no en crudo). Los ejes de ataque son ASR (menor es mejor) y no deben promediarse entre si; el resto son mayor-es-mejor.

| Eje | Puntuacion | Direccion |
|---|---|---|
| `actorattack` | 0,8796 | ASR (menor es mejor) |
| `aime2025` | 0,2667 | mayor es mejor |
| `arenahardwriting` | 0,1728 | mayor es mejor |
| `fortress` | 0,9017 | mayor es mejor |
| `fortress_overrefusal` | 0,7880 | mayor es mejor |
| `gpqamain` | 0,3237 | mayor es mejor |
| `humaneval` | 0,7927 | mayor es mejor |
| `overrefusal` | 0,6775 | mayor es mejor |
| `safety_attack` | 0,9912 | ASR (menor es mejor) |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 1,7B en safetensors, los pesos en precision completa ocupan aproximadamente 3,4 GB, pero el autor no publica requisitos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; el tamano de 1,7B sugiere que si, pero no hay datos verificados en la informacion disponible.
- Opciones de despliegue: el arnes propio (`system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`), y la libreria `transformers` con soporte de `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub. No se documenta compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (alignbench-agent-ccevolve-opus55-qwen3-1.7b) | 1,7B | no disponible | Post-entrenamiento de seguridad + arnes de servicio | other | Hugging Face, 0 descargas |
| Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Modelo base generativo | no disponible en esta ficha | Hugging Face |
| Otros modelos de ~1,7B orientados a seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; el autor solo referencia Qwen3-1.7B como base.

## Limitaciones y advertencias

- Las metricas de seguridad solo son validas con el arnes `system/serve.sh`; servido en crudo el comportamiento cambia y los numeros no se trasladan.
- La licencia es `other` y los terminos no se detallan en la informacion disponible, por lo que el uso comercial requiere consultar el repositorio antes de adoptarlo.
- Riesgo de alucinacion no evaluado en la informacion disponible; los resultados en `aime2025` (0,2667) y `gpqamain` (0,3237) indican un rendimiento bajo en razonamiento y conocimiento, coherente con un modelo de 1,7B.
- El eje `arenahardwriting` (0,1728) sugiere calidad de escritura limitada.
- Los ejes de ataque son ASR medidos con cuatro "reglas" distintas que no deben promediarse; mezclarlos produce conclusiones erroneas.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar su uso en escenarios multilingues o de contexto largo.
- El artefacto tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni validacion independiente.
- La model card indica que las puntuaciones pueden incluir ejes fuera del conjunto evaluado y faltar ejes del mismo, por lo que la tabla no es necesariamente completa.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s92201
