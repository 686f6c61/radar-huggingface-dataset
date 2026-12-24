# sensenova/NavInOne-8B

## Resumen

NavInOne-8B es un modelo multimodal de vision-lenguaje desarrollado por SenseNova (OpenSenseNova) para navegacion secuencial multiobjeto. Parte del checkpoint SenseNova-SI-1.4-InternVL3-8B y se ha afinado conjuntamente para resolver varias subtareas necesarias en navegacion: descomponer instrucciones en subobjetivos ordenados, predecir acciones, identificar regiones, determinar si dos vistas pertenecen a la misma region y comprobar la visibilidad del objetivo.

El modelo tiene 7.944.373.760 parametros (aproximadamente 8B) y un repositorio de 15,9 GB en formato safetensors, con licencia Apache 2.0. Su relevancia actual radica en que unifica en un unico checkpoint capacidades de descomposicion de instrucciones, memoria espacial y decision de parada, necesarias para tareas de navegacion embodied con multiples objetivos.

La evaluacion publicada por el autor cubre LHPR-VLN-114 (114 episodios) y los cuatro ajustes de MultiON 2.0 (1.050 episodios de validacion por ajuste), con resultados de exito de hasta el 41,33 % en secuencias de 3 objetivos con cilindros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje basada en InternVL3 (no se detalla la configuracion interna) |
| Parametros totales | 7.944.373.760 (aproximadamente 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card esta en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, custom_code, arquitectura internvl_chat) |

## Arquitectura y entrenamiento

NavInOne-8B se inicializa a partir de SenseNova-SI-1.4-InternVL3-8B y se entrena durante una epoca sobre aproximadamente 13,03 millones de ejemplos, repartidos al 50 % entre LHPR-VLN y MultiON. El entrenamiento conjunto cubre cinco capacidades: descomposicion de instrucciones en subobjetivos ordenados, prediccion de acciones, identificacion de regiones, comparacion de vistas para determinar si pertenecen a la misma region y verificacion de visibilidad del objetivo.

Durante la navegacion, el agente mantiene un grafo de memoria espacial entre subobjetivos y revisa las observaciones recientes para localizar el objetivo antes de detener la ejecucion. Esta combinacion de capacidades de percepcion, memoria y decision en un mismo checkpoint es la innovacion principal del modelo. No se publican datos sobre composicion detallada del dataset, tecnicas de RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (pipeline image-text-to-text).
- Descomposicion de instrucciones de navegacion en subobjetivos ordenados.
- Prediccion de acciones de navegacion.
- Identificacion y comparacion de regiones entre dos vistas.
- Verificacion de visibilidad del objetivo antes de detener la navegacion.
- Mantenimiento de memoria espacial a traves de un grafo entre subobjetivos.
- Soporte de conversacion multi-turno (tag conversational).
- Extraccion de caracteristicas (tag feature-extraction).
- No se reporta soporte explicito de tool calling, agentes genericos, modo thinking, audio ni capacidades multilingues documentadas.

## Casos de uso

- Navegacion embodied en simulacion: evaluacion de agentes en Habitat-Sim sobre LHPR-VLN y MultiON 2.0, con rutas de 3 o 5 objetivos y control de metrica SR, Progress y SPL.
- Robots de servicio en interiores: ejecucion de instrucciones como "ve a la cocina, coge la taza y llevala al salon" mediante descomposicion en subobjetivos y verificacion de visibilidad del objetivo.
- Gestion de memoria espacial en almacenes: el grafo espacial entre subobjetivos permite recordar regiones visitadas y descartar zonas ya exploradas.
- Investigacion en vision-lenguaje-accion (VLA): punto de partida para comparar metodos de navegacion multiobjeto con un checkpoint homogeneo.
- Sistemas de guiado asistido: generacion de acciones de navegacion a partir de vistas de camara en entornos 3D conocidos.
- Evaluacion de robustez en secuencias largas: los ajustes 5ON (5 objetivos) permiten estudiar la degradacion con cadenas de subobjetivos mas largas.
- No se recomienda su uso como chatbot generalista sin un ajuste adicional, ya que el entrenamiento esta orientado a navegacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; SR y Success miden si el agente alcanza todos los objetivos en orden).

