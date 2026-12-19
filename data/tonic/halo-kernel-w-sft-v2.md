# Tonic/halo-kernel-w-sft-v2

## Resumen

`Tonic/halo-kernel-w-sft-v2` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario Tonic en Hugging Face. El adaptador se ha entrenado sobre las trayectorias verificadas del conjunto de datos `Tonic/halo-kernel-traj-v2` (fichero `sft.jsonl`, 1955 filas generadas por un profesor y verificadas de forma procedural), con el objetivo de especializar al modelo base en la generacion y resolucion de kernels, presumiblemente en el contexto de una competicion de evaluacion de kernels.

El modelo se enmarca en la White Circle Halo Competition (pista `ft-hf`, modelo base Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con JosephRP como lider de equipo. El entrenamiento se realizo con la herramienta Halo sobre una GPU RTX 4090 en Daytona, usando rango 64, 2 epocas, tasa de aprendizaje 1e-4 y semilla por defecto.

Se trata de un adaptador PEFT de 20 GB de tamano en el repositorio (incluyendo pesos y artefactos), con licencia Apache-2.0 heredada del modelo base. No hay resultados de evaluacion publicados todavia: la model card indica que el entrenamiento y la evaluacion estan en curso y que los resultados se publicaran automaticamente cuando esten disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el modelo base tiene ~4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de la familia Qwen3 en su variante Instruct. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con rango 64, lo que anade matrices de bajo rango a las capas del modelo base sin modificar los pesos originales. El entrenamiento se ejecuto durante 2 epocas con tasa de aprendizaje 1e-4 y semilla por defecto, sobre una GPU RTX 4090 en el entorno Daytona, usando la herramienta Halo.

Los datos de entrenamiento provienen del conjunto `Tonic/halo-kernel-traj-v2`, concretamente el fichero `sft.jsonl` con 1955 filas de trayectorias generadas por un modelo profesor y verificadas de forma procedural. No se dispone de informacion sobre la composicion detallada del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO adicionales. La verificacion procedural de las trayectorias sugiere un enfoque de filtrado de calidad basado en la comprobacion automatica de la correccion de las soluciones de kernel.

## Capacidades

- Generacion de codigo especializado en kernels (presumiblemente kernels de computo, dado el nombre y el contexto de la competicion).
- Razonamiento y resolucion de problemas de programacion de bajo nivel, segun la naturaleza del dataset de entrenamiento.
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507: generacion de texto, razonamiento, matematicas y codigo general.
- Soporte de tool calling y function calling heredado del modelo base (no confirmado explicitamente en la documentacion del adaptador).
- Capacidades multilingues heredadas del modelo base (no documentadas en el adaptador).
- No se documentan capacidades de vision, audio ni modo de pensamiento (thinking mode) especificas del adaptador.

## Casos de uso

- Generacion de kernels de computo en produccion: el adaptador esta especializado en la resolucion de tareas de kernel verificadas proceduralmente, por lo que puede emplearse para proponer implementaciones de kernels optimizados en pipelines de desarrollo de bajo nivel.
- Asistencia en competiciones de evaluacion de kernels: el modelo se ha disenado especificamente para la White Circle Halo Competition, por lo que es adecuado para tareas de generacion y verificacion de kernels dentro de ese marco.
- Automatizacion de pruebas de correccion de kernels: dado que el entrenamiento se basa en trayectorias verificadas, el modelo puede usarse para generar candidatos que se validen automaticamente en un pipeline de CI.
- Prototipado rapido de operaciones de bajo nivel: con 4B parametros y un adaptador ligero, puede desplegarse en entornos de desarrollo para sugerir implementaciones de kernels en iteraciones rapidas.
- Fine-tuning incremental sobre dominios especificos: al ser un adaptador LoRA, puede combinarse o sustituirse por otros adaptadores para especializar el modelo base en tareas concretas sin reentrenar los pesos completos.
- Investigacion en SFT con datos verificados proceduralmente: el par adaptador + dataset sirve como referencia metodologica para estudiar el efecto del filtrado procedural en el ajuste de modelos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento y la evaluacion estan en curso y que los resultados se actualizaran automaticamente en `Tonic/halo-demo-v1`. El comando de evaluacion documentado es `python -m competition.eval_kernel_api --adapter Tonic/halo-kernel-w-sft-v2 --holdout 4 --seed 64122`, pero no se incluyen metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Qwen3-4B-Instruct-2507 en precision completa (fp16/bf16) requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 4 bits puede caber en torno a 3-4 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090, por lo que se confirma compatibilidad con GPU consumer de gama alta. Para inferencia, una RTX 4090 o superior (A100, H100) es adecuada; el modelo base de 4B tambien puede ejecutarse en GPU consumer de gama media con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas como RTX 4090, RTX 3090 o similares con al menos 8 GB de VRAM en fp16, o menos con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-4B-Instruct-2507, puede desplegarse con vLLM (con soporte LoRA), llama.cpp (tras fusionar el adaptador con el modelo base y convertir a GGUF), Ollama (igualmente tras fusion), TGI y el stack de transformers con PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-v2 | Adaptador LoRA sobre Qwen3-4B (~4B base) | No disponible | No disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otros adaptadores de la White Circle Halo Competition | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo identificable es el modelo base `Qwen/Qwen3-4B-Instruct-2507`, del que este adaptador hereda arquitectura, contexto y licencia. No se dispone de informacion sobre otros adaptadores o modelos de la misma competicion para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de lenguaje ajustado con SFT, puede generar codigo o kernels incorrectos que parezcan plausibles; la verificacion procedural del dataset de entrenamiento no garantiza la correccion en inferencia.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base y del dataset de trayectorias.
- Limitaciones de contexto o idioma: no documentadas en el adaptador; dependen del modelo base Qwen3-4B-Instruct-2507.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el adaptador depende del modelo base cuya licencia (Apache-2.0) debe respetarse.
- Caveat para produccion: el modelo no tiene resultados de evaluacion publicados (entrenamiento y evaluacion en curso), por lo que no se recomienda su uso en produccion sin una evaluacion propia previa.
- El repositorio tiene 20 GB de tamano, lo que sugiere que puede contener artefactos adicionales ademas del adaptador; conviene revisar el contenido antes de descargarlo.
- La documentacion no especifica el dominio exacto de los kernels ni el formato de las trayectorias, lo que limita la evaluacion de su aplicabilidad fuera de la competicion.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de trayectorias: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2 (referenciado en la model card)
- Demo de resultados: https://huggingface.co/Tonic/halo-demo-v1 (referenciado en la model card)
