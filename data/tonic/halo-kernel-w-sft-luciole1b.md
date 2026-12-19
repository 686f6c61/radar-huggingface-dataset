# Tonic/halo-kernel-w-sft-luciole1b

## Resumen

Halo-kernel-w-sft-luciole1b es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base OpenLLM-France/Luciole-1B-Instruct-1.1, publicado por el usuario Tonic en Hugging Face. El adaptador se ha entrenado con el framework Halo (script `scripts/training/sft.py`) usando rango 64, tasa de aprendizaje 1e-4 y una época sobre 1.955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`. El modelo base es un transformer de 1.000 millones de parámetros orientado a instrucciones, con especial foco en el idioma francés.

El adaptador se produjo para la White Circle Halo Competition (pista `ft-hf`, fecha límite 10 de diciembre de 2026), con @Josephrp como líder de equipo, y fue entrenado en una RTX 4090 de Daytona. El repositorio ocupa 0,2 GB y se distribuye con licencia Apache 2.0. Su relevancia es acotada: se trata de un artefacto de competición y no de un modelo generalista, por lo que su interés principal es como ejemplo de SFT con LoRA sobre un modelo pequeño en francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Luciole-1B-Instruct-1.1); adaptador LoRA con rango 64 |
| Parametros totales | 1.000 millones en el modelo base; el adaptador LoRA añade un subconjunto reducido (tamaño de repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con base en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles en la ficha; el modelo base Luciole está orientado al francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) de rango 64 montado sobre el transformer OpenLLM-France/Luciole-1B-Instruct-1.1. El entrenamiento se realizó con el framework Halo mediante el script `scripts/training/sft.py`, con tasa de aprendizaje 1e-4, una época y el modelo base en bf16. El conjunto de datos son 1.955 filas verificadas de `Tonic/halo-kernel-traj-v2/sft.jsonl`, orientadas a la tarea de escritura de kernels (kernel-writer). No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO; tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredadas del modelo base Luciole-1B-Instruct-1.1.
- Escritura de kernels (kernel-writer) como tarea específica del ajuste SFT, según la denominación del repositorio.
- Capacidades multilingües: no disponibles en la ficha; el modelo base está orientado al francés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking), visión o audio: no disponible.

## Casos de uso

- Generación de kernels en competición: el adaptador está entrenado específicamente para la tarea kernel-writer de la White Circle Halo Competition, por lo que su uso principal es la generación de kernels dentro de ese contexto evaluativo.
- Experimentación con SFT de LoRA sobre modelos pequeños: sirve como referencia reproducible (r=64, lr 1e-4, 1 época) para investigadores que quieran replicar el pipeline de Halo sobre un modelo de 1B en una RTX 4090.
- Evaluación de adaptadores PEFT: el repositorio permite probar la carga de adaptadores LoRA con la librería `peft` sobre el modelo base Luciole-1B-Instruct-1.1 en pipelines de evaluación.
- Prototipado en francés: al heredar el modelo base Luciole, puede emplearse en tareas de generación de texto en francés en entornos de prototipado, siempre que se valide el efecto del ajuste SFT sobre la tarea general.
- Investigación sobre conjuntos de datos verificados: las 1.955 filas de `Tonic/halo-kernel-traj-v2/sft.jsonl` permiten estudiar el impacto de datos verificados en el ajuste de modelos de 1B.
- Base para comparativas de competición: útil como punto de partida para comparar variantes de adaptadores (por ejemplo, el sufijo `-w-` sugiere una variante concreta dentro de la familia de adaptadores Halo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 1B en bf16 se estima del orden de 2-3 GB de pesos, más overhead de contexto y activaciones (estimación orientativa, no documentada en la ficha).
- GPU recomendadas: el adaptador se entrenó en una RTX 4090; no se documentan GPU recomendadas para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de consumo con al menos 4-8 GB de VRAM, aunque no está documentado.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-luciole1b | 1B (base) + LoRA r=64 | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| OpenLLM-France/Luciole-1B-Instruct-1.1 (base) | 1B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de 1B en francés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única referencia directa es el modelo base Luciole-1B-Instruct-1.1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el modelo base Luciole, puede presentar los sesgos del corpus francés de entrenamiento de dicho modelo.
- Riesgo de alucinación: no evaluado en la ficha; un ajuste SFT sobre 1.955 filas no garantiza robustez fuera de la distribución de la tarea kernel-writer.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo base está orientado al francés y no se declaran idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Luciole-1B-Instruct-1.1, no incluida en esta ficha.
- Caveat para producción: es un artefacto de competición (White Circle Halo Competition) con 0 descargas y 1 like; no hay evidencia de validación en producción ni benchmarks publicados. El adaptador requiere cargar el modelo base para funcionar.
- El tamaño del repo (0,2 GB) corresponde al adaptador, no a los pesos completos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-luciole1b
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Conjunto de datos citado: `Tonic/halo-kernel-traj-v2/sft.jsonl` (no se proporciona URL directa en la información disponible)
- Enlaces de búsqueda web: los resultados encontrados (tonicapp.fr, eau tonique en Wikipedia, ToNIC Inserm, Tonic Web, Etonic Europe) no guardan relación con el modelo y no se incluyen como referencias relevantes.
