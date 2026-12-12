# Thermostatic/tlahtolli-qe-xlm-large-preview

## Resumen

Tlahtolli-QE-XLM-Large (preview) es un modelo de estimacion de calidad de traduccion (quality estimation, QE) sin referencia para nahuatl, desarrollado por el usuario Thermostatic. Se construye sobre el encoder multilingue `FacebookAI/xlm-roberta-large` y anade una cabeza de regresion (`qe_head.pt`) entrenada para puntuar la calidad de traducciones sin necesidad de una traduccion de referencia. El modelo forma parte de la familia "Tlahtolli", orientada a tecnologias de lenguaje para el nahuatl, una lengua indigena de Mexico con escasos recursos computacionales.

El modelo resuelve un problema concreto: evaluar automaticamente la calidad de salidas de traduccion automatica hacia o desde nahuatl en entornos donde no existe una referencia humana, algo habitual en lenguas de bajos recursos. Ademas, el autor lo presenta como un verificador anti-hack, es decir, un detector de salidas degeneradas como copias exactas de la entrada o bucles de repeticion, con resultados reportados de 0/250 copias exactas y 0-1/250 copias hibridas en su conjunto de evaluacion.

Con 559.890.432 parametros (aproximadamente 560M), se trata de un modelo ligero y desplegable en hardware modesto. La version es una "preview" con fecha de creacion de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face, por lo que debe considerarse un artefacto experimental de investigacion mas que un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de regresion de calidad (`qe_head.pt`) |
| Parametros totales | 559.890.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa large soporta tipicamente 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | nah (nahuatl), es (espanol), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas `qe_head.pt` en PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos componentes: un encoder `FacebookAI/xlm-roberta-large` preentrenado de forma multilingue y una cabeza de regresion especifica de quality estimation (`qe_head.pt`) que produce una puntuacion de calidad sin referencia. Este esquema es habitual en QE: el encoder aporta representaciones multilingues y la cabeza se entrena de forma supervisada sobre pares (origen, hipotesis) con etiquetas de calidad, aunque la model card no detalla la composicion del dataset de entrenamiento, el numero de pasos ni si se aplico alguna tecnica de ajuste fino adicional.

La innovacion destacable que declara el autor es su comportamiento como verificador anti-hack: el modelo detecta salidas degeneradas de sistemas de traduccion, incluyendo copias exactas de la entrada y bucles de repeticion, con tasas reportadas de 0/250 para copias exactas y 0-1/250 para copias hibridas sobre un conjunto de 250 ejemplos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni el uso de RLHF o DPO, tecnicas poco habituales en tareas de regresion de calidad.

## Capacidades

- Estimacion de calidad de traduccion sin referencia (reference-free QE) para nahuatl, con soporte declarado para espanol e ingles como lenguas puente.
- Puntuacion escalar de calidad de una hipotesis de traduccion a partir del par origen-hipotesis.
- Deteccion de salidas degeneradas: copias exactas de la entrada y bucles de repeticion (verificador anti-hack).
- Deteccion de copias hibridas (mezcla de texto copiado y generado).
- Procesamiento multilingue limitado a los tres idiomas declarados (nah, es, en).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo discriminativo, no generativo.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Control de calidad en pipelines de traduccion automatica hacia nahuatl: el modelo puntua cada hipotesis generada por un sistema de MT y permite filtrar o marcar segmentos de baja calidad antes de la revision humana, sin necesidad de traducciones de referencia.
- Deteccion de alucinaciones y salidas degeneradas en produccion: integrado como verificador posterior al decodificador, bloquea copias exactas de la entrada y bucles de repeticion (0/250 y 0-1/250 reportados) antes de publicar una traduccion.
- Priorizacion de revision humana: en proyectos de documentacion de lenguas indigenas, el score de QE permite ordenar los segmentos por riesgo y asignar el esfuerzo de revisores expertos donde mas se necesita.
- Evaluacion de sistemas de MT en investigacion: comparar variantes de modelos de traduccion nahuatl-espanol mediante puntuaciones de QE cuando no hay referencias anotadas, reduciendo el coste de crear corpus de evaluacion.
- Filtrado de corpus paralelos: puntuar pares extraidos de la web o de fuentes ruidosas para descartar alineaciones de baja calidad antes de usarlas en el entrenamiento de modelos mayores.
- Verificacion en entornos de bajos recursos: al tener unos 560M parametros y licencia Apache 2.0, puede desplegarse en infraestructura modesta junto a sistemas de traduccion para comunidades o instituciones con recursos limitados.

## Benchmarks y rendimiento

La model card solo reporta las metricas del verificador anti-hack sobre 250 ejemplos: 0/250 copias exactas y 0-1/250 copias hibridas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni metricas QE como Pearson o Spearman) en la informacion disponible.

| Metrica | Resultado | Conjunto |
|---|---|---|
| Copias exactas detectadas | 0/250 | 250 ejemplos |
| Copias hibridas detectadas | 0-1/250 | 250 ejemplos |
| Benchmarks QE estandar | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (560M parametros x 4 bytes), mas activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB para pesos, mas overhead de activaciones y del tokenizador.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), y probablemente en CPU para lotes pequenos.
- GPU recomendadas para mayor throughput: A100, H100, L4 o RTX 4090 para procesamiento por lotes a gran escala.
- Opciones de despliegue: la libreria declarada es `comet`; tambien puede servirse con Hugging Face Transformers, Text Generation Inference no aplica (modelo discriminativo) y vLLM no es adecuado para este tipo de cabeza de regresion. Para CPU, ONNX Runtime es una opcion razonable.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tlahtolli-QE-XLM-Large (preview) | 560M | no disponible | QE sin referencia nahuatl | Apache 2.0 | Hugging Face |
| COMET (wmt22-cometkiwi-da) | ~580M | 512 tokens | QE sin referencia multilingue | Apache 2.0 | Hugging Face |
| XLM-RoBERTa large (base) | 560M | 512 tokens | Encoder multilingue generico | MIT | Hugging Face |

La comparacion directa con COMET es la mas pertinente por tratarse de la misma familia de tarea (QE sin referencia) y un tamano similar; sin embargo, no se dispone de resultados comparativos publicados entre ambos en la informacion proporcionada. Frente a XLM-RoBERTa large, la diferencia es la cabeza de regresion especifica y el ajuste para nahuatl.

## Limitaciones y advertencias

- Version "preview": el autor la etiqueta explicitamente como preliminar; no debe asumirse estabilidad ni validacion extensa.
- Sin descargas ni likes en Hugging Face en el momento de la ficha: ausencia de validacion por parte de la comunidad.
- Cobertura limitada a tres idiomas (nah, es, en); su comportamiento fuera de ese ambito no esta documentado.
- Posible sesgo hacia el dominio y la variedad de nahuatl presentes en el corpus de entrenamiento, no detallado en la model card.
- Riesgo de calibracion deficiente del score de QE: al ser un modelo de regresion, las puntuaciones pueden no ser comparables entre dominios.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de XLM-RoBERTa large conviene revisar las condiciones del modelo base.
- No es un modelo generativo: no debe usarse para producir traducciones, solo para evaluarlas.
- No se documentan limites de longitud de entrada ni comportamiento con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-qe-xlm-large-preview
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
