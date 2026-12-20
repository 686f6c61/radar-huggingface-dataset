# RahulKate-173/cgr-gate-qwen3-0.6b-gsm8k

## Resumen

El repositorio `RahulKate-173/cgr-gate-qwen3-0.6b-gsm8k` no contiene un modelo de lenguaje, sino un router de inferencia (confidence-gating) entrenado para decidir dinamicamente si una consulta debe responderse con un borrador rapido de Qwen3-0.6B en modo no-thinking o escalarse a cadena de pensamiento (thinking mode). El sistema se denomina Confidence-Gated Reasoning (CGR) y se ha entrenado sobre el split de entrenamiento de GSM8K, evaluandose sobre el split de test (n=1319).

El problema que aborda es el coste de test-time compute: en modelos pequenos como Qwen3-0.6B, el modo thinking mejora mucho la precision en matematicas (66,9% frente a 25,2% del modo rapido), pero multiplica los tokens generados. El gate aprende a predecir la probabilidad de que el borrador rapido sea incorrecto a partir de senales de incertidumbre (margen, perplejidad, entropia, acuerdo entre muestras de self-consistency), permitiendo escalar selectivamente solo los casos dificiles.

Es relevante como ejemplo de tecnica de computo adaptativo aplicable a modelos pequenos desplegables en hardware modesto. El repo ocupa 0,0 GB porque solo publica los artefactos del router (pesos de clasificadores en `.pkl`/`.pt`, escaladores, calibradores y CSVs de senales), no los pesos del LLM base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router de clasificacion sobre senales de incertidumbre (familias logreg, xgb, mlp, cnn); modelo base Qwen3-0.6B |
| Parametros totales | No disponible para el router; Qwen3-0.6B tiene ~0,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pkl` (joblib) y `.pt` (PyTorch) para los gates; escaladores y calibradores en `.pkl` |

## Arquitectura y entrenamiento

El componente principal es un gate binario que recibe 7 caracteristicas escalares (`margin`, `perplexity`, `uncertainty`, `token_entropy`, `ans_margin`, `sc_agreement`, `sc_nunique`) mas una traza de confianza por token de dimension (2 x 32) para la variante CNN. Se evaluaron cuatro familias de clasificadores (regresion logistica, XGBoost, MLP y CNN) y dos objetivos: `oracle` (probabilidad de que el borrador rapido falle) y `cot_correct` (probabilidad de que el modo thinking acierte). El router campeon es una CNN con AUROC de validacion de 0,792 para predecir fallo del borrador rapido.

Las probabilidades se calibran con isotonic regression, reduciendo el ECE de validacion de 0,206 a 0,000, de modo que el umbral tau se interpreta como una probabilidad real. El umbral optimo reportado es tau* = 0,41 (en el ejemplo de uso se emplea 0,405). Se entreno en un notebook de Kaggle con 2x T4 y vLLM. Existe una variante de despliegue (`gate_logreg_nosc_oracle.pkl` + `scaler_nosc.pkl`) que no usa caracteristicas de self-consistency, de forma que el coste del camino rapido se reduce a un unico borrador greedy.

## Capacidades

- Enrutamiento adaptativo entre modo rapido (draft + 4 muestras de self-consistency) y modo thinking CoT.
- Prediccion calibrada de la probabilidad de fallo del borrador rapido (AUROC 0,792 en validacion).
- Soporte de dos variantes de despliegue: con caracteristicas de self-consistency y sin ellas.
- Extraccion de senales de incertidumbre a partir de la distribucion de salida del LLM (margen, perplejidad, entropia, acuerdo entre muestras).
- No es un modelo generativo: no produce texto, codigo ni respuestas; solo decide la ruta de inferencia.
- Entrenado y evaluado especificamente sobre GSM8K; no hay evidencia de generalizacion a otras tareas en la informacion disponible.

## Casos de uso

- Reduccion de coste en inferencia matematica: en un pipeline de resolucion de problemas GSM8K con Qwen3-0.6B, el gate evita ejecutar thinking CoT en las consultas que el borrador rapido ya resuelve, manteniendo una precision cercana al modo thinking (65,5% frente a 66,9%) a cambio de un mayor numero medio de tokens solo en los casos escalados.
- Servicio de bajo presupuesto en GPU consumer: al usar un modelo de 0,6B y un router ligero, el sistema completo puede desplegarse en una unica T4 o GPU consumer, con la logica de escalado controlando el gasto de computo.
- Enrutamiento en sistemas multi-modelo: el gate puede integrarse como capa previa en un orquestador que decida entre un modelo pequeno rapido y un modelo mayor o modo thinking, usando la probabilidad calibrada como criterio de escalado.
- Analisis de incertidumbre en produccion: las probabilidades isotonic-calibradas permiten fijar umbrales con significado probabilistico (por ejemplo, escalar cuando P(fallo) >= 0,405) y monitorizar la tasa de escalado como metrica operativa.
- Experimentacion en test-time compute: el repo incluye CSVs de senales de entrenamiento y test, figuras y multiples familias de gates, lo que facilita reproducir y comparar estrategias de computo adaptativo en investigacion.
- Evaluacion de tecnicas de calibracion: sirve como caso practico de isotonic calibration sobre un clasificador de incertidumbre, con ECE documentado antes y despues de calibrar.

## Benchmarks y rendimiento

Resultados sobre el split de test de GSM8K (n=1319), segun la model card:

| Sistema | Precision | Tokens medios por pregunta |
|---|---|---|
| Always fast (draft + 4 SC) | 25,2% | 322 |
| Always thinking CoT | 66,9% | 772 |
| Oracle gate (cota superior) | 69,5% | 945 |
| CGR @ tau*=0,41 | 65,5% | 1052 |

El gate campeon (CNN) alcanza un AUROC de validacion de 0,792 para predecir P(fallo del borrador rapido). La calibracion isotonica reduce el ECE de validacion de 0,206 a 0,000. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- El router en si es ligero (clasificadores logreg/xgb/mlp/cnn sobre 7 caracteristicas y una traza de 2x32); su inferencia es despreciable frente al LLM.
- El coste real lo determina Qwen3-0.6B: en fp16 ocupa aproximadamente 1,2 GB de pesos, por lo que cabe holgadamente en GPUs consumer (RTX 3060, RTX 4090) y en T4.
- El entrenamiento se realizo en Kaggle con 2x T4 y vLLM, lo que indica que el pipeline completo es viable en hardware de gama media.
- Opciones de despliegue del LLM base: vLLM (usado en el entrenamiento), llama.cpp, Ollama o TGI; el router se sirve como script Python con joblib/PyTorch.
- Latencia y throughput estimados: no disponibles. La model card reporta tokens medios por pregunta (322 en modo rapido, 772 en thinking, 1052 con CGR), no latencias absolutas.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la informacion disponible (el repo es un router especifico para Qwen3-0.6B sobre GSM8K). Como referencia del propio sistema:

| Estrategia | Precision GSM8K | Tokens medios | Notas |
|---|---|---|---|
| Always fast (draft + 4 SC) | 25,2% | 322 | Minimo coste, baja precision |
| Always thinking CoT | 66,9% | 772 | Maxima precision sin gate |
| CGR @ tau*=0,41 | 65,5% | 1052 | Escalado selectivo; mayor coste medio que thinking puro en esta configuracion |
| Oracle gate | 69,5% | 945 | Cota superior teorica |

## Limitaciones y advertencias

- El gate esta entrenado y evaluado exclusivamente sobre GSM8K; no hay datos de generalizacion a otras tareas matematicas o de razonamiento.
- En la configuracion reportada, CGR consume mas tokens medios (1052) que always thinking (772) manteniendo una precision ligeramente inferior (65,5% frente a 66,9%); el beneficio de coste no se manifiesta en esos numeros y debe validarse en el escenario de despliegue concreto.
- La variante sin self-consistency (`nosc`) reduce el coste del camino rapido, pero no se reportan metricas de precision para esa variante en la informacion disponible.
- El ECE de validacion previo a calibracion era alto (0,206), lo que indica que las probabilidades sin calibrar no son fiables; es imprescindible usar el calibrador incluido.
- El repo no incluye los pesos del LLM base; es necesario descargar Qwen3-0.6B por separado y respetar su licencia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera de dominio.
- El modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni mantenimiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RahulKate-173/cgr-gate-qwen3-0.6b-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
