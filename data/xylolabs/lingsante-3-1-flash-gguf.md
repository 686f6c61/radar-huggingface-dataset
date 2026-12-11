# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de pesos abiertos especializado en razonamiento médico complejo, comunicación profesional sanitaria, investigación profunda basada en evidencia y tareas médicas de horizonte largo. Lo desarrolla inclusionAI y se construye sobre Ling-3.1-flash, del que hereda la arquitectura. Cuenta con 560 mil millones de parámetros totales, activa unos 25 mil millones por token y soporta una ventana de contexto de un millón de tokens.

La ficha que nos ocupa, `Xylolabs/LingSante-3.1-flash-GGUF`, es una cuantización Q8_0 en formato GGUF del checkpoint original en FP8, publicada por Xylolabs para su uso con llama.cpp. El repositorio ocupa 608,3 GB repartidos en 31 partes y requiere una compilación de llama.cpp con soporte para la arquitectura `bailingmoe3`. Está pensada para despliegues con offload de expertos a CPU (`--cpu-moe`), dado que el modelo completo no cabe en ninguna GPU individual de consumo.

Su relevancia actual radica en que traslada un modelo médico de gran escala, con capacidades de razonamiento clínico y ejecución de flujos de trabajo multi-etapa, a un formato ejecutable en infraestructura local o privada mediante llama.cpp, bajo licencia MIT. Esto permite a equipos de investigación y a organizaciones sanitarias evaluar y desplegar el modelo sin depender de APIs propietarias, aunque con requisitos de memoria muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (arquitectura `bailingmoe3` en llama.cpp) |
| Parametros totales | 560B (572.120.680.768 según safetensors del modelo base) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1.000.000 de tokens en el modelo original; la configuración de ejemplo usa 32.768 tokens |
| Tipos de cuantizacion | Q8_0 (única disponible en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (31 partes, 608,33 GB en total) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida con componentes lineales de atención, según la descripción del modelo original. Con 560B parámetros totales y 25B activos por token, sigue un esquema de activación dispersa que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La model card del repositorio cuantizado no detalla la composición exacta de las capas ni el número de expertos.

El entrenamiento descrito por inclusionAI combina preentrenamiento médico nativo mixto, mid-training, ajuste fino supervisado, aprendizaje por refuerzo específico de tarea y destilación on-policy con múltiples profesores. Además, se mencionan tres marcos de trabajo propios: alineación entre evidencia y razonamiento médico, tareas médicas de horizonte largo con entornos interactivos y verificación estructurada, y alineación de comportamiento profesional sanitario. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La cuantización de Xylolabs convierte el checkpoint FP8 original a Q8_0 GGUF. Según la model card, requiere llama.cpp en el commit `cd959bae` con soporte para `bailingmoe3`, y el modo de ejecución recomendado usa `--cpu-moe` con al menos 640 GiB de RAM de sistema separada para el offload de expertos.

## Capacidades

- Razonamiento médico complejo: identificación de factores clave en decisiones clínicas, validación de evidencia de soporte y resolución de conflictos entre fuentes.
- Comunicación sanitaria profesional: respuestas contextualizadas y alineadas con estándares clínicos, según el marco de alineación de comportamiento profesional del autor.
- Investigación profunda basada en evidencia: verificación de evidencia a través de distintos escenarios.
- Tareas médicas de horizonte largo: ejecución de flujos de trabajo multi-etapa con coordinación de herramientas e información y replanificación ante información nueva.
- Uso de herramientas en entornos interactivos: el marco de tareas de horizonte largo incluye ajustes diversos de uso de herramientas.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Triaje clínico asistido: el modelo puede procesar historiales extensos y notas de evolución dentro de su ventana de contexto de hasta un millón de tokens, identificando factores relevantes y señalando información incompleta antes de proponer una evaluación inicial.
- Resumen y síntesis de evidencia científica: dado su entrenamiento en alineación evidencia-razonamiento, es adecuado para consolidar múltiples fuentes bibliográficas, detectar conflictos entre estudios y producir síntesis con trazabilidad de la evidencia.
- Apoyo a la documentación clínica: generación de informes y resúmenes de alta con un registro profesional alineado con estándares sanitarios, reduciendo el tiempo de redacción del personal facultativo.
- Flujos de trabajo médicos multi-etapa: coordinación de subtareas encadenadas (recogida de datos, verificación, decisión y comunicación) en un mismo proceso, gracias a su entrenamiento específico en tareas de horizonte largo.
- Investigación clínica y farmacológica: análisis de protocolos, criterios de inclusión y exclusión y literatura regulatoria en contextos de documentos muy largos, donde la ventana de contexto amplia evita la fragmentación.
- Despliegue en infraestructura privada sanitaria: al distribuirse como GGUF bajo licencia MIT y ejecutarse con llama.cpp, permite evaluar el modelo en entornos con requisitos de confidencialidad sin enviar datos a APIs externas, siempre que se disponga de la memoria necesaria.
- Formación médica simulada: generación de casos clínicos y diálogos de práctica con comportamiento profesional alineado, útil en plataformas de entrenamiento para residentes.

## Benchmarks y rendimiento

La model card del modelo original menciona que LingSante-3.1-flash obtiene un rendimiento líder entre modelos abiertos en tareas de razonamiento médico complejo y queda segundo en la clasificación general de benchmarks de comportamiento profesional médico, por detrás de GPT-6 Astra. Sin embargo, no se proporcionan cifras concretas de benchmarks en la información disponible, y la referencia a una imagen de resumen de benchmarks no permite extraer valores numéricos.

| Benchmark | LingSante-3.1-flash | Comparativa |
|---|---|---|
| Razonamiento médico complejo | no disponible (descrito como líder entre modelos abiertos) | no disponible |
| Comportamiento profesional médico | no disponible (segundo puesto general) | GPT-6 Astra, primero |

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 completo ocupa 608,33 GB; con offload de expertos a CPU (`--cpu-moe`) se requiere al menos 640 GiB de RAM de sistema separada.
- GPU recomendadas según la model card: una B300 (288 GB HBM3e) o una B200 (192 GB) con offload y contexto de 32K; cuatro B200 (768 GB) para ejecutar el archivo Q8_0 completo con 32K de contexto.
- GPU de gama profesional: RTX PRO 6000 Blackwell (96 GB), RTX 6000 Ada o 2 × 24 GB (48 GB) y H100 (80 GB) con offload y 32K de contexto.
- GPU de consumo: una RTX 5090 (32 GB) permite offload con 32K de contexto; en RTX 4090 o RTX 3090 (24 GB) se debe reducir `-ngl` para colocar más capas en RAM del sistema y el contexto aparece como no disponible en la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) mediante offload.
- Opciones de despliegue: llama.cpp (compilación con soporte `bailingmoe3`, commit `cd959bae`), con `llama-server`, `--jinja`, `-fa on` y `-c 32768` en la configuración de ejemplo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| LingSante-3.1-flash (esta ficha, Q8_0 GGUF) | 560B totales / 25B activos | 1M tokens (original) | Razonamiento y flujos médicos | MIT | GGUF |
| Ling-3.1-flash (modelo base) | no disponible | no disponible | Propósito general | no disponible | no disponible |
| GPT-6 Astra | no disponible | no disponible | Propósito general | Propietaria | API |

