# soumickmj/MIRTO-MAD-AD

## Resumen

MIRTO-MAD-AD es el conjunto de pesos de un modelo de difusion enmascarada (masked diffusion) para deteccion no supervisada de anomalias en resonancia magnetica cerebral (T2-weighted, 1,5 T), publicado por el usuario de Hugging Face `soumickmj` como parte del proyecto MIRTO. El metodo subyacente, MAD-AD, restaura el codigo latente de cada corte y genera el mapa de anomalias como la diferencia entre el codigo antes y despues de la restauracion; el modelo devuelve un mapa de anomalias, una segmentacion y una prediccion booleana por corte y por volumen.

La relevancia practica esta en que se distribuyen pesos entrenados y reproducibles junto a un pipeline de inferencia (`mirto infer`) y un contenedor con todas las dependencias, lo que permite validar el metodo sin reentrenar. El modelo tiene 257.735.941 parametros (unos 258 M) en un unico `model.safetensors` de 1031 MB, y requiere como backbone el VAE `vae_medical_kl_f8` del repositorio MIRTO-backbones.

Se publica bajo licencia CC BY-SA 4.0, es decir, permite uso comercial con atribucion y compartir-derivados bajo la misma licencia. El autor indica explicitamente "research use only", por lo que no debe emplearse en diagnostico clinico. La ficha recoge unicamente los datos disponibles; los apartados sin informacion se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion enmascarada latente (masked diffusion) que restaura codigos latentes por corte, apoyado en el VAE `vae_medical_kl_f8` |
| Parametros totales | 257.735.941 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de imagen, trabaja corte a corte) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 (pesos); licencia del codigo de los autores: no indicada |
| Formato de pesos | safetensors (`model.safetensors`, 1031 MB, SHA-256 `1bca61d3b4ffe408b39b9a8cbab58063db3eb2f574048c98151fd78ed52567bd`) |
| Pipeline | image-segmentation |
| Entrada | MRI cerebral T2-weighted, skull-stripped, en espacio SRI24 (MIRTO prepara los escaneos crudos) |
| Entrenamiento | IXI, T2, 1,5 T (Guys); se procesan el 70 % central de los cortes |
| Reproducibilidad | ruido con semilla fija: el mismo escaneo produce el mismo mapa en el mismo tipo de dispositivo |

## Arquitectura y entrenamiento

El modelo sigue el metodo MAD-AD (Beizaee et al., IPMI 2025, arXiv:2502.16943): un modelo de difusion enmascarada que toma el codigo latente de cada corte producido por el VAE `vae_medical_kl_f8` y lo reconstruye; el mapa de anomalias es la diferencia entre el latente reconstruido y el latente de la imagen original. Al operar sobre latentes en lugar de sobre voxeles, la inferencia es mas ligera que un modelo de difusion en espacio de imagen, y el resultado se proyecta a nivel de corte y de volumen para obtener las predicciones booleanas.

Los pesos de este repositorio han sido entrenados por los mantenimientos de MIRTO, no por los autores originales del metodo. El entrenamiento se realizo con la coleccion IXI de resonancias T2 ponderadas a 1,5 T (sitio Guys), quedando fuera del alcance las imagenes de 3 T de otros sitios. La inferencia se ejecuta sobre el 70 % central de los cortes, de modo que las regiones craneales extremas se ignoran. La card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste adicionales; esos datos no estan disponibles. La generacion del mapa es determinista en la practica porque el ruido de la difusion va sembrado, condicion que depende del dispositivo empleado.

## Capacidades

- Deteccion no supervisada de anomalias en resonancias T2 de cerebro a 1,5 T.
- Generacion de mapa de anomalias por voxel/corte y segmentacion derivada del mapa.
- Clasificacion binaria (true/false) por corte y por volumen completo.
- Reproducibilidad determinista del mapa de anomalias dado el mismo escaneo y tipo de dispositivo.
- Integracion en el pipeline de inferencia MIRTO (`mirto weights fetch`, `mirto upstream fetch`, `mirto infer`).
- No dispone de: generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, capacidades multilingues ni modo de razonamiento ampliado.

## Casos de uso

