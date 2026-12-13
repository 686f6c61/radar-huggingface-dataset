# skkyshine/LanguageDoLanguage

## Resumen

LanguageDoLanguage es un repositorio de checkpoints de modelos vision-language-action (VLA) publicados por el usuario skkyshine en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una coleccion de ajustes finos (fine-tuning) sobre dos arquitecturas VLA preexistentes, SimVLA y VLA-Adapter-Pro, realizados sobre grabaciones reales de un unico robot ejecutando una unica tarea: coger una esponja, transportarla y soltarla. El repositorio contiene ocho configuraciones de entrenamiento (RS-S0, RS-B9, VA-S0, VA-B9 y sus variantes g2, g3, g3w, g3k, g3r y off), cada una con uno o varios checkpoints intermedios y finales de runs de 3.000 pasos.

El interes tecnico del repositorio es acotado pero concreto: documenta el proceso de adaptacion de modelos VLA de simulacion (entrenados originalmente sobre LIBERO) a datos reales de robot, incluyendo detalles poco habituales como la provenance del entrenamiento, los ficheros de normalizacion de acciones y las limitaciones explicitas de cada checkpoint. El autor advierte que el codigo de servidor, el cliente de robot y los datos de entrenamiento no estan incluidos, por lo que los checkpoints no pueden servirse solo con este repositorio.

El tamano del repositorio (63,6 GB) se explica por la acumulacion de multiples checkpoints de modelos VLA con backbone de vision-lenguaje, no por un unico modelo de gran tamano. No se dispone de informacion sobre licencia, idiomas ni especificaciones detalladas de arquitectura en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); dos familias: SimVLA y VLA-Adapter-Pro |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de dos arquitecturas VLA distintas. La familia SimVLA parte de `YuankaiLuo/SimVLA-LIBERO`; segun la model card, el entrenamiento oficial de SimVLA usa `train_smolvlm.py` con los ajustes de modelo grande de `train_smolvlm_large.sh`, lo que sugiere un backbone basado en SmolVLM. La familia VLA-Adapter-Pro parte de `VLA-Adapter/LIBERO-Object-Pro`. Ambos modelos originales estan entrenados sobre el benchmark LIBERO de manipulacion robotica en simulacion.

Cada run de ajuste fino entrena durante 3.000 pasos sobre grabaciones reales de la misma tarea (coger, transportar y soltar una esponja). Los checkpoints servidos se guardaron a los 500 pasos (VA-S0 a los 1.000) y el checkpoint final a los 3.000 pasos. El caso RS-S0-off se entreno con el codigo oficial de SimVLA, 3.000 pasos con batch 64 en una sola GPU (el script oficial usa cuatro GPUs con batch 64 cada una), partiendo de SimVLA-LIBERO y convirtiendo las grabaciones al formato HDF5 de LIBERO. En ese run, los primeros 1.000 pasos solo entrenan las cabezas de accion, de modo que `ckpt-1000` conserva 782 tensores del modelo original sin cambios y solo la cabeza de accion (encoder y decoder) ha sido reentrenada.

Los checkpoints RS-S0-off aceptan las entradas de LIBERO (imagen frontal, imagen de muneca, vector de estado de 8 numeros y frase de tarea) y devuelven 10 acciones en el formato de 7 numeros de LIBERO: deltas del efector final en metros y radianes por paso de 10 Hz, y la pinza como +1 cerrar y -1 abrir. Las estadisticas de normalizacion se leen de `off/norm_stats/real_sponge_norm.json`. Los checkpoints con g3 en el nombre leen sus estadisticas de `g3/rs_norm_g3.json`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de robot (manipulacion) a partir de observaciones visuales y estado del robot: los checkpoints SimVLA devuelven 10 acciones en formato LIBERO de 7 numeros.
- Percepcion vision-lenguaje: procesan imagenes frontales y de muneca junto con una frase de tarea.
- Ejecucion de una tarea especifica de manipulacion: coger una esponja, transportarla y soltarla.
- Control de pinza mediante acciones discretas (+1 cerrar, -1 abrir) en los checkpoints SimVLA.
- Soporte de multiples checkpoints intermedios para evaluar la evolucion del entrenamiento (pasos 500, 1.000, 2.000 y 3.000).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingueismo ni modos de pensamiento (etiquetas think).

