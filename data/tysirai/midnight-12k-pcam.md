# tysirai/Midnight-12k-PCam

## Resumen

Midnight-12k-PCam es un modelo de clasificacion multiclase de imagenes histopatologicas publicado por TysirAI. Se construye sobre el encoder Midnight-12k de Kaiko AI (descrito en el articulo arXiv:2504.05186) y anade una cabeza lineal de regresion logistica entrenada especificamente para la tarea PatchCamelyon (PCam), que consiste en detectar tejido metastasico en el centro de un parche de 96x96 pixeles.

El modelo es de tipo "hosted": se distribuye a traves de la libreria `tysirai`, que expone una interfaz de entrada `images` y salidas de logits, probabilidades y etiqueta. El encoder se mantiene congelado y solo se entrena la cabeza, con 262.144 parches del split de entrenamiento de PCam. El repositorio pesa 4,5 GB y los metadatos del Hub indican 1.136.486.914 parametros totales, lo que corresponde al encoder de aproximadamente 1,1 mil millones de parametros mas la cabeza lineal.

Es relevante porque demuestra una receta de adaptacion de un foundation model de patologia a una tarea concreta de clasificacion con un coste de entrenamiento minimo (regresion logistica sobre caracteristicas estandarizadas), manteniendo resultados competitivos en PCam (AUROC 97,58 y accuracy 92,89). La licencia de pesos es MIT, aunque el autor restringe el uso a investigacion y prohibe explicitamente el uso diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Midnight-12k (Kaiko AI) congelado mas cabeza lineal de regresion logistica (scikit-learn) sobre caracteristicas estandarizadas |
| Parametros totales | 1.136.486.914 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen) |
| Licencia | MIT (pesos), Apache-2.0 (codigo), CC0-1.0 (datos de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un encoder de patologia de aproximadamente 1,1 mil millones de parametros (Midnight-12k, de Kaiko AI) con una cabeza de clasificacion lineal. El encoder se mantiene completamente congelado y se utiliza para extraer caracteristicas de cada parche de imagen. Sobre esas caracteristicas se aplica una estandarizacion (cuyos parametros se integran en la propia cabeza) y una regresion logistica de scikit-learn con regularizacion C = 0,0001, entrenada sobre el split de entrenamiento de PCam (262.144 parches). El valor de C se selecciono en el split oficial de validacion optimizando accuracy.

La tarea resuelta es de dos clases: deteccion de tejido metastasico en el centro de un parche de PCam. Los datos de entrenamiento declarados son TCGA y `tysirai/PatchCamelyon-Cls@v1`. El articulo de referencia (Karasikov et al., arXiv:2504.05186) aborda el entrenamiento de foundation models de patologia con ordenes de magnitud menos datos que los enfoques convencionales. No se dispone de informacion sobre el proceso de entrenamiento del encoder original (numero de tokens, composicion exacta del dataset, uso de RLHF/DPO u otras tecnicas) en la informacion proporcionada.

## Capacidades

- Clasificacion multiclase de imagenes histopatologicas (parches de PCam) en dos clases: tejido metastasico presente o ausente en el centro del parche.
- Salida de logits (`cls:logits`, tensor de forma B x C), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`, int64).
- Inferencia por lotes sobre imagenes de entrada (`images`).
- Extraccion de caracteristicas mediante el encoder Midnight-12k subyacente.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision para clasificacion.

## Casos de uso

- Investigacion en patologia computacional: evaluar el rendimiento de foundation models de patologia en la tarea PCam como referencia para comparar encoders y recetas de adaptacion (probe lineal frente a fine-tuning completo).
- Deteccion automatizada de metastasis en parches de ganglio linfatico: el modelo clasifica cada parche de 96x96 pixeles y devuelve probabilidades que pueden agregarse a nivel de imagen completa para priorizar revisiones.
- Construccion de pipelines de cribado histologico: integrar el modelo como etapa de primera pasada que marca parches sospechosos para revision por un patologo humano, reduciendo el volumen de parches a inspeccionar.
- Benchmarking de encoders de patologia: usar la cabeza lineal congelada como sonda estandarizada para medir la calidad de las representaciones del encoder Midnight-12k frente a otros foundation models.
- Prototipado rapido de clasificadores histologicos: la receta de regresion logistica sobre caracteristicas congeladas permite adaptar el encoder a nuevas tareas con coste computacional minimo, sirviendo como linea base antes de invertir en fine-tuning.
- Docencia y formacion en IA medica: ejemplo reproducible de adaptacion de un foundation model a una tarea de clasificacion binaria con datos publicos (PCam) y metricas verificables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| PCam (split test, revision v1) | accuracy | 92,89 |
| PCam (split test, revision v1) | AUROC | 97,58 |
| PCam (split test, revision v1) | balanced accuracy | 92,89 |
| PCam (split test, revision v1) | f1_macro | 92,87 |
| histo/pcam@v1 average (revision 2026.2) | accuracy (media) | 92,89 |
| histo/pcam@v1 average (revision 2026.2) | AUROC (media) | 97,58 |
| histo/pcam@v1 average (revision 2026.2) | balanced accuracy (media) | 92,89 |
| histo/pcam@v1 average (revision 2026.2) | f1_macro (media) | 92,87 |

La model card indica que el README original de Midnight reporta 0,931 de accuracy en PCam, sin especificar metrica ni sonda. El intervalo de confianza al 95 % para la accuracy en el split de test es de 0,926 a 0,932.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.136.486.914 parametros, la inferencia en precision completa (fp32) requiere aproximadamente 4,5 GB solo para pesos; en fp16/bf16, unos 2,3 GB, mas el espacio de activaciones y el lote de imagenes.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3070, RTX 4060 Ti, RTX 4070) en fp16, y en GPUs de datacenter como A100, H100 o L40S para lotes grandes.
- Cabeza de clasificacion: la regresion logistica es ligera y puede ejecutarse en CPU sin coste apreciable.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/Midnight-12k-PCam@v2")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k-PCam | 1.136.486.914 | no aplica (vision) | accuracy 92,89; AUROC 97,58 | MIT (pesos) | Hugging Face, libreria tysirai |
| kaiko-ai/midnight (encoder original) | no disponible | no aplica (vision) | accuracy 0,931 segun README (metrica y sonda no especificadas) | no disponible en la informacion proporcionada | Hugging Face |
| Otros foundation models de patologia | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como UNI, CONCH, Virchow o Prov-GigaPath.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clinicas ni diagnosticas.
- Sesgos conocidos: no disponibles. Al entrenarse sobre TCGA y PCam, el modelo puede reflejar los sesgos de esos datasets (distribucion de centros, tecnicas de tincion, poblaciones).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; la accuracy reportada es del 92,89, con un intervalo de confianza de 0,926 a 0,932.
- Limitaciones de contexto o idioma: el modelo solo procesa imagenes; no tiene capacidades de texto ni multilingues.
- Restricciones de licencia: los pesos son MIT, el codigo Apache-2.0 y los datos de entrenamiento CC0-1.0, pero la restriccion de uso solo investigacion y no diagnostico prevalece como caveat de uso.
- Dependencia de la libreria `tysirai`: el modelo se distribuye como "hosted" y la model card solo documenta la carga mediante esa libreria, lo que limita la portabilidad a otros frameworks.
- La cabeza de clasificacion esta entrenada especificamente para PCam (dos clases, metastasis en el centro del parche); no es directamente reutilizable para otras tareas histologicas sin reentrenar la cabeza.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Midnight-12k-PCam
- Encoder original (Kaiko Midnight): https://huggingface.co/kaiko-ai/midnight
- Pesos originales del encoder: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Articulo de referencia: https://arxiv.org/abs/2504.05186
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Receta de entrenamiento (probe/1): https://github.com/tysirai/tysirai/blob/6698ad6/src/tysirai/packs/histo/recipes/midnight-pcam-v1.yaml
- Dataset PatchCamelyon-Cls: https://huggingface.co/datasets/tysirai/PatchCamelyon-Cls
