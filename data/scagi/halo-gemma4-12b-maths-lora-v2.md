# ScAGI/halo-gemma4-12b-maths-lora-v2

## Resumen

`ScAGI/halo-gemma4-12b-maths-lora-v2` es un adaptador LoRA (formato PEFT) entrenado sobre el modelo base `google/gemma-4-12B-it` para mejorar el razonamiento matematico en el conjunto de datos MATH. Lo desarrolla el usuario ScAGI como entrada para la competicion White Circle Halo, en la categoria de post-entrenamiento (ft-gemma), y utiliza la tecnica STaR (Self-Taught Reasoning) con soluciones generadas por el propio modelo base y filtradas por rejection sampling.

El repositorio conserva cuatro ejecuciones del mismo recetario (Runs A, B, C y D) con distinto volumen de datos y entrenador (HF Trainer frente al entrenador de Halo). La entrada vigente es el Run D, entrenado con el trainer de Halo sobre 5.321 ejemplos STaR con etiquetas exactas. El adaptador ocupa aproximadamente 1,0 GB y se distribuye bajo licencia Apache 2.0, heredando las restricciones del modelo base Gemma.

La relevancia de esta ficha radica en que documenta de forma inusualmente transparente el efecto del limite de tokens de generacion sobre la evaluacion de un LoRA matematico: bajo un tope de 1.024 tokens el Run D mejora +1,6 puntos sobre el modelo base, y bajo 4.096 tokens la mejora es de +0,8 puntos, con una mejora relativa clara en el nivel de dificultad mas alto (Level 5) de MATH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `google/gemma-4-12B-it` |
| Parametros totales | 12B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador es PEFT; la cuantizacion se aplica al modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (adaptador), sujeta a los terminos del modelo base Gemma |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Tamano del repositorio | 1,0 GB |
| Libreria | peft |
| Modelo base | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT (LoRA) sobre el transformer `google/gemma-4-12B-it`. El entrenamiento sigue el metodo STaR: se generan soluciones de problemas MATH con el modelo base, se filtran por rejection sampling las que resultan correctas y se usan como datos de supervision para el ajuste fino. El procedimiento se ejecuto con cuatro variantes: Run A con HF Trainer sobre 1.222 filas originales; Run B con el trainer de Halo sobre las mismas 1.222 filas; Run C con el trainer de Halo y etiquetas exactas sobre 3.628 ejemplos; y Run D, la entrada vigente, con el trainer de Halo y etiquetas exactas sobre 5.321 ejemplos. El Run D se entreno dentro de la imagen Docker de Halo mediante `halo launch sft`, con spans de etiqueta byte-identicos al script de referencia.

Un aspecto tecnico destacable es la evaluacion en dos protocolos: uno con limite de 1.024 tokens nuevos y otro con 4.096 tokens nuevos, ambos sobre la misma particion fija de 500 ejemplos del conjunto de test de MATH (primeros 500 de una permutacion con semilla 123). El autor documenta que alrededor de 70 de las 500 generaciones por lado se truncaban con el tope de 1.024 tokens, lo que motivó adoptar el protocolo de 4.096 tokens como medicion decisoria. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento matematico: el adaptador especializa el modelo base en la resolucion de problemas de MATH con soluciones paso a paso.
- Razonamiento de varios pasos: las soluciones STaR empleadas como supervision contienen cadenas de razonamiento completas.
- Capacidades de codigo, vision, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada; dependen del modelo base `google/gemma-4-12B-it`.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos de nivel escolar y universitario: el adaptador esta entrenado especificamente sobre MATH y mejora el rendimiento en niveles de dificultad altos (Level 5 pasa de 96/117 en el modelo base a 98/117 en el Run D con 4.096 tokens), por lo que es adecuado para tutoria o generacion de soluciones paso a paso.
- Generacion de conjuntos de datos sinteticos de matematicas: el recetario STaR documentado en la model card puede reproducirse para ampliar datos de entrenamiento con soluciones verificadas por rejection sampling.
- Investigacion sobre post-entrenamiento con LoRA: el repositorio conserva los adaptadores de cuatro ejecuciones (A, B, C y D) y sus registros de evaluacion, lo que permite estudiar el efecto del volumen de datos y del entrenador sobre un mismo modelo base.
- Evaluacion comparativa de protocolos de generacion: los resultados a 1.024 y 4.096 tokens documentan como el limite de tokens afecta la medicion de mejoras, util para disenar harness de evaluacion en produccion.
- Integracion en pipelines de inferencia con PEFT: al ser un adaptador safetensors de 1,0 GB sobre un modelo base de 12B, puede cargarse y descargarse dinamicamente sobre el modelo base en servidores de inferencia.
- Prototipado de asistentes matematicos especializados: el adaptador puede combinarse con el modelo base para tareas de resolucion de ejercicios en entornos educativos, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

