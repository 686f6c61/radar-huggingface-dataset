# RhizomeResearch/tabpfn-v3-regressor-ood

## Resumen

tabpfn-v3-regressor-ood es un checkpoint de regresión tabular del modelo fundacional TabPFN-3, desarrollado originalmente por Prior Labs y redistribuido por RhizomeResearch como conversión independiente al formato JAX/Equinox de su librería Meristax. TabPFN-3 es un transformer que resuelve tareas de clasificación y regresión sobre tablas nuevas mediante aprendizaje en contexto (in-context learning): recibe el conjunto de entrenamiento y las consultas en un único forward pass, sin necesidad de ajuste por gradiente. Esta variante concreta está especializada en datos fuera de distribución (out-of-distribution, OOD).

El checkpoint contiene 58.274.936 parámetros (aproximadamente 58,3 millones) y pesa 233,2 MB en safetensors. La conversión mantiene la licencia upstream TabPFN-3 License v1.0, distinta de las licencias MIT y Apache-2.0 del propio proyecto Meristax. Es relevante para equipos que trabajan en el ecosistema JAX y necesitan un modelo tabular fundacional sin reentrenamiento, especialmente en escenarios donde la distribución de los datos de inferencia difiere de la de entrenamiento.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos del repositorio; los detalles de arquitectura interna, datos de entrenamiento y benchmarks no están publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia TabPFN, in-context learning tabular) |
| Parámetros totales | 58.274.936 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | tabpfn-3-license-v1.0 (TabPFN-3 License v1.0) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Librería | meristax |
| Pipeline | tabular-regression |
| Modelo base | Prior-Labs/tabpfn_3 |
| Tamaño del repo | 0,2 GB |
| Pesos | 233,2 MB |
| Variante | regressor_ood (fuera de distribución) |

## Arquitectura y entrenamiento

TabPFN-3 es un transformer basado en aprendizaje en contexto para datos tabulares: en lugar de entrenar un modelo específico por tabla, se le presenta el conjunto de entrenamiento como contexto y realiza la predicción en un solo forward pass. Esta variante `regressor_ood` está especializada en regresión sobre datos fuera de distribución, según indica la model card del repositorio upstream.

Los pesos se han convertido desde un archivo Equimo 1.1.1-a6 del repositorio `poiretclement/equimo` (SHA-256 `fd33ed7c864c7a3417d343ac560d0a89f1a6e05425d8c8849cac1e96eda095d1`) al layout de parámetros JAX/Equinox de Meristax y se almacenan en safetensors. La carga del modelo verifica cada archivo descargado contra su digest SHA-256 y construye la arquitectura sin asignar pesos aleatorios previamente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Regresión tabular mediante in-context learning en un único forward pass, sin entrenamiento por gradiente.
- Especialización en datos fuera de distribución (OOD), orientada a escenarios de cambio de distribución.
- Procesamiento de una única instancia no batcheada por llamada; el batching se realiza con `jax.vmap`.
- Carga de pesos en otra precisión o dispositivo mediante los argumentos `dtype=` y `device=`.
- Integración con el ecosistema JAX/Equinox a través de la librería Meristax.
- Verificación de integridad de los pesos mediante SHA-256 en la carga.
- No dispone de capacidades de generación de texto, código, visión ni audio: es un modelo estrictamente tabular.

## Casos de uso

- Predicción de riesgo de crédito con deriva de distribución: el checkpoint OOD está pensado para tablas donde la distribución de inferencia difiere de la de entrenamiento, como cambios en la población de solicitantes.
- Estimación de demanda con cambios de régimen: útil cuando los patrones históricos dejan de ser representativos y se necesita un regresor que generalice sin reentrenar.
- Scoring de seguros o siniestralidad: el modelo predice valores continuos (primas, severidad) a partir de tablas de pólizas sin ajuste específico por cartera.
- Investigación en modelos fundacionales tabulares: permite reproducir y evaluar el comportamiento OOD de TabPFN-3 dentro de pipelines JAX sin depender de PyTorch.
- Prototipado rápido de regresores en entornos JAX: al no requerir entrenamiento por gradiente, permite obtener predicciones en un solo forward pass para validar hipótesis sobre una tabla nueva.
- Despliegue en infraestructura JAX existente: equipos con aceleradores y stacks basados en JAX pueden integrar el modelo sin introducir una dependencia de PyTorch.
- Evaluación de robustez ante cambios de distribución: sirve como referencia para comparar con modelos entrenados específicamente en la tabla objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 58,3 millones de parámetros en fp32 el peso ronda los 233 MB, por lo que la huella de pesos es pequeña y el consumo dominante dependerá del tamaño del contexto tabular.
- GPU recomendadas: no disponible; al ser un modelo JAX/Equinox, requiere aceleradores compatibles con JAX (GPU NVIDIA con CUDA, TPU o CPU).
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque la memoria real depende de la longitud del contexto tabular; no hay cifras oficiales.
- Opciones de despliegue: librería Meristax (`meristax.from_pretrained` o constructor `tabpfn_v3_regressor_ood(pretrained=True)`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-regressor-ood (este) | 58,3 M | no disponible | Regresión tabular OOD | TabPFN-3 License v1.0 | Hugging Face (conversión Meristax) |
| Prior-Labs/tabpfn_3 (upstream) | no disponible | no disponible | Clasificación y regresión tabular | TabPFN-3 License v1.0 | Hugging Face |
| Otras variantes TabPFN-3 (binaria, multiclase, time-series) | no disponible | no disponible | Clasificación y series temporales | TabPFN-3 License v1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión independiente, no un release oficial de Prior Labs; no implica respaldo de los autores originales.
- La licencia TabPFN-3 License v1.0 es distinta de MIT y Apache-2.0 de Meristax; hay que revisar los términos vigentes upstream antes de cualquier uso comercial, ya que pueden cambiar.
- El archivo LICENSE del repositorio es una instantánea de los términos y NOTICE recoge la atribución requerida.
- Modelo estrictamente tabular: no procesa texto, imágenes ni audio, y no soporta tool calling ni razonamiento multi-step.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto en la información disponible.
- El rendimiento en datos OOD depende de la similitud entre el contexto tabular y la tabla objetivo; no hay métricas publicadas que lo cuantifiquen.
- Requiere la librería Meristax y el ecosistema JAX/Equinox; no es compatible directamente con stacks PyTorch.
- El modelo procesa una instancia no batcheada por llamada, lo que exige gestionar el batching con `jax.vmap`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-regressor-ood
- Modelo upstream: https://huggingface.co/Prior-Labs/tabpfn_3
- Licencia upstream: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
- Paper TabPFN-3: https://arxiv.org/abs/2605.13986
- Repositorio TabPFN (Prior Labs): https://github.com/PriorLabs/TabPFN
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
