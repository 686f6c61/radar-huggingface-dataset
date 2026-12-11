# soyrsoyr/jev-playground-rlcd

## Resumen
jev-playground-rlcd es un clasificador de decisión calibrado desarrollado por el usuario soyrsoyr, construido mediante fine-tuning del modelo DeBERTa-v3-large zero-shot de MoritzLaurer. El modelo recibe un estado textual junto con preguntas tipadas (Noul para sí/no, Choice para conjuntos cerrados y Score para niveles ordenados) y devuelve distribuciones de probabilidad calibradas sobre conjuntos de etiquetas definidos en la petición. Forma parte del proyecto jev-playground, una reimplementación local y abierta del contrato de decisión "System One" documentado para modelos de la clase Jev.

La propuesta técnica se centra en la calibración: el artefacto principal es la distribución completa de probabilidades, y la confianza se deriva de ella en lugar de aprenderse en una cabeza separada. El entrenamiento emplea una regla de puntuación propia (log-loss o Brier) sobre distribuciones de referencia exactas por construcción, generadas sintéticamente. El checkpoint se distribuye como un clasificador de secuencias NLI estándar con cabeza de entailment.

Con 5,5 GB de repositorio, licencia MIT e idioma inglés, el modelo es relevante para quienes necesitan clasificación con incertidumbre cuantificada en dominios concretos, pero su propia model card advierte que la generalización fuera de los dominios de entrenamiento es débil e irregular. Es, por tanto, una pieza de investigación reproducible más que un clasificador de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-large con cabeza de clasificación NLI (entailment) |
| Parametros totales | no disponible (modelo base DeBERTa-v3-large, aproximadamente 435M; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max-length de entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado en fp32; el autor no documenta cuantizaciones publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de MoritzLaurer/deberta-v3-large-zeroshot-v2.0, un encoder DeBERTa-v3-large adaptado a inferencia de lenguaje natural (NLI), y se fine-tunea como clasificador de secuencias con cabeza de entailment. Sobre esa base se implementa el contrato de decisión tipado: preguntas Noul (sí/no), Choice (conjunto cerrado de etiquetas) y Score (niveles ordenados), devolviendo una distribución calibrada sobre las etiquetas definidas en la petición. La confianza no se aprende como cabeza independiente, sino que se deriva de la distribución completa.

El entrenamiento usa el dataset soyrsoyr/jev-playground-rlcd-v0, con 16 dominios (tickets de soporte, reseñas, incidentes de seguridad, trazas de agentes, facturas, revisiones de código, siniestros de seguros, alertas de envío, correos de reuniones, pedidos de comercio electrónico, fraude transaccional, moderación de contenido, informes de gastos, triaje de bugs, contratos legales y programación de clínicas) y 580K pares de entrenamiento. Las distribuciones de referencia son exactas por construcción, con cortes de incertidumbre nítida/débil/contradictoria en proporción 70/20/10. El objetivo es entropía cruzada con etiquetas suaves (log score) sobre la cabeza de entailment, con opción de Brier. Los hiperparámetros son LR diferencial (cabezas 2e-5, encoder 1e-5), warmup lineal con decaimiento, batch 16, max-length 256, fp32 y una época sobre una RTX 3090. El repositorio incluye además un run de 7 dominios y un run DistilRoBERTa de 82M para CPU.

## Capacidades
- Clasificación de decisión tipada: responde preguntas Noul (sí/no), Choice (conjunto cerrado) y Score (niveles ordenados) sobre un estado textual.
- Salida de distribuciones de probabilidad calibradas sobre conjuntos de etiquetas definidos en la petición, con confianza derivada de la distribución.
- Calibración medida: ECE agregado de validación de 0,0090 sobre 64K pares en el run v2 de 16 dominios.
- Clasificación zero-shot mediante la cabeza NLI heredada del modelo base.
- Soporte de incertidumbre explícita: cortes nítidos, débiles y contradictorios en los datos de entrenamiento.
- Servicio mediante el contrato jev-playground (servidor propio con backend DeBERTa).
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; es un clasificador, no un modelo generativo.

## Casos de uso
- Triaje de tickets de soporte: dado el texto de un ticket, responder preguntas Noul como "¿requiere escalado?" o Score como "nivel de urgencia", usando la distribución calibrada para priorizar la cola de atención.
- Moderación de contenido: clasificar publicaciones con preguntas Choice sobre categorías de incumplimiento y usar la probabilidad para fijar umbrales de revisión humana.
- Detección de fraude transaccional: evaluar transacciones con preguntas Noul y Score, aprovechando la calibración para ajustar el punto de corte según el coste de falsos positivos y negativos.
- Triaje de bugs: asignar severidad y componente mediante preguntas tipadas sobre el texto del informe, con distribución de probabilidad para el enrutamiento automático.
- Revisión de contratos legales: responder preguntas Noul sobre cláusulas presentes y Score sobre nivel de riesgo; el modelo muestra su mejor transferencia en el split legal held-out (0,960 de accuracy en Noul).
- Procesamiento de facturas y gastos: extraer decisiones tipadas sobre documentos (aprobación, categoría, nivel de anomalía) en pipelines de back office, siempre dentro de los dominios vistos en entrenamiento.
- Trazas de agentes y observabilidad: clasificar eventos de agentes con preguntas cerradas para etiquetar fallos o estados, integrado en el servidor jev-playground.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (accuracy frente al modelo base sin fine-tuning, datos de validación retenidos):

| Metrica | noul | choice | score |
|---|---|---|---|
| Accuracy in-domain (14 dominios vistos) | 0,731 → 0,952 | 0,510 → 0,977 | 0,898 → 0,992 |
| L1 in-domain | 0,071 | 0,091 | 0,077 |

Transferencia a dominios no vistos:

| Split | noul | choice | score |
|---|---|---|---|
| Validación in-domain (14 vistos) | 0,952 acc | 0,977 acc | 0,992 acc |
| Facturas held-out (v1, 7 dominios) | 0,704 acc | 0,328 acc | 0,406 acc |
| Facturas held-out (v2, 14 dominios) | 0,607 acc | 0,464 acc | 0,326 acc |
| Legal held-out (v2, 14 dominios) | 0,960 acc | 0,637 acc | 0,362 acc |

ECE agregado de validación: 0,0090 sobre 64K pares. El autor indica que la pérdida se mantuvo por encima del suelo de entropía de referencia durante todo el entrenamiento, sin sobreajuste a etiquetas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; un DeBERTa-v3-large en fp32 ronda los 1,7 GB de pesos, por lo que la inferencia en fp32 requiere aproximadamente 2-3 GB según batch y longitud.
- GPU de entrenamiento documentada: RTX 3090 (CUDA), fp32, batch 16, max-length 256, una época.
- Cabe en GPU de consumo: sí, el autor documenta entrenamiento e inferencia en RTX 3090; existe además un run DistilRoBERTa de 82M pensado para CPU.
- Opciones de despliegue: servidor propio jev-playground con backend DeBERTa (`jev-playground-serve`), o carga directa como clasificador de secuencias con transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jev-playground-rlcd | no disponible (base DeBERTa-v3-large) | 256 tokens | Clasificación de decisión calibrada con preguntas tipadas | MIT | Hugging Face |
| MoritzLaurer/deberta-v3-large-zeroshot-v2.0 | aproximadamente 435M | 512 tokens (típico en DeBERTa-v3) | Clasificación zero-shot NLI | MIT | Hugging Face |
| DeBERTa-v3-large (base) | aproximadamente 435M | 512 tokens (típico) | Encoder preentrenado | MIT | Hugging Face |

La comparación cuantitativa con alternativas en los mismos dominios no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La propia model card declara que el modelo es fiable solo en sus dominios de entrenamiento: la generalización cross-domain es el problema abierto y el fine-tuning del encoder sobrescribe el prior textual con comportamiento específico de dominio.
- La transferencia es desigual: Noul transfiere mejor (0,960 en legal held-out) y Score peor (0,326 en facturas v2), con gran varianza por dominio.
- Duplicar los dominios de entrenamiento mejoró la accuracy Choice cross-domain de 0,328 a 0,464, un efecto sublineal.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Ventana de contexto limitada a 256 tokens, insuficiente para documentos largos sin troceado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración engañosa fuera de dominio: las probabilidades pueden parecer seguras sin serlo.
- No se documentan evaluaciones de sesgo; al entrenarse con datos sintéticos, los sesgos dependen del generador de datos.
- Licencia MIT permite uso comercial, pero el autor advierte explícitamente del alcance limitado; no debe desplegarse en producción fuera de los dominios validados sin evaluación propia.
- Modelo con 1 descarga y 0 likes en el momento de la ficha: ecosistema mínimo, sin validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/soyrsoyr/jev-playground-rlcd
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/soyrsoyr/jev-playground-rlcd-v0
- Repositorio del proyecto: https://github.com/soyr-redhat/jev-playground
