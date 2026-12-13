# smalls257/Llama-3.2-1B-symbiont-judge-adapters

## Resumen

Llama-3.2-1B-symbiont-judge-adapters es un conjunto de adaptadores LoRA (PEFT) entrenados sobre el modelo base meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario smalls257 dentro del denominado "ai-symbiont reproduction kit". No se trata de un modelo independiente, sino de pesos delta de bajo rango que modifican el comportamiento del modelo base para una unica tarea binaria: decidir si una leccion almacenada ("stored lesson") es aplicable a un fallo observado. La salida del juicio es la probabilidad de "yes" que asigna el modelo a esa pregunta.

El repositorio contiene cuatro adaptadores: tres semillas de entrenamiento del juez de la ronda 3 (`judge-s0`, `judge-s1`, `judge-s2`) y un juez general de la ronda 4 (`general`) que se entrena sobre el juez de la ronda 3 ya fusionado. Cada adaptador es de rango 16, escala 32, aplicado sobre las siete matrices de proyeccion de Llama 3.2 1B Instruct. El tamano total del repositorio es de 0,2 GB, coherente con adaptadores LoRA sin pesos del modelo base.

La relevancia de esta publicacion es metodologica: forma parte de un kit de reproduccion con niveles de evidencia declarados ([measured], [established], [hypothesis]) y con pines SHA-256 para verificar cada fichero. El autor documenta un resultado medido de cobertura de 0,611 sobre 924 items de un estudio de correccion de codigo, aunque advierte que ese resultado no puede re-puntuarse desde los pesos publicados porque los dos adaptadores nocturnos por repositorio estan retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 1B Instruct |
| Parametros totales | no disponible (adaptadores LoRA de rango 16; el modelo base tiene 1,24 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, 128 000 tokens segun la familia Llama 3.2) |
| Tipos de cuantizacion | no disponible (adaptadores en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License, Copyright Meta Platforms, Inc.) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y escala 32 aplicados sobre las siete matrices de proyeccion del transformer decoder-only de Llama 3.2 1B Instruct. No contienen pesos del modelo base ni copias fusionadas: el flujo de uso consiste en fusionar cada etapa sobre la anterior y aplicar despues el siguiente adaptador. La pila documentada es: `base-judge-s0` = Llama-3.2-1B-Instruct con `judge-s0` fusionado; `base-general` = `base-judge-s0` con `general` fusionado; los tres adaptadores de la ronda 3 se aplican cada uno sobre el Llama-3.2-1B-Instruct sin modificar.

El entrenamiento de los adaptadores retenidos (nocturnos, por repositorio, para pydantic y moto) uso lecciones extraidas de trayectorias publicas de SWE-smith (dataset `SWE-bench/SWE-smith-trajectories`, licencia MIT en su model card), con situaciones y etiquetas escritas por un modelo de lenguaje a partir de texto de lecciones construido con plantillas. El autor advierte que los bugs de SWE-smith son sinteticos e inyectados, aunque los errores de los agentes al corregirlos son reales; los fallos se infieren del texto de error porque las observaciones no llevan codigo de salida, y las tareas se ordenan por un hash con semilla porque no tienen fechas. El entrenamiento y la fusion se realizaron en un portatil (MPS) y en una maquina CUDA, por lo que los numeros pueden diferir en los ultimos bits al reconstruir.

## Capacidades

- Juicio binario de aplicabilidad: dado un par (leccion almacenada, fallo), el adaptador devuelve la probabilidad de "yes" como puntuacion del juez.
- Agregacion por semillas: la puntuacion del juez de la ronda 3 es la media de P(yes) de las tres semillas `judge-s0`, `judge-s1` y `judge-s2`.
- Apilamiento por etapas: los adaptadores se pueden fusionar secuencialmente para reconstruir el juez general de la ronda 4.
- Reproducibilidad verificable: el kit incluye pines SHA-256 por fichero y comandos (`fetch-adapters`, `rescore`) para reconstruir los jueces y comparar con el resultado comprometido dentro de bandas declaradas.
- No es un modelo generativo de proposito general: cada adaptador responde a una unica pregunta de si/no y no debe usarse como modelo de codigo general.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible (fuera del alcance de estos adaptadores).

## Casos de uso