**LHPR-VLN-114** (114 episodios de test):

| Metodo | SR | ISR | CSR | CGT |
|---|---:|---:|---:|---:|
| NavInOne | 11,40 | 31,63 | 25,77 | 27,20 |

**MultiON 2.0** (1.050 episodios de validacion por ajuste):

| Ajuste | Success | Progress | SPL | PPL |
|---|---:|---:|---:|---:|
| 3ON-CYL | 41,33 | 54,03 | 12,00 | 17,39 |
| 3ON-NAT | 39,24 | 53,68 | 11,54 | 17,49 |
| 5ON-CYL | 25,90 | 44,32 | 6,91 | 12,46 |
| 5ON-NAT | 22,76 | 42,76 | 6,09 | 12,08 |

3ON y 5ON indican secuencias de 3 y 5 objetivos; CYL y NAT indican objetivos cilindros o naturales. No se publican comparativas con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de aproximadamente 8B en bfloat16 el peso de los parametros ronda los 16 GB, pero el autor no publica cifras.
- GPU recomendadas: no especificadas. La evaluacion oficial usa un servidor vLLM; no se indica el modelo de GPU.
- Encaje en GPU de consumo: no disponible; no se documenta cuantizacion ni despliegue en GPUs consumer.
- Opciones de despliegue: vLLM (usado en los scripts de evaluacion oficiales) y transformers con `custom_code` e `internvl_chat`. Requiere Habitat-Sim con CUDA y EGL para la evaluacion, y acceso al dataset HM3D (Matterport) con token API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NavInOne-8B | 7.944.373.760 | No disponible | Apache 2.0 | Hugging Face y GitHub (OpenSenseNova) |
| SenseNova-SI-1.4-InternVL3-8B (modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos de navegacion multiobjeto | No disponible | No disponible | No disponible | No disponible |

No se dispone de benchmarks de alternativas en la informacion proporcionada para establecer comparativas numéricas.

## Limitaciones y advertencias

- El modelo esta especializado en navegacion multiobjeto; su uso fuera de ese dominio no esta validado.
- El rendimiento absoluto es bajo en algunas tareas: 11,40 % de SR en LHPR-VLN-114 y 22,76-25,90 % en 5ON, por lo que no es apto para despliegue en produccion sin validacion adicional.
- La evaluacion requiere Habitat-Sim, el dataset HM3D y un token de Matterport, con la friccion y las restricciones de licencia de esos recursos.
- No se documentan sesgos, riesgos de alucinacion ni comportamientos fuera de distribucion.
- No se documenta la longitud de contexto, la cuantizacion soportada ni los idiomas atendidos, lo que limita su planificacion en produccion.
- Licencia Apache 2.0 permite uso comercial del modelo, pero los datasets y simuladores asociados pueden tener licencias independientes.
- La model card esta en ingles y chino; no hay documentacion en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/NavInOne-8B
- Modelo base: https://huggingface.co/sensenova/SenseNova-SI-1.4-InternVL3-8B
- Dataset NavInOne-Spatial: https://huggingface.co/datasets/sensenova/NavInOne-Spatial
- Codigo: https://github.com/OpenSenseNova/NavInOne
- Guia de entorno: https://github.com/OpenSenseNova/NavInOne/blob/main/docs/environment.md
- Evaluacion: https://github.com/OpenSenseNova/NavInOne#evaluation
- README en chino: https://huggingface.co/sensenova/NavInOne-8B/blob/main/README_CN.md
- HM3D (Matterport): https://matterport.com/habitat-matterport-3d-research-dataset
- Documentacion de instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
- Articulo: Zuo et al., 2026, "NavInOne: Joint Capability Learning for Sequential Multi-Object Navigation" (arXiv)
