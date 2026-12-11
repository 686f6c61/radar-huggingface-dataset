# silver-22/hanuman-hi-42m-hindi-gec-v5

## Resumen

hanuman-hi-42m-hindi-gec-v5 es un ajuste fino completo del modelo base hindi ashishpatel26/hanuman-hi-42m, un transformer causal tipo Llama de 42 millones de parametros, especializado en correccion gramatical de hindi (GEC, grammatical error correction). Lo publica el usuario silver-22 en Hugging Face y resuelve un problema muy concreto: dada una frase en hindi con errores gramaticales, devolver la version corregida. No es un modelo de proposito general, sino una herramienta de tarea unica entrenada sobre pares de frases incorrectas y corregidas.

El modelo parte de un base model de 42M de parametros y se entrena con 5.255 pares de entrenamiento procedentes de HiWikiEdits, un corpus derivado de revisiones de Wikipedia en hindi. El ajuste es de precision completa en fp32, sin cuantizacion, y el repositorio incluye el modelo en formato safetensors junto con un modelo SentencePiece (spm.model) en lugar de un tokenizer de Hugging Face. La validacion se hace sobre 929 pares del split valid de HiWikiEdits.

Es relevante porque los modelos de correccion gramatical para lenguas indias de bajos recursos siguen siendo escasos, y este es un ejemplo de ajuste fino barato y reproducible sobre una arquitectura Llama pequena. Ahora bien, con 42M de parametros y solo 5.255 pares de entrenamiento, sus prestaciones deben evaluarse con metricas GEC reales (F0.5, GLEU, exact match) antes de considerarlo para produccion; la model card lo advierte explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (LlamaForCausalLM) |
| Parametros totales | 42.082.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) + SentencePiece spm.model |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Llama, con 42M de parametros totales, cargado mediante LlamaForCausalLM de transformers. El modelo se ajusta de forma completa (full fine-tuning) sobre el base model ashishpatel26/hanuman-hi-42m en su revision f998d86b0d. El entrenamiento usa AdamW con learning rate 1e-06, warm-up de 300 pasos, decaimiento coseno hasta 0,1x, batch de 128, weight decay 0,01, grad-clip 1,0, precision fp32 y semilla 42.

Los datos de entrenamiento son 5.255 pares de hindi GEC del tier "all" de HiWikiEdits, derivados de revisiones de Wikipedia, tras deduplicacion y eliminacion de cualquier par que comparta frase con los splits de validacion, dev o test. La validacion usa 929 pares de HiWikiEdits valid; el split dev de IndiGEC (1.088 pares) solo se registro y los splits de test nunca se usaron. El prompt sigue un formato fijo con etiquetas de control: "<hi>हिंदी व्याकरण सुधारें।", seguido de "अशुद्ध:" (fuente) y "शुद्ध:" (objetivo), terminando en el token </s> (id 3). La perdida se calcula solo sobre la frase corregida y el token </s>. El entrenamiento se detuvo por early stopping a los 5.000 pasos; el modelo de la raiz del repositorio es el mejor por validacion (paso 3750, val loss 0.2874 frente a 1.7486 del base). Hay checkpoints intermedios completos en checkpoints/step-XXXXX/ (1000, 2000, 3000, 4000, 5000) y el historial completo de perdida en logs/training_log.json.

## Capacidades

- Generacion de texto en hindi con correccion gramatical como tarea principal.
- Correccion de errores gramaticales en frases en hindi mediante un formato de prompt fijo.
- Generacion determinista (do_sample=False en el ejemplo del autor) con parada en el token </s> (id 3).
- Decodificacion con SentencePiece directo (spm.model), sin tokenizer de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento explicito.
- Multilingue: solo hindi; no hay capacidades en otras lenguas.

## Casos de uso

- Correccion de texto en hindi en editores y correctores ortograficos: el modelo recibe una frase con errores y devuelve la version corregida, integrable en un corrector de escritorio o web con una llamada por frase.
- Preprocesado de corpus hindi para NLP: normalizar y corregir frases de Wikipedia u otras fuentes antes de usarlas en entrenamiento de modelos mayores, reduciendo ruido gramatical.
- Moderacion y limpieza de contenido generado por usuarios: pasar los comentarios en hindi por el modelo para corregir errores antes de publicarlos o de analizarlos con otros sistemas.
- Asistencia a la redaccion en hindi: sugerir correcciones a medida que el usuario escribe, dado el bajo coste de inferencia de un modelo de 42M.
- Evaluacion de pipelines GEC: usar los checkpoints intermedios como linea base para comparar con modelos de correccion gramatical en hindi de mayor tamano.
- Investigacion en lenguas de bajos recursos: servir como ejemplo reproducible de ajuste fino de un modelo Llama pequeno sobre un corpus GEC hindi, con logs y checkpoints publicados.
- Filtrado de calidad en datasets: detectar y corregir frases mal formadas en colecciones de texto hindi antes de incorporarlas a un corpus mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (cross-entropy a nivel de token): 0,2874 en el paso 3750 para el modelo de la raiz, frente a 1,7486 del modelo base. El autor advierte que esta perdida no es una metrica GEC y que los checkpoints deben evaluarse con F0.5, GLEU o exact match antes de extraer conclusiones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 170 MB en fp32 (42M parametros x 4 bytes), mas el overhead de activaciones y del modelo SentencePiece; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona tambien en CPU para inferencia por frase.
- Cabe en GPU consumer: si, en cualquier RTX (incluso series antiguas) y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (LlamaForCausalLM) con SentencePiece directo; text-generation-inference esta entre las etiquetas del repositorio. No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la inferencia por frase en GPU deberia ser de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanuman-hi-42m-hindi-gec-v5 | 42M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| ashishpatel26/hanuman-hi-42m (base) | 42M | no disponible | LM hindi general | no disponible en la informacion | Hugging Face |
| Modelos GEC hindi de mayor tamano | no disponible | no disponible | GEC hindi | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo pequeno (42M) entrenado con un dataset pequeno de estilo edicion de Wikipedia: puede sobrecorregir, no detectar errores o cambiar el significado de la frase.
- El mejor paso por validacion se selecciono sobre un unico split de validacion, lo que introduce riesgo de sobreajuste a ese split.
- La perdida de validacion reportada es cross-entropy por token, no una metrica GEC; no debe interpretarse como calidad de correccion.
- Riesgo de alucinacion y de introducir cambios no solicitados en la frase de entrada.
- Solo soporta hindi; no hay capacidades multilingues.
- Requiere respetar el formato de prompt exacto y usar el token id 3 como </s>; usar el texto "</s>" en lugar del id produce resultados incorrectos.
- No incluye tokenizer de Hugging Face: hay que usar spm.model con SentencePiece directamente.
- Los datos de entrenamiento derivan de HiWikiEdits y estan sujetos a los terminos de la fuente original.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda revisar las salidas antes de usarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/hanuman-hi-42m-hindi-gec-v5
- Modelo base: https://huggingface.co/ashishpatel26/hanuman-hi-42m
