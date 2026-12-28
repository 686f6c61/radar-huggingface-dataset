# yangxiaoda/OpenDialogue-bridge-lp

## Resumen

OpenDialogue-bridge-lp es un repositorio de pesos (0,4 GB) publicado por el usuario yangxiaoda que empaqueta los componentes entrenables de un sistema de conversacion hablada con cabeza animada (talking head) en chino. No es un modelo de lenguaje independiente: contiene un Bridge de 4,8 millones de parametros, los modulos W/G de LivePortrait, parametros de normalizacion y un adaptador RGLA de rango 8 orientado a la escucha activa, pensado para montarse sobre el sistema DyStream de generacion de video facial.

El repositorio resuelve la parte de integracion entre un sistema de dialogo por voz (DyStream, con ramas de audio del hablante y del interlocutor) y el renderizado facial de LivePortrait: el Bridge transforma las representaciones del audio en las senales de control que LivePortrait necesita, y el adaptador RGLA se activa solo cuando habla el usuario para que el avatar mantenga una conducta de escucha. La relevancia es practica: permite reproducir el pipeline completo con pesos verificables por SHA256 (fichero `SHA256SUMS`), aunque la documentacion publicada es minima y depende del repositorio de codigo en GitHub.

La informacion disponible es escasa: no hay model card con especificaciones de entrenamiento, licencia ni resultados de benchmarks, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Todos los datos tecnicos proceden de la tabla de ficheros y de las notas del README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (Bridge de red neuronal combinado con LivePortrait y DyStream; no se describe la arquitectura interna) |
| Parametros totales | No disponible en conjunto; el Bridge de primera fase tiene 4,8 M de parametros; tamano del repo 0,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `.pt`) |
| Idiomas soportados | Chino (`zh`) segun los tags de la model card |
| Licencia | No disponible (se indica que cada componente upstream mantiene sus condiciones de uso originales) |
| Formato de pesos | PyTorch (`.pt`): `bridge_lp_joint_step20000.pt`, `step_001500.pt`, `bridge_4.8m_step2600.pt`; verificacion con `SHA256SUMS` |

## Arquitectura y entrenamiento

El repositorio contiene tres ficheros de pesos. `bridge_lp_joint_step20000.pt` es el peso de inferencia por defecto e incluye conjuntamente el Bridge, los modulos W/G de LivePortrait y los parametros de normalizacion; corresponde al paso 20.000 de un entrenamiento conjunto. `step_001500.pt` es un adaptador RGLA (rango 8) de escucha activa que se acopla a la rama de audio del interlocutor de DyStream y se activa cuando habla el usuario; segun el README, su version 1500 reutiliza el fichero original del adaptador de OpenVA (`ours_listener_lora1500` de closed-avatar-eval-kit), con SHA256 `c6e9d2e7cc82ff84a419d78d0c7ae85d56adb2540f147de24e5ec44209afc466`. `bridge_4.8m_step2600.pt` es el Bridge de 4,8 M de parametros de la primera fase (paso 2.600), utilizable como punto de partida de la segunda fase de entrenamiento.

No se documentan en la informacion disponible el numero de tokens o horas de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. El README remite a la descripcion del dataset de escucha `openva-listener-494` para los datos de entrenamiento del adaptador. Como innovacion operativa destacable, el adaptador RGLA debe montarse sobre el EMA de la base correspondiente y no puede cargarse como un peso completo de DyStream. La inferencia requiere descargar aparte los pesos base de LivePortrait, DyStream, LIA y Wav2Vec2 siguiendo las instrucciones del repositorio de codigo; el repositorio HF debe colocarse en un directorio `hf/` junto al codigo.

## Capacidades

- Generacion de video de cabeza animada (talking head) condicionada por audio, mediante LivePortrait y DyStream.
- Sincronizacion labial y control facial a partir de representaciones de audio (percepcion por Wav2Vec2 segun las dependencias indicadas).
- Conducta de escucha activa: el adaptador RGLA de rango 8 se activa en la rama del interlocutor cuando habla el usuario, de forma que el avatar reacciona mientras escucha.
- Integracion en un sistema de dialogo por voz con dos ramas de audio (hablante e interlocutor).
- Evaluacion especifica de escucha publicada en el repositorio de codigo (`metrics/listener.csv`).
- Idiomas: chino (`zh`) segun los tags; no se documenta soporte multilingue adicional.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision general ni modo de razonamiento (etiquetas think).

## Casos de uso

