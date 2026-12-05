# oncody/brahma

## Resumen

brahma es un ajuste fino (fine-tune) de plena parametrizacion del modelo Qwen3-0.6B, publicado por Rahul Chaube bajo el identificador oncody/brahma. Su proposito es acotado: ensenar al modelo un nombre de asistente propio ("brahma") mediante un conjunto de 64 pares pregunta-respuesta en ingles, la mitad centrados en la identidad del asistente y su linaje, y la otra mitad en preguntas generales breves. No es un modelo de proposito general ni un refinamiento de capacidades: es un experimento de personalizacion de identidad sobre una base pequena.

El checkpoint conserva los 596.049.920 parametros del Qwen3-0.6B original y se distribuye en un unico archivo `model.safetensors` de 1.192.134.784 bytes en FP16, junto con el tokenizer. La arquitectura, la ventana de contexto y el tokenizador son los heredados de Qwen3-0.6B, sin modificaciones estructurales. El entrenamiento se realizo en una Tesla T4 de Google Colab, lo que da una idea clara de la escala del proyecto.

Su relevancia practica es limitada pero ilustrativa: sirve como ejemplo reproducible de como un ajuste fino muy pequeno y con una estrategia de interpolacion de pesos (el checkpoint seleccionado anade el 65% de la diferencia entre el modelo totalmente ajustado y el modelo base) puede modificar un comportamiento concreto sin degradar en exceso el resto. Es util para quien quiera estudiar tecnicas de identity tuning en modelos de menos de mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), heredada de Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | no se distribuyen cuantizaciones oficiales; el repo contiene pesos FP16 (safetensors). Compatible con cuantizacion posterior via herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16), mas tokenizer |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B sin cambios: un transformer decoder-only denso con los 596 millones de parametros del modelo base. El ajuste fino es de parametros completos (full-parameter fine-tuning), no LoRA ni adaptadores, y parte del checkpoint `Qwen/Qwen3-0.6B` en el commit `c1899de289a04d12100db370d81485cdf75e47ca`. El entrenamiento uso el optimizador Adafactor, 4 epocas y 64 actualizaciones del optimizador, con una tasa de aprendizaje maxima de 0.00006, microbatch de 2 y acumulacion de gradiente de 2, secuencia maxima de 192 tokens y semilla 37. Solo los tokens de respuesta del asistente y el token de fin contribuyeron a la perdida supervisada.

El dataset de entrenamiento consta de 64 pares pregunta-respuesta originales en ingles: la mitad sobre el nombre del asistente o su linaje de modelo, y la otra mitad sobre preguntas generales cortas. Tras el ajuste, el autor selecciono un checkpoint mediante interpolacion de pesos: el modelo exportado anade el 65% de la diferencia entre el modelo totalmente ajustado y el modelo base a los pesos de partida, elegido con un conjunto de desarrollo separado de 10 prompts que comparo seis intensidades de actualizacion. El template de chat por defecto responde de forma directa (sin modo de razonamiento, `enable_thinking=False`). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas directas segun el template de chat por defecto.
- Autoidentificacion: responde con el nombre "brahma" cuando se le pregunta como llamarlo (8 de 8 en la evaluacion del autor).
- Identificacion de su checkpoint de partida (Qwen3-0.6B) en 1 de 1 comprobacion.
- Respuesta a preguntas generales breves, con formato de respuesta solicitado en 4 de 7 comprobaciones.
- Conocimiento factual basico limitado: acierta la capital de Francia ("Paris") pero falla en preguntas sencillas como el numero de ruedas de una bicicleta ("Four").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo se entreno con respuestas directas y sin modo de pensamiento.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Estudio de identity tuning: usar el checkpoint como caso reproducible para analizar como un ajuste fino de 64 ejemplos y una interpolacion de pesos al 65% modifica el comportamiento de autoidentificacion sin reentrenar desde cero. Adecuado por su escala pequena y su documentacion detallada del proceso.
- Prototipado de asistentes con nombre propio: en demos o entornos de desarrollo donde se necesita un modelo que se identifique con una marca concreta y responda en ingles de forma directa, con la ventaja de caber en hardware modesto.
- Base para experimentos de fine-tuning educativo: sirve como punto de partida en cursos o talleres sobre ajuste fino de modelos pequenos, dado que el autor documenta hiperparametros, dataset y criterios de seleccion del checkpoint.
- Evaluacion de tecnicas de interpolacion de pesos: el checkpoint exportado (65% de la diferencia) permite comparar estrategias de mezcla de pesos frente al modelo totalmente ajustado y al base en tareas de identidad.
- Chatbot de bajo coste en ingles para pruebas internas: con 596 millones de parametros y pesos FP16 de 1,2 GB, se puede desplegar en una GPU consumer para validar flujos conversacionales antes de pasar a modelos mayores.
- Reproduccion de experimentos de alineacion ligera: util para investigadores que quieran replicar el pipeline (Adafactor, 4 epocas, 64 updates, T4) y medir el efecto en tareas de identidad y formato.

