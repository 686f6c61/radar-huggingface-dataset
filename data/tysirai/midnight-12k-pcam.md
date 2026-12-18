# tysirai/Midnight-12k-PCam

## Resumen

Midnight-12k-PCam es un clasificador de imagenes histopatologicas publicado por TysirAI (usuario tysirai) sobre Hugging Face. Se trata de un modelo de clasificacion multiclase orientado a patologia digital que combina un encoder congelado (Kaiko Midnight-12k, sin modificar) con una cabeza lineal de regresion logistica para detectar tejido metastasico en el centro de un parche PCam (dos clases). El modelo se distribuye como artefacto "hosted" dentro del ecosistema tysirai, con una interfaz declarada de entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`.

El modelo deriva del trabajo de Karasikov et al. (arXiv:2504.05186), centrado en entrenar modelos fundacionales de patologia de ultima generacion con ordenes de magnitud menos datos que los enfoques convencionales. Midnight-12k-PCam no es un modelo de lenguaje: es un clasificador de vision especializado en un unico benchmark (PatchCamelyon), con 1.136.486.914 parametros totales en el repositorio (4,5 GB en safetensors) y licencia MIT en los pesos.

Es relevante ahora porque demuestra un patron de reutilizacion de encoders fundacionales en patologia: congelar el encoder y ajustar una cabeza lineal barata (regresion logistica con C = 0,0001) permite obtener resultados competitivos en PCam (accuracy 0,929, AUROC 0,976) sin reentrenar el backbone. Su publicacion es muy reciente (diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision fundacional para patologia (Kaiko Midnight-12k) congelado + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | 1.136.486.914 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de vision) |
| Licencia | MIT (pesos); Apache-2.0 (codigo); CC0-1.0 (datos de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas: un encoder de vision fundacional para imagenes de patologia (Kaiko Midnight-12k, version v1, sin cambios) que actua como extractor de caracteristicas congelado, seguido de una cabeza de clasificacion consistente en una regresion logistica de scikit-learn sobre caracteristicas estandarizadas. La estandarizacion esta plegada dentro de la propia cabeza. La cabeza fue ajustada con C = 0,0001 sobre el split de entrenamiento de PCam (262.144 parches), seleccionando C mediante accuracy sobre el split oficial de validacion. El encoder no se reentrena en ningun momento.

Los datos de entrenamiento declarados son TCGA (split de entrenamiento) y tysirai/PatchCamelyon-Cls@v1 (split de entrenamiento). La tarea concreta es clasificacion binaria (dos clases) de tejido metastasico en el centro de un parche PCam, aunque la etiqueta de tarea del Hub indica `medical/classification/multiclass`. No se documentan procesos de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo. La innovacion tecnica destacable es de eficiencia: reutilizar el encoder Midnight-12k congelado y una sonda lineal extremadamente regularizada (C muy bajo) para obtener resultados competitivos sin coste de reentrenamiento del backbone.

## Capacidades

- Clasificacion de imagenes histopatologicas de parches PCam en dos clases (tejido metastasico en el centro del parche frente a tejido no metastasico).
- Extraccion de caracteristicas mediante el encoder fundacional Midnight-12k, reutilizable potencialmente para otras tareas de patologia.
- Salidas estructuradas: logits (`cls:logits`, Tensor(B, C)), probabilidades opcionales (`cls:probs`, Tensor(B, C)) y etiqueta opcional (`cls:label`, Tensor(B) int64).
- Procesamiento por lotes: la interfaz declara dimension de batch B en todas las salidas.
- Carga mediante el cliente `tysirai` con referencia `hf://tysirai/Midnight-12k-PCam@v1`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio o vision general fuera del dominio histopatologico.

## Casos de uso

