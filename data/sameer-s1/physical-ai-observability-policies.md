# sameer-s1/physical-ai-observability-policies

## Resumen

`sameer-s1/physical-ai-observability-policies` es un repositorio de Hugging Face que agrupa seis políticas de imitación robótica entrenadas con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot. Lo publica el usuario sameer-s1 como material reproducible del artículo "Toward Observability in Physical AI: Offline Diagnostics for Imitation-Learning Policies in Robotics" (DOI 10.5281/zenodo.24496518). No es un modelo de lenguaje, sino un conjunto de checkpoints de control robótico orientados a diagnosticar el comportamiento de políticas de aprendizaje por imitación.

El repositorio contiene seis subcarpetas, cada una con un checkpoint de LeRobot entrenado durante 20.000 pasos con semilla 1000: dos variantes de la tarea `ball-in-the-hole` (una con aumento de datos de imagen) y cuatro variantes de `bread-in-toaster` entrenadas con 2, 8, 29 y 58 demostraciones. El tamaño total del repositorio es de 1,2 GB en formato safetensors.

Su relevancia es metodológica más que de rendimiento: sirve como banco de pruebas abierto para estudiar observabilidad offline de políticas ACT, comparar el efecto de la aumentación de imagen y analizar la sensibilidad al número de demostraciones de entrenamiento. La licencia Apache 2.0 facilita su reutilización en investigación y en pipelines de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación para robótica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de control robótico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints LeRobot) |

## Arquitectura y entrenamiento

Las seis políticas emplean ACT (Action Chunking Transformer), una arquitectura de transformer con codificador visual y decodificador de acciones que predice secuencias de acciones (chunks) a partir de observaciones de cámara y estado del robot. Es el algoritmo de referencia de LeRobot para manipulación con aprendizaje por imitación.

Los checkpoints se entrenaron durante 20.000 pasos con semilla 1000. Dos de ellos corresponden a la tarea `ball-in-the-hole`, uno de ellos con aumento de datos de imagen. Los otros cuatro corresponden a `bread-in-toaster` con 2, 8, 29 y 58 demostraciones respectivamente, lo que permite estudiar la curva de rendimiento frente al volumen de datos. No se dispone de información sobre el número de tokens, composición del dataset ni uso de RLHF/DPO, que no aplican a este tipo de política. El repositorio incluye además un enlace a una política fallida de primera ejecución (2 pasos) en `sameer-s1/act-ball-in-the-hole`.

## Capacidades

- Control robótico por imitación para tareas de manipulación (`ball-in-the-hole`, `bread-in-toaster`).
- Predicción de secuencias de acciones (action chunking) a partir de observaciones visuales.
- Integración nativa con la librería LeRobot para entrenamiento, evaluación e inferencia.
- Variantes controladas para análisis experimental: con y sin aumento de imagen, y con distinto número de demostraciones.
- Soporte para diagnóstico offline de políticas (objetivo del artículo asociado).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades multilingües ni visión generalista fuera del entorno robótico.

## Casos de uso

- Investigación en observabilidad de políticas: usar los seis checkpoints como banco de pruebas para validar métricas offline de diagnóstico y detectar modos de fallo antes del despliegue en robot real.
- Estudio de aumento de datos: comparar `ball-020000` frente a `ball-augmented-020000` para cuantificar el impacto de la aumentación de imagen en la robustez de la política.
- Análisis de escalado con demostraciones: emplear las cuatro variantes `toaster-02-demos` a `toaster-58-demos` para trazar curvas de rendimiento frente al número de demostraciones y estimar el mínimo viable.
- Reproducción de experimentos: ejecutar el código del repositorio de GitHub asociado para replicar los resultados del artículo con semilla fija (1000) y 20.000 pasos.
- Evaluación de pipelines LeRobot: servir como referencia para comprobar que una instalación de LeRobot carga, evalúa e infiere correctamente checkpoints ACT.
- Docencia y formación: ilustrar en cursos de robótica cómo se comporta una política de imitación con datos escasos (2 demostraciones) frente a datos abundantes (58 demostraciones).
- Base para comparativas: punto de partida para entrenar variantes propias con el mismo protocolo y comparar métricas de diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,2 GB, por lo que cada checkpoint individual es sustancialmente menor y cabe con holgura en GPU consumer.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los checkpoints ACT, tarjetas consumer como RTX 3060, RTX 4090 o superiores son suficientes para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM, dado el tamaño del repositorio.
- Opciones de despliegue: LeRobot (librería principal), con inferencia local en el robot o en estación de trabajo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sameer-s1/physical-ai-observability-policies | ACT (robótica) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| sameer-s1/act-ball-in-the-hole | ACT (robótica) | no disponible | no disponible | no disponible | Hugging Face |
| Políticas ACT de referencia en LeRobot | ACT (robótica) | no disponible | no disponible | según repositorio | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser políticas de imitación, heredan los sesgos y la distribución de los datos de demostración, pero no se documentan sesgos específicos.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generalización deficiente fuera de la distribución de entrenamiento, especialmente en la variante con solo 2 demostraciones.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en productos derivados.
- Caveats para producción: los checkpoints están entrenados a 20.000 pasos con semilla 1000 y no se documentan métricas de éxito en robot real; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria. El autor enlaza explícitamente una política fallida de primera ejecución, lo que sugiere que estos checkpoints son material de diagnóstico y no necesariamente políticas listas para producción.

## Enlaces

- Hugging Face: https://huggingface.co/sameer-s1/physical-ai-observability-policies
- Política fallida de primera ejecución: https://huggingface.co/sameer-s1/act-ball-in-the-hole
- Código y reproducción: https://github.com/sameershah21/physical-ai-observability
- Artículo (DOI): https://doi.org/10.5281/zenodo.24496518
