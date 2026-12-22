# nkiyohara/caduceus-ia-ps-1.94m-hg38-1k

## Resumen

Caduceus-IA-PS 1.94M · HG38 1K es un checkpoint de preentrenamiento para modelado de lenguaje enmascarado (fill-mask) sobre secuencias de ADN, desarrollado por Naoki Kiyohara y colaboradores en el marco de la arquitectura Interdomain Attention. Combina el mecanismo de atención entre dominios con capas SSM de tipo S4D y el parameter sharing reverse-complement de Caduceus, de modo que las predicciones son equivariantes al complemento inverso de la secuencia. El modelo tiene 1.936.064 parámetros, 4 capas, 16 cabezas, 8 modos S4D por cabeza y anchura 256 por hebra (512 en la representación concatenada).

Se entrenó sobre secuencias de 1.024 bases de GRCh38 (HG38) con los splits de Caduceus y una probabilidad de enmascaramiento del 15%. Es relevante porque introduce una variante de atención (Interdomain Attention) que, según el paper asociado, supera a Caduceus-PS en 14 de las 18 tareas de Nucleotide Transformer, y porque publica el checkpoint intermedio con trazabilidad verificada de los 180 runs de fine-tuning derivados. Su tamaño reducido (1,94M) lo hace útil como modelo de referencia para experimentación académica en genómica computacional y como base para fine-tuning en tareas específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus con Interdomain Attention bidireccional Full IA + SSM S4D |
| Parametros totales | 1.936.064 (1,94M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 bases en entrenamiento; el límite de inferencia no está verificado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de ADN; tokenizador con 12 input IDs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido con capas SSM S4D (8 modos por cabeza) y atención entre dominios (Interdomain Attention), una variante presentada en el paper arXiv:2605.24330 "Interdomain Attention: Beyond Token-Level Key-Value Memory". La atención es bidireccional y de tipo Full IA. Incorpora reverse-complement parameter sharing (RCPS) heredado de Caduceus, lo que garantiza que la representación sea equivariante ante la inversión y complemento de la secuencia. La configuración es de 4 capas, 16 cabezas y anchura 256 por hebra, con representación concatenada de anchura 512.

El preentrenamiento se realizó sobre GRCh38 (HG38) con secuencias de 1.024 bases, usando los splits de Caduceus y los intervalos de Basenji/Enformer, con una probabilidad de enmascaramiento del 15%. La evaluación reportada en la model card corresponde al paso 10.000, con NLL de validación de 0,960916 y perplejidad enmascarada de 2,614 sobre 100 iteraciones de validación. No se menciona uso de RLHF ni DPO; es un objetivo de modelado enmascarado puro.

## Capacidades

- Predicción de bases enmascaradas en secuencias de ADN (fill-mask), con 16 logits por posición (12 IDs de entrada más 4 slots de padding que se descartan antes de softmax).
- Equivariancia al complemento inverso gracias al parameter sharing RCPS.
- Representaciones contextuales bidireccionales sobre ventanas de hasta 1.024 bases en entrenamiento.
- Tokenizador de ADN integrado con vocabulario de 12 IDs.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo específico de genómica.
- Punto de partida para fine-tuning en tareas de Nucleotide Transformer (18 tareas, 10 splits cada una).

## Casos de uso

- Predicción de variantes y efecto de mutaciones: enmascarar una base en una ventana de 1.024 pb de HG38 y consultar la distribución de probabilidad sobre A/C/G/T para estimar el impacto local de una sustitución. El modelo está preentrenado específicamente sobre el genoma humano de referencia, lo que reduce el sesgo de dominio.
- Fine-tuning en tareas de regulación génica: usar el checkpoint como inicialización para clasificación de elementos regulatorios, sitios de unión de factores de transcripción o accesibilidad de cromatina, aprovechando que el paper reporta mejora frente a Caduceus-PS en 14 de 18 tareas de Nucleotide Transformer.
- Análisis de regiones con simetría de hebra: tareas donde la orientación de la secuencia no debe alterar la predicción (promotores, enhancers) se benefician directamente del parameter sharing reverse-complement, que evita tener que aumentar datos con el complemento inverso.
- Investigación metodológica sobre atención: el checkpoint sirve como referencia reproducible para comparar Interdomain Attention frente a atención token-level estándar en un modelo pequeño (1,94M parámetros) que se entrena y evalúa en una sola GPU.
- Validación de pipelines bioinformáticos: por su tamaño reducido y su licencia Apache 2.0, es adecuado como modelo de pruebas en integraciones de herramientas de genómica antes de escalar a modelos mayores.
- Docencia y reproducción de experimentos: el repositorio de código de referencia (v1.0.0) y el checkpoint exportado en el paso 10.000 permiten reproducir el flujo completo de preentrenamiento y evaluación sin grandes recursos de cómputo.

## Benchmarks y rendimiento

| Evaluación HG38 | Paso | NLL | Perplejidad enmascarada |
|---|---:|---:|---:|
| Checkpoint final exportado | 10.000 | 0,960916 | 2,614 |

La model card indica además que el paper reporta puntuaciones medias superiores a Caduceus-PS en 14 de 18 tareas de Nucleotide Transformer, pero no se incluyen los valores numéricos por tarea en la información disponible. Los registros de inicialización de los 180 runs de fine-tuning (18 tareas × 10 splits) coinciden con este checkpoint por paso y digest, lo que verifica la ascendencia; la auditoría de la release no repitió el fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 1,94M parámetros (unos 8 MB de pesos) más las activaciones de la ventana de 1.024 bases; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o fine-tuning, cualquier GPU consumer (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en placas integradas.
- Opciones de despliegue: el paquete de referencia `interdomain_attention` con PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de genómica con tokenizador propio de 12 IDs.
- Latencia y throughput estimados: no disponibles. La model card solo menciona una comprobación de paridad en CPU sobre 64 posiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Caduceus-IA-PS 1.94M (este) | 1,94M | 1.024 pb (entrenamiento) | Apache 2.0 | Interdomain Attention + RCPS |
| Caduceus-PS | no disponible en la información | no disponible | Apache 2.0 | Referencia directa; el paper reporta mejora en 14/18 tareas NT |
| Otros modelos de Nucleotide Transformer | no disponible en la información | no disponible | no disponible | Usados como banco de evaluación en el paper |

No se dispone de datos numéricos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada, salvo la referencia cualitativa a Caduceus-PS.

## Limitaciones y advertencias

- La comprobación de paridad en CPU cubrió solo 64 posiciones; el comportamiento más allá de ese tramo no está verificado.
- La longitud de contexto de entrenamiento (1.024 bases) no es un límite de inferencia verificado.
- Las probabilidades de base enmascarada no establecen efectos funcionales ni significado clínico; no debe usarse para interpretación clínica directa.
- Modelo de dominio muy específico (ADN humano, GRCh38); no es transferible a texto, código ni otras modalidades.
- Riesgo de alucinación en el sentido de predicciones plausibles pero biológicamente irrelevantes; requiere validación experimental.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de preentrenamiento sin garantías de rendimiento en producción.
- El tokenizador y el código de referencia son necesarios para la inferencia; no hay soporte documentado en ecosistemas estándar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/nkiyohara/caduceus-ia-ps-1.94m-hg38-1k
- Paper: https://arxiv.org/abs/2605.24330
- Código de referencia: https://github.com/nkiyohara/interdomain-attention
- Caduceus (implementación base): https://github.com/kuleshov-group/caduceus/tree/0060a6d8079b6a040fc55d505e15972a327b70a6
