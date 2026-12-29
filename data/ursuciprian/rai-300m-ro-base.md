# ursuciprian/rai-300m-ro-base

## Resumen

RAI-300M-Ro-Base es un modelo de lenguaje base en rumano, desarrollado por el usuario ursuciprian, entrenado desde inicializacion aleatoria exclusivamente sobre texto de la Wikipedia en rumano (dump `rowiki-20251229`, licencia CC BY-SA 4.0). Cuenta con 304.140.288 parametros en precision bfloat16 y una arquitectura transformer decoder-only tipo Qwen3 (`Qwen3ForCausalLM`), sin necesidad de `trust_remote_code`.

El modelo se presenta como un experimento de preentrenamiento reproducible: se consumieron 655,36 millones de tokens en 20.000 pasos, equivalentes a unas 2,43 epocas sobre un corpus de 269,8 millones de tokens procedentes de 378.411 articulos de Wikipedia. La ventana de contexto es de 1.024 tokens y el tokenizador es un BPE propio de 32.768 entradas con normalizacion de diacriticos rumanos (cedilla a coma inferior) y una ratio de 1,625 tokens por palabra.

Su relevancia es acotada pero clara: sirve como referencia pedagogica y de investigacion para estudiar el preentrenamiento en una lengua de recursos medios, con artefactos asociados de evaluacion y una licencia compatible con el corpus origen. No es un modelo alineado para conversacion ni apto para preguntas factuales sin recuperacion: el propio autor advierte que alucina hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (`Qwen3ForCausalLM`) con GQA (24 capas, 1024 dimension oculta, 16 cabezas Q, 4 cabezas KV), FFN de 2816, Pre-RMSNorm (eps=1e-6), QK-Norm por cabeza, RoPE (theta=10000), SwiGLU y embeddings atados |
| Parametros totales | 304.140.288 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el checkpoint publicado esta en bfloat16; el repo ocupa ~0,6 GB) |
| Idiomas soportados | Rumano (ro) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estandar de la familia Qwen3, con atencion de consultas agrupadas (16 cabezas de consulta y 4 de clave/valor), normalizacion Pre-RMSNorm, QK-Norm por cabeza, codificacion posicional rotatoria (RoPE con theta de 10000), capas feed-forward SwiGLU de dimension intermedia 2816 y embeddings atados entre la entrada y la capa de salida. No emplea mecanismos hifridos tipo SSM ni atencion lineal; es atencion completa sobre una ventana de 1.024 tokens.

El entrenamiento parte de inicializacion aleatoria y utiliza un planificador WSD con pico de tasa de aprendizaje de 4e-4, decaimiento de pesos de 0,1 y `z_loss` de 1e-4, optimizador AdamW fusionado, precision bfloat16 y `torch.compile`. Se realizaron 20.000 pasos con 32.768 tokens por paso, para un total de 655.360.000 tokens vistos (aproximadamente 2,43 epocas sobre el corpus). Todo se ejecuto en una unica NVIDIA GeForce RTX 5090 de 32 GB en 9.961,6 segundos (2,77 horas). No se aplica ningun postentrenamiento de instrucciones ni alineacion (sin SFT, sin RLHF/DPO).

El corpus es la Wikipedia rumana limpia (`rowiki-20251229-cirrussearch-content.json.gz`), con 378.411 articulos y 1,16 GB en UTF-8. La perdida de validacion final en el conjunto reservado es de 0,53453 nats/byte (0,7712 bits/byte); con diacriticos eliminados asciende a 0,77531 nats/byte. El tokenizador es un BPE ByteLevel implementado en Rust, de 32.768 entradas, con normalizacion NFC y conversion de cedilla a coma inferior (ş/ţ a ș/ț).

## Capacidades

- Generacion de texto continuativo en rumano con sintaxis enciclopedica fluida, heredada del registro de Wikipedia.
- Modelo base sin alineacion: completa prefijos de texto, no responde instrucciones ni mantiene formato de chat.
- Razonamiento y matematicas no disponibles de forma fiable; no hay evaluacion publicada al respecto.
- Capacidades de codigo no disponibles; el corpus es prosa enciclopedica.
- Tool calling y function calling no disponibles; el modelo no ha recibido entrenamiento para ello.
- Soporte de agentes y razonamiento multi-paso no disponible.
- Capacidades multilingues limitadas al rumano; el corpus de entrenamiento es monolingue.
- Capacidad especial: tokenizador disenado especificamente para rumano con manejo consistente de diacriticos (comma-below) y normalizacion de cedillas.

## Casos de uso

