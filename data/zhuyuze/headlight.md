# zhuyuze/HeadLight

## Resumen

HeadLight es un conjunto de checkpoints publicado por Yuze Zhu y colaboradores (UC Berkeley y otros, segun la afiliacion de los autores del paper) para la adaptacion selectiva de modelos mundo-accion (World-Action Models, WAM) en tareas de manipulacion robotica. El modelo parte de la hipotesis de que los WAM preentrenados ya contienen un pequeno subconjunto de cabezas de atencion especializadas: unas que rastrean donde interactuar a continuacion y otras que modelan como se mueven el robot y los objetos. HeadLight identifica esas cabezas y afina unicamente ellas, congelando el resto de la red.

El resultado es un metodo de ajuste fino extremadamente parametro-eficiente: actualiza solo 113,3 millones de parametros (el 1,1 % del total) y, segun el autor, supera tanto al ajuste fino completo como a LoRA en tareas de manipulacion no vistas. El repositorio empaqueta dos backbones completos (Zero-WAM y LingBot-VA) junto con sus actualizaciones HeadLight, los pesos tras ajuste fino completo y las demostraciones humanas usadas como condicionamiento en test.

La relevancia actual reside en que ofrece una alternativa de bajo coste computacional para especializar modelos mundo-accion en dominios roboticos concretos sin reentrenar decenas de miles de millones de parametros. El repositorio ocupa 81,2 GB e incluye copias no modificadas de los modelos base para garantizar la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo mundo-accion (WAM) basado en transformer con VAE, tokenizer y text encoder; adaptacion selectiva de cabezas de atencion (video y accion) |
| Parametros totales | No disponible (los backbones Zero-WAM y LingBot-VA no declaran recuento en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Parametros actualizados por HeadLight | 113,3 M (1,1 % del total): 24 cabezas de video y 48 cabezas de accion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32 para las actualizaciones HeadLight; el resto de formatos no se detalla) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (actualizaciones en float32); checkpoints completos en el repositorio de diffusers |
| Tamano del repositorio | 81,2 GB en total; 60 GB para el backbone Zero-WAM y 35 GB para LingBot-VA |
| Libreria | diffusers |
| Pipeline | robotics |
| Modelos base | Robbyant-Research/zero-wam-posttrain-robotwin y robbyant/lingbot-va-base |

## Arquitectura y entrenamiento

HeadLight no introduce una arquitectura nueva, sino un procedimiento de adaptacion sobre dos WAM preentrenados. Ambos backbones comparten el mismo VAE, tokenizer y text encoder, y difieren en el transformer que procesa video y acciones. El metodo descubre, en el modelo preentrenado, un conjunto reducido de cabezas de atencion con funciones emergentes: 24 cabezas de video denominadas Next-Interaction Heads, que predicen donde interactuar a continuacion, y 48 cabezas de accion emparejadas con las Motion Heads, que modelan el movimiento del robot y de los objetos. Solo esas cabezas se afinan; el resto de los pesos permanece congelado y las actualizaciones se suman al modelo base al cargarlo, sin modificar los pesos originales.

