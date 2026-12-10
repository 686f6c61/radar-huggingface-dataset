# open-athena/tinker-qwen3.5-9b-native-sft-step-400

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) extraido del paso 400 de un entrenamiento SFT de 3.000 pasos sobre el modelo base Qwen/Qwen3.5-9B-Base, realizado por el colectivo open-athena en el marco de un esfuerzo de reproduccion del pipeline Tinker. No es un modelo completo ni un checkpoint final: es un artefacto intermedio de investigacion que preserva los pesos del adaptador en su forma fusionada QKV, lista para inferencia, junto con el checkpoint original de Axolotl (20 ficheros) necesario para reanudar el entrenamiento.

El modelo base es un transformer denso de 9.000 millones de parametros de la familia Qwen3.5, y el adaptador tiene rango 128. La relevancia de esta publicacion es metodologica: documenta con hashes SHA-256, revisiones exactas del modelo base y del fork de Axolotl, y artefactos duraderos en S3, un flujo reproducible de SFT y de actualizacion OPD (on-policy distillation) con evaluacion en AIME 2024. Resulta util para investigadores que quieran auditar o extender la reproduccion, no para despliegue en produccion.

El checkpoint parte de una evaluacion de 19/30 en AIME 2024 (muestra unica, sin truncamientos), y una unica actualizacion OPD con 512 prompts de DeepMath y cuatro rollouts por prompt produjo un checkpoint separado que puntuo 26/30 en bruto. El autor advierte explicitamente de que el SFT original de Axolotl y el optimizador alojado en Tinker no son identicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B) con adaptador LoRA de rango 128 sobre atencion QKV fusionada |
| Parametros totales | 9.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; checkpoint Axolotl con optimizer.pt |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-9B-Base (revision 68c46c4b3498877f3ef123c856ecfde50c39f404) |
| Rango LoRA | 128 |
| Paso de entrenamiento | 400 de 3.000 |
| Tamano del repo | 10,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B-Base, un transformer denso de 9.000 millones de parametros. El entrenamiento SFT se realizo con Axolotl usando un stream OpenThoughts3 de 384.000 filas con semilla 0, y el adaptador resultante tiene rango 128. La conversion de los factores Q/K/V separados a un formato QKV fusionado la realizo el fork de Axolotl de Marin en la revision d5ae94ae7446d3f3fc4ebc8d97fd9d00319f9811. El autor senala que el SFT original de Axolotl y el optimizador alojado en Tinker no son identicos, lo que introduce una fuente de divergencia respecto a la reproduccion objetivo.

El repositorio separa dos artefactos: en la raiz, el adaptador fusionado para inferencia y carga OPD; en sft-training-checkpoint-400/, el checkpoint original de Axolotl con 20 ficheros que incluye el adaptador QKV separado, el estado del optimizador, el scheduler, el estado RNG, el tokenizer, el estado del trainer y checkpoint-commit.json. Este segundo directorio es imprescindible para reanudar el SFT, no solo para cargar los pesos del paso 400. Los hashes SHA-256 publicados permiten verificar la integridad de adapter_config.json (ab604790...b131), adapter_model.safetensors (50a45102...45b0), el adaptador QKV separado (684f168d...e1352) y optimizer.pt (376e4aec...a445). Como innovacion metodologica, el autor documenta una actualizacion OPD nativa de MarinSkyRL con 512 prompts de DeepMath y cuatro rollouts de estudiante por prompt.

## Capacidades

