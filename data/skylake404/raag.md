# skylake404/RAAG

## Resumen

RAAG (Retrieval-Augmented Action Generation) es un conjunto de recursos publicados por skylake404 asociados al artículo *RAAG: Training-Free Retrieval-Augmented Action Generation Guided by Gripper–Object Geometry from Successful Experience*, firmado por investigadores de la University of Warwick, University of Cambridge y Shanghai Jiao Tong University. No se trata de un modelo de lenguaje generativo al uso, sino de un paquete de artefactos para robótica de manipulacion: bancos de memoria de episodios, un modelo de percepcion SAM 3 afinado, pesos de politica OpenVLA-OFT para el brazo SO-ARM101 y los datasets de demostracion correspondientes.

El repositorio ocupa 24,4 GB y se distribuye con licencia Apache-2.0 (con la salvedad de que el derivado de SAM 3 queda bajo la SAM License de Meta). La propuesta central del trabajo es la generacion de acciones aumentada por recuperacion sin entrenamiento adicional: en lugar de reentrenar una politica para cada tarea, el sistema recupera experiencias exitosas de una memoria y las usa como guia geometrica entre pinza y objeto.

Es relevante ahora porque combina dos lineas calientes: por un lado, politicas VLA (vision-language-action) preentrenadas como OpenVLA-OFT y, por otro, la adaptacion de modelos de segmentacion promptables de gran tamano (SAM 3) a dominios roboticos concretos. La ficha se limita a lo que la model card documenta; los detalles de arquitectura interna, contexto o cuantizacion no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete incluye una politica OpenVLA-OFT y un SAM 3 afinado; la arquitectura del metodo RAAG no se detalla) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el repositorio; el derivado de SAM 3 se distribuye bajo SAM License |
| Formato de pesos | safetensors (tag del repositorio); checkpoints OpenVLA-OFT y SAM 3 en subdirectorios; datasets en HDF5 y RLDS |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del metodo RAAG ni del modelo de politica. Lo que si documenta es la composicion del paquete: bancos de memoria para distintos entornos de simulacion (ManiSkill3 y FailureBench comparten la memoria OpenVLA-OFT-PPO; hay una memoria GRPO opcional; LIBERO-Plus usa los bancos p1 y p2; SimplerEnv Bridge usa v1_svla; los archivos s5 y v1_jepa contienen episodios adicionales para la adaptacion de SAM 3), junto con cuatro bancos de percepcion SAM 3, ejemplares de apariencia y anclas de robot para autocalibracion de camara en LIBERO y ManiSkill3.

El modelo de percepcion es un SAM 3 de Meta afinado sobre LIBERO-Spatial, Object, Goal y Long, ManiSkill3 y SimplerEnv Bridge; el README del subdirectorio enlaza los datos de entrenamiento y el comando de reproduccion. La politica SO-ARM101 se distribuye en dos checkpoints OpenVLA-OFT (placa negra y placa blanca), donde el de placa blanca continua el entrenamiento desde el de placa negra, y ambos deben mantenerse en carpetas hermanas para que el cargador de RAAG los localice. La memoria del brazo SO-ARM101 retiene 49 demostraciones de placa negra y 19 de placa blanca. No se especifican volumen de tokens, composicion del dataset de preentrenamiento ni si hubo RLHF/DPO; el uso de PPO y GRPO se deduce de los nombres de las memorias, no de una descripcion explicita.

## Capacidades

- Percepcion robotica promptable: segmentacion de objetos y escenas mediante el SAM 3 afinado, con bancos de percepcion especificos para LIBERO y ManiSkill3.
- Autocalibracion de camara: anclas de robot y ejemplares de apariencia incluidos en los bancos de memoria.
- Generacion de acciones guiada por recuperacion: el metodo recupera experiencias exitosas y las usa como referencia geometrica pinza-objeto, sin entrenamiento adicional por tarea.
- Control de politicas VLA: checkpoints OpenVLA-OFT para el brazo SO-ARM101 en configuracion de placa negra y placa blanca.
- Soporte de simulacion multiple: memorias para ManiSkill3, FailureBench, LIBERO-Plus y SimplerEnv Bridge.
- Reutilizacion de demostraciones: datasets en grabaciones, exportaciones HDF5 y conjuntos RLDS listos para entrenamiento.
- Reproduccion de hardware fisico: proyecto de impresion 3D (un 3MF con dos zanahorias, un platano, un limon y un iman de nevera con forma de pepino) para replicar el entorno de manipulacion.
- Analisis de fallos: el dataset FailureBench, alojado aparte, contiene estados de fallo y videos de rollouts.

No se documentan capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling ni agentes conversacionales.

## Casos de uso