Los resultados se miden sobre los primeros 500 ejemplos del test de MATH (permutacion con semilla 123), con decodificacion greedy y el mismo harness para todas las variantes.

Protocolo 1 (1.024 tokens nuevos maximos):

| Run | Modelo base | Ajustado | Delta | Pares (ambos / solo base / solo ajustado / ambos mal) |
|---|---|---|---|---|
| A — HF Trainer | 79,0% (395/500) | 80,4% (402/500) | +1,4 | 387 / 8 / 15 / 90 |
| B — Halo trainer (1.222 filas) | 79,0% (395/500) | 79,0% (395/500) | 0,0 | 384 / 11 / 11 / 94 |
| C — Halo trainer, etiquetas exactas, 3.628 filas | 79,0% (395/500) | 79,8% (399/500) | +0,8 | 386 / 9 / 13 / 92 |
| D — Halo trainer, etiquetas exactas, 5.321 filas (entrada) | 79,0% (395/500) | 80,6% (403/500) | +1,6 | 387 / 8 / 16 / 89 |

Protocolo 2 (4.096 tokens nuevos maximos):

| Run | Puntuacion | Truncados |
|---|---|---|
| Modelo base | 87,4% (437/500) | 13 |
| C — Halo trainer, etiquetas exactas, 3.628 filas | 87,8% (439/500) | 10 |
| D — Halo trainer, etiquetas exactas, 5.321 filas (entrada) | 88,2% (441/500) | 10 |

Los Runs A y B no se midieron bajo el protocolo 2. Pruebas de McNemar exacto a 4.096 tokens: Run D frente a Run C, p ≈ 0,79; Run D frente al modelo base, p ≈ 0,39; Run C frente al modelo base, p ≈ 0,79. El autor senala que ninguna de las diferencias es estadisticamente significativa con n = 500.

Desglose por nivel a 4.096 tokens (correctos de n; base → Run C → Run D): L1 48/51 → 48/51 → 48/51; L2 90/103 → 90/103 → 91/103; L3 100/109 → 101/109 → 102/109; L4 103/120 → 103/120 → 102/120; L5 96/117 → 97/117 → 98/117.

Desglose por nivel a 1.024 tokens (base → Run D): L1 48/51 → 48/51; L2 86/103 → 90/103; L3 96/109 → 100/109; L4 89/120 → 92/120; L5 76/117 → 73/117. En este protocolo se truncaron 67 de las 500 generaciones del Run D (frente a 70 del base y 69 del Run C).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende del modelo base `google/gemma-4-12B-it` y de la cuantizacion empleada; el adaptador LoRA anade aproximadamente 1,0 GB de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el adaptador es PEFT/safetensors y se carga sobre el modelo base; no se mencionan opciones concretas como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa interna del repositorio se limita a las cuatro ejecuciones del mismo recetario (Runs A, B, C y D) frente al modelo base `google/gemma-4-12B-it`, cuyos resultados se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Las mejoras sobre el modelo base no son estadisticamente significativas con n = 500 (p ≈ 0,15 a 0,39 segun la comparacion).
- El adaptador esta especializado en MATH; no hay evidencia en la informacion proporcionada de que mejore otras tareas ni de que no degrade capacidades generales del modelo base.
- La evaluacion se realizo con decodificacion greedy y un unico harness; no se reportan resultados con muestreo ni con otras temperaturas.
- El tope de 1.024 tokens trunca aproximadamente el 13-14% de las generaciones y distorsiona la comparacion; los resultados a 4.096 tokens son los que el autor considera decisorios.
- El modelo base Gemma tiene sus propios terminos de uso; la licencia apache-2.0 del adaptador no exime de cumplir las restricciones del modelo base para uso comercial.
- Los idiomas soportados no estan documentados en la ficha; el entrenamiento se realizo sobre MATH, en ingles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, aunque son inherentes a un modelo de 12B ajustado con datos sinteticos generados por si mismo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de un adaptador de competicion con validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/halo-gemma4-12b-maths-lora-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
