# yiyangd/csp3-checkpoints

## Resumen

`yiyangd/csp3-checkpoints` es un repositorio de checkpoints de investigación publicado por el usuario `yiyangd` en Hugging Face. No es un modelo de lenguaje generativo al uso, sino un conjunto de estados de entrenamiento (pesos, optimizadores, buffers y estados RNG) correspondientes a diez ejecuciones experimentales de un "world model" entrenado con aprendizaje por refuerzo sobre cuatro entornos: Push-T, Reacher, Cube y Two-Room.

El repositorio está etiquetado como `world-model`, `reinforcement-learning` y `research-checkpoints`, y su pipeline declarado es `reinforcement-learning`. El autor lo presenta explícitamente como material experimental, sin pretensión de éxito en benchmarks ni de estar listo para producción, con una única semilla de entrenamiento por configuración.

Su relevancia es acotada pero concreta: sirve como archivo reproducible de curvas de aprendizaje escalares y estados de reanudación verificables por SHA256 para investigaciones en modelos del mundo y RL. El tamaño del repositorio es de 69,9 GB y no se dispone de información sobre arquitectura, número de parámetros, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (world model para RL; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints de PyTorch (estados completos de entrenamiento y exportaciones solo de pesos); no se indica GGUF ni safetensors |
| Tamano del repositorio | 69,9 GB |
| Pipeline declarado | reinforcement-learning |
| Entornos de entrenamiento | Push-T, Reacher, Cube, Two-Room |
| Numero de ejecuciones | 10 (una semilla por configuracion) |
| Esquema de transporte | m2-csp3-hf-20260924-public-v1 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo del mundo: no se especifica si se trata de un transformer, un modelo híbrido, un SSM ni qué tipo de representación latente utiliza. Lo que sí se documenta es el marco de entrenamiento: diez ejecuciones de investigación en cuatro entornos de control (Push-T, Reacher, Cube y Two-Room), con una sola semilla por configuración y curvas de aprendizaje escalares publicadas junto a los checkpoints.

Cada ejecución incluye un `config.json` con los ajustes científicos, un `latest.json` que identifica los estados completos de reanudación actual y anterior junto con sus SHA256, y ficheros de reanudación que contienen módulos neuronales, optimizadores, buffers de SIGReg, estados RNG, modos de módulo y posición de entrenamiento. Se conservan además exportaciones de hitos solo de pesos y registros escalares de entrenamiento. La publicación es transaccional y se verifica descargando el commit fijado y comprobando hash e igualdad de estado; se mantienen dos ranuras de recuperación por ejecución y se ha autorizado la compactación periódica del historial antiguo en este repositorio concreto.

## Capacidades

- Entrenamiento y reanudación de modelos del mundo en tareas de control y manipulación (Push-T, Reacher, Cube, Two-Room).
- Reanudación exacta de estado de entrenamiento: módulos neuronales, optimizadores, buffers de SIGReg, estados RNG, modos de módulo y posición de entrenamiento.
- Exportación de hitos solo de pesos para evaluación.
- Registro de curvas de aprendizaje escalares por ejecución.
- Verificación de integridad mediante SHA256 y comparación de estado tras descarga.
- No es un modelo de lenguaje: no se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de RL: descargar un checkpoint concreto por su hash y reanudar el entrenamiento con el entrenador nativo sin cambios, usando el adaptador de transporte que restaura la configuración fijada localmente y la identidad del código fuente.
- Auditoría de curvas de aprendizaje: analizar los registros escalares de las diez ejecuciones para comparar el comportamiento de las cuatro tareas y detectar divergencias entre configuraciones.
- Evaluación de políticas entrenadas: cargar las exportaciones de hitos solo de pesos para medir el rendimiento de la política en Push-T, Reacher, Cube o Two-Room sin arrastrar el estado completo del optimizador.
- Investigación sobre modelos del mundo: reutilizar los estados de reanudación como punto de partida para experimentos de continuación o ajuste fino en los mismos entornos.
- Infraestructura de checkpoints tolerante a fallos: servir como referencia de un esquema de publicación transaccional con dos ranuras de recuperación, verificación por hash y compactación de historial, replicable en otros proyectos de entrenamiento distribuido.
- Trazabilidad científica: fijar hashes exactos de checkpoint en publicaciones y evaluaciones, evitando usar la rama `main` mutable como resultado científico sin versionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que estos modelos son experimentales y que no constituyen una afirmación de éxito en benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 69,9 GB en total, pero ese tamaño corresponde al conjunto de diez ejecuciones con estados completos de entrenamiento y no a un único modelo cargado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama); el material está pensado para cargarse con PyTorch en el entrenador nativo del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (world models para RL con checkpoints públicos de investigación) en la información disponible.

## Limitaciones y advertencias

- Modelo experimental: el propio autor declara que no es apto para producción ni constituye una afirmación de éxito en benchmarks.
- Una sola semilla por configuración: los resultados no permiten estimar varianza entre semillas.
- Licencia no especificada: no hay información sobre condiciones de uso comercial o redistribución.
- Riesgo de seguridad al cargar checkpoints: los ficheros completos de estado de entrenamiento en PyTorch usan pickle y no son seguros de cargar desde autores desconocidos; el autor recomienda descargar solo de fuentes de confianza.
- Publicación potencialmente desfasada: la publicación de checkpoints puede ir por detrás de la actualización en curso, y una preempción abrupta puede perder las actualizaciones posteriores a la última subida completada.
- Historial no permanente: los checkpoints reemplazados antiguos no se conservan como archivo permanente; solo permanecen las dos ranuras de recuperación actuales y los hitos de pesos.
- La rama `main` es mutable: no debe usarse como resultado científico sin versionar; hay que registrar los hashes exactos de checkpoint.
- No se incluyen datasets, imágenes, credenciales, volcados de entorno ni comunicaciones privadas, por lo que no hay material para reproducir el entrenamiento desde cero.
- Sin información sobre sesgos, alucinación, contexto o idiomas, al no tratarse de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yiyangd/csp3-checkpoints