- Generacion de texto y razonamiento de tipo matematico, heredados del modelo base y reforzados por el SFT sobre OpenThoughts3.
- Resolucion de problemas de competicion: la evaluacion en AIME 2024 es el unico dato de capacidad publicado.
- Aprendizaje por destilacion on-policy: el adaptador sirve como punto de partida para actualizaciones OPD con MarinSkyRL.
- Reanudacion de entrenamiento: el checkpoint de Axolotl permite continuar el SFT desde el paso 400.
- Capacidades de codigo, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de SFT: cargar el adaptador fusionado con la revision exacta del modelo base y verificar los hashes SHA-256 para auditar la cadena de entrenamiento.
- Reanudacion de entrenamiento: usar sft-training-checkpoint-400/ con su optimizer.pt, scheduler y estado RNG para continuar el SFT mas alla del paso 400 sin reiniciar desde cero.
- Investigacion en destilacion on-policy: emplear el adaptador como estudiante inicial en actualizaciones OPD con MarinSkyRL, replicando la configuracion de 512 prompts de DeepMath y cuatro rollouts por prompt.
- Evaluacion de razonamiento matematico: ejecutar el protocolo de AIME 2024 descrito en el README de MarinSkyRL para comparar el paso 400 con checkpoints posteriores.
- Estudio de conversiones de adaptadores: analizar la transformacion de factores Q/K/V separados a QKV fusionado realizada por el fork de Axolotl de Marin, comparando ambos artefactos.
- Base para fine-tuning posterior: partir de un adaptador de rango 128 ya entrenado en OpenThoughts3 para experimentos de ajuste con dominios especificos, aunque el autor no garantiza el rendimiento fuera del pipeline documentado.
- Docencia y formacion: ilustrar un flujo reproducible de SFT con trazabilidad completa de revisiones, datos y artefactos duraderos.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| AIME 2024 (paso 400, muestra unica) | 19/30 | Sin truncamientos |
| AIME 2024 (tras una actualizacion OPD) | 26/30 en bruto; 26/28 entre respuestas completadas | Dos respuestas truncadas; marcada como no comparable en su manifiesto |

El autor advierte de que las repeticiones estocasticas pueden no reproducir la misma puntuacion de muestra unica. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.5-9B y de la cuantizacion elegida.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; un modelo denso de 9.000 millones requiere cuantizacion para encajar en GPU de consumo, pero el autor no publica requisitos.
- Opciones de despliegue: carga via PEFT sobre el modelo base; el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa 10,3 GB, incluyendo el checkpoint de entrenamiento completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-athena/tinker-qwen3.5-9b-native-sft-step-400 | 9.000 M (base) + LoRA rango 128 | no disponible | AIME 2024: 19/30 | no disponible | Hugging Face, 9 descargas |
| Qwen/Qwen3.5-9B-Base | 9.000 M | no disponible | no disponible | no disponible | Hugging Face |
| Checkpoint OPD derivado (MarinSkyRL) | 9.000 M (base) + LoRA | no disponible | AIME 2024: 26/30 | no disponible | Artefactos en S3 y README de MarinSkyRL |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio modelo base y del checkpoint derivado.

## Limitaciones y advertencias

- Es un checkpoint intermedio del paso 400 de 3.000, no la reproduccion final de Tinker; el autor lo califica explicitamente como no definitivo.
- El SFT original de Axolotl y el optimizador alojado en Tinker no son identicos, por lo que la reproduccion no es exacta.
- La evaluacion en AIME 2024 es de muestra unica y estocastica; no debe interpretarse como una medida estable de capacidad.
- La evaluacion del checkpoint OPD esta marcada como no comparable por dos truncamientos.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Solo 9 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- El repositorio incluye el estado del optimizador y del entrenamiento (10,3 GB), lo que aumenta el coste de almacenamiento frente a un adaptador de inferencia puro.
- No se documentan requisitos de hardware ni opciones de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/tinker-qwen3.5-9b-native-sft-step-400
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README de reproduccion de MarinSkyRL: https://github.com/marin-community/MarinSkyRL/blob/main/skyrl-train/ci/opd/tinker_repro/README.md#step-400-sft-and-one-step-opd-result
- Repositorio MarinSkyRL: https://github.com/marin-community/MarinSkyRL
- Artefacto original en S3: s3://marin-us-east-02a/iris/cw-rno2a/experiments/tinker-native-repro/20260916t/sft-full/peft/checkpoint-400/
