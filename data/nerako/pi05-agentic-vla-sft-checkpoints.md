# nerako/pi05-agentic-vla-sft-checkpoints

## Resumen

`nerako/pi05-agentic-vla-sft-checkpoints` es un repositorio de checkpoints de politicas de vision-language-action (VLA) basadas en la arquitectura pi0.5 de openpi, publicadas por el usuario nerako. El modelo parte del checkpoint `JSLdr/pi05-droid-jointpos-agentic-vla-v2` y se ha ajustado mediante supervised fine-tuning (SFT) sobre demostraciones de agarre de objetos en una mesa simulada, con el objetivo de evaluar si el razonamiento espacial explicito mejora el control de un brazo robotico.

El repositorio agrupa tres variantes de politica entrenadas durante 25.000 pasos cada una: una linea base que recibe solo RGB externo y de muneca, estado del robot e instruccion original; una variante que anade coordenadas normalizadas del centro del objeto objetivo cada cuatro consultas; y una variante que anade un vector XYZ y una distancia en centimetros entre pinza y objetivo. La relevancia actual reside en que explora la incorporacion de informacion espacial estructurada en politicas VLA para robotica de manipulacion, un area donde la fusion de vision, lenguaje y accion con grounding geometrico es un cuello de botella.

El repositorio ocupa 97,4 GB e incluye pesos en safetensors, configuracion de entrenamiento, estadisticas de normalizacion de DROID y, para entrenamiento, el estado del optimizador y metadatos. La licencia no esta declarada y el unico idioma indicado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5 de openpi, basada en transformer multimodal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento, safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (mas `optimizer.pt` y `metadata.pt` para entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue la familia pi0.5 de openpi, una arquitectura VLA que combina un backbone de vision-lenguaje con un cabezal de accion que emite comandos de robot a partir de observaciones visuales, estado del robot e instrucciones en lenguaje natural. No se dispone de detalles publicados sobre el numero de parametros, la composicion exacta del backbone ni la longitud de contexto en la informacion proporcionada.

El entrenamiento consiste en SFT sobre dos datasets propios de nerako: `nerako/Spatial-Reasoning-VLA-SFT` y `nerako/Spatial-Reasoning-VLA-SFT-Stage2-Part2`, compuestos por demostraciones de agarre en mesa simulada. Las tres variantes se entrenaron 25.000 pasos partiendo de `JSLdr/pi05-droid-jointpos-agentic-vla-v2`. La innovacion destacable es la inyeccion periodica de informacion espacial explicita (coordenadas del objetivo o vector pinza-objetivo) cada cuatro consultas de politica, lo que permite comparar el efecto del grounding geometrico frente a la instruccion original. No se indica si se empleo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Control de robot manipulador mediante politica VLA: genera acciones de pinza y brazo a partir de observaciones.
- Entrada multimodal: imagenes RGB externas y de muneca, estado del robot e instruccion en lenguaje natural.
- Razonamiento espacial opcional: acepta coordenadas normalizadas del centro del objeto o un vector XYZ con distancia en centimetros como entrada adicional.
- Ejecucion de politicas de agarre en entornos de mesa simulados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Investigacion en manipulacion robotica: comparar las tres variantes (linea base, punto objetivo y vector pinza-objetivo) para medir el impacto del grounding espacial en tareas de agarre.
- Evaluacion de politicas VLA en simulacion: cargar un checkpoint con `snapshot_download` y ejecutar inferencia en un entorno de mesa simulado con observaciones RGB y estado del robot.
- Desarrollo de pipelines de robotica con openpi: integrar el checkpoint en el framework openpi para reproducir experimentos de SFT sobre DROID.
- Estudio de prompting geometrico: usar la variante de vector pinza-objetivo para analizar como la distancia en centimetros afecta la precision del agarre.
- Fine-tuning posterior: reutilizar el checkpoint junto con `optimizer.pt` y `metadata.pt` para continuar el entrenamiento sobre nuevos datasets de demostraciones.
- Benchmarking interno de arquitecturas VLA: servir como referencia base frente a otros checkpoints pi0.5 en tareas de agarre simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 97,4 GB, pero cada checkpoint individual es un subconjunto del mismo y su tamano exacto no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio sugiere que la inferencia completa probablemente requiera GPU de datacenter, pero no se confirma.
- Opciones de despliegue: inferencia via openpi con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerako/pi05-agentic-vla-sft-checkpoints | no disponible | no disponible | VLA robotica (agarre simulado) | no disponible | Hugging Face |
| JSLdr/pi05-droid-jointpos-agentic-vla-v2 | no disponible | no disponible | VLA robotica (modelo base) | no disponible | Hugging Face |
| nerako/pi05-spatial-reasoning-vla-sft-25k | no disponible | no disponible | VLA robotica (linea base original) | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Entrenado exclusivamente sobre demostraciones de agarre en mesa simulada; la transferencia a robots reales no esta documentada.
- Solo soporta ingles en las instrucciones.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a la linea base ni frente a otros modelos.
- El repositorio contiene tres checkpoints y artefactos de entrenamiento; es necesario seleccionar el subconjunto correcto al descargar para evitar consumir 97,4 GB innecesariamente.
- Riesgo de sobreajuste al entorno simulado y al dataset especifico de nerako.
- No se documentan sesgos, pero al ser un modelo de robotica los fallos pueden tener consecuencias fisicas si se despliega en hardware real sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/nerako/pi05-agentic-vla-sft-checkpoints
- Modelo base: https://huggingface.co/JSLdr/pi05-droid-jointpos-agentic-vla-v2
- Linea base original: https://huggingface.co/nerako/pi05-spatial-reasoning-vla-sft-25k
- Dataset etapa 1: https://huggingface.co/datasets/nerako/Spatial-Reasoning-VLA-SFT
- Dataset etapa 2: https://huggingface.co/datasets/nerako/Spatial-Reasoning-VLA-SFT-Stage2-Part2
