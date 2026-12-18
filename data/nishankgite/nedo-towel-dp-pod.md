# nishankgite/nedo-towel-dp-pod

## Resumen

`nishankgite/nedo-towel-dp-pod` es un conjunto de checkpoints de investigación para una política de difusión (Diffusion Policy) bimanual orientada al plegado de toallas, desarrollado por el usuario de Hugging Face nishankgite. No es un modelo de lenguaje: es un artefacto de robótica que implementa una adaptación a dos muñecas del Diffusion Policy de Stanford, con un codificador de imagen ResNet-18 y una U-Net de difusión condicional como cabezal de acción.

El modelo consume dos observaciones visuales y 29 características relativas de efector final, y produce acciones bimanuales relativas de 20 dimensiones con un horizonte de 16 pasos (se ejecuta típicamente la rebanada de pasos 1 a 8). Se entrenó con una mezcla de 2.000 episodios simulados, 206 clips reales utilizables y 2.794 aumentaciones visuales procedentes de una colección real de acceso controlado.

Su relevancia es limitada y experimental: el propio autor advierte de que la comparación autónoma registrada midió cero recogidas exitosas en 16 pruebas por candidato, y que las métricas de error de ruido no establecen finalización autónoma de la tarea. El repositorio ocupa 33,1 GB y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy bimanual: codificador ResNet-18 + U-Net de difusión condicional |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 16 pasos, ejecución de pasos 1 a 8 |
| Tipos de cuantización | no disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`); estados de entrenamiento con modelo, EMA y optimizador |

## Arquitectura y entrenamiento

La política sigue el esquema de Diffusion Policy: un codificador de imagen ResNet-18 procesa dos observaciones (una por muñeca) y se condiciona una U-Net de difusión que genera trayectorias de acción. La entrada combina las observaciones con 29 características relativas de efector final; la salida es una secuencia de 20 dimensiones relativas bimanuales sobre un horizonte de 16 pasos, de la que se ejecutan los pasos 1 a 8. Requiere una implementación de política compatible y la normalización correspondiente.

El entrenamiento parte de una mezcla inicial de 2.000 episodios simulados, 206 clips reales originales utilizables y 2.794 aumentaciones visuales de una colección real de acceso controlado. Las aumentaciones comparten movimientos con los datos originales, y la validación real supervisa ediciones de apariencia reservadas que pueden tener las mismas trayectorias subyacentes que el entrenamiento, lo que introduce fuga de información en la evaluación. El autor menciona además un candidato de corrección entrenado con DAgger por rondas.

Checkpoints incluidos bajo `towel-dp/runs`:

| Archivo | Descripción |
|---|---|
| `umi5000_to50k/ema-26000.pt` | Base extendida seleccionada; MSE de ruido en edición real 0,014336 y en simulación 0,015556 |
| `umi5000_to50k/ema-50000.pt` | Última EMA del run base extendido |
| `aggregate900/aggregate900.pt` | Candidato de corrección seleccionado en la actualización 7.600; MSE de ruido en edición real 0,016066 y validación DAgger por ronda 0,027626 |
| `latest.pt` en las carpetas del run base | Estados de entrenamiento mayores con modelo, EMA y optimizador |

## Capacidades

- Generación de trayectorias de acción bimanual relativa (20 dimensiones) a partir de observaciones visuales de dos muñecas.
- Codificación visual mediante ResNet-18 para condicionar la difusión.
- Predicción de horizonte corto (16 pasos) con ejecución parcial (pasos 1 a 8).
- Aprendizaje por imitación (imitation learning) con datos simulados y reales.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se documentan modos de pensamiento, visión general, audio ni otras modalidades fuera de la observación visual robótica.

## Casos de uso

- Investigación en plegado de toallas bimanual: usar los checkpoints como línea base reproducible para comparar variantes de Diffusion Policy con ResNet-18 y U-Net condicional en el mismo conjunto de datos.
- Estudio de aumentación visual en robótica: evaluar cómo las 2.794 aumentaciones afectan al error de ruido y a la generalización, teniendo en cuenta que comparten movimientos con los datos originales.
- Análisis de DAgger y corrección de políticas: comparar el candidato `aggregate900.pt` (entrenado con DAgger por rondas) frente a la base extendida `ema-26000.pt` usando las métricas de validación publicadas.
- Reproducción de pipelines de entrenamiento: los archivos `latest.pt` incluyen modelo, EMA y optimizador, lo que permite reanudar el entrenamiento en un entorno de investigación controlado.
- Evaluación de métricas de ruido frente a éxito real: el caso documentado de cero recogidas exitosas en 16 pruebas por candidato sirve para estudiar la brecha entre MSE de difusión y finalización de tarea.
- Referencia para simulación: combinado con el dataset asociado `nishankgite/nedo-towel-folding-pod`, puede emplearse para generar datos simulados de referencia en estudios de manipulación bimanual.

## Benchmarks y rendimiento

| Métrica | `ema-26000.pt` | `aggregate900.pt` |
|---|---|---|
| MSE de ruido en edición real | 0,014336 | 0,016066 |
| MSE de ruido en simulación | 0,015556 | no disponible |
| Validación DAgger por ronda | no disponible | 0,027626 |
| Recogidas exitosas en comparación autónoma | 0 de 16 | 0 de 16 |

El autor indica explícitamente que estas métricas no establecen finalización autónoma de la tarea. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 33,1 GB, pero incluye estados de entrenamiento con optimizador, por lo que el tamaño de inferencia es menor y no está cuantificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); se trata de checkpoints PyTorch que requieren una implementación de política compatible y la normalización asociada.
- Latencia y throughput: no disponibles.
- Requisito de seguridad: cargar checkpoints verificados por hash y con carga solo de pesos (`weights_only`) cuando sea posible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nishankgite/nedo-towel-dp-pod` | Diffusion Policy bimanual (ResNet-18 + U-Net) | no disponible | Horizonte de 16 pasos, ejecución 1-8 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Diffusion Policy de Stanford (referencia citada por el autor) | Diffusion Policy | no disponible | no disponible | no disponible | Referencia académica |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El autor reporta cero recogidas exitosas en 16 pruebas por candidato en la comparación autónoma registrada; no hay evidencia de finalización autónoma de la tarea.
- Las métricas de MSE de ruido no equivalen a éxito en la tarea real.
- Fuga de información en la validación: las ediciones de apariencia reservadas pueden compartir trayectorias subyacentes con el entrenamiento, y las aumentaciones comparten movimientos con los datos originales.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución.
- No usar los pesos para comandar hardware sin ingeniería, calibración, supervisión y validación de seguridad independientes.
- Requiere una implementación de política compatible y la normalización exacta; sin ellas los resultados no son reproducibles.
- Cargar solo checkpoints verificados por hash y con carga de solo pesos cuando sea posible.
- Modelo de investigación con 0 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- Sin capacidades lingüísticas ni multilingües; no apto para tareas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishankgite/nedo-towel-dp-pod
- Dataset asociado: https://huggingface.co/datasets/nishankgite/nedo-towel-folding-pod
