# PRC25/hingbert-distilled-l3

## Resumen

HingBERT-Sentimix-3L (`kd_randmask`) es un modelo de clasificacion de sentimientos para texto Hinglish (hindi-ingles con code-mixing) desarrollado por PRC25. Se trata de un estudiante destilado de 3 capas y 31,4 millones de parametros, comprimido a partir del profesor `l3cube-pune/hing-bert` (12 capas, 109,5M de parametros) sobre el conjunto de datos SemEval-2020 Task 9 (SentiMix). El modelo clasifica cada texto en tres categorias: negativo, neutro o positivo.

La relevancia practica del modelo radica en su eficiencia: reduce el tamano del profesor en un factor de 3,49x y multiplica por 3,97 el throughput en CPU (31,6 frases/s frente a 8,0 frases/s en 2 vCPU con FP32), manteniendo el 97,0% del macro-F1 del profesor (0,7119 ± 0,0042 frente a 0,7337). Esto lo hace adecuado para despliegues en entornos con recursos limitados o sin GPU, donde un transformer de 12 capas resultaria prohibitivo.

La arquitectura es BERT (encoder transformer) con una tabla de embeddings recortada a 11.899 WordPieces (frente a los 30.522 del profesor), lo que exige un remapeo de IDs de token mediante el fichero `kept_ids.npy`. La licencia es MIT y el modelo se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), 3 capas |
| Parametros totales | 31.393.542 (31,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa max_length=160 en inferencia) |
| Tipos de cuantizacion | no disponible (pesos en FP32, 119,76 MiB) |
| Idiomas soportados | hindi (hi), ingles (en); texto Hinglish con code-mixing |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un estudiante BERT de 3 capas inicializado copiando las capas del encoder del profesor en los indices `{3, 7, 11}` (indexado desde 0). El profesor es `l3cube-pune/hing-bert`, un BERT de 12 capas y 109,5M de parametros especializado en Hinglish. La tabla de embeddings del estudiante se recorta de 30.522 a 11.899 WordPieces, lo que reduce el tamano total del modelo y requiere el remapeo de IDs documentado en la model card.

El entrenamiento se realizo mediante destilacion de conocimiento (knowledge distillation) sobre una piscina de 13.931 tweets de entrenamiento de SemEval-2020 Task 9 (deduplicados) mas 30.460 frases sin etiquetar de L3Cube-HingLID (19.893 naturales y 10.567 empalmadas). La variante `kd_randmask` aplica una mascara aleatoria durante la destilacion. El hallazgo principal del estudio es que la destilacion simple (plain KD) es un baseline fuerte: ninguna de las 18 pruebas con objetivos de destilacion conscientes del code-mixing supero a plain KD tras la correccion de Bonferroni. La variante `kd_randmask` obtuvo 0,7119 ± 0,0042 de macro-F1 frente a 0,7053 ± 0,0102 de `kd_plain`, con 0,7337 del profesor congelado (media de 3 semillas: 0,7369).

## Capacidades

- Clasificacion de sentimientos en tres clases: `0` = negative, `1` = neutral, `2` = positive.
- Procesamiento de texto Hinglish con code-mixing hindi-ingles.
- Inferencia en CPU con throughput de 31,6 frases/s en 2 vCPU (FP32, batch 128, max length 160).
- No soporta tool calling, function calling, agentes, generacion de texto ni razonamiento multi-paso: es un modelo exclusivamente de clasificacion.
- No dispone de modo de pensamiento ni capacidades de vision o audio.
- Capacidades multilingues limitadas a hindi e ingles y a su mezcla (Hinglish).

## Casos de uso

- Analisis de sentimiento en redes sociales en tiempo real: el modelo clasifica tweets y comentarios Hinglish en negativo, neutro o positivo, con un throughput de 31,6 frases/s en CPU que permite procesar volumenes elevados sin GPU.
- Moderacion de contenido en plataformas con audiencia india: detectar comentarios negativos o toxicos en Hinglish antes de que lleguen a moderacion humana, usando la clase `negative` como senal de filtrado.
- Monitorizacion de marca en mercados hindi-ingles: procesar menciones en redes sociales y foros para calcular la polaridad agregada de la percepcion de marca.
- Analisis de resenas de productos para comercio electronico en India: clasificar resenas escritas en Hinglish para agregar puntuaciones de satisfaccion por producto.
- Encuestas y feedback abierto: procesar respuestas de encuestas en texto libre donde los usuarios mezclan hindi e ingles, clasificandolas automaticamente por polaridad.
- Despliegue en dispositivos edge o entornos sin GPU: al ocupar 119,76 MiB en FP32 y ejecutarse en CPU a 31,6 frases/s, es viable en servidores modestos o contenedores con recursos limitados.
- Pipeline de etiquetado previo para entrenamiento de modelos mayores: usar el estudiante para pre-etiquetar grandes volumenes de texto Hinglish de forma rapida y barata antes de un refinamiento con modelos mayores.

