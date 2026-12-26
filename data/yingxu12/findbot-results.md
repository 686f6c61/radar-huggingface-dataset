# Yingxu12/findbot-results

## Resumen

FindBot results es un repositorio de Hugging Face publicado por el usuario Yingxu12 que no contiene un modelo de lenguaje, sino los registros brutos y preliminares (logs, JSON por ejecución, vídeos y fotos) de los experimentos de un sistema denominado FindBot. El sistema controla un manipulador móvil con ruedas (PandaOmron dentro del simulador RoboCasa) que debe buscar un objeto en una vivienda simulada desconocida, abrir armarios y cajones, recogerlo y entregárselo a una persona. En tiempo de ejecución solo utiliza su propia cámara RGB-D, la propiocepción y odometría con ruido.

El repositorio ocupa 9,1 GB y se presenta explícitamente como trabajo en curso: el autor advierte de que los datos son preliminares, no constituyen los resultados finales de un artículo y las versiones de código varían entre carpetas, por lo que no deben agruparse. Incluye resultados de tres máquinas distintas, además de código y experimentos archivados. Es relevante ahora únicamente como material de depuración y trazabilidad para el propio autor: no hay pesos, configuración de inferencia ni licencia declarada que permita reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio almacena registros de un robot móvil en RoboCasa, no pesos de un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (los artefactos son `.tar`, `.tgz` y `.jsonl` de registros, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay información sobre una arquitectura de red neuronal. Lo que describe la model card es el sistema físico y de software evaluado: un manipulador móvil de ruedas PandaOmron en RoboCasa que dispone únicamente de cámara RGB-D, propiocepción y odometría con ruido como entradas de tiempo de ejecución. El agente debe explorar viviendas simuladas no vistas, abrir armarios y cajones, localizar un objeto y transportarlo hasta una persona.

No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni procesos de ajuste (RLHF, DPO u otros). Tampoco se describe ninguna innovación técnica de modelado. Las carpetas documentadas son: `ev4` (primera mitad del examen en 9 viviendas no usadas en desarrollo, 36 ejecuciones con 15 éxitos, 42 %), `reh95`, `reh99`, `reh109` y `reh113` (ensayos en viviendas de práctica sobre las que se ajustó el sistema), `dv*` (pruebas cortas de desarrollo, muchas con el objeto indicado como `near`, por lo que no miden búsqueda), `fetch_1225` (código y resultados anteriores al 25 de diciembre de 2026) y `old_1226` (experimentos tempranos archivados). El éxito de cada ejecución lo determina un juez externo que lee el estado del simulador, no el propio robot.

## Capacidades

- Navegación y búsqueda en viviendas simuladas desconocidas (RoboCasa).
- Manipulación de armarios y cajones para inspeccionar su interior.
- Detección y recogida de objetos mediante cámara RGB-D y propiocepción.
- Transporte de un objeto hasta una persona objetivo.
- Registro reproducible de cada ejecución en una línea JSON (`rows.jsonl`) con la etiqueta de éxito producida por un juez externo.
- Almacenamiento de vídeos y fotos de las ejecuciones de dos de las tres máquinas.
- No es un modelo de lenguaje: no se documentan generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de reflexión.

## Casos de uso

- Revisión interna de experimentos: inspeccionar `rows.jsonl` para identificar qué episodios fallan y por qué, separando por carpeta de código dado que el autor prohíbe agrupar versiones.
- Reproducción de resultados preliminares: ejecutar `fetch_1225/` para recrear las condiciones de las ejecuciones del 25 de diciembre de 2026 y comparar con `results_1226/`.
- Análisis cualitativo de fallos de manipulación: revisar los vídeos y fotos de `vast.tar` y `vast2.tar` y correlacionarlos con la línea JSON de cada ejecución.
- Auditoría del protocolo de evaluación: comprobar que el conjunto `ev4` (9 viviendas no usadas en desarrollo) no se solapa con `reh95`/`reh99`/`reh109`/`reh113`, sobre los que sí se ajustó el sistema.
- Trazabilidad de código: comparar los archivos de `fetch_1225/` con los de `old_1226/` para documentar qué cambios separan las versiones.
- Recopilación de logs de la tercera máquina: procesar `vast3_text.tgz`, que solo contiene registros y JSON sin vídeos, para completar el conteo de ejecuciones.

## Benchmarks y rendimiento

Único dato publicado por el autor:

| Conjunto | Viviendas | Ejecuciones | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| `ev4` (no usadas en desarrollo) | 9 | 36 | 15 | 42 % |

No se han publicado resultados de benchmarks de modelos de lenguaje ni comparativas con sistemas externos. El autor indica que estos datos no son resultados finales de artículo y que las versiones de código difieren entre carpetas.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; no hay modelo que servir.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 9,1 GB y requiere espacio para descargarlo completo; las ejecuciones precisan el simulador RoboCasa y el hardware robótico o simulado correspondiente.
- El sistema evaluado se ejecuta en un robot PandaOmron dentro del simulador; los recursos de cómputo de entrenamiento o inferencia no se detallan.

## Comparativa con modelos similares

| Modelo o artefacto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yingxu12/findbot-results | Registros de evaluación robótica | no disponible | no disponible | no disponible | Público en Hugging Face, 0 descargas, 0 likes |
| Modelos comparables de búsqueda y manipulación robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada otros modelos o repositorios comparables de la misma tarea.

## Limitaciones y advertencias

- Datos preliminares y en curso: el autor declara explícitamente que no son resultados finales de artículo.
- Mezcla de versiones de código: no se deben agrupar las carpetas; agregar tasas de éxito entre ellas invalida la comparación.
- Contaminación de desarrollo: `dv*` incluye ejecuciones en las que se indica al sistema qué armario contiene el objeto (`near`), por lo que no miden capacidad de búsqueda.
- Sobreajuste a las viviendas de práctica: `reh95`, `reh99`, `reh109` y `reh113` se usaron para ajustar el sistema y no son una medida independiente.
- Cobertura incompleta: `vast3_text.tgz` carece de vídeos, por lo que el análisis visual de esa máquina no es posible.
- Licencia no disponible: no se concede permiso explícito de uso comercial ni de redistribución; debe consultarse al autor antes de cualquier reutilización.
- Ausencia de pesos y de ficha de modelo: no permite inferencia, despliegue ni reproducción fuera del entorno original.
- Sin información sobre sesgos, alucinación o idiomas, porque no se trata de un modelo generativo.
- Métrica de éxito dependiente de un juez externo sobre el estado del simulador; el autor no detalla su implementación ni su fiabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yingxu12/findbot-results
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demostraciones.
