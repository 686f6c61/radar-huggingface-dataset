# Tonic/halo-kernel-ziburu-large-bit-best

## Resumen

`Tonic/halo-kernel-ziburu-large-bit-best` es un checkpoint de generacion de texto derivado de `Qwen/Qwen3-4B-Instruct-2507` mediante ajuste fino con LoRA (r=16) en el marco de la competicion White Circle Halo (Track 1, rama kernel-VCV). El autor, Tonic, lo entrena con GRPO sobre casos de kernel verificados y lo publica bajo licencia Apache 2.0. El modelo base es un transformer denso de 4.000 millones de parametros con ventana de contexto de 262.144 tokens, segun la informacion publicada por Qwen para la familia Qwen3-4B.

La relevancia de este checkpoint es acotada: no es un modelo generalista nuevo, sino un experimento de investigacion orientado a una tarea concreta (generacion de kernels) dentro de una competicion. El resultado reportado es un pass@1 en holdout de 0,833 frente a 0,500 del modelo base, con familias de kernels excluidas del entrenamiento. El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de competicion de distribucion muy limitada.

La model card presenta ademas una inconsistencia: el titulo interno hace referencia a `Tonic/halo-kernel-vcv-best` mientras que el ID del repositorio es `Tonic/halo-kernel-ziburu-large-bit-best`. Conviene tratar la documentacion como parcial y verificar el contenido real del repositorio antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base; el checkpoint es un adaptador LoRA r=16 o un fine-tune completo, no se especifica cual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun la especificacion de Qwen3-4B-Instruct-2507; no se indica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tag del repositorio); el tamano del repo figura como 0,0 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de la familia Qwen3 con modo de razonamiento desactivado en la variante Instruct-2507. Sobre esa base se aplica un ajuste fino con LoRA de rango 16, entrenado con GRPO (Group Relative Policy Optimization) durante 30 pasos, con semilla 732 y alpha=0 (VCV desactivado). El entrenamiento se ejecuto con la herramienta Halo (repositorio `whitecircle/halo`) sobre la imagen blackwell mediante HF Jobs.

Los datos de entrenamiento proceden de `competition/data/kernels`, generados por `competition.kernelgen2` con semilla 732; las filas del profesor se verificaron antes de su uso y se declara que no hay solapamiento con el conjunto de evaluacion. No se indica el numero total de tokens de entrenamiento ni la composicion del dataset. La innovacion tecnica destacable es el uso de GRPO con casos de kernel verificados (verified-bootstrapped kernel cases), es decir, recompensas basadas en la correccion verificada de los kernels generados en lugar de juicios humanos o de modelo.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Generacion de kernels, tarea objetivo del ajuste fino, evaluada con `competition.eval_kernel`.
- Razonamiento y matematicas: capacidades del modelo base, no evaluadas especificamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no figuran en los metadatos.
- Modo de pensamiento (etiquetas think): el modelo base Qwen3-4B-Instruct-2507 es la variante sin modo de pensamiento; no se documenta en el checkpoint.
- Vision y audio: no disponible.

## Casos de uso

- Generacion asistida de kernels para competiciones o benchmarks: el checkpoint se entreno especificamente para producir kernels verificables, y su evaluacion oficial (`eval_kernel` con holdout de 8 casos) mide exactamente esa tarea. Es el uso para el que existen datos de rendimiento.
- Investigacion sobre RL con recompensas verificadas: sirve como referencia reproducible de un pipeline GRPO con LoRA r=16, semilla y pasos documentados, para comparar configuraciones de entrenamiento.
- Experimentos de ajuste fino sobre Qwen3-4B: al partir de un modelo Apache 2.0 ampliamente soportado por transformers, puede reutilizarse como punto de partida para otros ajustes con LoRA.
- Evaluacion de metodologias de holdout por familias: el diseno de excluir familias completas de kernels del entrenamiento permite estudiar generalizacion fuera de distribucion.
- Prototipado de pipelines de generacion y verificacion de codigo: el flujo kernelgen2 mas evaluacion verificada puede adaptarse a otros dominios de codigo con comprobacion automatica.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia Apache 2.0 permite uso comercial del checkpoint y del modelo base, siempre que se respeten las condiciones de atribucion.

