# sultthegreat/ising-35b-r10x

## Resumen

Ising-35B R10X es un checkpoint cuantizado del modelo `nvidia/Ising-Calibration-1-35B-A3B`, un transformer de tipo mezcla de expertos (MoE) de 35B de parametros totales y aproximadamente 3B activos por token. Lo publica el usuario `sultthegreat` aplicando una tecnica de cuantizacion propia denominada R10X, basada en una retícula diádica, con el objetivo de reducir el coste de memoria e inferencia del modelo original manteniendo una alta fidelidad respecto al oraculo BF16.

La relevancia de esta ficha es doble. Por un lado, el modelo base de NVIDIA esta orientado a tareas de calibracion y evaluacion, no a uso general. Por otro, el checkpoint demuestra una metodologia de cuantizacion con metricas de fidelidad medidas contra el modelo original (PPL, KL, Top1, Top5, H_Cos) sobre dos conjuntos de prompts, lo que resulta util como referencia tecnica para quien evalue tecnicas de compresion de modelos MoE.

Es importante subrayar que no se trata de un checkpoint GGUF ni safetensors: requiere los motores candle personalizados del repositorio de publicacion. El modelo esta publicado bajo licencia Apache-2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base NVIDIA Ising-Calibration-1-35B-A3B), 40 capas |
| Parametros totales | 35B (heredado del modelo base) |
| Parametros activos | ~3B (heredado del modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | R10X (retícula diádica); capa 0 y enclave float sin cuantizar; 39 capas no ancla con `use_r10x=true` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (codigo de cuantizacion, docs y datos: MIT) |
| Formato de pesos | Formato propietario del pack R10X, requiere motores candle personalizados; no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base `nvidia/Ising-Calibration-1-35B-A3B`, un transformer MoE de 40 capas con 35B de parametros totales y aproximadamente 3B activos. La model card del checkpoint no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de NVIDIA y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este checkpoint es el esquema de cuantizacion R10X, que aplica una retícula diádica a 39 de las 40 capas (la capa 0 y el enclave float permanecen sin cuantizar, siguiendo el formato de pack upstream). El perfil ALU medido muestra que la ruta R10X emplea 35.607 G de operaciones enteras y 437,2 G de FMULs (1,21% del total), confinadas a reescalado por bloque y correcciones de banda lateral; el checkpoint rigido R5X-v2 de comparacion usa 11.671 G de operaciones enteras y 0 FMULs. El tiempo de carga en frio desde NVMe en la maquina de referencia fue de 41,49 s.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados del modelo base.
- Razonamiento multi-paso y respuestas de tipo QA, segun los conjuntos de evaluacion empleados (general_qa, math_logic, circuit_qed, systems, python_code).
- Generacion de codigo Python, evaluada en el conjunto `python_code` del benchmark de replicacion.
- Razonamiento matematico y logico, evaluado en el conjunto `math_logic`.
- Dominio tecnico de sistemas y quimica computacional (QED), segun las familias de evaluacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar esquemas de compresion (R10X frente a R5X-v2) con metricas de fidelidad contra el oraculo BF16, usando los prompts y logs publicados.
- Investigacion en eficiencia de MoE: permite estudiar el impacto de cuantizar 39 de 40 capas en un MoE de 35B con ~3B activos, midiendo PPL, KL y acuerdo Top1/Top5 por familia de tareas.
- Generacion de codigo Python en entornos de investigacion: el modelo conserva alta fidelidad en la familia `python_code` (delta NLL de -0,37 frente a R5X-v2), adecuado para prototipos y validacion de pipelines, no para produccion sin evaluacion adicional.
- Razonamiento matematico y logico controlado: util en experimentos que requieran un modelo MoE cuantizado con comportamiento cercano al BF16 en tareas de `math_logic`.
- Preguntas y respuestas generales en ingles: para prototipos de asistentes conversacionales donde el coste de memoria sea critico y se acepte la perdida de fidelidad medida.
- Reproduccion de resultados: el comando `r5x-ising-engine` con `eval_cal_prompts.bin` y `teacher_profile/` permite replicar las metricas publicadas en una maquina con RTX 2080 SUPER 8 GiB y RTX 3060.
- Analisis de dominio cientifico (circuit_qed): evaluacion de respuestas en quimica computacional, con la mayor mejora relativa del checkpoint frente a R5X-v2 (-1,11 de delta NLL).

## Benchmarks y rendimiento

Resultados publicados en la model card. Evaluacion contra el oraculo BF16 sobre 6 prompts (724 tokens, 221 tokens de respuesta):

| Metrica | R10X | Rigid R5X-v2 |
|---|---:|---:|
| Eval PPL | 6,06 | 10,89 |
| Answer PPL | 3,75 | 7,04 |
| KL(GT) | 0,0125 | 0,5834 |
| Top1 | 94,89% | 74,59% |
| Top5 | 100,00% | 93,37% |
| H_Cos | 0,9909 | 0,7716 |

Replicacion ampliada con 60 prompts nuevos (3.129 tokens de respuesta, 5 familias, sin solapamiento de 6-gramas con el corpus de calibracion):

| Metrica | R10X | Rigid R5X-v2 |
|---|---:|---:|
| Eval PPL | 6,82 | 15,21 |
| Answer PPL | 4,99 | 11,00 |
| Victorias NLL por prompt | 60/60 | 0/60 |

Metricas relativas al profesor BF16 sobre los 60 prompts:

| Metrica | BF16 teacher | R10X | Rigid R5X-v2 |
|---|---:|---:|---:|
| Eval PPL | 6,78 | 6,82 | 15,21 |
| Answer PPL | 4,95 | 4,99 | 11,00 |
| KL(GT) | — | 0,0160 | 0,7103 |
| Top1 | — | 95,14% | 70,41% |
| Top5 | — | 99,95% | 90,56% |
| H_Cos | — | 0,9907 | 0,7713 |

Delta NLL pareado por prompt (R10X - v2): media -0,924, IC 95% [-1,06, -0,79], mediana -0,894, rango [-2,36, -0,09]. Por familia: circuit_qed -1,11; systems -1,64; general_qa -0,97; math_logic -0,53; python_code -0,37.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la maquina de referencia usa una RTX 2080 SUPER de 8 GiB mas una RTX 3060, con 31 GiB de RAM del sistema.
- GPU recomendadas: no disponible; la unica configuracion documentada es RTX 2080 SUPER 8 GiB + RTX 3060.
- Cabe en GPU de consumo: si, segun la maquina de referencia documentada (RTX 2080 SUPER + RTX 3060), aunque el reparto exacto de capas no se detalla.
- Opciones de despliegue: exclusivamente los motores candle personalizados del repositorio de publicacion (`r5x-ising-engine`). No compatible con vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Latencia y throughput: no disponibles. Se documenta tiempo de carga en frio de 41,49 s desde NVMe y 245,15 s desde HDD rotacional para el checkpoint rigido (la diferencia se atribuye a la ubicacion, no al formato).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ising-35B R10X (este) | 35B totales / ~3B activos | no disponible | Apache-2.0 | Pack R10X propietario (candle) | Cuantizacion diádica, alta fidelidad BF16 medida |
| Ising-35B Rigid R5X-v2 | 35B totales / ~3B activos | no disponible | no disponible | Pack propietario (candle) | Esquema rigido, peor fidelidad (PPL 15,21 en 60 prompts) |
| nvidia/Ising-Calibration-1-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar, oraculo de referencia |

No se dispone de comparacion con modelos de otras familias (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Mediciones realizadas en una sola maquina (RTX 2080 SUPER 8 GiB + RTX 3060, 31 GiB de RAM), una ejecucion por configuracion; deben tratarse como datos pareados, no como suite de benchmarks.
- La calidad en tareas downstream generales no se midio; solo se evaluo el acuerdo a nivel de token con el profesor BF16 sobre 6 y 60 prompts.
- El despliegue requiere los motores candle personalizados del repositorio de publicacion; no es un checkpoint GGUF ni safetensors y no funciona con las herramientas de inferencia habituales.
- Solo declara soporte de ingles; no hay datos sobre otros idiomas.
- No se documentan sesgos conocidos, riesgo de alucinacion ni comportamiento en contexto largo en la informacion proporcionada.
- El modelo base esta orientado a calibracion; su idoneidad para produccion general no esta validada en esta ficha.
- Licencia Apache-2.0 para el checkpoint y el modelo base; el codigo de cuantizacion, docs y datos del repositorio de publicacion son MIT. Verificar terminos del modelo base NVIDIA antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/sultthegreat/ising-35b-r10x
- Modelo base: https://huggingface.co/nvidia/Ising-Calibration-1-35B-A3B
- Repositorio de publicacion (motores candle, docs y datos): no disponible como URL en la informacion proporcionada; la model card referencia `docs/REPRODUCIBILITY.md` y los logs `teacher-v2.log`, `ising-v2bin-v2-teacher.log`, `eval_prompts_v2.py`, `ising-r10x-eval.log`, `ising-v2-eval.log` en el directorio `data/` del release repo.
- Paper, blog o demo: no disponible en la informacion proporcionada.
