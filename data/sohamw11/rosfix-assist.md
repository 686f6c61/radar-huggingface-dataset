# SohamW11/rosfix-assist

## Resumen

rosfix-assist es el asistente de corrección integrado en rosfix, un analizador estático para misconfiguraciones silenciosas en ROS 2. Lo desarrolla SohamW11 y se publica bajo licencia Apache-2.0. Su función no es generar texto, sino ordenar un conjunto cerrado de nombres candidatos (parámetros declarados, joints, frames, ejecutables, controladores) cuando rosfix detecta un valor sin corrección mecánica, por ejemplo `max_lin_vel` en un nodo que declara `max_linear_velocity`. El modelo elige una opción o se abstiene, y cada elección se verifica reanalizando el workspace antes de escribirse con `rosfix fix --write --accept-assist`.

Técnicamente no es un transformer ni un modelo de lenguaje: es un clasificador de ranking muy pequeño compuesto por 16 características de cadena construidas a mano y un MLP 16→16→1 con activación tanh, con softmax sobre las opciones más una puntuación fija de "ninguna de estas". Tiene 289 pesos y 32 constantes de normalización, unos 1,3 KB en f32. Se ejecuta en Rust puro dentro del binario de rosfix, sin runtime de ML, sin GPU y sin red. Es relevante porque demuestra un patrón de asistencia embebida para herramientas de análisis estático: un modelo de ranking con abstención que se despliega en el propio linter y aporta una mejora medible sobre una línea base léxica (68,07 % frente a 51,74 % de aciertos en el conjunto de prueba de fold 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 16 características de cadena hechas a mano → MLP 16→16→1 (tanh), softmax sobre opciones más puntuación fija de "ninguna de estas" |
| Parametros totales | 289 pesos más 32 constantes de normalización (≈1,3 KB en f32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; opera sobre conjuntos cerrados de candidatos) |
| Tipos de cuantizacion | No disponible (pesos f32 embebidos en el binario) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (el repositorio rosfix se ofrece bajo Apache-2.0 o MIT, a elección) |
| Formato de pesos | Código Rust: `learned_weights.rs` (pesos) y `learned.rs` (características e inferencia), compilados en el binario |

## Arquitectura y entrenamiento

El modelo recibe, por cada opción candidata, 16 características calculadas en Rust: distancia de edición y de transposición, solapamiento de 2-gramas y 3-gramas de caracteres, solapamiento de palabras tras expandir abreviaturas de ROS (`vel`→`velocity`, `freq`→`frequency`, etc.), coincidencia de prefijo y sufijo, cobertura de abreviaturas por subsecuencia y por prefijo de palabra, ratios de longitud y número de palabras, y el rango y margen de la opción bajo similitud léxica. Un MLP 16→16→1 con tanh produce la puntuación, y un softmax sobre las opciones más una puntuación fija de "ninguna de estas" determina la elección o la abstención. La inferencia no genera texto en ningún caso.

El entrenamiento se hizo en Rust puro con `rosfix-train`, 40 épocas de Adam en la CPU de un portátil y de forma determinista para una semilla dada. Los datos son sintéticos a partir de nombres reales: parámetros y ejecutables declarados por paquetes ROS 2 de upstream (Nav2, ros2_controllers, ros2_control, slam_toolbox, robot_localization, entre otros; ramas Humble, Jazzy y Kilted) tomados de los knowledge packs de rosfix, corrompidos con erratas, dobles erratas, abreviaturas, abreviaturas con errata, palabras eliminadas o intercambiadas, camelCase y plurales (16.456 casos). Se añaden 10.874 nombres reales en contexto procedentes de ficheros de launch y parámetros de 135 de 1.052 repositorios públicos de ROS 2, corrompidos de la misma forma y ofreciendo las opciones que rosfix da en ese punto (P003: 7.572, L001: 3.302). Los errores son generados, no recogidos de usuarios. También hay casos de "respuesta ausente", con el nombre intencionado eliminado de las opciones más nombres no relacionados, que enseñan al modelo a abstenerse y pesan 4 veces en la pérdida. La partición es por paquete y por nombre en 5 folds; el modelo publicado es el fold 0, con 12.823 casos de entrenamiento, 2.021 de calibración y 2.840 retenidos (6.331 casos retenidos adicionales se excluyeron por compartir nombre con el entrenamiento).

## Capacidades

- Ranking de valores de reparación sobre un conjunto cerrado de candidatos: parámetros declarados, joints, frames, ejecutables y controladores.
- Abstención explícita mediante la puntuación fija de "ninguna de estas" cuando la respuesta correcta no está entre las opciones.
- Verificación de cada elección reanalizando el workspace antes de aplicar el cambio.
- Escritura controlada: solo se aplica con `rosfix fix --write --accept-assist`.
- Expansión de abreviaturas específicas de ROS 2 en las características léxicas.
- Inferencia puramente local en Rust, sin runtime de ML, sin GPU y sin red.
- No genera texto libre ni mantiene conversación; no es un modelo de chat.
- No dispone de tool calling, modo de razonamiento, visión ni audio.

## Casos de uso

- Corrección asistida de parámetros en ficheros de configuración de ROS 2: cuando rosfix detecta `max_lin_vel` en un nodo que declara `max_linear_velocity`, el modelo ordena el conjunto de parámetros declarados y propone el candidato más probable, que el usuario acepta con `--accept-assist` y que se verifica reanalizando el workspace.
- Integración en pipelines de CI/CD de robótica: el binario de rosfix puede ejecutarse en un job de integración sin dependencias externas ni GPU, de modo que los errores de configuración se detectan y se sugieren correcciones antes del despliegue en el robot.
- Detección de nombres de frames y joints mal escritos en ficheros de launch: el modelo compara el nombre ofrecido con los frames y joints declarados en el paquete y elige el más cercano o se abstiene si ninguno encaja.
- Revisión de configuraciones heredadas: en repositorios con años de cambios y abreviaturas inconsistentes (`vel`, `freq`, `lin`, `ang`), las características de expansión de abreviaturas permiten proponer el nombre canónico declarado por el paquete.
- Herramientas de migración entre distribuciones de ROS 2: al comparar ramas Humble, Jazzy y Kilted, el asistente ayuda a mapear nombres de parámetros y ejecutables que cambiaron entre versiones, siempre dentro del conjunto de nombres válidos del paquete destino.
- Prevención de fallos silenciosos en robots en producción: las misconfiguraciones que rosfix detecta no provocan errores en tiempo de ejecución sino comportamientos incorrectos; el asistente reduce el tiempo de corrección sin introducir ediciones automáticas no verificadas.
- Uso en entornos aislados o embarcados: al compilarse dentro del binario y no requerir red ni GPU, es adecuado para estaciones de trabajo de desarrollo en fábrica o en campo con conectividad limitada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Ranking de valores de reparación con abstención | Fold 0, respuesta ofrecida (n=2161) | Aciertos correctos (aprendido) | 68,07 % |
| Ranking de valores de reparación con abstención | Fold 0, respuesta ofrecida (n=2161) | Aciertos correctos (línea base léxica) | 51,74 % |
| Ranking de valores de reparación con abstención | Fold 0, respuesta ofrecida (n=2161) | Elecciones erróneas (aprendido) | 0,05 % |
| Abstención cuando la respuesta está ausente | Fold 0, respuesta ausente (n=679) | Abstenciones correctas (aprendido) | 99,56 % |
| Abstención cuando la respuesta está ausente | Fold 0, respuesta ausente (n=679) | Abstenciones correctas (línea base léxica) | 98,09 % |
| Validación cruzada de 5 folds (agregada) | 5 folds por paquete, nombres disjuntos (n=9547) | Aciertos correctos (aprendido) | 67,43 % |
| Validación cruzada de 5 folds (agregada) | 5 folds por paquete, nombres disjuntos (n=9547) | Aciertos correctos (línea base léxica) | 43,69 % |
| Validación cruzada de 5 folds (agregada) | 5 folds por paquete, nombres disjuntos (n=9547) | Ediciones erróneas (aprendido) | 0,52 % |
| Validación cruzada de 5 folds (agregada) | 5 folds por paquete, nombres disjuntos (n=9547) | Ediciones erróneas (línea base léxica) | 0,57 % |

## Requisitos de hardware

- VRAM: 0 MB. El modelo no usa GPU; corre en la CPU como parte del binario de rosfix.
- GPU recomendadas: ninguna. No requiere GPU de ningún tipo.
- Cabe en cualquier máquina, incluidos portátiles y equipos embarcados, al ocupar unos 1,3 KB de pesos en f32 más el código de características e inferencia.
- Opciones de despliegue: compilación estática en el binario de rosfix (`learned_weights.rs` y `learned.rs`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada, aunque el coste por inferencia es el de evaluar 16 características por opción y un MLP de 289 pesos.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la información disponible. La categoría es la de asistentes de reparación embebidos en analizadores estáticos de ROS 2, y no se dispone de datos de alternativas con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo no genera texto ni razona: solo ordena un conjunto cerrado de opciones y puede abstenerse; cualquier uso fuera de ese contrato no está soportado.
- Los datos de entrenamiento son corrupciones sintéticas de nombres reales, no errores recogidos de usuarios; el rendimiento en patrones de error reales no observados puede diferir.
- La abstención es muy alta cuando la respuesta no está (99,56 %), pero el porcentaje de aciertos cuando la respuesta sí está es del 68,07 % en fold 0, lo que implica que aproximadamente uno de cada tres casos con respuesta disponible no se resuelve correctamente.
- El modelo publicado corresponde al fold 0; el rendimiento en paquetes o repositorios con convenciones de nombres muy distintas a los de los knowledge packs no está caracterizado.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Solo soporta inglés en sus características léxicas y la tabla de abreviaturas está orientada a ROS 2; no hay soporte multilingüe.
- Las ediciones solo deben aplicarse con `rosfix fix --write --accept-assist` y tras la verificación por reanálisis; no se recomienda usar las puntuaciones del modelo como corrección automática sin ese paso.
- La licencia Apache-2.0 permite uso comercial, pero el módulo `learned.rs` publicado en Hugging Face es un extracto que no compila por sí solo y depende de `super::lexical` y `crate::util::edit_distance` del repositorio rosfix.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SohamW11/rosfix-assist
- Dataset de knowledge packs: https://huggingface.co/datasets/SohamW11/rosfix-knowledge-packs
- Repositorio rosfix: https://github.com/SohamWalam11/RosFix
- Módulo de asistencia (código fuente): https://github.com/SohamWalam11/RosFix/tree/main/crates/ros2-safety-lint/src/assist
- `learned.rs`: https://github.com/SohamWalam11/RosFix/blob/main/crates/ros2-safety-lint/src/assist/learned.rs
- `lexical.rs`: https://github.com/SohamWalam11/RosFix/blob/main/crates/ros2-safety-lint/src/assist/lexical.rs
- `util.rs`: https://github.com/SohamWalam11/RosFix/blob/main/crates/ros2-safety-lint/src/util.rs