## Benchmarks y rendimiento

| Metrica | Modelo base | Checkpoint | Notas |
|---|---|---|---|
| Holdout pass@1 (kernel) | 0,500 | 0,833 | Semilla 732, 8 casos de holdout, familias excluidas del entrenamiento |
| Holdout pass@1 en semilla 732 | 1,000 | No disponible | La model card indica que la base estaba saturada en 1,000, por lo que el delta de 732 no es el resultado principal |

El comando de evaluacion documentado es `python -m competition.eval_kernel --base_url <sglang>/v1 --holdout 8 --seed 732`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base de 4.000 millones de parametros, la inferencia en FP16 requiere aproximadamente 8 GB de VRAM mas overhead de contexto; en cuantizacion de 4 bits, del orden de 3 a 4 GB. Son estimaciones basadas en el tamano del modelo base, no datos publicados para este checkpoint.
- GPU recomendadas: no disponible. El entrenamiento se realizo sobre la imagen blackwell de HF Jobs, lo que sugiere GPU de la generacion Blackwell, pero no se especifica el modelo exacto.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas en FP16 y con 4 a 6 GB en cuantizacion de 4 bits, segun el modelo base; no confirmado para este checkpoint.
- Opciones de despliegue: la evaluacion usa un servidor compatible con la API de SGLang (`<sglang>/v1`). El repositorio esta etiquetado como `endpoints_compatible` y usa la libreria transformers. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-ziburu-large-bit-best | 4.000 millones (base) | 262.144 tokens (base) | Holdout pass@1 0,833 en tarea de kernels | Apache 2.0 | Repositorio HF, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 millones | 262.144 tokens | Holdout pass@1 0,500 en la misma evaluacion | Apache 2.0 | Publico en HF |
| Tonic/halo-kernel-vcv-best | No disponible | No disponible | No disponible | Apache 2.0 (segun cabecera de la model card) | Mencionado en la model card; no confirmado como repositorio separado |

No se dispone de datos para comparar con otras familias de modelos de 4.000 millones en la tarea especifica de generacion de kernels.

## Limitaciones y advertencias

- Entrenamiento con una unica semilla (732); no hay validacion multi-semilla, por lo que la varianza del resultado es desconocida.
- La model card indica que una rama de 120 pasos se quedo plana en 0,500, lo que sugiere inestabilidad del entrenamiento GRPO en esta configuracion.
- El resultado de 0,833 se mide sobre solo 8 casos de holdout, una muestra muy pequena con alta incertidumbre estadistica.
- La model card senala que la base en la semilla 732 estaba saturada en 1,000, de modo que el delta reportado no es representativo del rendimiento general.
- Inconsistencia entre el titulo interno (`Tonic/halo-kernel-vcv-best`) y el ID del repositorio (`Tonic/halo-kernel-ziburu-large-bit-best`); verificar los artefactos antes de usarlos.
- El repositorio figura con 0,0 GB de tamano, lo que puede indicar que los pesos no estan subidos o que el adaptador es de tamano despreciable; no se especifica si el checkpoint es un adaptador LoRA o un fine-tune completo.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion en generacion de codigo: inherente al modelo base y no mitigado de forma documentada; la evaluacion se limita a verificacion automatica de kernels.
- Uso comercial permitido por Apache 2.0, pero el modelo es un artefacto de competicion sin garantias de calidad fuera de la tarea de kernels.
- La seccion de resultados en vivo de la model card indica que el entrenamiento y la evaluacion seguian en progreso en el momento de la actualizacion (2026-12-12), por lo que los datos pueden cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
- Repositorio de resultados en vivo mencionado en la model card: https://huggingface.co/Tonic/halo-demo-v1
- Los resultados de busqueda web no contienen enlaces relacionados con este modelo (solo referencias a Tonic App, agua tonica, ToNIC y Etonic, sin relacion con el checkpoint).
