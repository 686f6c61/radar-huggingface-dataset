# tysirai/Midnight-12k-NCT-CRC

## Resumen

Midnight-12k-NCT-CRC es un clasificador multimodal de imagenes histopatologicas para cancer colorrectal, publicado por TysirAI sobre el encoder Kaiko Midnight-12k. El modelo resuelve una tarea de clasificacion multiclase en nueve clases de tejido del dataset NCT-CRC-HE (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM) y se distribuye como modelo "hosted" bajo la libreria `tysirai`, con pesos en safetensors y un total de 1.136.508.425 parametros.

La relevancia de esta ficha radica en que combina un encoder de patologia de nueva generacion (Midnight-12k, descrito en el paper arXiv:2504.05186 de Karasikov et al.) con una cabeza lineal de regresion logistica entrenada sobre 100.000 parches de NCT-CRC-HE-100K. El resultado es un pipeline de inferencia simple, reproducible y con metricas declaradas de 96,3 % de accuracy y 94,9 % de F1 macro en el conjunto de test CRC-VAL-HE-7K.

El modelo se publica con licencia MIT para los pesos, Apache-2.0 para el codigo y CC-BY-4.0 para los datos de entrenamiento. Esta orientado a investigacion, no a diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de fundacion para patologia (Kaiko Midnight-12k) congelado + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | 1.136.508.425 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT (pesos), Apache-2.0 (codigo), CC-BY-4.0 (datos de entrenamiento) |
| Formato de pesos | safetensors |
| Version | v2 |
| Tarea | medical/classification/multiclass |
| Entrada | `images` (tipo `image`) |
| Salidas | `cls:logits` (Tensor B,C), `cls:probs` (opcional), `cls:label` (opcional, int64) |
| Tamano del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. La primera es el encoder Kaiko Midnight-12k, tomado sin modificaciones del repositorio original `kaiko-ai/midnight` (commit `adc6b15679c981cce6f9b018bbad09d16eeeda9f`). La segunda es una cabeza de clasificacion lineal implementada como regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza. El hiperparametro C se fijo en 1,0 y se selecciono mediante balanced accuracy sobre un 10 % de holdout de NCT-CRC-HE-100K. El encoder permanece congelado durante el ajuste de la cabeza.

Los datos de entrenamiento proceden de TCGA (split de train) y de `tysirai/NCT-CRC-HE-Cls@v1`. La cabeza se ajusto sobre 100.000 parches de NCT-CRC-HE-100K. No se documenta en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si hubo tecnicas de RLHF o DPO, algo esperable en un modelo de vision y clasificacion. La receta completa de ajuste esta publicada en el repositorio de TysirAI (`src/tysirai/packs/histo/recipes/midnight-crc-v1.yaml`).

## Capacidades

- Clasificacion multiclase de parches histopatologicos de cancer colorrectal en nueve clases de tejido: ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM.
- Inferencia por lotes sobre imagenes: la interfaz acepta un tensor `images` y devuelve logits, probabilidades y etiqueta predicha por muestra.
- Salida de probabilidades calibradas mediante `cls:probs`, util para umbrales y analisis de confianza.
- Integracion con el runtime `tysirai` mediante carga `hf://tysirai/Midnight-12k-NCT-CRC@v2`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Clasificacion automatizada de parches de tejido en pipelines de investigacion onco-patologica: el modelo recibe lotes de imagenes y devuelve etiquetas entre las nueve clases de NCT-CRC-HE, lo que permite prefiltrar laminas completas antes de la revision humana.
- Control de calidad de datasets histopatologicos: al clasificar cada parche en tejido tumoral, estroma, mucina, linfocitos o necrosis, se pueden detectar desbalances de clases o parches mal etiquetados en conjuntos propios.
- Experimentos de comparacion de encoders de patologia: el modelo sirve como baseline reproducible con metricas declaradas sobre CRC-VAL-HE-7K, util para contrastar con otros encoders o cabezas lineales.
- Docencia y formacion en patologia computacional: la interfaz simple (imagen de entrada, logits y probabilidades de salida) facilita demostraciones en asignaturas de vision medica.
- Generacion de caracteristicas para modelos aguas abajo: los logits y probabilidades pueden usarse como senales auxiliares en tareas de segmentacion o clasificacion de laminas completas.
- Validacion de protocolos de evaluacion: el modelo publica su protocolo `histo/crc@v1` y sus intervalos de confianza, por lo que puede emplearse como referencia para auditar implementaciones propias de la metrica balanced accuracy.
- Investigacion sobre reduccion de datos de entrenamiento: al estar basado en Midnight-12k, que segun el paper de Karasikov et al. se entrena con ordenes de magnitud menos datos, permite reproducir estudios sobre eficiencia de datos en patologia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (split test, protocolo histo/crc@v1) | balanced_accuracy | 95,2 % (IC 95 %: 94,6-95,8) |
| CRC-VAL-HE-7K | accuracy | 96,3 % |
| CRC-VAL-HE-7K | f1_macro | 94,9 % |
| histo/crc@v1 average (board 2026.2) | accuracy | 96,3 % |
| histo/crc@v1 average (board 2026.2) | balanced_accuracy | 95,2 % |
| histo/crc@v1 average (board 2026.2) | f1_macro | 94,9 % |

