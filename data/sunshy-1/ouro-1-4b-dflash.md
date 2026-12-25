# sunshy-1/Ouro-1.4B-DFlash

## Resumen

Ouro-1.4B-DFlash es un modelo borrador (draft model) paralelo entrenado por el usuario sunshy-1 para acelerar la inferencia de ByteDance/Ouro-1.4B mediante decodificacion especulativa. No es un modelo generativo autonomo, sino un componente auxiliar de un sistema de speculative decoding disenado especificamente para transformers con bucles (looped transformers), una arquitectura poco habitual que repite capas internas en lugar de apilarlas linealmente.

El modelo se publica como parte del trabajo *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers* y de la coleccion LoopedSpec-Bench, que evalua tecnicas de decodificacion especulativa sobre este tipo de arquitecturas. El objetivo es reducir el coste por token en inferencia manteniendo la distribucion de salida del modelo objetivo. La verificacion mediante arbol se realiza con DDTree, reutilizando los mismos pesos del borrador.

El repositorio tiene un tamano de 0.9 GB y las metadatos del Hub indican 432.052.224 parametros de pesos completos, aunque el identificador del modelo referencia una familia de 1.4B. No se especifica licencia, idiomas ni pipeline en la informacion disponible, y el modelo cuenta con cero descargas y cero likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformers), modelo borrador paralelo para decodificacion especulativa |
| Parametros totales | 432.052.224 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

El modelo es un draft model paralelo, es decir, predice varios tokens candidatos de forma simultanea en una sola pasada hacia delante, en lugar de generar token a token como un drafter autoregresivo clasico. Esta disenado para emparejarse con Ouro-1.4B, un transformer con bucles de ByteDance en el que las capas se aplican repetidamente. El script de evaluacion menciona que DDTree utiliza los mismos pesos para la verificacion en arbol, de modo que las candidaturas del borrador se validan con la infraestructura de arbol de decision del framework LoopedSpec-Bench.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se especifica el mecanismo exacto de entrenamiento del borrador (por ejemplo, destilacion del modelo objetivo o entrenamiento con perdida de aceptacion). La innovacion tecnica principal es precisamente adaptar la decodificacion especulativa al regimen de transformers con bucles, donde el drafter debe alinearse con la dinamica iterativa del modelo objetivo.

## Capacidades

- Generacion de candidatos de token para decodificacion especulativa sobre Ouro-1.4B (no es un modelo de proposito general).
- Prediccion paralela de multiples tokens por paso, lo que permite verificar candidaturas con DDTree.
- Integracion en el framework LoopedSpec-Bench para medir speedup y longitud media de aceptacion.
- Soporte de batching continuo segun el script de evaluacion (`code/run.sh`), que reporta metricas para peticiones individuales y batching continuo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingueismo.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Servicio de inferencia de baja latencia con Ouro-1.4B: desplegar el par draft-target reduce el tiempo por token en tareas de generacion larga, siempre que el trafico permita amortizar la verificacion en arbol.
- Evaluacion de tecnicas de speculative decoding en investigacion: el repositorio LoopedSpec-Bench permite reproducir experimentos de speedup y longitud media de aceptacion sobre GSM8K con el metodo DFlash.
- Benchmarking de arquitecturas con bucles: sirve como referencia para medir cuanto gana la decodificacion especulativa en un transformer con bucles frente a un drafter autoregresivo estandar.
- Despliegue en produccion de asistentes conversacionales con Ouro-1.4B: el batching continuo reportado en la evaluacion facilita el escalado con multiples peticiones concurrentes.
- Integracion en pipelines de generacion de codigo o matematicas con Ouro-1.4B, donde las secuencias largas se benefician de la prediccion paralela de tokens.
- Educacion y divulgacion tecnica: el repositorio y el articulo asociado documentan de forma reproducible como construir un drafter paralelo para una arquitectura no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el procedimiento de evaluacion (comandos `hf download` y `bash code/run.sh --models ouro14 --tasks GSM8K --methods DFlash`) y senala que el benchmark reporta speedup y longitud media de aceptacion, sin incluir cifras concretas.

## Requisitos de hardware

- VRAM estimada para el borrador: 0.9 GB en precision completa (repo de 0.9 GB con 432M parametros); en fp16 el peso ronda los 0.86 GB, y en cuantizacion de 8 bits o 4 bits se reduce aproximadamente a la mitad o a la cuarta parte.
- GPU recomendadas: no disponibles en la documentacion; para ejecutar el par completo (Ouro-1.4B + drafter) se necesita VRAM adicional para el modelo objetivo, no especificada.
- Cabe en GPU de consumo: si, el borrador por si solo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); el modelo objetivo de 1.4B tambien deberia caber en GPU con 8-12 GB de VRAM en fp16, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: el repositorio usa PyTorch (`pytorch`) y el codigo de LoopedSpec-Bench; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; la evaluacion reporta speedup y longitud media de aceptacion en el marco del benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunshy-1/Ouro-1.4B-DFlash | 432.052.224 | no disponible | no disponible (pendiente de benchmark) | no disponible | Hugging Face, repositorio de codigo |
| ByteDance/Ouro-1.4B (objetivo) | 1.4B (familia) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros draft models para speculative decoding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numerica con alternativas de la misma categoria; los unicos modelos directamente relacionados son el propio Ouro-1.4B y las otras entradas de la coleccion LoopedSpec-Bench, cuyas cifras no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador dependiente de Ouro-1.4B; no funciona como modelo de proposito general y su salida debe verificarse contra el modelo objetivo.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de integrarlo en produccion.
- Idiomas y dominio de entrenamiento no documentados; no hay garantias de cobertura multilingue.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que el speedup real es desconocido.
- Riesgo de alucinacion propio de un draft model: las candidaturas erroneas se descartan en la verificacion, pero una aceptacion incorrecta degradaria la fidelidad frente al modelo objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; puede tratarse de un trabajo muy reciente y sin validacion externa.
- Requiere el framework LoopedSpec-Bench y los prompts de evaluacion especificos; el uso fuera de ese entorno no esta documentado.
- No se documentan cuantizaciones oficiales ni soporte en runtimes populares.

## Enlaces

- Hugging Face: https://huggingface.co/sunshy-1/Ouro-1.4B-DFlash
- Modelo objetivo (Ouro-1.4B): https://huggingface.co/ByteDance/Ouro-1.4B/tree/574fa66cb8bf5abdc979642d01cf2b79b16bfab1
- Coleccion LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Codigo del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench
