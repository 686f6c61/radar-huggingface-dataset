# Nemo0412/RL4SD-v2-checkpoints

## Resumen

RL4SD-v2-checkpoints es una colección de checkpoints de politicas de control entrenadas mediante aprendizaje por refuerzo para decodificacion especulativa con arboles adaptativos. No es un modelo de lenguaje en si, sino un conjunto de controladores que ajustan dinamicamente la anchura y el tamano del arbol de borradores (draft tree) durante la inferencia de modelos como Qwen3-8B, Llama-3.1-8B-Instruct, DeepSeek-R1-Distill-Llama-8B y Vicuna-13B, emparejados con sus respectivos drafters EAGLE-3. Lo publica el usuario Nemo0412 bajo la libreria stable-baselines3, con codigo asociado en el repositorio GitHub Nemo0412/RL4SD.

El problema que aborda es la gestion del presupuesto de tokens especulados: en lugar de fijar hiperparametros estaticos (profundidad, top-k, total de tokens), el controlador coopera via MAPPO entre el modelo objetivo y el sistema de inferencia para decidir la configuracion del arbol en cada paso, con el objetivo de maximizar la tasa de aceptacion y el throughput. La ficha describe un artefacto de investigacion recien publicado (creado el 26 de diciembre de 2026, sin descargas ni likes), por lo que los datos disponibles son los de su model card y el repositorio referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control para decodificacion especulativa con arboles adaptativos (MAPPO, Stable-Baselines3); drafter EAGLE-3 |
| Parametros totales | No disponible (no se especifica el tamano de las redes de la politica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base con el que se empareja; p. ej., Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base al que se aplica cada checkpoint) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints `.zip` de Stable-Baselines3 |
| Espacio de acciones v2 | `depth 12`, `top-k 24`, `total-token 256` |
| Mapas de configuracion | `width_map 0 8 12 16 20 24 30`; `size_map 63 95 127 159 191 255` |

## Arquitectura y entrenamiento

El repositorio contiene cuatro checkpoints cooperativos entrenados con MAPPO (Multi-Agent PPO) mediante el stack RL4SD v2 Policy-System Co-Design. Cada checkpoint corresponde a un par (modelo base, drafter EAGLE-3) y controla conjuntamente la anchura y el tamano del arbol especulativo. El entrenamiento se integra en un sistema con KV estatico, CUDA Graphs para el draft, verificacion zero-copy y rejection sampling zero-sync, segun indica la model card.

Los checkpoints disponibles son: `q8b` (Qwen3-8B + AngelSlim/Qwen3-8B_eagle3, mejor paso 120000), `llama31_8b` (NousResearch/Meta-Llama-3.1-8B-Instruct + yuhuili/EAGLE3-LLaMA3.1-Instruct-8B, paso 80000), `dsr1_8b` (DeepSeek-R1-Distill-Llama-8B + yuhuili/EAGLE3-DeepSeek-R1-Distill-LLaMA-8B, paso 60000) y `vicuna13b` (lmsys/vicuna-13b-v1.3 + yuhuili/EAGLE3-Vicuna1.3-13B, paso 120000). No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el esquema de recompensa.

## Capacidades

- Control adaptativo del arbol de decodificacion especulativa (anchura y tamano) por paso de generacion.
- Coordinacion multi-agente (MAPPO) entre la politica y el sistema de inferencia.
- Compatibilidad con cuatro configuraciones base + drafter EAGLE-3 distintas mediante un unico espacio de acciones.
- Interoperacion con correccion especulativa EAGLE-3 y rejection sampling.
- Integracion con scripts de evaluacion de EAGLE (`eagle.evaluation.gen_ea_answer_qwen3`).
- Evaluacion en benchmarks de generacion, como MT-Bench (parametro `--bench-name mt_bench`).
- No implementa generacion de texto por si mismo: requiere el modelo base y el drafter correspondientes.

## Casos de uso

- Ahorro de presupuesto de draft en inferencia con Qwen3-8B: cargar el checkpoint `q8b` en el script EAGLE para que el controlador ajuste profundidad y anchura del arbol segun la aceptacion observada, reduciendo tokens borrador desperdiciados en prompts de MT-Bench con temperatura 0.0.
- Despliegue de EAGLE-3 con Llama-3.1-8B-Instruct: usar `llama31_8b` para controlar el arbol en entornos con presupuesto fijo de 256 tokens especulados, evaluando el efecto en la latencia frente al control estatico.
- Razonamiento con DeepSeek-R1-Distill-Llama-8B: emplear `dsr1_8b` con `--no-system` en el pipeline de evaluacion EAGLE, donde las cadenas de razonamiento largas suelen hacer que la aceptacion de borradores decaiga con arboles fijos.
- Servicio de chat con Vicuna-13B: aplicar `vicuna13b` en un backend con decodificacion especulativa para ajustar el arbol en modelos de 13B, donde el coste de verificacion es mayor y la politica de anchura importa mas.
- Investigacion en RL para co-diseno sistema-modelo: reutilizar los checkpoints como punto de partida (warm-start) o como baseline para nuevas politicas MAPPO en el repositorio RL4SD.
- Evaluacion comparativa de decodificacion especulativa: ejecutar el mismo benchmark con y sin `--use_dyn_joint` para cuantificar la ganancia del control aprendido frente a hiperparametros estaticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los checkpoints son ficheros `.zip` de politicas de Stable-Baselines3; el peso del repositorio es de 0.0 GB, por lo que la ocupacion propia es despreciable.
- La VRAM real depende del modelo base: Qwen3-8B, Llama-3.1-8B-Instruct y DeepSeek-R1-Distill-Llama-8B (8B) requieren aproximadamente 16 GB en FP16/BF16; Vicuna-13B aproximadamente 26 GB.
- Los modelos de 8B caben en GPUs de consumo con 24 GB (RTX 3090, RTX 4090) en BF16; Vicuna-13B en BF16 exige GPU profesional (A100 40GB, L40S) o cuantizacion.
- El stack mencionado (KV estatico, CUDA Graphs, zero-copy verify, rejection sampling zero-sync) requiere GPU NVIDIA con soporte CUDA.
- Opciones de despliegue: el pipeline de evaluacion del repositorio RL4SD y EAGLE; no hay integracion declarada con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento para comparar con otras politicas o sistemas de decodificacion especulativa como Medusa, EAGLE (version estatica) o estrategias de draft fijas. La unica comparativa cualitativa posible es frente a configuraciones estaticas de EAGLE-3: RL4SD-v2 añade control adaptativo de `depth`, `top-k`, `width_map` y `size_map` por paso, mientras que EAGLE estatico usa valores fijos.

| Aspecto | RL4SD-v2 (este repo) | EAGLE-3 estatico | Medusa |
|---|---|---|---|
| Tipo | Politica RL que controla el arbol | Drafting fijo + verificacion | Cabezas de prediccion paralela |
| Parametros | No disponible | Depende del drafter | Depende del modelo base |
| Adaptatividad | Si (por paso) | No | No |
| Licencia | No disponible | Segun el repositorio EAGLE | MIT (referencia) |
| Datos comparativos | No disponibles | No disponibles | No disponibles |

## Limitaciones y advertencias

- Es un artefacto de investigacion sin descargas ni likes publicados, creado el mismo dia de la consulta; no hay evidencia de validacion externa.
- No se especifica la licencia: no se puede asumir uso comercial sin consultar al autor.
- Los checkpoints son especificos de cada par (modelo base, drafter); usar `q8b` con un modelo distinto invalida la politica.
- El controlador depende de la implementacion CUDA-Graphed y zero-sync del repositorio RL4SD; no es portable a otros motores sin adaptacion.
- No se ofrecen datos sobre sesgos, alucinacion ni comportamiento multilingue; estos dependen integramente del modelo base.
- Para `dsr1_8b` el script exige `--no-system`, lo que puede alterar el formato de las respuestas respecto a la configuracion estandar.
- Riesgo de sobreajuste a los benchmarks de evaluacion usados durante el aprendizaje (no documentados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nemo0412/RL4SD-v2-checkpoints
- Repositorio de codigo: https://github.com/Nemo0412/RL4SD
- Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Drafter EAGLE-3 para Qwen3-8B: https://huggingface.co/AngelSlim/Qwen3-8B_eagle3
- Llama-3.1-8B-Instruct: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Drafter EAGLE-3 para Llama-3.1-8B-Instruct: https://huggingface.co/yuhuili/EAGLE3-LLaMA3.1-Instruct-8B
- DeepSeek-R1-Distill-Llama-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Drafter EAGLE-3 para DeepSeek-R1-Distill-Llama-8B: https://huggingface.co/yuhuili/EAGLE3-DeepSeek-R1-Distill-LLaMA-8B
- Vicuna-13B-v1.3: https://huggingface.co/lmsys/vicuna-13b-v1.3
- Drafter EAGLE-3 para Vicuna-13B-v1.3: https://huggingface.co/yuhuili/EAGLE3-Vicuna1.3-13B
