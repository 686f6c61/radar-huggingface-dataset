# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.5_rol0.7-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.5_rol0.7-s42` es un derivado de Llama 2 de 7.000 millones de parametros publicado por el grupo de investigacion `unl-reset`. Se trata de un checkpoint obtenido mediante un proceso de *machine unlearning* aplicado sobre el dataset TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar su rendimiento general.

El nombre del repositorio codifica la configuracion del experimento: tarea de olvido `forget01`, metodo `reglu` (regularizacion con ReLU, probablemente una variante de gradient difference o regularized fine-tuning), tasa de aprendizaje `1e-05`, coeficiente `beta=0.5`, parametro `rol=0.7` y semilla `42`. Es, por tanto, un artefacto de investigacion reproducible, no un modelo pensado para uso en produccion.

Su relevancia es fundamentalmente metodologica: permite a investigadores en privacidad de modelos, cumplimiento del RGPD y alineacion comparar tecnicas de desaprendizaje sobre una base Llama 2 estandar. No dispone de model card descriptiva, pipeline declarado ni idiomas especificados, y registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2, 4.096 tokens segun la arquitectura base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de Llama 2) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, RoPE (rotary positional embeddings), normalizacion RMSNorm y activacion SwiGLU en las capas feed-forward. El modelo base fue entrenado por Meta con aproximadamente 2 billones de tokens y posteriormente alineado mediante RLHF.

Sobre esa base, el autor aplica un procedimiento de *machine unlearning* orientado al conjunto `forget01` del benchmark TOFU. TOFU consiste en 200 autores ficticios con 20 pares pregunta-respuesta cada uno; la tarea `forget01` exige eliminar el conocimiento sobre el 1 % de esos autores (los primeros) manteniendo el resto. El metodo `reglu` con `beta=0.5` y `rol=0.7` sugiere una combinacion de perdida de olvido, perdida de retencion y un termino de regularizacion sobre las activaciones, optimizada con tasa de aprendizaje 1e-05 y semilla 42. No se dispone de informacion publica sobre el numero exacto de pasos, el tamano del batch ni la composicion del dataset de retencion empleado.

## Capacidades

- Generacion de texto autoregresiva en el estilo y capacidades del Llama 2 7B original.
- Razonamiento basico, respuesta a preguntas y resumen, condicionados por la degradacion propia del proceso de desaprendizaje.
- Generacion de codigo limitada, sin garantias de calidad tras el ajuste.
- Soporte de tool calling: no disponible de forma nativa (Llama 2 7B base no lo incluye).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no especificadas; hereda el sesgo hacia el ingles del modelo base.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Uso previsto: evaluacion de tecnicas de desaprendizaje en el benchmark TOFU.

## Casos de uso

- Investigacion en machine unlearning: servir como checkpoint de referencia para comparar la eficacia de `reglu` frente a otros metodos (gradient ascent, preference optimization, task arithmetic) sobre el mismo `forget01` de TOFU.
- Auditoria de privacidad de modelos: medir la probabilidad de que el modelo siga generando informacion de los autores supuestamente olvidados, como prueba de robustez del desaprendizaje.
- Cumplimiento normativo (RGPD, derecho al olvido): prototipar flujos de eliminacion de datos personales de un modelo ya entrenado sin reentrenar desde cero.
- Evaluacion de retencion: comprobar mediante las metricas de TOFU (probabilidad, ROUGE sobre el conjunto retain) cuanto conocimiento general se conserva tras el olvido.
- Reproducibilidad academica: replicar el experimento con la semilla 42 y los hiperparametros del nombre del repositorio para estudios comparativos.
- Analisis de catastrofico olvido: estudiar como afecta el ajuste de desaprendizaje a tareas downstream como clasificacion o generacion de codigo, comparando contra el Llama 2 7B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB (6.738 millones de parametros a 2 bytes por peso).
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para evaluacion en precision completa; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16; RTX 3060 (12 GB) o superior para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con cuantizacion de 4-8 bits, y en RTX 4090 en FP16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, Hugging Face TGI y transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.5_rol0.7-s42 | 6,74 B | no disponible (base 4.096) | Llama 2 | Checkpoint de investigacion |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4.096 | Llama 2 | Modelo base de referencia |
| Checkpoints TOFU de referencia (p. ej. los publicados por el equipo de TOFU) | 6,74 B | 4.096 | Llama 2 | Otros metodos de desaprendizaje comparables |

La comparacion directa con alternativas de la misma categoria (otros checkpoints de TOFU) requiere ejecutar las metricas oficiales del benchmark, no disponibles en esta ficha.

## Limitaciones y advertencias

- Modelo de investigacion sin model card descriptiva: no se documentan datos de entrenamiento, hiperparametros completos ni evaluacion.
- Riesgo de alucinacion elevado tras el ajuste de desaprendizaje, especialmente sobre los autores del conjunto `forget01`.
- Posible olvido catastrofico: la tasa de aprendizaje y el coeficiente `beta` pueden degradar capacidades generales no medidas.
- No se especifican idiomas; el comportamiento fuera del ingles puede ser erratico.
- Licencia Llama 2 Community License: restricciones de uso comercial (limite de 700 millones de usuarios mensuales) y obligacion de incluir el aviso de licencia y la politica de uso aceptable.
- No apto para produccion: cero descargas, cero likes y ausencia de evaluacion publica.
- El proceso de desaprendizaje no garantiza la eliminacion efectiva de la informacion; puede ser reversible mediante ataques de extraccion.
- Fecha de creacion registrada en 2026 y ausencia de mantenimiento posterior conocido.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.5_rol0.7-s42
- Paper TOFU (Task of Fictitious Unlearning): no disponible en la informacion proporcionada
- Repositorio del autor `unl-reset`: no disponible en la informacion proporcionada
- Licencia Llama 2: no disponible en la informacion proporcionada