- Investigacion en patologia digital: evaluacion de la capacidad de encoders fundacionales congelados para clasificar parches histopatologicos, usando la cabeza lineal como sonda de referencia frente a otros backbones.
- Deteccion de metastasis en ganglio linfatico en pipelines de investigacion: el modelo clasifica parches PCam de 96x96 pixeles y devuelve probabilidades, util como modulo de cribado preliminar en estudios retrospectivos sobre cohortes TCGA.
- Reproduccion de benchmarks: comparar el resultado declarado (accuracy 0,929, AUROC 0,976 en el split de test de PCam) con otras sondas o encoders para validar metodologias de evaluacion.
- Prototipado rapido de clasificadores histopatologicos: al congelar el encoder y usar una cabeza lineal, el coste de adaptacion a nuevas tareas es minimo, lo que permite iterar sobre conjuntos de datos pequenos.
- Analisis de sensibilidad a la regularizacion: el hiperparametro C = 0,0001 documentado sirve como punto de partida para estudiar el compromiso entre sesgo y varianza en sondas lineales sobre caracteristicas de patologia.
- Docencia y formacion en IA medica: ejemplo reproducible de pipeline encoder congelado + sonda lineal con metricas y protocolo de evaluacion documentados (protocolo histo/pcam@v1).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy (PCam test, protocolo histo/pcam@v1) | 0,929 | Intervalo de confianza del 95 %: 0,926 a 0,932 |
| AUROC (PCam test) | 0,976 | — |
| Balanced accuracy (PCam test) | 0,929 | — |
| Accuracy reportada en el README de Midnight | 0,931 | Metrica y sonda no especificadas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,5 GB en safetensors con 1.136.486.914 parametros, lo que sugiere un consumo en torno a 4-5 GB en precision de 32 bits y aproximadamente 2-3 GB en 16 bits, aunque no se documenta el tipo de cuantizacion soportado.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabria en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090), asi como en A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: probablemente si, en modelos con 8 GB o mas de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: carga mediante el cliente `tysirai` (`tysirai.load("hf://tysirai/Midnight-12k-PCam@v1")`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k-PCam | 1.136.486.914 | no aplica (vision) | Accuracy 0,929; AUROC 0,976 | MIT (pesos) | Hugging Face (hosted tysirai) |
| kaiko-ai/midnight (encoder original) | no disponible | no aplica (vision) | Accuracy 0,931 reportada (metrica y sonda no especificadas) | no disponible | Hugging Face |
| Otras sondas lineales sobre encoders de patologia | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

La comparativa se limita al encoder original de Kaiko, del que este modelo reutiliza los pesos sin cambios. No se dispone de datos de otros clasificadores PCam comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decision clinica.
- Sesgos conocidos: no documentados, pero el entrenamiento se basa en TCGA y en el split de entrenamiento de PCam, con posible sesgo de dominio hacia esos conjuntos y hacia las condiciones de tincion y escaneo de esas cohortes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; el intervalo de confianza del 95 % de la accuracy (0,926 a 0,932) refleja la incertidumbre en el split de test.
- Limitaciones de contexto o idioma: no aplica contexto de texto ni idiomas; el modelo solo procesa imagenes de parches PCam.
- Restricciones de licencia: pesos bajo MIT, codigo bajo Apache-2.0 y datos de entrenamiento bajo CC0-1.0, lo que permite uso comercial segun las licencias, pero la model card restringe el uso a investigacion y excluye el diagnostico.
- Caveat de produccion: el modelo es un artefacto hosted dependiente del cliente `tysirai` y de la referencia `hf://tysirai/Midnight-12k-PCam@v1`; no se documentan cuantizaciones, latencias ni soporte de frameworks de inferencia estandar, lo que complica su integracion en produccion.
- Fidelidad numerica: la model card declara tolerancias de fidelidad para `cls:logits` (atol 0,001, rtol 0) y `cls:probs` (atol 0,0001, rtol 0), lo que debe tenerse en cuenta al comparar salidas entre versiones.
- Sin descargas ni likes registrados en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Midnight-12k-PCam
- Paper: Karasikov et al., "Training state-of-the-art pathology foundation models with orders of magnitude less data", arXiv:2504.05186 (https://arxiv.org/abs/2504.05186)
- Codigo original: https://huggingface.co/kaiko-ai/midnight
- Pesos originales: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Receta de la sonda: https://github.com/tysirai/tysirai/blob/6698ad6/src/tysirai/packs/histo/recipes/midnight-pcam-v1.yaml
- Dataset de entrenamiento: tysirai/PatchCamelyon-Cls@v1 y TCGA
