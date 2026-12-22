# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-1.7B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-1.7B es un ajuste fino por destilacion contrastiva del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won como parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo esta especializado en razonamiento matematico y se entrena con una recompensa contrastiva que compara las salidas de Qwen3-14B bajo un prompt estandar de matematicas frente a las de una politica de referencia Qwen3-1.7B guiada negativamente mediante un ejemplo resuelto que comienza con un enfoque invalido.

El metodo, denominado Negative-1Shot (1.7B), corresponde al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). El estudiante es Qwen3-4B, con 4.022.468.096 parametros en pesos completos, y el entrenamiento se realiza sobre el split de matematicas de OpenThoughts (30.000 ejemplos) durante 50 pasos con un coeficiente KL de 1. El checkpoint principal (`main`) apunta a `step-50`, con etiquetas intermedias cada 10 pasos.

Su relevancia radica en que propone una alternativa a la destilacion clasica: en lugar de usar solo un profesor fuerte, emplea un profesor peor pero fiable (guiado negativamente) para mejorar la senal de recompensa en la destilacion contrastiva. El autor reporta una Accuracy@12 media del 41,18 % en el paso 50 sobre un conjunto de benchmarks de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino del modelo base Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen3-4B, un transformer decoder-only de la familia Qwen3. El entrenamiento sigue el metodo Negative-1Shot (1.7B) descrito en el articulo arXiv:2612.15491: la recompensa contrastiva compara las salidas de Qwen3-14B bajo el prompt estandar de matematicas (numerador) con las de Qwen3-1.7B bajo un prompt de referencia guiado negativamente (denominador), donde el ejemplo resuelto comienza con un enfoque invalido. El estudiante es Qwen3-4B.

Los datos de entrenamiento provienen del split de matematicas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`). Se entrenaron 50 pasos con un coeficiente KL (beta) de 1. El repositorio incluye checkpoints etiquetados cada 10 pasos (`step-10` a `step-50`), y la rama `main` apunta a `step-50`. No se dispone de informacion sobre el numero total de tokens vistos, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion (AMC, AIME, HMMT).
- Razonamiento multi-paso orientado a la resolucion de problemas matematicos.
- Destilacion de conocimiento desde un profesor mayor (Qwen3-14B) hacia un estudiante de 4B.
- Capacidades de conversacion (tag `conversational` en los metadatos del Hub).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas de matematicas de competicion: el modelo esta entrenado especificamente sobre datos de OpenThoughts math y evaluado en AMC23, AIME24/25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de investigacion matematica.
- Generacion de soluciones con multiples muestras y seleccion por consenso: el autor evalua con Accuracy@12 (12 completions por problema a temperatura 1.0), lo que sugiere un uso practico en pipelines de muestreo multiple con verificacion o votacion.
- Investigacion en destilacion contrastiva: el modelo sirve como caso de estudio reproducible del metodo Negative-1Shot, con checkpoints intermedios cada 10 pasos para analizar la evolucion del entrenamiento.
- Fine-tuning posterior sobre dominios matematicos especificos: al ser un checkpoint de 4B en safetensors y compatible con transformers, puede usarse como punto de partida para ajustes adicionales en tareas de razonamiento cuantitativo.
- Evaluacion comparativa de metodos de destilacion: util para reproducir y comparar frente a otros checkpoints de la coleccion CRISP (misma base Qwen3-4B con distintas politicas de recompensa).
- Despliegue en entornos con recursos limitados: con 4B parametros, es viable en GPUs de consumo para inferencia de texto, aunque no se dispone de datos de cuantizacion publicados.
- Generacion de cadenas de razonamiento para datasets sinteticos: puede emplearse para producir trazas de solucion matematicas que alimenten otros procesos de entrenamiento o evaluacion.

## Benchmarks y rendimiento

El autor reporta un unico resultado agregado en la model card:

| Metrica | Valor | Condiciones |
|---|---|---|
| Mean Accuracy@12 (step 50) | 41,18 % | Media sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre; thinking desactivado; 12 completions por problema; temperatura 1.0; top-p 1.0; sin top-k; limite de 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 4B en safetensors, la inferencia en precision completa requiere del orden de 8-10 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano (4B) es plausible en GPUs de consumo de gama alta, pero no hay datos publicados.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-1.7B | 4,02 B | no disponible | Mean Accuracy@12 41,18 % (step 50) | no disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (modelo base) | 4 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-1.7B (politica de referencia negativa) | 1,7 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-14B (profesor en la recompensa) | 14 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de los modelos base ni de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de razonamiento matematico, la verificacion de las soluciones generadas es recomendable en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha; el modelo base Qwen3-4B define el marco, pero no se confirma en esta informacion.
- Restricciones de licencia: la licencia no esta disponible; debe consultarse antes de cualquier uso comercial.
- Caveats para produccion: el modelo es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; la evaluacion se realizo con thinking desactivado y sin top-k, condiciones que conviene replicar para comparar resultados. El entrenamiento es corto (50 pasos) y sobre un unico split de matematicas, por lo que la generalizacion fuera de ese dominio no esta documentada.
- El articulo asociado (arXiv:2612.15491) esta marcado como ICLR 2027 en la model card; verificar su estado de publicacion antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-1.7B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-1.7B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
