# suheeyoon/qwen3-8b-stage2-no_review-20k-h200

## Resumen

`qwen3-8b-stage2-no_review-20k-h200` es un ajuste fino supervisado (SFT) de segunda etapa del modelo base Qwen/Qwen3-8B, desarrollado por el usuario suheeyoon para la tarea de diseño molecular dentro del agente G2D-Mol, en su modo de revisión `no_review`. El entrenamiento se realizó durante 30 épocas completas sobre el conjunto de datos de 20 000 grupos (53 663 rondas) con 8 GPU NVIDIA H200 y paralelismo FSDP2.

El repositorio destaca por conservar un export verificado en formato Hugging Face por cada época, es decir, 30 checkpoints en lugar de únicamente el mejor. El checkpoint seleccionado por métrica de validación (Success@6) es `epoch_008`, con 0,76, muy por encima del rendimiento del último epoch (`epoch_030`), lo que indica que la validación satura y degrada antes del final del entrenamiento.

Es relevante ahora porque documenta una práctica útil en ajustes finos de dominio científico: trazabilidad completa por época, verificación tensorial de cada export y métricas de generalización fuera de distribución (test_ood) que muestran una brecha considerable respecto a validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 8 000 millones (según el modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | other (licencia del modelo base Qwen3-8B; restricciones específicas no disponibles) |
| Formato de pesos | safetensors (export Hugging Face por época: `epoch_001` a `epoch_030`) |

## Arquitectura y entrenamiento

El modelo parte del transformer decoder-only Qwen/Qwen3-8B y se somete a una segunda etapa de supervisión fina (stage2) para la tarea de diseño molecular con el agente G2D-Mol, en el modo de revisión `no_review`. El dataset de entrenamiento, `stage2_scatter_20k`, contiene 20 000 grupos y 53 663 rondas, y proviene del conjunto privado `hanbum/g2d-mol-20k-h200`. Se entrenó durante 30 épocas con semilla 42 en 8 GPU NVIDIA H200 usando FSDP2.

La innovación operativa más destacable es el proceso de exportación: cada una de las 30 épocas se exportó a formato Hugging Face y se verificó tensorialmente contra los pesos de entrenamiento, lo que permite reproducir cualquier estado intermedio. La evaluación por época sobre Success@6 muestra que el mejor resultado en validación se alcanza en `epoch_008` (0,76), con un pico secundario en `epoch_010` (0,7533), mientras que `test_ood` oscila alrededor de 0,29–0,34 y nunca supera 0,3367 (epoch 15), evidenciando una brecha de generalización apreciable.

## Capacidades

- Generación de texto condicionada a la tarea de diseño molecular dentro del agente G2D-Mol (modo `no_review`).
- Razonamiento multi-paso heredado del modelo base Qwen3-8B, si bien no se documenta explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este ajuste.
- Soporte específico de agentes: el modelo está entrenado para operar como el componente de generación de un agente concreto (G2D-Mol), no como agente genérico.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: etiquetas think heredadas del modelo base (no verificadas en la información proporcionada).

## Casos de uso

- Generación de candidatos moleculares en pipelines de descubrimiento temprano: el modelo produce moléculas condicionadas a criterios de diseño en un flujo multi-ronda (cada muestra abarca varias rondas dentro de un grupo); su rendimiento Success@6 de hasta 0,76 en validación lo hace adecuado para generar candidatos a filtrar en etapas posteriores.
- Selección de checkpoints para despliegue en producción: al conservarse los 30 epochs, es posible comparar `epoch_008` (mejor validación), `epoch_004` (mejor `test_id`, 0,7456) y `epoch_015` (mejor `test_ood`, 0,3367) según el sesgo del entorno objetivo.
- Experimentos de ablación de modos de revisión: el sufijo `no_review` permite comparar frente a variantes con revisión en estudios de agente, manteniendo constante el modelo base y el dataset.
- Investigación reproducible en SFT de dominio científico: los logs de generación y métricas por época en `gen_eval/` permiten reproducir y auditar la evolución del entrenamiento sin re-ejecutar 30 épocas.
- Prototipado con Hugging Face Transformers: el modelo carga directamente con `AutoModelForCausalLM` seleccionando la subcarpeta `epoch_008`, lo que simplifica su integración en cuadernos de investigación.
- Evaluación de deriva fuera de distribución: el conjunto `test_ood` permite caracterizar el comportamiento del modelo ante moléculas no vistas, útil como referencia en estudios de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas específicas de la tarea molecular (Success@6) por época.

| Metrica | epoch_008 (mejor validacion) | epoch_004 | epoch_030 | intervalos aproximados |
|---|---|---|---|---|
| Success@6 valset | 0,7600 | 0,7450 | 0,7400 | 0,6517 (epoch 12) a 0,7600 |
| Success@6 test_id | 0,7411 | 0,7456 | 0,7156 | 0,6411 (epoch 12) a 0,7456 |
| Success@6 test_ood | 0,2900 | 0,3067 | 0,3133 | 0,2800 (epoch 29) a 0,3367 (epoch 15) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base Qwen3-8B, en BF16 rondaría los 16 GB de pesos, pero no se ha verificado en la información disponible.
- GPU recomendadas: el entrenamiento utilizó 8 NVIDIA H200 con FSDP2. Para inferencia no se especifica una configuración recomendada.
- Compatibilidad con GPU consumer: no confirmada en la información proporcionada.
- Opciones de despliegue: carga estándar con Hugging Face Transformers mediante `AutoTokenizer.from_pretrained(id, subfolder="epoch_008")` y `AutoModelForCausalLM.from_pretrained(id, subfolder="epoch_008")`. No se documentan configuraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible en la información proporcionada; no se referencian modelos comparables ni resultados de terceros. Como referencia contextual, el modelo base Qwen/Qwen3-8B es el punto de partida, pero no se han publicado métricas propias de dicho base frente a este ajuste.

## Limitaciones y advertencias

- Brecha de generalización notable: Success@6 en `test_ood` se mantiene entre aproximadamente 0,28 y 0,34, muy por debajo de validación (hasta 0,76), lo que indica un comportamiento frágil ante dominios fuera de distribución.
- Selección de checkpoint crítica: usar `epoch_030` por defecto reduce la validación respecto a `epoch_008`; el autor advierte explícitamente de este punto.
- Licencia `other` derivada del modelo base: las condiciones exactas de uso comercial no se detallan en la información proporcionada y deben verificarse contra la licencia de Qwen/Qwen3-8B y del repositorio.
- Dominio restringido: el ajuste está especializado en diseño molecular con el agente G2D-Mol en modo `no_review`; no se ha validado su comportamiento en tareas generales de texto, código o matemáticas tras el ajuste.
- Idiomas soportados no declarados: no puede asumirse cobertura multilingüe en este ajuste.
- Dataset fuente privado (`hanbum/g2d-mol-20k-h200`): no es posible auditar la composición del conjunto de entrenamiento, con el consiguiente riesgo de sesgos no caracterizados.
- Repositorio sin descargas registradas y con una única interacción positiva en el momento de la consulta, lo que refleja una comunidad reducida de usuarios y escasa validación independiente.
- Riesgo de alucinación en la generación molecular: no se documentan filtros de validez química en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suheeyoon/qwen3-8b-stage2-no_review-20k-h200
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset fuente privado (no accesible públicamente): https://huggingface.co/datasets/hanbum/g2d-mol-20k-h200
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