- Deteccion prospectiva de anomalias en cohortes de investigacion: procesar resonancias T2 de 1,5 T en espacio SRI24 y obtener un ranking de cortes y volumenes sospechosos para revision manual posterior.
- Seleccion de candidatos en estudios radiologicos: usar la salida booleana por volumen para priorizar que escaneos revisar primero, reduciendo el coste de lectura en conjuntos grandes.
- Control de calidad de datasets: identificar escaneos con artefactos o anatomias atipicas que podrian contaminar el entrenamiento de otros modelos.
- Validacion de protocolos de adquisicion: comparar mapas de anomalias antes y despues de cambios de protocolo o de centro para medir sensibilidad del modelo.
- Investigacion en aprendizaje no supervisado: reentrenar o hacer fine-tuning del VAE/backbone con las mismas convenciones de SRI24 y comparar contra los pesos publicados.
- Demostraciones reproducibles en laboratorio: ejecutar el contenedor de MIRTO y obtener un flujo completo desde el escaneo crudo hasta la prediccion, gracias a la semilla fija del ruido.
- Integracion en pipelines de experimentacion: encadenar `mirto infer` sobre directorios de `.nii.gz` y exportar mapas y predicciones a un sistema de almacenamiento o anotacion para revision clinica de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tabla de resultados del repositorio MIRTO (`docs/results.md`) y a los articulos arXiv:2610.02136 y arXiv:2502.16943, pero no incluye valores numericos en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Los 258 M parametros en FP32 rondan 1,0 GB; la inferencia en FP16/BF16 se situaria aproximadamente en 0,5-1 GB solo para los pesos, mas el VAE `vae_medical_kl_f8` y los tensores intermedios de la difusion.
- GPU recomendadas: no disponibles. El modelo es lo bastante pequeno como para ejecutarse en GPU consumer actuales (p. ej. RTX 3060 12 GB o superiores), pero el autor no publica una lista de hardware validado.
- Cabe en GPU consumer: si, previsiblemente, aunque la cifra concreta no se ha publicado.
- Opciones de despliegue: pipeline `mirto` (comandos `mirto weights fetch`, `mirto upstream fetch`, `mirto infer`) y contenedor publicado en `soumickmj/MIRTO-containers`; no se mencionan vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-MAD-AD | Masked diffusion latente sobre VAE (anomalia por diferencia) | 258 M | MRI cerebral T2 1,5 T, 70 % central de cortes | CC BY-SA 4.0 (pesos) | Hugging Face + contenedor |
| MAD-AD original (github.com/farzad-bz/MAD-AD) | Metodo MAD-AD sin pesos de MIRTO | no disponible | MRI cerebral | licencia del codigo no indicada | Repositorio GitHub |
| Alternativas publicadas de anomaly detection cerebral | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto o rendimiento; la comparativa se limita a la relacion entre MIRTO-MAD-AD y los pesos originales del metodo.

## Limitaciones y advertencias

- Uso exclusivo para investigacion: la card indica "research use only" y el modelo no esta validado para diagnostico clinico.
- Entrenado solo con IXI T2 a 1,5 T (Guys): su comportamiento en otras intensidades de campo, otras secuencias (T1, FLAIR) u otros centros no esta demostrado.
- Requiere preprocesado especifico: MRI T2 skull-stripped en espacio SRI24; MIRTO puede preparar escaneos crudos pero la salida depende de esa normalizacion.
- Solo procesa el 70 % central de cortes: anomalias en las regiones craneales extremas pueden quedar fuera del analisis.
- Salida no determinista entre dispositivos: la semilla fija la reproducibilidad solo en el mismo tipo de dispositivo.
- Riesgo de falsos positivos y negativos en anomalias poco representadas en IXI; al ser un modelo no supervisado, el umbral de decision debe calibrarse por cohorte.
- Licencia CC BY-SA 4.0: uso comercial permitido con atribucion, pero obras derivadas (incluidos pesos ajustados) deben compartirse bajo la misma licencia. El codigo de los autores no declara licencia, lo que puede condicionar su reutilizacion.
- No se dispone de cuantizaciones publicadas, por lo que el despliegue se limita a los formatos entregados.
- La SHA-256 del fichero de pesos permite verificar la integridad, pero no hay informacion sobre sesgos de la cohorte de entrenamiento ni sobre estandares regulatorios aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-MAD-AD
- Code and documentation: https://github.com/soumickmj/MIRTO
- Resultados: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Backbone VAE: https://huggingface.co/soumickmj/MIRTO-backbones
- Contenedor: https://huggingface.co/soumickmj/MIRTO-containers
- Codigo de los autores: https://github.com/farzad-bz/MAD-AD
- Paper MAD-AD: https://arxiv.org/abs/2502.16943
- Paper MIRTO: https://arxiv.org/abs/2610.02136
