# Shokou1/Qwen4-9B-SFT

## Resumen

Qwen4-9B-SFT es un adaptador LoRA experimental publicado por Shokou1 sobre el modelo comunitario Qwen4-9B-Preview de AGofficial. No se trata de un modelo completo, sino de un adaptador de bajo rango orientado a una tarea muy concreta: la reparacion de codigo mediante la generacion de diffs unificados a partir de un informe de error y el codigo fuente. El repositorio incluye dos variantes, una entrenada con SFT y otra con DPO, que deben cargarse de una en una sobre el mismo modelo base.

El adaptador contiene 5.570.560 parametros entrenados distribuidos en 80 proyecciones, con rango 16 y alpha 32, y se distribuye tanto en safetensors como en GGUF para su uso con llama.cpp. La arquitectura subyacente corresponde al modelo base Qwen4-9B-Preview, del que no se detallan especificaciones en la informacion disponible; el adaptador hereda por tanto sus caracteristicas de contexto y tokenizacion.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo de ajuste fino con verificacion por ejecucion (los diffs deben aplicar y superar pruebas de comportamiento) sobre una GPU de consumo, la RTX 5090 Laptop. Los resultados publicados son modestos y de desarrollo local, con 2 de 60 tareas superadas en el primer intento por la variante SFT y resultados de DPO pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen4-9B-Preview (arquitectura del base no detallada) |
| Parametros totales | 5.570.560 parametros entrenados en el adaptador (80 proyecciones, rank 16, alpha 32) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en la evaluacion publicada (depende del base) |
| Tipos de cuantizacion | GGUF (adaptador); cuantizaciones del base no detalladas |
| Idiomas soportados | en |
| Licencia | MIT (adaptador); el base comunitario esta marcado como Apache 2.0 por su editor |
| Formato de pesos | safetensors (FP32, claves `.a.weight` y `.b.weight`) y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen4-9B-Preview y computa `base(x) + 2 × B(A(x))`, con rango 16 y alpha 32 sobre 80 proyecciones. La inferencia GGUF tiene en cuenta el orden de cabezas de Gated DeltaNet del base, lo que sugiere que el modelo subyacente incorpora componentes de atencion lineal o hibridos, aunque no se detalla su arquitectura completa. El adaptador se evaluo con una build de llama.cpp con `QWEN4_LOOP_PASSES=1`, contexto de 4.096 tokens y escala de adaptador 1.

El entrenamiento se realizo en dos fases. La primera ronda de SFT uso 600 demostraciones ejecutables, 587 generadas por DeepSeek Flash y 13 del dataset comunitario Fable 5.1. La segunda ronda uso 118 correcciones verificadas de errores del estudiante mas 118 ejemplos de replay. Sobre ese punto de control (paso 65) se aplico DPO con 80 actualizaciones de preferencia, muestreando cuatro respuestas por prompt y generando 80 pares de preferencia validados por ejecucion; la respuesta preferida provino del estudiante en 3 tareas, de DeepSeek Flash en 50 y de Codex en 27. Todo el entrenamiento se ejecuto en una unica RTX 5090 Laptop.

## Capacidades