## Casos de uso

- Investigacion en adaptacion sim-a-real de modelos VLA: los checkpoints permiten estudiar como evoluciona el rendimiento de un modelo entrenado en simulacion (LIBERO) al ajustarse con grabaciones reales de una tarea concreta, comparando checkpoints de 500, 1.000 y 3.000 pasos.
- Reproduccion de experimentos de fine-tuning VLA: el repositorio documenta los ficheros `args.json`, `off_provenance.json` y `train_smolvlm.log`, utiles para replicar el proceso de entrenamiento y verificar la provenance de cada checkpoint.
- Benchmarking de tareas de picking y placing: la tarea de coger, transportar y soltar una esponja sirve como caso de prueba controlado para comparar SimVLA frente a VLA-Adapter-Pro en el mismo escenario real.
- Estudio de limitaciones de generalizacion: el caso RS-S0-off documenta explicitamente que ningun objetivo de entrenamiento abre la pinza tras el agarre, lo que convierte al modelo en un ejemplo de sesgo de datos para analisis de fallos.
- Desarrollo de pipelines de servicio robotico: los ficheros Docker incluidos en `docker/` permiten construir imagenes de servicio para los checkpoints, aunque requieren codigo de servidor y datos auxiliares no incluidos en el repositorio.
- Analisis de normalizacion de acciones: los ficheros de estadisticas (`real_sponge_norm.json`, `rs_norm_g3.json`) permiten estudiar como se mapean las acciones del robot a espacios normalizados en distintos runs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (63,6 GB) incluye multiples checkpoints, no un unico modelo, por lo que no permite inferir la VRAM de un checkpoint individual.
- GPU recomendadas: no disponible. El entrenamiento de RS-S0-off se realizo en una sola GPU con batch 64, pero no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye ficheros Docker en `docker/` para servir los checkpoints, pero el codigo de servidor no esta incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LanguageDoLanguage (este repo) | no disponible | no disponible | VLA para una tarea real de manipulacion | no disponible | Hugging Face, checkpoints + Docker |
| SimVLA-LIBERO (`YuankaiLuo/SimVLA-LIBERO`) | no disponible | no disponible | VLA para LIBERO (simulacion) | no disponible | Hugging Face |
| VLA-Adapter-Pro (`VLA-Adapter/LIBERO-Object-Pro`) | no disponible | no disponible | VLA para LIBERO (simulacion) | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para una comparacion cuantitativa. La comparativa se limita a la relacion de dependencia: LanguageDoLanguage son ajustes finos de los dos modelos anteriores sobre datos reales.

## Limitaciones y advertencias

- El repositorio no incluye el codigo de servidor, el cliente de robot ni los datos de entrenamiento; los checkpoints no pueden servirse solo con este repositorio.
- La tarea es unica y muy especifica (coger, transportar y soltar una esponja); no hay evidencia de generalizacion a otras tareas u objetos.
- El caso RS-S0-off nunca fue entrenado para abrir la pinza tras el agarre, porque ningun objetivo de entrenamiento lo hace; no puede soltar la esponja.
- Los checkpoints con g3 en el nombre requieren ficheros de datos no incluidos (`g3/cache/rows.npz` y `g3/b9/demo_b9.npz` para RS-B9-g3r).
- El servidor incluido en `docker/README.md` rechaza los checkpoints de la seccion "Further checkpoints"; los servidores que necesitan no estan en el repositorio.
- Los checkpoints S0 y B9 difieren en datos de entrenamiento y en las entradas que esperan; el codigo que construye las entradas no esta en el repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas, aunque al ser un modelo VLA la salida son acciones de robot, no texto libre.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skkyshine/LanguageDoLanguage
- Modelo base SimVLA-LIBERO: https://huggingface.co/YuankaiLuo/SimVLA-LIBERO
- Modelo base VLA-Adapter-Pro: https://huggingface.co/VLA-Adapter/LIBERO-Object-Pro
