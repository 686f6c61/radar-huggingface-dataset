# pokeandwiggle/groot-n2-place-loaded-boxes-in-container-bimanual

## Resumen

GrootN2 es un modelo de robotica basado en la arquitectura GR00T N2 de NVIDIA, distribuido por el usuario pokeandwiggle bajo el proyecto "poke-and-wiggle". Esta variante concreta, `groot-n2-place-loaded-boxes-in-container-bimanual`, esta especializada en una tarea de manipulacion bimanual: colocar cajas cargadas dentro de un contenedor. Se trata de un modelo de politica (policy) para control de robots, no de un modelo de lenguaje, y se publica como checkpoint afinado sobre la base GR00T N2.

El modelo cuenta con aproximadamente 2.880 millones de parametros (2,88 B) en formato safetensors y un repositorio de 5,8 GB. La arquitectura GR00T N2 es un modelo vision-lenguaje-accion (VLA) orientado a robotica generalista, desarrollado originalmente por NVIDIA Research, que combina percepcion visual, comprension de instrucciones en lenguaje natural y generacion de acciones motoras. Esta variante se ha especializado mediante ajuste fino en una unica tarea de manipulacion.

Es relevante ahora porque representa el patron de despliegue de politicas roboticas especializadas derivadas de modelos fundacionales: en lugar de entrenar desde cero, se parte de un VLA generalista y se adapta a una tarea concreta con datos de demostracion. El acceso esta restringido (gated) y la licencia es la NVIDIA Software and Model Evaluation License, lo que condiciona su uso comercial. El numero de descargas (12) y likes (0) indica que es un checkpoint de investigacion de distribucion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GrootN2 (modelo vision-lenguaje-accion, GR00T N2 de NVIDIA) |
| Parametros totales | 2.882.776.872 (~2,88 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-software-and-model-evaluation-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la familia GR00T N2 de NVIDIA, un modelo vision-lenguaje-accion (VLA) disenado para control de robots humanoides y brazos roboticos. La arquitectura combina un codificador visual, un componente de comprension de lenguaje y un modulo de generacion de acciones (action head) que produce comandos motores. Esta variante concreta ha sido afinada para una tarea bimanual especifica: colocar cajas cargadas en un contenedor.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de demostraciones, ni si se emplearon tecnicas de RLHF o aprendizaje por imitacion en esta variante concreta. El autor (pokeandwiggle) no ha publicado una model card con estos detalles en la informacion disponible. El tag "poke-and-wiggle" sugiere una metodologia de recoleccion de datos de manipulacion basada en movimientos exploratorios, pero no se confirma en la documentacion accesible.

## Capacidades

- Control de robot bimanual: genera acciones motoras para dos brazos coordinados en la tarea de colocar cajas en un contenedor.
- Percepcion visual: procesa entradas visuales para localizar cajas y el contenedor objetivo.
- Comprension de instrucciones: al ser un modelo VLA, integra instrucciones en lenguaje natural para condicionar la politica.
- Manipulacion de objetos: orientado a pick-and-place con objetos cargados.
- Especializacion en tarea unica: no es un modelo generalista; su rendimiento esta acotado al escenario de entrenamiento.
- No se ha confirmado soporte de tool calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento extendido, dado que es un modelo de robotica y no de lenguaje.

## Casos de uso

- Automatizacion de linea de empaquetado: el modelo puede controlar un par de brazos roboticos para colocar cajas cargadas dentro de contenedores en una linea de produccion, reduciendo la intervencion manual en tareas repetitivas de carga.
- Investigacion en manipulacion bimanual: sirve como checkpoint de referencia para estudiar coordinacion de dos brazos en tareas de pick-and-place con restricciones de carga.
- Prototipado de politicas en simulacion: puede desplegarse en entornos simulados (por ejemplo, Isaac Sim) para validar la politica antes de transferirla a hardware real.
- Benchmark de modelos VLA especializados: util como punto de comparacion frente a otras variantes de GR00T N2 afinadas para tareas distintas.
- Formacion y docencia en robotica: permite ilustrar el flujo de ajuste fino de un VLA fundacional a una tarea concreta con datos de demostracion.
- Despliegue en laboratorios con hardware NVIDIA: adecuado para entornos que ya cuentan con la pila de software GR00T/Isaac y buscan una politica preentrenada para una tarea de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,88 B de parametros en safetensors, los pesos en precision original (probablemente fp32 o bf16) ocupan entre 5,8 y 11,5 GB; se requiere VRAM adicional para el codificador visual y el estado del entorno.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) es viable para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16-24 GB de VRAM (RTX 4090, RTX 4080, A6000), dependiendo de la precision y del buffer del entorno.
- Opciones de despliegue: pila GR00T de NVIDIA e Isaac Sim/Isaac Lab para robotica; no se ha confirmado soporte en vLLM, llama.cpp u Ollama, dado que es un modelo de accion y no de generacion de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groot-n2-place-loaded-boxes-in-container-bimanual | ~2,88 B | no disponible | Manipulacion bimanual (cajas en contenedor) | NVIDIA Software and Model Evaluation License | Gated en Hugging Face |
| GR00T N2 base (NVIDIA) | no disponible en esta ficha | no disponible | VLA generalista para robotica | NVIDIA license | Requiere acceso |
| Otras variantes GR00T N2 afinadas | variable | no disponible | Tareas especificas de manipulacion | NVIDIA license | Variable |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta afinado para una unica tarea (colocar cajas cargadas en un contenedor en configuracion bimanual); no generaliza a otras tareas sin reentrenamiento.
- Licencia restrictiva: la NVIDIA Software and Model Evaluation License limita el uso comercial; es necesario revisar los terminos antes de cualquier despliegue en produccion.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Sin model card detallada: no se documentan sesgos, composicion del dataset ni metricas de evaluacion, lo que dificulta evaluar su robustez.
- Riesgo de fallo en entornos no vistos: al ser una politica entrenada con datos limitados (12 descargas, 0 likes sugieren escasa validacion comunitaria), su comportamiento fuera de las condiciones de entrenamiento es incierto.
- Dependencia de la pila NVIDIA: su uso practico requiere el ecosistema GR00T/Isaac, lo que ata el despliegue al hardware y software de NVIDIA.
- Idiomas: no se ha confirmado soporte multilingue en las instrucciones de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/pokeandwiggle/groot-n2-place-loaded-boxes-in-container-bimanual
- GR00T N2 de NVIDIA (referencia de la arquitectura base): no disponible en la informacion proporcionada
- Repositorio GR00T de NVIDIA: no disponible en la informacion proporcionada