- Generacion de diffs unificados a partir de un informe de error y el codigo fuente, en una sola pasada por token.
- Reparacion de codigo orientada a que el parche aplique y supere pruebas de comportamiento.
- Razonamiento de un solo paso acotado a la tarea de reparacion; el modo de razonamiento se desactiva en la invocacion de referencia (`--reasoning off`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: dos variantes de adaptador (SFT y DPO) que deben cargarse por separado; el fichero DPO ya contiene los pesos aprendidos durante el SFT.

## Casos de uso

- Reparacion automatizada de bugs en integracion continua: el adaptador genera un diff que se puede aplicar y validar con la bateria de pruebas del repositorio, integrándose como paso previo a la revision humana.
- Triage de incidencias en proyectos Python cientifico: el conjunto de evaluacion incluye 42 tareas de SciPy, por lo que encaja en flujos de correccion de codigo numerico con pruebas de comportamiento.
- Sugerencia de parches en herramientas de desarrollo: dado un traceback y el fichero afectado, el modelo propone una modificacion acotada en una sola pasada.
- Generacion de candidatos para revision por pares: el adaptador produce varios diffs por tarea (la evaluacion muestrea varias respuestas) que un revisor filtra antes de fusionar.
- Experimentacion en ajuste fino con verificacion por ejecucion: sirve como referencia reproducible de un pipeline SFT mas DPO con validacion automatica sobre una GPU de consumo.
- Prototipado local sin conexion: al distribuirse en GGUF y ejecutarse con llama.cpp, permite probar reparacion de codigo en estaciones de trabajo sin GPU de datacenter.
- Formacion e investigacion: util para estudiar como el DPO sobre pares validados por ejecucion afecta a la calidad de los parches en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos publicados son resultados de desarrollo local sobre 60 tareas de reparacion de cinco repositorios, con generacion greedy y hasta 1.024 tokens nuevos por intento. Un envio se considera correcto si el diff aplica y el codigo resultante supera las comprobaciones de comportamiento.

| Modelo | Aprobado al primer intento | Aprobado tras una ronda de feedback |
|---|---:|---:|
| Base comunitario | 0 / 60 | No medido |
| SFT paso 65 | 2 / 60 | 2 / 60 |
| DPO paso 80 | Pendiente | Pendiente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB y el consumo dominante corresponde al modelo base de 9B, que en cuantizacion de 4 bits requiere del orden de 5-6 GB y en FP16 alrededor de 18 GB.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5090 Laptop; para inferencia se puede usar cualquier GPU con VRAM suficiente para el base en la cuantizacion elegida.
- Cabe en GPU de consumo: si, siempre que la cuantizacion del base lo permita; el adaptador en si es minimo.
- Opciones de despliegue: llama.cpp mediante `llama-server` con soporte de GGUF y LoRA para Qwen4, con `QWEN4_LOOP_PASSES=1` y `--lora` apuntando al adaptador elegido; contexto de 4.096 tokens en la configuracion de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se puede contrastar con el propio base Qwen4-9B-Preview sin adaptador (0/60 frente a 2/60 en la evaluacion local) y con los generadores usados para construir los datos, DeepSeek Flash y Codex, que aportaron la mayoria de las respuestas preferidas en el DPO, pero no se publican sus resultados en el mismo conjunto de tareas.

| Modelo | Parametros | Contexto | Resultado en el conjunto local | Licencia |
|---|---|---|---|---|
| Qwen4-9B-SFT (adaptador) | 5,57 M en adaptador sobre base 9B | 4.096 en evaluacion | 2/60 (SFT) | MIT |
| Qwen4-9B-Preview (base) | no disponible | no disponible | 0/60 | Apache 2.0 segun el editor |
| DeepSeek Flash | no disponible | no disponible | no disponible | no disponible |
| Codex | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados muy limitados: 2 de 60 tareas superadas al primer intento y sin mejora tras una ronda de feedback; los resultados de DPO estan pendientes.
- El conjunto de evaluacion es pequeno (60 tareas, 42 de ellas de SciPy) y de desarrollo local, por lo que no es representativo de un uso en produccion.
- Solo admite ingles declarado; no hay soporte multilingue documentado.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- El adaptador depende de una revision concreta del base (`d1dce3b...`) y de una build especifica de llama.cpp con soporte Qwen4 GGUF y LoRA; otras versiones pueden no ser compatibles.
- Solo se debe cargar un adaptador a la vez; el DPO ya incluye los pesos del SFT.
- Riesgo de alucinacion en la generacion de diffs: el modelo puede producir parches que no apliquen o que rompan el codigo, por lo que la validacion por ejecucion es imprescindible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT para el adaptador, pero el uso comercial queda condicionado tambien por la licencia del base comunitario, marcado como Apache 2.0 por su editor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-9B-SFT
- Modelo base: https://huggingface.co/AGofficial/Qwen4-9b-Preview
- Revision fijada del base: https://huggingface.co/AGofficial/Qwen4-9b-Preview/tree/d1dce3b186b28cff5f226a9dcd6fa0c3f3ee3f7a
- Dataset Fable 5.1: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x/tree/4904ca0c09044f447aff16e4f66b6f2f53c9f702
- Receta de la build de llama.cpp: https://huggingface.co/Shokou1/looped-qwen4-35b/tree/c256ac77f3e202aeeeecb8892ef937539951adf4
- Manifiesto SHA-256: manifest.json (en el repositorio del modelo)
- Licencia del adaptador: LICENSE (en el repositorio del modelo)
- Texto de licencia del base: LICENSE-base (en el repositorio del modelo)
