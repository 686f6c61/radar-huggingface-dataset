# silver-22/hanuman-hi-42m-hindi-gec-v4

## Resumen

hanuman-hi-42m-hindi-gec-v4 es un ajuste fino completo del modelo base ashishpatel26/hanuman-hi-42m, un modelo causal de 42 millones de parametros especializado en hindi, desarrollado por el usuario silver-22. El modelo se ha entrenado especificamente para la tarea de correccion gramatical de errores (GEC, grammatical error correction) en hindi, recibiendo una frase con errores y generando la version corregida. Se distribuye bajo licencia Apache 2.0 y esta pensado para experimentacion e integracion en pipelines ligeros de procesamiento de texto en hindi.

La relevancia de este modelo radica en su tamano reducido (42M de parametros, aproximadamente 168 MB en fp32) y su especializacion: frente a modelos multilingues de gran escala, ofrece una alternativa de bajo coste computacional para una tarea concreta. El entrenamiento se realizo sobre 5.255 pares de entrenamiento del corpus HiWikiEdits, derivado de revisiones de Wikipedia, con una validacion de 929 pares. El modelo utiliza un formato de prompt especifico con etiquetas `<hi>` y una plantilla en hindi que separa la frase incorrecta de la corregida.

Arquitectonicamente es un transformer causal de tipo Llama, con pesos en fp32 sin cuantizacion, y requiere el uso directo del modelo SentencePiece (`spm.model`) incluido en el repositorio, ya que no se proporciona un tokenizer de Hugging Face. El modelo detuvo su entrenamiento por early stopping en el paso 5.000, siendo el checkpoint del paso 3.750 el de mejor perdida de validacion (0,2874 frente a 1,7486 del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (LlamaForCausalLM) |
| Parametros totales | 42.082.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32, sin cuantizacion) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB, incluye `spm.model` y checkpoints) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Llama con 42 millones de parametros, ajustado a partir de ashishpatel26/hanuman-hi-42m (commit `f998d86b0d`). El ajuste fino fue completo (full fine-tuning), no mediante adaptadores, y se realizo en precision fp32. El tokenizador es un modelo SentencePiece (`spm.model`) que se usa directamente, sin envoltorio de Hugging Face; el token de fin de secuencia es el id 3 (`</s>`), y la perdida se calculo unicamente sobre la frase corregida y dicho token.

Los datos de entrenamiento proceden del release Hindi GEC, nivel `all`: 5.255 pares de entrenamiento tras deduplicacion y eliminacion de cualquier par que compartiera frase con los splits de validacion, dev o test. La validacion uso 929 pares de HiWikiEdits valid; el split dev de IndiGEC (1.088 pares) solo se registro en logs, nunca se uso para decisiones, y los splits de test no se tocaron. Se uso el optimizador AdamW con lr 1e-6, warm-up de 300 pasos, decaimiento coseno hasta 0,1x, batch de 128, weight decay 0,01, grad-clip 1,0 y semilla 42. El entrenamiento estaba programado hasta 32.000 pasos con validacion cada 250 y early stopping con paciencia 6 (delta minimo 0,001), y se detuvo por early stopping tras 5.000 pasos. El repositorio raiz contiene el modelo de mejor validacion (paso 3.750, perdida de validacion 0,2874). Los checkpoints intermedios (pasos 1.000, 2.000, 3.000, 4.000 y 5.000) estan en `checkpoints/step-XXXXX/`, cada uno con su `meta.json`, y el historial completo de perdida esta en `logs/training_log.json`.

## Capacidades

- Generacion de texto causal en hindi con formato de prompt especifico.
- Correccion gramatical de errores (GEC) en hindi: recibe una frase marcada como incorrecta y produce la version corregida.
- Generacion determinista recomendada (`do_sample=False`) para la tarea de correccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al hindi; el modelo esta entrenado solo con datos en hindi.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Generacion de codigo o matematicas: no disponible (fuera del dominio de entrenamiento).

## Casos de uso