- Avatares conversacionales en tiempo real: el pipeline Bridge + LivePortrait genera la animacion facial a partir del audio del asistente y conmuta al adaptador RGLA cuando habla el usuario, de modo que el avatar muestra atencion durante los turnos de escucha.
- Atencion al cliente con agente virtual en chino: un sistema de voz puede montar el Bridge conjunto (`bridge_lp_joint_step20000.pt`) como capa de control facial sobre su TTS existente, siempre que disponga de los pesos base de DyStream, LIA y Wav2Vec2.
- Investigacion sobre conducta de escucha: el adaptador RGLA y la metrica `listener.csv` permiten comparar variantes del adaptador (por ejemplo, el adaptador original de OpenVA frente a una version propia) sobre el mismo conjunto de evaluacion.
- Reentrenamiento y ajuste fino: `bridge_4.8m_step2600.pt` sirve como inicializacion documentada de la segunda fase, util para equipos que quieran reproducir el entrenamiento conjunto en dos etapas.
- Demostraciones de video generativo en entornos controlados: el peso conjunto ya incluye normalizacion y los modulos W/G, lo que simplifica el despliegue de una demo reproducible y verificable con `sha256sum -c SHA256SUMS`.
- Preservacion y auditoria de pipelines: al publicar los pesos con hashes SHA256 y referenciar los componentes upstream, el repositorio facilita la trazabilidad de versiones en proyectos de investigacion con requisitos de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README menciona una tabla de evaluacion de escucha en `metrics/listener.csv` dentro del repositorio de GitHub, pero no se han proporcionado los valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,4 GB, pero la inferencia requiere ademas LivePortrait, DyStream, LIA y Wav2Vec2, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible; el sistema completo de generacion de video facial con Wav2Vec2 exige normalmente GPU con soporte CUDA, pero no se especifica una clase concreta.
- Compatibilidad con GPU de consumo: no disponible en la documentacion; el Bridge (4,8 M de parametros) es pequeno, pero el cuello de botella depende de los modelos base de video no incluidos en este repo.
- Opciones de despliegue: inferencia con PyTorch mediante el repositorio de codigo `Yangxiaoda1/OpenDialogue-bridge-lp`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de sistema).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDialogue-bridge-lp | Bridge de 4,8 M + adaptador RGLA rango 8 (resto no disponible) | No disponible | No disponible | No disponible (componentes upstream con sus condiciones) | Repo HF de 0,4 GB y repo GitHub de codigo |
| OpenVA listener adapters (`ours_listener_lora1500`) | Adaptador LoRA rango 8 | No disponible | No disponible | No disponible | Repo GitHub `closed-avatar-eval-kit` |
| LivePortrait | No disponible | No disponible | No disponible | No disponible en esta ficha | Repositorio upstream citado como dependencia |
| DyStream | No disponible | No disponible | No disponible | No disponible en esta ficha | Repositorio upstream citado como dependencia |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion minima: la model card solo contiene una tabla de ficheros y notas de integracion; no hay especificacion de arquitectura interna del Bridge, datos de entrenamiento ni licencia.
- Licencia no declarada: el uso comercial queda en un estado juridico incierto; el README indica que cada componente upstream (LivePortrait, DyStream, LIA, Wav2Vec2, adaptador de OpenVA) mantiene sus condiciones originales, que deben revisarse individualmente.
- Dependencias externas obligatorias: los pesos no son autosuficientes; sin LivePortrait, DyStream, LIA y Wav2Vec2 no hay inferencia posible.
- Compatibilidad del adaptador RGLA: debe usarse con el EMA base correspondiente y no puede cargarse como peso completo de DyStream; un uso incorrecto falla en silencio o produce resultados invalidos.
- Cobertura de idioma limitada al chino segun los tags; no se documenta rendimiento en castellano ni en otros idiomas.
- Repositorio con 0 descargas y 0 likes y creado apenas unos dias antes de la consulta, sin evidencia externa de validacion por terceros.
- Riesgo de artefactos y alucinacion visual en la generacion facial: no se publican metricas de fidelidad ni de sincronizacion labial en la informacion disponible.
- Sesgos: no disponibles; no hay informacion sobre sesgos demograficos del sistema de video.
- Aplicacion en produccion: al no haber benchmarks ni requisitos de hardware documentados, cualquier despliegue productivo requiere una evaluacion propia previa.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/yangxiaoda/OpenDialogue-bridge-lp)
- [Repositorio de codigo e instrucciones de integracion en GitHub](https://github.com/Yangxiaoda1/OpenDialogue-bridge-lp)
- [Tabla de evaluacion de escucha (metrics/listener.csv)](https://github.com/Yangxiaoda1/OpenDialogue-bridge-lp/blob/main/metrics/listener.csv)
- [Adaptador de escucha original de OpenVA (closed-avatar-eval-kit)](https://github.com/XinchengSun/closed-avatar-eval-kit/tree/main/ours_listener_lora1500)
- [Dataset de escucha openva-listener-494](https://huggingface.co/datasets/xinxin713/openva-listener-494)