Nota de la model card: el README original de Midnight reporta 0,967 en CRC, pero sin especificar la metrica ni la sonda empleada, por lo que no es directamente comparable con los valores anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.136.508.425 parametros y pesos en safetensors (tamano de repositorio 4,5 GB), la inferencia en precision completa ronda los 4-5 GB de VRAM; en fp16 aproximadamente 2,3 GB, y en int8 alrededor de 1,2 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU consumer: si, segun la estimacion anterior, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: el modelo se carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/Midnight-12k-NCT-CRC@v2")`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para otros clasificadores de NCT-CRC-HE ni para el encoder base Midnight-12k sin cabeza. La model card menciona que el README original de Midnight reporta 0,967 en CRC, pero sin especificar metrica ni sonda, por lo que la comparacion no es concluyente.

| Modelo | Parametros | Contexto | Rendimiento en CRC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k-NCT-CRC v2 | 1.136.508.425 | no disponible | accuracy 96,3 %, balanced accuracy 95,2 %, F1 macro 94,9 % | MIT (pesos) | Hugging Face |
| kaiko-ai/midnight (encoder base) | no disponible | no disponible | 0,967 en CRC (metrica y sonda no especificadas) | no disponible | Hugging Face |
| Otros clasificadores de NCT-CRC-HE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clinicas.
- Riesgo de alucinacion y errores de clasificacion: como todo clasificador, puede asignar una clase incorrecta a parches ambiguos o fuera de distribucion; las probabilidades de salida deben interpretarse con cautela.
- Sesgos conocidos: no se documentan en la informacion disponible, pero el entrenamiento sobre TCGA y NCT-CRC-HE puede introducir sesgos de dominio (coloracion, escaner, centro de origen) que afecten a la generalizacion a otras cohortes.
- Limitaciones de contexto o idioma: no aplica como modelo de texto, pero si existe una limitacion de dominio: el modelo solo reconoce las nueve clases de NCT-CRC-HE y no otras patologias ni tipos de tejido.
- Restricciones de licencia: pesos MIT, codigo Apache-2.0 y datos CC-BY-4.0. La licencia MIT permite uso comercial de los pesos, pero la restriccion "research use only" de la model card debe respetarse como condicion de uso.
- Caveat de produccion: las metricas declaradas no estan verificadas (`verified: false`) y proceden de un tablero propio del autor (TysirAI histo-crc board 2026.2, run 720f31dd10f0ef5c). La cabeza es una regresion logistica sobre caracteristicas estandarizadas, por lo que su capacidad expresiva es limitada en comparacion con cabezas no lineales.
- Dependencia del runtime `tysirai`: el modelo se distribuye como "hosted" bajo esa libreria, lo que puede limitar la portabilidad a otros frameworks sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Midnight-12k-NCT-CRC
- Paper: Karasikov et al., "Training state-of-the-art pathology foundation models with orders of magnitude less data", arXiv:2504.05186 (https://arxiv.org/abs/2504.05186)
- Codigo original del encoder: https://huggingface.co/kaiko-ai/midnight
- Pesos originales del encoder: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Receta de ajuste de la cabeza: https://github.com/tysirai/tysirai/blob/6698ad6/src/tysirai/packs/histo/recipes/midnight-crc-v1.yaml
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Dataset NCT-CRC-HE-Cls: https://huggingface.co/datasets/tysirai/NCT-CRC-HE-Cls
