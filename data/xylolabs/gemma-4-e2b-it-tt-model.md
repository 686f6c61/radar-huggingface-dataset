# Xylolabs/gemma-4-E2B-it-tt-model

## Resumen

`Xylolabs/gemma-4-E2B-it-tt-model` es un paquete de despliegue ("bundle") publicado por Xylolabs que permite servir el modelo de chat `google/gemma-4-E2B-it` por HTTP sobre un único chip Tenstorrent Blackhole. No es un modelo entrenado desde cero: empaqueta los pesos cuantizados en formato `bfp8-packed/` procedentes del repositorio `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` y los acompaña de scripts de instalación, configuración de servidor y utilidades de verificación.

El interés práctico del paquete es la integración con el ecosistema de Tenstorrent: se instala y ejecuta mediante `tt-model` (tt-model-manager), que prepara TT-NN 0.83.0 y SFPI 7.96.0, y expone el modelo en un endpoint compatible con clientes OpenAI. Está orientado a desarrolladores que quieren evaluar inferencia de Gemma 4 en hardware Blackhole (por ejemplo, en configuraciones P150 o QuietBox2, según las etiquetas del repositorio) sin compilar manualmente los kernels.

La licencia declarada es Apache-2.0 tanto para el código del bundle como para los pesos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 20 de diciembre de 2026, con última actualización el 22 de diciembre de 2026: se trata de un artefacto muy reciente y de nicho, no de una publicación ampliamente validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (block floating point, pesos empaquetados en `bfp8-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | BFP8 empaquetado para Tenstorrent Tensix (`bfp8-packed/`), distribuido a traves de `tt-model-manager` |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura ni sobre el proceso de entrenamiento en la documentacion disponible de este repositorio. El paquete deriva del modelo base `google/gemma-4-E2B-it`, cuyas caracteristicas arquitectonicas (numero de capas, dimension de atencion, tipo de atencion, composicion del dataset de entrenamiento y si hubo etapas de RLHF o DPO) no aparecen en la model card de este bundle.

Lo que si documenta el repositorio es la adaptacion al hardware: los pesos se cargan desde la revision `edba1876f0c7` del repositorio `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix`, en la carpeta `bfp8-packed/`, en un formato de coma flotante por bloques (BFP8) pensado para los nucleos Tensix de los chips Blackhole. La ejecucion se delega en `tensix-runner` y `tensix-kernels`, con commits fijados en el `install.sh`, lo que hace reproducible la version del runtime. El servidor aplica la plantilla de chat de Gemma para mensajes de texto y expone un endpoint compatible con clientes OpenAI.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Gemma.
- Servicio HTTP compatible con clientes OpenAI mediante `tt-model serve`, lo que facilita integrarlo en aplicaciones existentes.
- Verificacion de extremo a extremo con `tt-model check`, que envia una solicitud de prueba por el mismo endpoint de chat.
- Uso con el gestor `tt-model` (`pull` y `serve`), con soporte de `--with-weights` para descargar los pesos empaquetados.
- Ejecucion sobre un unico chip Blackhole, sin necesidad de compilar kernels a mano.
- Capacidades especificas del modelo base Gemma 4 (razonamiento, codigo, matematicas, multilingue) no documentadas en este repositorio: no disponible.

## Casos de uso

- Prototipado de aplicaciones de chat sobre hardware Tenstorrent: levantar un endpoint compatible con OpenAI con `tt-model serve --port 20000` y apuntar un cliente de pruebas para validar respuestas de Gemma 4-E2B-it antes de migrar a produccion.
- Evaluacion comparativa de inferencia en Blackhole frente a GPU: el bundle permite medir latencias y throughput del mismo modelo base en silicio Tensix sin invertir tiempo en compilar kernels.
- Despliegue en entornos de borde con P150 o QuietBox2: el paquete esta etiquetado para estas configuraciones y resuelve el despliegue sobre un chip unico, adecuado para escenarios con restricciones de espacio o de red.
- Integracion en pipelines internos de desarrollo: al heredar la interfaz de chat de Gemma y la API tipo OpenAI, los mismos scripts usados con otros backends funcionan sin cambios salvo la URL del servidor.
- Entornos de formacion o demostracion: `tt-model check --no-tools` proporciona una prueba minima de inferencia util para comprobar que el chip y el runtime funcionan tras la instalacion.
- Reproduccion de resultados: el `install.sh` fija commits concretos de `tensix-runner` y `tensix-kernels` y el repositorio de pesos referencia una revision concreta (`edba1876f0c7`), lo que permite reconstruir el entorno exacto para depurar o auditar ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chip Tenstorrent Blackhole (el repositorio menciona configuraciones P150 y QuietBox2 en sus etiquetas); un unico chip es suficiente para alojar el modelo.
- Sistema operativo x86-64 Linux, segun las instrucciones de `tt-model`.
- Stack de software instalado por `install.sh`: TT-NN 0.83.0 y SFPI 7.96.0.
- VRAM estimada en GPU: no aplica; este bundle esta pensado para ejecucion en Tensix. El consumo de memoria del chip no esta documentado en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; el paquete no publica un despliegue alternativo en CUDA.
- Opciones de despliegue: `tt-model serve` (tt-model-manager) con servidor HTTP compatible con OpenAI; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-tt-model | No disponible | No disponible | 1 chip Tenstorrent Blackhole | Apache-2.0 | Hugging Face (0 descargas) |
| google/gemma-4-E2B-it | No disponible | No disponible | GPU / CPU (formato estandar del modelo base) | No disponible en esta ficha | Referenciado como `base_model` |
| Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix | No disponible | No disponible | Tenstorrent Tensix | No disponible en esta ficha | Origen de los pesos `bfp8-packed/` |

No se dispone de datos de rendimiento ni de especificaciones numericas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Repositorio recien creado (20 de diciembre de 2026) sin descargas ni likes: no existe validacion de la comunidad, por lo que su comportamiento en produccion no esta contrastado.
- Dependencia fuerte de hardware y version de software: solo funciona en Blackhole con x86-64 Linux y con las versiones fijadas de TT-NN 0.83.0 y SFPI 7.96.0; cualquier cambio de versions de los kernels puede romper la ejecucion.
- Restriccion de plataforma: no sirve como alternativa a un despliegue en GPU; un equipo que no disponga de silicio Tenstorrent no puede usar este paquete.
- Riesgo de alucinacion y sesgos: no documentado en este repositorio; deben evaluarse sobre el modelo base `google/gemma-4-E2B-it`, cuyas fichas no forman parte de la informacion disponible.
- Idiomas soportados: no disponibles. No se puede confirmar si la plantilla de chat y el tokenizador del paquete conservan todas las capacidades multilingues del modelo base.
- Licencia: el codigo del bundle y los pesos se declaran Apache-2.0; conviene revisar tambien la licencia del modelo base por si impone condiciones adicionales, ya que este repositorio no la detalla.
- Marca: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas registradas de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de pesos BFP8: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix/tree/edba1876f0c7003ab7952e1f74763d2d55cb7c7b/bfp8-packed
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
