# xuguanyu04/cis6280-final-project-model

## Resumen

`xuguanyu04/cis6280-final-project-model` es el conjunto de pesos de un agente de manipulación robótica presentado como proyecto final del curso CIS 6280. No es un modelo de lenguaje: es un sistema de control visomotor entrenado para resolver una tarea concreta de apilamiento de cuatro cajas (four-box stacking) en un entorno de simulación proporcionado por el curso. El repositorio contiene dos artefactos: `policy.pt`, una política condicionada por objetivo basada en diffusion forcing, y `state.pt`, un paquete de estimación de estado que incluye estimadores de estado a partir de píxeles y latentes, un regresor de subobjetivos condicionado por clase y posturas de mano calibradas.

La relevancia del trabajo es metodológica más que de producto: demuestra un bucle cerrado en el que el agente genera subobjetivos a partir de un estado estimado, leyendo únicamente dos cámaras de muñeca en tiempo de test y sin acceso al simulador. El modelo del mundo utilizado no es propio, sino el del curso (`YongYong/cis6280-stack-world-models-v2`, concretamente `jepa/smwm-c3/model.pt`), lo que sitúa la contribución en la política y en el pipeline de estimación de estado, no en el aprendizaje del modelo del mundo.

El tamaño del repositorio es de 0,3 GB y no se han publicado resultados de benchmarks, licencia ni idiomas soportados en la información disponible. Se trata de un artefacto de investigación académica, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política condicionada por objetivo con diffusion forcing (arquitectura del curso más un token de objetivo); paquete de estimación de estado con estimadores de píxeles y latentes, regresor de subobjetivos condicionado por clase y posturas de mano calibradas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: dos fotogramas de cámaras de muñeca) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch): `policy.pt` y `state.pt` |
| Modelo del mundo asociado | `YongYong/cis6280-stack-world-models-v2`, checkpoint `jepa/smwm-c3/model.pt` (sin modificar) |
| Tarea | Apilamiento de cuatro cajas (four-box stacking), pista Training |
| Entradas en test | Dos fotogramas de cámaras de muñeca únicamente; sin acceso al simulador |
| Esquema del bundle de estado | `state-deploy-v2` |

## Arquitectura y entrenamiento

La política (`policy.pt`) es una política condicionada por objetivo construida sobre la arquitectura del curso, a la que se añade un token de objetivo. El método de entrenamiento es diffusion forcing. Se entrenó exclusivamente con los datos de demostración del curso, generando objetivos hindsight a partir de la misma episodio. Esto implica que el modelo aprende a alcanzar metas derivadas de trayectorias ya observadas, sin refuerzo adicional ni datos externos.

El paquete de estimación de estado (`state.pt`, esquema `state-deploy-v2`) se entrenó con etiquetas derivadas del estado del simulador: 3.000 rollouts de un oráculo de reglas privilegiado y 1.000 rollouts del propio agente (una ronda de DAgger), todos sobre escenas del split de entrenamiento. Las escenas de validación no se usaron para entrenar. El modelo del mundo es el del curso (`jepa/smwm-c3/model.pt`) sin cambios, por lo que la innovación técnica se concentra en el bucle cerrado: estimar estado desde píxeles, predecir subobjetivos condicionados por clase y ejecutar la política de difusión contra esos subobjetivos. En tiempo de test el agente solo lee dos cámaras de muñeca y no construye, avanza ni lee ningún simulador.

## Capacidades

- Control visomotor de manipulación robótica para la tarea de apilamiento de cuatro cajas.
- Estimación de estado a partir de píxeles y de representaciones latentes (bundle `state.pt`).
- Generación de subobjetivos condicionada por clase mediante un regresor dedicado.
- Política condicionada por objetivo con diffusion forcing para generar acciones.
- Ejecución en bucle cerrado sin acceso al simulador en tiempo de test.
- Entrenamiento con DAgger para corregir la distribución de estados visitados por el propio agente.
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües, visión general, audio ni modo de razonamiento. Es un artefacto específico de robótica.

## Casos de uso

- Investigación académica en manipulación: reproducir el experimento del curso con `scripts/run_official.sh` sobre 300 escenas de validación con las semillas 0, 2 y 3, usando el evaluador oficial.
- Estudio de diffusion forcing en políticas robóticas: la política sirve como referencia para comparar métodos de generación de acciones condicionadas por objetivo en tareas de apilamiento.
- Evaluación de estimación de estado desde cámaras de muñeca: el bundle `state.pt` permite analizar la calidad de estimadores de píxeles y latentes en un entorno controlado con etiquetas de simulador.
- Investigación sobre DAgger: el entrenamiento del estimador de estado incluye una ronda de DAgger documentada, útil para estudiar corrección de distribución en pipelines visomotores.
- Bucle cerrado con subobjetivos: el regresor de subobjetivos condicionado por clase permite experimentar con descomposición jerárquica de tareas de manipulación.
- Docencia y reproducibilidad: el repositorio incluye código, comandos y memoria, lo que facilita replicar el pipeline completo desde la descarga de pesos hasta la evaluación.
- No es adecuado para despliegue en producción, atención al cliente, generación de código ni ninguna aplicación de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación (300 escenas de validación con las semillas 0, 2 y 3 mediante el evaluador del curso) pero no incluye cifras de éxito, recompensa ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,3 GB, lo que sugiere que los pesos caben holgadamente en cualquier GPU consumer, pero no se especifica el consumo real en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamaño del repositorio, pero no confirmada en la información disponible.
- Opciones de despliegue: PyTorch con los scripts del repositorio (`scripts/setup.sh`, `scripts/run_official.sh`); requiere descargar aparte el modelo del mundo del curso. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas visomotoras para apilamiento de cuatro cajas en el entorno del curso CIS 6280). El único artefacto relacionado es el modelo del mundo del curso (`YongYong/cis6280-stack-world-models-v2`), que este proyecto reutiliza sin modificaciones y que no es una alternativa sino un componente.

## Limitaciones y advertencias

- Ámbito muy restringido: solo resuelve la tarea de apilamiento de cuatro cajas del curso CIS 6280; no generaliza a otras tareas de manipulación sin reentrenamiento.
- Sin licencia declarada: no se especifican términos de uso comercial ni de redistribución, lo que impide asumir permiso para uso en producción.
- Sin idiomas ni benchmarks publicados: no hay métricas de éxito ni comparaciones que permitan evaluar su rendimiento de forma independiente.
- Dependencia de un modelo del mundo externo: requiere descargar `YongYong/cis6280-stack-world-models-v2` para funcionar; la política y el estimador no son autónomos.
- Entrenamiento limitado a datos del curso y a una sola ronda de DAgger: el estimador de estado puede degradarse fuera de la distribución de escenas de entrenamiento.
- Entradas restringidas a dos cámaras de muñeca: cualquier cambio en la configuración de sensores invalida el pipeline.
- Riesgo de sobreajuste a las escenas del split de entrenamiento, aunque las escenas de validación se mantuvieron fuera del entrenamiento.
- Artefacto académico sin mantenimiento declarado: creado y actualizado en diciembre de 2026, sin descargas ni likes, sin garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xuguanyu04/cis6280-final-project-model
- Repositorio del proyecto (código, comandos y memoria): https://github.com/GuanyuXu04/cis6280-final-project
- Modelo del mundo del curso: https://huggingface.co/YongYong/cis6280-stack-world-models-v2
