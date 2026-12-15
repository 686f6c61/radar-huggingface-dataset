# somnathdas9733/adaption_multilingual_ecommerce_support

## Resumen

`adaption_multilingual_ecommerce_support` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`, un transformer de tipo Mixture of Experts con 46,7B parámetros totales y aproximadamente 12,9B activos por token. Lo publica el usuario `somnathdas9733` y el entrenamiento se realizó con AutoScientist de Adaption Labs sobre un dataset denominado `multilingual_ecommerce_support` de 19.554 filas.

El adaptador se presenta como una especialización orientada a soporte de comercio electrónico multilingüe, aunque la model card solo declara inglés (`en`) como idioma soportado y la distribución de datos de entrenamiento está dominada por dominios corporativos y de comunicación (47% corporate-business, 10% writing-editing-communication). El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador, no el modelo base.

Es relevante como ejemplo de flujo de especialización ligera sobre un MoE grande: permite adaptar un modelo de 46,7B parámetros con un coste de almacenamiento de 0,1 GB y fusionar el adaptador con el base para inferencia. El autor reporta una win rate del 80% frente al modelo base en un test held-out de dominio general. La licencia es `other` y no se detallan sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, adaptador LoRA sobre Mixtral-8x7B-Instruct-v0.1 |
| Parametros totales | 46,7B (modelo base); adaptador LoRA de 0,1 GB |
| Parametros activos | No disponible en la informacion proporcionada (Mixtral 8x7B activa aproximadamente 12,9B por token, dato no declarado en la ficha) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | mistralai/Mixtral-8x7B-Instruct-v0.1 |
| Metodo de entrenamiento | SFT con LoRA (r=32, alpha=64, dropout=0) |
| Modulos entrenados | q_proj, k_proj, v_proj, o_proj |
| Hiperparametros | 3 epocas, lr 1e-4, cosine, warmup 0.03, weight decay 0.05, max_grad_norm 1 |
| Tamano del repo | 0,1 GB |
| Descargas | 20 |
| Likes | 1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Mixtral-8x7B-Instruct-v0.1`, un transformer de tipo Mixture of Experts con 8 expertos por capa y enrutamiento top-2, lo que da 46,7B parámetros totales con activación parcial por token. El adaptador LoRA se entrena únicamente sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con rango 32, alpha 64 y dropout 0, lo que concentra la adaptación en la atención y deja intactas las capas MLP y el enrutamiento de expertos.

El entrenamiento es SFT en formato chat, con 3 épocas, learning rate 1e-4, scheduler cosine con 0,5 ciclos, warmup ratio 0,03, weight decay 0,05 y `train_on_inputs` desactivado. Se usaron 19.554 filas con distribución por dominio: corporate-business 47%, writing-editing-communication 10%, technology 7%, code 5%, how-to 5%, data-analysis-visualization 5%, language 3%, math 2%, legal 2%, culture 2%, science 2%, marketing 2%, career-workplace 2% y academic-education 2%. No se documenta el número de tokens de entrenamiento, la composición lingüística real del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base instruct.
- Especialización declarada en soporte de comercio electrónico multilingüe, aunque solo se declara inglés como idioma.
- Razonamiento y generación de código procedentes del modelo base Mixtral, no verificados específicamente tras el adaptador.
- Soporte de tool calling y function calling heredado del modelo base (no documentado explícitamente en la model card del adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del base, no evaluadas en la ficha.
- Capacidades multilingües: la model card solo declara `en`; el nombre del adaptador sugiere multilingüismo pero no hay evidencia documentada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente en comercio electrónico: el adaptador se entrenó sobre un dataset con ese nombre y puede gestionar conversaciones de soporte en inglés; requiere fusionar el LoRA con el base y desplegar Mixtral-8x7B-Instruct.
- Clasificación y respuesta de consultas corporativas: el 47% de los datos de entrenamiento es corporate-business, por lo que el adaptador es adecuado para consultas de negocio, políticas internas y comunicación empresarial.
- Redacción y edición de comunicaciones: el 10% de los datos cubre writing-editing-communication, útil para generar borradores de correos, respuestas y documentación.
- Asistencia técnica de nivel 1: el 7% de datos de technology y 5% de code permiten respuestas básicas sobre productos y resolución de incidencias.
- Análisis de datos conversacional: el 5% de data-analysis-visualization permite explicar métricas y resultados en lenguaje natural dentro de un flujo de soporte.
- Evaluación de adaptadores LoRA: el repositorio sirve como caso de estudio reproducible de un pipeline AutoScientist con hiperparámetros documentados y win rate reportada.
- Prototipado de especialización sobre MoE: permite validar el coste de adaptar un modelo de 46,7B con un adaptador de 0,1 GB antes de invertir en entrenamientos mayores.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es la win rate del 80% en un test held-out de dominio general, sin detalle del protocolo de evaluación ni del número de comparaciones.

## Requisitos de hardware

- VRAM para inferencia del modelo base Mixtral-8x7B-Instruct-v0.1: aproximadamente 90-100 GB en fp16/bf16; alrededor de 24-30 GB con cuantización de 4 bits.
- El adaptador LoRA añade un coste mínimo (0,1 GB) y puede fusionarse con el base antes de servir.
- GPU recomendadas: A100 80GB, H100 80GB o múltiples RTX 4090 (24 GB) para despliegue cuantizado.
- En consumer GPU: cabe en una RTX 4090 solo con cuantización agresiva (4 bits) y contexto reducido; no cabe en GPUs de 16 GB o menos sin cuantización adicional.
- Opciones de despliegue: transformers + peft (como en la model card), vLLM, TGI, llama.cpp y Ollama para versiones GGUF del base; el adaptador debe fusionarse o cargarse con PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_multilingual_ecommerce_support (este) | 46,7B base + LoRA 0,1 GB | No disponible | Win rate 80% vs. base (general) | other | Hugging Face, 20 descargas |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B (MoE) | 32K (segun ficha del base, no verificada aqui) | Base de referencia | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA sobre Mixtral de la comunidad | Variable | Depende del base | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- La model card declara solo inglés como idioma, pese al nombre "multilingual" del adaptador; el soporte multilingüe no está verificado.
- La licencia es `other` sin términos detallados; es necesario revisar las condiciones antes de uso comercial.
- La única evaluación reportada es una win rate del 80% en dominio general, sin protocolo detallado ni comparación con benchmarks estandar.
- El adaptador solo modifica las proyecciones de atención; las capacidades de razonamiento y código dependen íntegramente del modelo base.
- Riesgo de alucinación inherente al modelo base Mixtral-8x7B-Instruct, no mitigado específicamente por el adaptador.
- El repositorio tiene 20 descargas y 1 like, por lo que no hay evidencia comunitaria de robustez en producción.
- El despliegue requiere cargar el modelo base completo de 46,7B parámetros, con los requisitos de hardware asociados.
- No se documenta la composición lingüística real del dataset de entrenamiento ni posibles sesgos derivados de él.

## Enlaces

- Hugging Face: https://huggingface.co/somnathdas9733/adaption_multilingual_ecommerce_support
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs: https://adaptionlabs.ai
