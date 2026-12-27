# wajason/tabletop-sequence-dp

## Resumen
`wajason/tabletop-sequence-dp` es una política de difusión (diffusion policy) para robótica de manipulación de sobremesa, entrenada mediante imitación y condicionada por lenguaje y cámaras. El checkpoint cubre la tarea `HCIS-ToyColorSequence-SingleArm-v0`, en la que un brazo robótico Franka debe ordenar dos bloques siguiendo una secuencia dictada por instrucciones de lenguaje.

Lo desarrolla el autor `wajason` en el contexto del proyecto del curso TAICA Physical AI (grupo 1). La relevancia principal es su tasa de éxito reportada: una evaluación pública de 256 episodios logra 239/256 aciertos (93,4 %) con 0 errores de orden, y el IIE reporta 256/256 aciertos en grounding del primer bloque. Los pesos ocupan aproximadamente 0,4 GB y suman 98.361.016 parámetros según metadatos del Hub.

Se distribuye con licencia MIT en formato `safetensors` para la librería LeRobot, lo que facilita su reutilización y reproducción. Debe tratarse como un artefacto académico especializado, no como un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion policy visual y condicionada por lenguaje sobre entorno robótico; detalles internos no disponibles |
| Parámetros totales | 98.361.016 |
| Parámetros activos | No disponible, no es un modelo MoE |
| Longitud de contexto | No disponible; se limita al episodio de control y a la instrucción de lenguaje |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible; incluye condicionamiento por lenguaje |
| Licencia | MIT |
| Formato de pesos | Safetensors (`lerobot`) |

## Arquitectura y entrenamiento
El modelo sigue un enfoque de diffusion policy para imitación robótica, con entradas de cámara y condicionamiento por lenguaje. El checkpoint está etiquetado para `HCIS-ToyColorSequence-SingleArm-v0`, robot Franka y entorno Isaac Sim. No se dispone de detalles arquitectónicos internos, como tipo de codificador visual, red de difusión o número de pasos de inferencia.

El entrenamiento se basó en `wajason/tabletop-sequence-img`, un conjunto de 376 episodios con cámara. La model card reporta una evaluación pública con 239/256 episodios correctos (93,4 %; intervalo de Wilson del 95 %: [89,6 %, 95,8 %]) y una prueba de estrés fuera de cobertura con inicios desplazados ±7 cm: 53/64 episodios correctos (82,8 %). En ambos conjuntos se reportan 0 errores de orden.

## Capacidades
- Ejecución de tareas de manipulación de sobremesa con un brazo Franka.
- Condicionamiento por lenguaje para interpretar secuencias de dos bloques.
- Aprendizaje por imitación a partir de demostraciones con cámara.
- Grounding del primer bloque: se reporta 256/256 en evaluación pública y 64/64 en estrés.
- Cumplimiento de orden de la secuencia: 0/256 errores de orden en evaluación pública y 0/64 en estrés.
- Integración con el flujo de trabajo de LeRobot e Isaac Sim.
- Soporte de tool calling, agentes, multimodalidad general o thinking mode: no disponible.

## Casos de uso
- Ordenación de bloques en un laboratorio de robótica: el modelo puede controlar un brazo Franka en una tarea de sobremesa con instrucciones de lenguaje y cámaras, usando la política de difusión entrenada para esa tarea.
- Evaluación de estudios de imitación: sirve como checkpoint reproducible para comparar políticas visuales condicionadas por lenguaje sobre el conjunto de 376 episodios.
- Integración en LeRobot: puede cargarse como modelo `lerobot` para pruebas de despliegue y reproducción con el código del repositorio.
- Simulación en Isaac Sim: permite validar la secuencia antes de transferir la política a hardware físico, usando el entorno `HCIS-ToyColorSequence-SingleArm-v0`.
- Análisis de robustez ante desplazamientos iniciales: la prueba de estrés con inicios ±7 cm permite estudiar degradaciones de 93,4 % a 82,8 %.
- Benchmarking académico de diffusion policies: el checkpoint publica métricas concretas con intervalo de Wilson, útil para comparaciones reproducibles.
- Validación de grounding en manipulación: se puede analizar el acierto del primer bloque con 256/256 episodios reportados.

## Benchmarks y rendimiento

| Evaluación | Episodios | Éxito | Errores de orden | Grounding del primer bloque |
|---|---:|---:|---:|---:|
| Pública, semilla 42 | 256 | 239/256 (93,4 %; IC 95 % Wilson [89,6 %, 95,8 %]) | 0/256 | 256/256 |
| Estrés fuera de cobertura, inicios ±7 cm, semilla 7 | 64 | 53/64 (82,8 %) | 0/64 | 64/64 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 0,4 GB y el modelo tiene 98.361.016 parámetros; la VRAM exacta de inferencia no está disponible.
- GPU recomendadas: no disponible; el entorno mencionado es Isaac Sim y el robot Franka, pero la model card no indica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `lerobot`; no se indican vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wajason/tabletop-sequence-dp` | 98.361.016 | No disponible | 93,4 % en 256 episodios; 82,8 % en estrés | MIT | Hugging Face |
| Alternativas de diffusion policy para Franka | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint de una tarea concreta, `HCIS-ToyColorSequence-SingleArm-v0`; no hay evidencia de generalización fuera de ese entorno.
- La prueba de estrés muestra una caída de 93,4 % a 82,8 % con desplazamientos iniciales de ±7 cm.
- No se indican sesgos, idiomas soportados ni riesgos de alucinación propios de este tipo de política; sí puede fallar por errores de percepción o control.
- Los datos de entrenamiento proceden de 376 episodios de un proyecto académico, lo que limita la cobertura de escenarios.
- La licencia MIT permite uso comercial, pero el modelo está reportado como proyecto de curso y requiere validación adicional en producción.
- La evaluación pública se ejecutó una sola vez con semilla 42, por lo que la variabilidad estadística está acotada por el intervalo de Wilson reportado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wajason/tabletop-sequence-dp
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/wajason/tabletop-sequence-img
- Código y reproducción: https://github.com/wajason/tabletop-policy-lab