- Re-puntuacion del juez de la ronda 3 sobre los 924 items del estudio de correccion de codigo: permite verificar desde los pesos publicados que el juez de la ronda 3 no responde afirmativamente en ese conjunto, tal como queda comprometido en el kit.
- Reconstruccion local de la pila de jueces: fusionar `judge-s0` sobre el modelo base y despues `general` para obtener `base-general`, util para auditar el comportamiento del juez general de la ronda 4.
- Investigacion en recuperacion de lecciones: usar la puntuacion P(yes) como senal de filtrado para decidir que lecciones de una memoria de agente se aplican a un fallo concreto antes de inyectarlas en el contexto.
- Validacion de kits de reproduccion: servir como caso de estudio de publicacion con niveles de evidencia ([measured], [established], [hypothesis]) y pines criptograficos para trabajos de reproducibilidad en IA.
- Experimentos de transferencia de dominio: comparar la cobertura del juez de la ronda 3 (que no transfiere a los datos del estudio de codigo) con la de adaptadores entrenados por repositorio, para medir la brecha de dominio.
- Docencia y formacion en PEFT: ejemplo minimo de adaptadores LoRA de rango 16 sobre un modelo de 1B, con flujo de fusion por etapas y verificacion de integridad de ficheros.
- Auditoria de evaluaciones con intervalos: reutilizar la metodologia de intervalos agrupados por tarea y cotas de Clopper-Pearson para estudios con pocos positivos.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Cobertura de recurrencias (brazo nocturno) | 0,611 | 924 items (462 recurrencias posteriores y 462 negativos) de dos repositorios; intervalo agrupado por tarea [0,556; 0,666] |
| Cobertura de la regla "agree" | 0,000 | Misma evaluacion; ganancia de +0,611 frente al brazo nocturno |
| Tasa de elecciones erroneas | 5 de 924 | Cota superior exacta de Clopper-Pearson al 95 %: 1,26 % |
| Juez de la ronda 3 sobre los 924 items | 0 respuestas afirmativas | El juez no transfiere a estos datos (brecha de dominio) |

El autor subraya que el resultado de 0,611 no puede re-puntuarse desde los pesos publicados porque los adaptadores nocturnos estan retenidos; solo puede verificarse desde los conteos comprometidos (nivel 2 del kit). La comparacion demuestra que el entrenamiento nocturno recupera cobertura donde el juez no transfiere, no que supere a una linea base funcional. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de adaptadores sobre un modelo de 1,24 mil millones de parametros, la huella depende del modelo base y de su cuantizacion.
- GPU recomendadas: no especificadas. El autor indica que el entrenamiento y la fusion se hicieron en un portatil con MPS y en una maquina CUDA.
- Cabe en GPU de consumo: previsiblemente si, al apoyarse en un modelo base de 1B, aunque no se aportan cifras concretas.
- Opciones de despliegue: PEFT para cargar y fusionar adaptadores; el kit proporciona los comandos `scripts/reproduce/rerun_learning.py fetch-adapters` y `rescore`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-symbiont-judge-adapters | LoRA r16 sobre 1B | no disponible | Juicio binario de aplicabilidad de lecciones | llama3.2 | Adaptadores publicos; adaptadores nocturnos retenidos |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 mil millones | 128 000 tokens (familia Llama 3.2) | Generacion de texto de proposito general | llama3.2 | Publico en Hugging Face |
| Juez de la ronda 3 (`judge-s0`/`s1`/`s2`) | LoRA r16 sobre 1B | no disponible | Juicio binario, sin entrenamiento por repositorio | llama3.2 | Publico; cobertura 0,000 en el estudio de codigo |
| Adaptadores nocturnos (pydantic, moto) | LoRA r16 sobre `base-general` | no disponible | Juicio binario entrenado por repositorio | no disponible | Retenidos, no publicados |

No se dispone de comparaciones con otros jueces o clasificadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: cada adaptador responde a una unica pregunta de si/no; no es un modelo de codigo general ni un asistente conversacional.
- Datos limitados: dos repositorios de un unico benchmark, bugs sinteticos e inyectados y una definicion nueva de leccion restringen la validez del resultado a ese tipo de datos.
- Resultado no re-puntuable: los adaptadores nocturnos estan retenidos, por lo que el 0,611 solo se verifica desde conteos comprometidos, no desde pesos publicados.
- Brecha de dominio demostrada: el juez de la ronda 3 no responde afirmativamente en los datos del estudio, lo que evidencia falta de transferencia.
- Riesgo de alucinacion: no evaluado en la model card; la salida es una probabilidad, no una respuesta verificable.
- Sesgos conocidos: no documentados; el entrenamiento usa etiquetas escritas por un modelo de lenguaje a partir de plantillas, lo que puede introducir sesgos sistematicos.
- Idiomas: no disponibles; el modelo base es multilingue, pero los adaptadores se entrenaron sobre datos en ingles presumiblemente.
- Restricciones de licencia: Llama 3.2 Community License con Acceptable Use Policy de Meta; el repositorio no incluye el modelo base ni copias fusionadas, que deben obtenerse por separado bajo la licencia de Meta.
- Reproducibilidad numerica: el entrenamiento en MPS y CUDA puede producir diferencias en los ultimos bits al reconstruir.
- Sin senal de adopcion: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/smalls257/Llama-3.2-1B-symbiont-judge-adapters
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Acceptable Use Policy de Meta: https://www.llama.com/llama3_2/use-policy
- Dataset SWE-smith trajectories: https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