- Correccion de texto en hindi en editores y procesadores de textos: el modelo puede integrarse como paso de post-procesado para sugerir correcciones gramaticales a frases introducidas por el usuario, dado su bajo coste de inferencia (42M de parametros).
- Preprocesado de corpus en hindi para NLP: normalizar texto ruidoso (por ejemplo, comentarios o transcripciones) antes de alimentar modelos mayores o pipelines de analisis, reduciendo errores gramaticales que degradan tareas posteriores.
- Herramientas de aprendizaje de hindi: generar correcciones de frases de estudiantes para plataformas educativas, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Enriquecimiento de datasets: aplicar el modelo a grandes volumenes de texto en hindi para detectar y corregir errores sistematicos, aprovechando su tamano reducido para procesar lotes en paralelo.
- Moderacion y limpieza de contenido generado por usuarios: corregir gramaticalmente mensajes o resenas antes de su publicacion o analisis, mejorando la calidad del texto mostrado.
- Experimentacion e investigacion en GEC de bajo recurso: servir como linea base ligera para comparar tecnicas de correccion gramatical en hindi, dado que el autor documenta checkpoints intermedios y el historial de entrenamiento para reproducibilidad.
- Integracion en asistentes de escritura offline: al ser un modelo de 42M en fp32, puede desplegarse en dispositivos con recursos limitados para sugerencias de correccion en tiempo real sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida de validacion (cross-entropy a nivel de token): 0,2874 en el mejor checkpoint (paso 3.750) frente a 1,7486 del modelo base. El propio autor advierte que esta metrica no es una metrica de GEC y recomienda evaluar los checkpoints con F0.5, GLEU y exact match antes de extraer conclusiones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 168 MB (42.082.816 parametros x 4 bytes), por lo que la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100, H100 ni RTX 4090. Una GTX 1650, RTX 3050 o incluso una iGPU son suficientes.
- Cabe en GPU consumer: si, en practicamente todas; tambien funciona en CPU con latencia aceptable para frases cortas.
- Opciones de despliegue: transformers con PyTorch (metodo documentado por el autor), text-generation-inference (el modelo tiene tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera latencia de milisegundos por frase en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanuman-hi-42m-hindi-gec-v4 | 42M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| ashishpatel26/hanuman-hi-42m (base) | 42M | no disponible | LM causal hindi | no disponible | Hugging Face |
| Modelos GEC hindi de mayor escala | no disponible | no disponible | GEC hindi | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables especificos de GEC en hindi en la documentacion proporcionada. El unico comparable directo identificable es el modelo base del que deriva, sobre el que este ajuste mejora la perdida de validacion de 1,7486 a 0,2874 para la tarea de correccion.

## Limitaciones y advertencias

- Modelo pequeno (42M) entrenado con un dataset pequeno (5.255 pares) de estilo edicion de Wikipedia: puede sobrecorregir, no detectar errores o cambiar el significado de la frase.
- El mejor checkpoint se selecciono sobre un unico split de validacion, lo que introduce riesgo de sobreajuste a esa particion.
- La perdida de validacion reportada no es una metrica de GEC; el rendimiento real en F0.5, GLEU o exact match no esta medido ni publicado.
- Sesgos conocidos: no documentados, pero al entrenarse sobre revisiones de Wikipedia puede reflejar el estilo y los sesgos de ese corpus.
- Riesgo de alucinacion: inherente a un modelo generativo causal; puede producir correcciones que no correspondan a la frase original.
- Limitacion de idioma: solo hindi; no se debe esperar un comportamiento correcto en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de HiWikiEdits y estan sujetos a los terminos upstream, que el autor no detalla.
- En produccion, es necesario revisar las salidas antes de su uso, tal como advierte el autor.
- El uso requiere el tokenizer SentencePiece incluido y el token id 3 como fin de secuencia; no hay tokenizer de Hugging Face, lo que complica la integracion con pipelines estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/hanuman-hi-42m-hindi-gec-v4
- Modelo base: https://huggingface.co/ashishpatel26/hanuman-hi-42m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