- Investigacion en manipulacion robotica con VLA: usar los checkpoints OpenVLA-OFT y las memorias de LIBERO-Plus para reproducir los experimentos del articulo y comparar recuperacion frente a entrenamiento especifico por tarea, aprovechando que el metodo no requiere reentrenamiento.
- Adaptacion de SAM 3 a un dominio robotico concreto: partir del SAM 3 afinado y de los bancos de percepcion para segmentar objetos en escenas de laboratorio, reduciendo el trabajo de anotacion frente a un ajuste desde cero.
- Prototipado con hardware de bajo coste: el brazo SO-ARM101 con los objetos impresos en 3D permite montar un banco de pruebas fisico completo siguiendo las demostraciones y los pesos incluidos.
- Autocalibracion de camaras en montajes nuevos: reutilizar las anclas de robot y los ejemplares de apariencia para estimar la pose de la camara sin un procedimiento manual extenso.
- Analisis de modos de fallo: emplear FailureBench para entrenar o evaluar detectores de fallo y para estudiar que recuperaciones de memoria conducen a ejecuciones incorrectas.
- Formacion y docencia: el paquete incluye grabaciones, exportaciones HDF5 y RLDS, lo que permite construir practicas de aprendizaje por imitacion y de recuperacion aumentada sobre datos reales.
- Benchmarking de politicas en simulacion: las memorias separadas por entorno (ManiSkill3, LIBERO-Plus, SimplerEnv Bridge) facilitan evaluaciones cruzadas con la misma politica base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 24,4 GB, pero incluye memorias, datasets y varios checkpoints, por lo que el peso de un unico modelo no se puede deducir del total.
- GPU recomendadas: no disponibles en la model card. Por el tipo de carga (SAM 3 y OpenVLA-OFT), se requiere una GPU con memoria suficiente para el checkpoint concreto que se cargue; no hay cifras publicadas.
- Compatibilidad con GPU de consumo: no confirmada. No se indica si los checkpoints caben en tarjetas como la RTX 4090.
- Opciones de despliegue: el paquete incluye un script de descarga que instala cada recurso en su directorio esperado y un cargador propio de RAAG que requiere los dos checkpoints de placa en carpetas hermanas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAAG (este paquete) | Recursos de politica VLA y percepcion para manipulacion | No disponible | No disponible | Apache-2.0 (SAM 3 bajo SAM License) | Hugging Face, 0 descargas |
| OpenVLA | Politica VLA preentrenada | No disponible en esta ficha | No disponible | No disponible en esta ficha | Publico |
| SAM 3 (Meta) | Segmentacion promptable | No disponible en esta ficha | No disponible | SAM License | Publico |

La comparacion cuantitativa no es posible con la informacion disponible: la model card no publica parametros, contexto ni resultados de los modelos de referencia, y RAAG no es estrictamente un modelo sino un paquete de artefactos de investigacion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como tal ni usarse para generacion de texto, codigo o conversacion.
- Ausencia de datos tecnicos: no se publican parametros, contexto, cuantizaciones ni benchmarks, lo que impide estimar coste de inferencia o calidad antes de descargar.
- Licencia mixta: el repositorio es Apache-2.0, pero el SAM 3 afinado queda bajo la SAM License de Meta, con posibles restricciones adicionales para uso comercial que deben revisarse antes de desplegar.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validacion por terceros.
- Dependencia de hardware fisico: parte del paquete (SO-ARM101, objetos impresos) asume un montaje concreto; los resultados en otro brazo o camara no estan garantizados.
- Riesgo de sobreajuste a los entornos de entrenamiento: las memorias y el SAM 3 afinado se limitan a LIBERO, ManiSkill3 y SimplerEnv Bridge; el comportamiento fuera de esos dominios no esta documentado.
- Sin garantias de produccion: es material de investigacion reproducible, no un producto con soporte ni mantenimiento declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skylake404/RAAG
- Memorias de simulacion: https://huggingface.co/skylake404/RAAG/tree/main/memories
- README de memorias y calibracion LIBERO SAM 3: https://huggingface.co/skylake404/RAAG/blob/main/memories/README.md
- SAM 3 afinado: https://huggingface.co/skylake404/RAAG/tree/main/models/sam3_finetuned
- Datos y comando de reproduccion del SAM 3 afinado: https://huggingface.co/skylake404/RAAG/blob/main/models/sam3_finetuned/README.md
- Licencia del derivado de SAM 3: https://huggingface.co/skylake404/RAAG/blob/main/models/sam3_finetuned/LICENSE
- Pesos de politica SO-ARM101: https://huggingface.co/skylake404/RAAG/tree/main/so101/weights
- Demostraciones SO-ARM101: https://huggingface.co/skylake404/RAAG/tree/main/so101/datasets
- Memoria SO-ARM101: https://huggingface.co/skylake404/RAAG/tree/main/so101/memory_bank
- Proyecto de impresion 3D y fuentes: https://huggingface.co/skylake404/RAAG/blob/main/so101/3D_print_objects/README.md
- Dataset FailureBench: https://huggingface.co/datasets/skylake404/FailureBench