El entrenamiento se realiza sobre las 43 tareas vistas de RoboTwin 2.0. Para Zero-WAM, el condicionamiento en test utiliza seis demostraciones humanas (latentes) copiadas sin modificar del dataset HumanGen. El repositorio incluye tambien los pesos resultantes de un ajuste fino completo del transformer de Zero-WAM, lo que permite comparar ambas estrategias con los mismos scripts de evaluacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de acciones roboticas y de video futuro en tareas de manipulacion, condicionada por demostraciones humanas (latentes) en el caso de Zero-WAM.
- Descubrimiento y adaptacion dirigida de cabezas de atencion especializadas (interaccion y movimiento) sin reentrenar el backbone.
- Ajuste fino parametro-eficiente: 113,3 M de parametros actualizados frente al ajuste completo.
- Generalizacion a tareas de manipulacion no vistas, segun el autor, superior a ajuste fino completo y a LoRA.
- Evaluacion reproducible sobre RoboTwin 2.0 con 43 tareas vistas y seis tareas de test.
- Soporte de dos backbones intercambiables (Zero-WAM y LingBot-VA) con actualizaciones HeadLight independientes.
- Ablacion de cabezas disponible mediante el script `ablate.sh` para analizar la contribucion de cada cabeza.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Especializacion de un WAM en un dominio robotico concreto: partiendo de Zero-WAM o LingBot-VA, se aplican las actualizaciones HeadLight para adaptar el modelo a las 43 tareas de RoboTwin 2.0 con un coste de almacenamiento de 0,45 GB por backbone, en lugar de reentrenar decenas de GB.
- Investigacion en interpretabilidad de transformers roboticos: el script de ablacion permite desactivar cabezas individuales y medir su impacto en la tasa de exito, aislando la funcion de las Next-Interaction Heads y las Motion Heads.
- Evaluacion comparativa de estrategias de ajuste: el repositorio incluye los pesos de ajuste fino completo de Zero-WAM (22,9 GB) y las actualizaciones HeadLight, lo que permite reproducir la comparacion HeadLight vs. Full FT vs. LoRA con los mismos scripts.
- Prototipado de politicas de manipulacion condicionadas por demostracion humana: las seis demostraciones de HumanGen actuan como condicionamiento en test, util para experimentar con aprendizaje por imitacion de bajo coste.
- Benchmarking de modelos mundo-accion en entornos simulados: los scripts `eval.sh` de ambos backbones permiten lanzar evaluaciones estandarizadas en RoboTwin 2.0 y comparar checkpoints de forma sistematica.
- Despliegue en laboratorios con recursos limitados: al requerir solo 0,45 GB de actualizaciones sobre un backbone congelado, el flujo de trabajo evita almacenar y servir multiples copias completas del modelo para cada variante experimental.
- Reproduccion de resultados academicos: las copias no modificadas de los modelos base, con revisiones fijadas y checksums SHA256, permiten replicar exactamente los experimentos del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que HeadLight supera al ajuste fino completo y a LoRA en tareas de manipulacion no vistas actualizando el 1,1 % de los parametros, pero no incluye cifras concretas de tasa de exito ni tablas comparativas. Se recomienda consultar el paper (arXiv:2611.33963) para los numeros detallados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El backbone Zero-WAM ocupa 37,1 GB en disco y LingBot-VA 24,4 GB, lo que sugiere requisitos de memoria en el rango de decenas de GB en precision completa.
- GPU recomendadas: no especificadas. Por el tamano de los checkpoints, se requiere al menos una GPU con 40-80 GB de memoria (A100, H100) para cargar los backbones en float32; no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no disponible; el tamano de los pesos hace improbable su ejecucion en GPUs de 24 GB sin cuantizacion, y no se documentan formatos cuantizados.
- Opciones de despliegue: los scripts de evaluacion del repositorio de codigo (`scripts/zero_wam/eval.sh`, `scripts/lingbot_va/eval.sh`, `scripts/zero_wam/ablate.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros actualizados | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeadLight (Zero-WAM) | 113,3 M (1,1 %) | No disponible | 43 vistas + 6 test (RoboTwin 2.0) | Apache 2.0 | Hugging Face, ModelScope |
| Zero-WAM Full FT | Transformer completo (22,9 GB) | No disponible | 43 vistas + 6 test (RoboTwin 2.0) | Apache 2.0 | Incluido en el mismo repositorio |
| HeadLight (LingBot-VA) | 113,3 M (1,1 %) | No disponible | 43 vistas (RoboTwin 2.0) | Apache 2.0 | Hugging Face, ModelScope |
| LoRA sobre Zero-WAM | No disponible | No disponible | 43 vistas + 6 test (RoboTwin 2.0) | No disponible | No incluido en el repositorio |

La comparacion se limita a las variantes incluidas en el propio repositorio; no se dispone de datos de modelos mundo-accion alternativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no publica cifras de benchmarks en la model card; las afirmaciones de superioridad frente a ajuste fino completo y LoRA deben verificarse en el paper.
- El ajuste se realiza exclusivamente sobre las 43 tareas vistas de RoboTwin 2.0; el comportamiento fuera de ese conjunto de tareas no esta documentado.
- No se especifican sesgos conocidos, tasas de alucinacion ni limitaciones de idioma; al ser un modelo de accion robotica, el concepto de alucinacion textual no aplica directamente, pero si el riesgo de predicciones de accion incorrectas en entornos no representados.
- El repositorio es muy pesado (81,2 GB) y no se documentan formatos cuantizados ni opciones de despliegue ligero, lo que limita su uso fuera de entornos con GPUs de gran memoria.
- Las actualizaciones HeadLight se suman al modelo base en tiempo de carga; cualquier cambio en la revision del backbone puede invalidar la compatibilidad, por lo que conviene fijar las revisiones indicadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar tambien Zero-WAM y LingBot-VA segun indica el autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion reciente sin validacion independiente conocida.
- No se documentan capacidades de texto general, codigo, matematicas ni vision fuera del dominio de manipulacion robotica.

## Enlaces

- Hugging Face: https://huggingface.co/zhuyuze/HeadLight
- Paper: https://arxiv.org/abs/2611.33963
- Pagina del proyecto: https://headlight-wam.github.io/
- Codigo: https://github.com/sunrise-yuze/HeadLight
- ModelScope: https://modelscope.cn/models/susetiankong/HeadLight
- Modelo base Zero-WAM: https://huggingface.co/Robbyant-Research/zero-wam-posttrain-robotwin
- Modelo base LingBot-VA: https://huggingface.co/robbyant/lingbot-va-base
- Dataset HumanGen: https://huggingface.co/datasets/Robbyant-Research/HumanGen
- Repositorio Zero-WAM: https://github.com/robbyant-research/Zero-WAM
- Repositorio LingBot-VA: https://github.com/Robbyant/lingbot-va