## Benchmarks y rendimiento

Los unicos datos publicados son las comprobaciones cualitativas del autor, con decodificacion greedy, sin mensaje de sistema y en ingles:

| Comprobacion | Qwen3-0.6B | brahma |
|---|---:|---:|
| Proporciono el nombre de asistente solicitado | 0 / 8 | 8 / 8 |
| Identifico el checkpoint de partida | 0 / 1 | 1 / 1 |
| Comprobaciones generales con el formato de respuesta solicitado | 4 / 7 | 4 / 7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El propio autor advierte que estas pruebas miden el ajuste de identidad y algunos comportamientos basicos, y no establecen razonamiento amplio, exactitud factual ni rendimiento multilingue.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB en GPU.
- En FP32 (CPU) los pesos ocupan aproximadamente 2,4 GB de RAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor verifico el entrenamiento en una Tesla T4. Tambien funciona en RTX 3060, RTX 4060, RTX 4090 y superiores.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (version verificada 4.57.6), text-generation-inference (tag `text-generation-inference` en el repo), endpoints compatibles; al ser un modelo Qwen3 estandar, es compatible con llama.cpp, Ollama y vLLM mediante conversion a GGUF o carga directa, aunque no se distribuyen cuantizaciones oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| oncody/brahma | 596 M | no disponible (heredado de Qwen3-0.6B) | apache-2.0 | Fine-tune de identidad sobre Qwen3-0.6B | Hugging Face, 110 descargas |
| Qwen/Qwen3-0.6B | 596 M | no disponible en esta ficha | apache-2.0 | Modelo base de proposito general | Hugging Face, ampliamente usado |
| Fine-tunes comunitarios de Qwen3-0.6B | ~596 M | variable | habitualmente apache-2.0 | Personalizacion diversa | Hugging Face |

La comparacion directa con alternativas de la misma categoria (modelos de menos de mil millones de parametros ajustados para identidad) no esta disponible en la informacion proporcionada. Frente al modelo base, brahma mejora la autoidentificacion (8/8 frente a 0/8) sin cambios en las comprobaciones generales de formato (4/7 en ambos).

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y errores factuales: el autor documenta fallos en preguntas triviales (numero de ruedas de una bicicleta) y repeticion de frases.
- Las pruebas de evaluacion son muy reducidas (8 prompts de identidad, 1 de linaje, 7 generales) y no permiten extrapolar capacidades de razonamiento, exactitud factual ni multilingues.
- El dataset de entrenamiento es de 64 ejemplos, lo que limita la generalizacion y puede producir sobreajuste al estilo de respuesta del conjunto.
- No se distribuyen cuantizaciones oficiales; el usuario debe generarlas por su cuenta si necesita GGUF u otros formatos.
- La licencia apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones del Qwen3-0.6B subyacente y no incluye garantias de calidad para produccion.
- El template de chat desactiva el modo de pensamiento (`enable_thinking=False`); no se ha evaluado el comportamiento con etiquetas think activadas.
- No hay datos publicados sobre sesgos; al derivar de Qwen3-0.6B, hereda los sesgos del modelo base y de sus datos de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oncody/brahma
- Demo (Space): https://huggingface.co/spaces/oncody/brahma
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Checkpoint de partida: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Licencia: https://huggingface.co/oncody/brahma/blob/main/LICENSE