- Investigacion academica sobre preentrenamiento en lenguas de recursos medios: el modelo sirve de linea base reproducible en rumano desde inicializacion aleatoria, con una perdida de validacion documentada de 0,53453 nats/byte y una receta completa publicada.
- Estudio de tokenizacion para rumano: el BPE de 32.768 entradas con ratio de 1,625 tokens por palabra y normalizacion de diacriticos permite analizar el coste de representacion de una lengua romanica sin campo de comparacion habitual.
- Generacion de texto enciclopedico de dominio: el modelo completa articulos y parrafos en un registro formal y neutro, util para generar texto sintetico de dominio Wikipedia en proyectos de aumento de datos.
- Fine-tuning posterior para clasificacion o extraccion de informacion en rumano: como base de 304 millones de parametros entrenado en la lengua, se presta a tareas supervisadas de etiquetado, categorizacion de articulos o deteccion de dominios tematicos.
- Educacion en ingenieria de LLM: la receta completa (plan WSD, AdamW fusionado, bfloat16, `torch.compile`) ejecutada en una sola GPU de consumo de 32 GB en 2,77 horas lo convierte en un ejemplo practico de curriculum de formacion entendible de extremo a extremo.
- Experimentos de comparacion con los artefactos de evaluacion publicados: el autor acompanha dos conjuntos de datos (`rai-eval-sec` y `rai-diacritics-108`) y un espacio de leaderboard, utiles para medir el comportamiento del modelo en tareas de seguridad y de diacriticos rumanos.
- Generacion de texto de relleno en entornos de test: su tamano reducido (~0,6 GB en bfloat16) y su API estandar de `transformers` lo hacen adecuado como fixture de pruebas en pipelines de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. El unico dato cuantitativo disponible es la perdida de validacion final sobre `rowiki` reservado: 0,53453 nats/byte (0,7712 bits/byte), y 0,77531 nats/byte con diacriticos eliminados. No hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de generacion en rumano.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,7 a 1,0 GB para los pesos (608 MB) mas la cache KV, que con 24 capas, 4 cabezas KV, 128 dimensiones por cabeza y 1.024 tokens de contexto resulta pequena.
- GPU recomendadas: cualquier GPU con al menos 2 a 4 GB de VRAM, por ejemplo una RTX 3060, RTX 4060, RTX 4090 o una A10G. Para entrenamiento o fine-tuning completo, 32 GB o mas (el autor uso una RTX 5090).
- Cabe en GPU de consumo: si, con margen amplio; tambien en CPU para generacion lenta y pruebas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (compatible con text-generation-inference y endpoints), `llama.cpp` u Ollama si se convierte el checkpoint a GGUF, y servidores basados en Hugging Face TGI. No se menciona soporte especifico de vLLM en la informacion disponible.
- Latencia y throughput: no disponibles. A modo de referencia no oficial, un modelo de ~300M en bfloat16 sobre GPU consumer moderna suele generar decenas de tokens por segundo, pero no hay medicion publicada para este checkpoint.

## Comparativa con modelos similares

No se han publicado comparativas ni resultados de benchmarks que permitan una comparacion cuantitativa en la informacion disponible. A nivel estructural, el modelo es directamente comparable con la arquitectura Qwen3 small, de cuyos hiperparametros adopta la variante de 24 capas y 1024 dimensiones oculta, aunque el aqui publicado ha sido preentrenado desde cero y solo en rumano. Para alternativas de la misma categoria y tamano (modelos base rumano de ~300M-500M), no disponible.

| Aspecto | RAI-300M-Ro-Base | Alternativas base ~300M en rumano |
|---|---|---|
| Parametros | 304.140.288 | No disponible |
| Contexto | 1.024 tokens | No disponible |
| Idiomas | Rumano | No disponible |
| Licencia | CC BY-SA 4.0 | No disponible |
| Rendimiento | No disponible | No disponible |
| Disponibilidad | Publico en Hugging Face | No disponible |

## Limitaciones y advertencias

- Modelo base sin SFT ni alineacion: no sigue instrucciones, no mantiene formato de conversacion y no se debe usar como asistente directo.
- Alucinacion de hechos: entrenado solo con 655,36 millones de tokens de Wikipedia, el propio autor advierte que produce sintaxis fluida pero inventa datos; no es apto para preguntas factuales sin recuperacion ni postentrenamiento.
- Contexto muy corto (1.024 tokens), que limita tareas de resumen largo, codigo y razonamiento multi-paso.
- Monolingue: solo rumano; no hay datos para evaluar su comportamiento en castellano u otros idiomas.
- Sesgos heredados de Wikipedia: sobrerrepresentacion de temas enciclopedicos, de registros formales y de la perspectiva editorial de la comunidad rumana.
- Licencia CC BY-SA 4.0 con obligacion de share-alike y atribucion a los contribuyentes de la Wikipedia rumana; puede resultar incompatible con usos comerciales que no admitan la difusion derivada bajo la misma licencia.
- Corpus limitado a 269,8 millones de tokens en 2,43 epocas, lo que restringe el alcance de la generalizacion frente a modelos entrenados con billones de tokens.
- El tamano del repositorio publicado en el Hub (0,6 GB) puede implicar pesos como fichero unico; conviene verificar el Shasum antes de integrarlo en produccion.
- No hay evaluaciones de seguridad ni de sesgo publicadas; los datos de `rai-eval-sec` existen, pero no hay resultado del modelo reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ursuciprian/rai-300m-ro-base
- Codigo de entrenamiento y conversion (Apache 2.0): https://github.com/ursuciprian/rai-lab
- Dataset de evaluacion de seguridad en rumano: https://huggingface.co/datasets/ursuciprian/rai-eval-sec
- Dataset de diacriticos rumanos: https://huggingface.co/datasets/ursuciprian/rai-diacritics-108
- Leaderboard interactivo: https://huggingface.co/spaces/ursuciprian/rai-eval-sec-leaderboard
- Corpus de origen: https://huggingface.co/datasets/wikimedia/wikipedia
- SHA-256 del checkpoint fuente: 7dd2e02d8391f23a0d6df18c1842669f23fafbf3787cd2b8aa054be397aae170