El modelo base Ling-3.1-flash es la referencia directa, ya que LingSante-3.1-flash conserva su arquitectura y añade el entrenamiento especializado en dominio médico. GPT-6 Astra aparece únicamente como referencia comparativa en la model card para comportamiento profesional médico. No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con otras alternativas abiertas especializadas en medicina.

## Limitaciones y advertencias

- El modelo está especializado en dominio médico y su comportamiento fuera de ese ámbito puede ser menos fiable que el de un modelo de propósito general.
- Riesgo de alucinación en contenido clínico: aunque el entrenamiento enfatiza la verificación de evidencia, no se han publicado tasas de error ni evaluaciones independientes en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; la heterogeneidad de pacientes mencionada por el autor sugiere riesgos de generalización clínica que no se cuantifican.
- Idiomas soportados: no disponible, lo que impide confirmar el rendimiento en castellano.
- Requisitos de hardware extremos: incluso con offload de expertos se necesitan al menos 640 GiB de RAM de sistema, lo que limita su uso a infraestructura de servidor o estaciones de trabajo de gama muy alta.
- Dependencia de una compilación específica de llama.cpp (commit `cd959bae` con `bailingmoe3`); otras versiones pueden no cargar el modelo.
- Solo se ofrece cuantización Q8_0; no hay variantes de menor precisión en este repositorio, lo que impide reducir el tamaño para hardware más modesto.
- Licencia MIT declarada por inclusionAI para el modelo original; conviene verificar los términos aplicables al uso clínico real y a la normativa sanitaria de cada jurisdicción.
- No apto como sustituto del juicio clínico profesional: cualquier uso en producción sanitaria requiere supervisión humana y validación regulatoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Model card del modelo base (referencia de commit): https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/README.md
- Licencia del modelo original: https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/LICENSE
- Modelo antecesor de la familia: https://huggingface.co/inclusionAI/Ling-3.1-flash
- llama.cpp (commit requerido): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/accuracy-by-size.csv