## Benchmarks y rendimiento

Evaluacion en SemEval-2020 Task 9 (n = 3.000):

| Modelo | Capas | Parametros | Test Macro-F1 (3 semillas) | Throughput CPU (batch 128) |
|---|---|---|---|---|
| Profesor (`l3cube-pune/hing-bert`, frozen s2024) | 12 | 109,5M | 0,7337 (media: 0,7369) | 8,0 frases/s |
| Estudiante (`kd_plain`) | 3 | 31,4M | 0,7053 ± 0,0102 | 31,6 frases/s (3,97x) |
| Estudiante (`kd_randmask`, este repo) | 3 | 31,4M | 0,7119 ± 0,0042 | 31,6 frases/s (3,97x) |

El estudiante `kd_randmask` retiene el 97,0% del macro-F1 del profesor; `kd_plain` retiene el 96,1%. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es exclusivamente de clasificacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 119,76 MiB en FP32 (31,4M de parametros). En cuantizacion de 8 bits o 4 bits el consumo seria aun menor, aunque no se documentan formatos cuantizados.
- GPU recomendadas: no requiere GPU; el modelo esta disenado para inferencia en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en CPU de 2 vCPU, donde alcanza 31,6 frases/s con batch 128 y max length 160.
- Opciones de despliegue: PyTorch + Transformers (documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo BERT de clasificacion, el despliegue tipico es via Transformers o un servidor de inferencia generico de clasificacion.
- Latencia y throughput estimados: 31,6 frases/s en 2 vCPU (FP32, batch 128, max length 160), frente a 8,0 frases/s del profesor (3,97x de mejora).

## Comparativa con modelos similares

| Modelo | Capas | Parametros | Contexto | Macro-F1 (SemEval-2020 Task 9) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PRC25/hingbert-distilled-l3 (`kd_randmask`) | 3 | 31,4M | no disponible | 0,7119 ± 0,0042 | MIT | Hugging Face |
| `l3cube-pune/hing-bert` (profesor) | 12 | 109,5M | no disponible | 0,7337 (media 0,7369) | no disponible | Hugging Face |
| Estudiante `kd_plain` (misma familia) | 3 | 31,4M | no disponible | 0,7053 ± 0,0102 | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de clasificacion de sentimientos en Hinglish en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en clasificacion de sentimientos en Hinglish; no genera texto ni responde preguntas.
- El remapeo de IDs de token es obligatorio: la tabla de embeddings tiene 11.899 entradas frente a las 30.522 del tokenizador original. Usar los IDs del tokenizador sin remapear produce resultados incorrectos.
- La longitud de contexto no esta documentada; la model card usa `max_length=160` en inferencia, por lo que textos mas largos se truncan.
- El modelo se selecciono como mejor de 7 ramas de destilacion evaluadas sobre el conjunto de test, lo que puede introducir un sesgo optimista en la metrica reportada.
- El rendimiento en dominios distintos a tweets de SemEval-2020 Task 9 (por ejemplo, resenas de productos o texto formal) no esta validado.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si existe riesgo de clasificaciones erroneas en textos ambiguos o fuera de dominio.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el modelo base `l3cube-pune/hing-bert` tiene licencia no disponible en la informacion proporcionada, lo que conviene verificar antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PRC25/hingbert-distilled-l3
- Modelo base (profesor): https://huggingface.co/l3cube-pune/hing-bert
- Repositorio de codigo: https://github.com/Prathvi-Raj-Chauhan/weighted_kd_bilingual_model
- Paper: *Code-Mixing-Aware Objectives for Distilling HingBERT: A Controlled Comparison and CPU Deployment Study* (referenciado en la model card, sin URL directa disponible)
