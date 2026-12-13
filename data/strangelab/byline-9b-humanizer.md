# strangelab/byline-9b-humanizer

## Resumen

Byline-9B es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 8,95 mil millones) afinado por Strange Lab a partir de Qwen/Qwen3.5-9B. Su proposito no es el razonamiento general ni el codigo, sino la reescritura de prosa en ingles: convierte notas en texto corrido, elimina el estilo reconocible de los borradores generados por IA ("anti-slop") y reescribe pasajes manteniendo nombres, cifras y matices. Se distribuye bajo licencia Apache 2.0 y esta etiquetado como `text-generation` con la libreria transformers.

El modelo se posiciona como un "humanizador" para no ficcion en ingles: explicaciones cientificas, resumenes de noticias, ensayos y documentacion tecnica. Su diferenciador es la preservacion de hechos: el autor declara comparaciones ciegas contra Cadence-9B, Smaug-Humanizer 12B y el Qwen3.5-9B original, con ventajas claras en calidad de escritura pero perdidas en precision factual frente al modelo base, un compromiso que la propia model card advierte.

Es relevante ahora porque cubre una necesidad concreta en flujos editoriales y de generacion asistida: el texto producido por LLM tiene una cadencia estereotipada que se detecta con facilidad. Byline ataca ese problema con un fine-tune pequeno y desplegable en hardware de consumo, incluyendo versiones GGUF cuantizadas para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B, familia `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF Q4_K_M (5,68 GB), GGUF Q8_0 (9,53 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Byline-9B es un fine-tune completo (relacion `finetune` respecto a Qwen/Qwen3.5-9B) sobre una arquitectura transformer decoder-only de la familia Qwen3.5. El tag `qwen3_5_text` indica que se ha conservado la torre de texto del modelo base. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

El autor si documenta el esquema de evaluacion: un conjunto propietario llamado `strangelab-byline-paired-writing` con 93 IDs emparejados por oponente, tras retener la ultima fila por ID, y un juez ciego de IA evaluado en ambos ordenes de presentacion para controlar el sesgo posicional. Los resultados incluyen recuentos de victorias, derrotas, empates y desacuerdos de orden, lo que indica una metodologia de comparacion por pares en lugar de benchmarks academicos estandar. Tambien se mencionan 16 tareas retenidas de conversion de notas a prosa, en las que Byline habria ganado a Cadence-9B en las 16. No hay informacion sobre innovaciones arquitectonicas como atencion lineal o decodificacion especulativa.

## Capacidades

- Reescritura de prosa en ingles: transforma borradores generados por IA en texto con cadencia mas natural y menos formulaica.
- Conversion de notas a prosa: toma vinetas o esquemas y produce parrafos para explicaciones cientificas, resumenes de noticias y ensayos.
- Preservacion de hechos: mantiene nombres, cifras y calificaciones del texto fuente, con la advertencia del autor de verificar pasajes densos.
- Estilo periodistico y tecnico: la model card muestra ejemplos de aperturas de noticias y explicaciones cientificas en ingles llano.
- Generacion conversacional: etiquetado como `conversational` y compatible con endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo de razonamiento explicito: no disponibles; la model card no menciona etiquetas think.

## Casos de uso

- Edicion de borradores generados por IA: un equipo editorial pasa un texto producido por otro LLM y Byline lo reescribe para eliminar la cadencia estereotipada, manteniendo la estructura y los datos del original. Adecuado porque su entrenamiento esta orientado especificamente a ese contraste de estilo.
- Redaccion de notas de prensa y resumenes de noticias: a partir de vinetas con hechos verificados, el modelo genera parrafos con atribucion de fuentes y nombres propios, como muestra el ejemplo de la model card con la apertura de una noticia.
- Explicaciones cientificas divulgativas: convierte un esquema tecnico en prosa llana sin perder el mecanismo descrito; el autor ilustra el caso con la via de senalizacion Wg/Wnt.
- Documentacion tecnica y guias: reescribe notas internas de ingenieria en parrafos legibles para manuales, manteniendo terminos y cifras.
- Asistencia a escritores y periodistas: borrador rapido seguido de reescritura con Byline para obtener un tono menos robotico antes de la revision humana.
- Despliegue local en estaciones de trabajo: con la version GGUF Q4_K_M de 5,68 GB se puede ejecutar en un portatil con GPU de consumo para tareas de reescritura sin enviar textos confidenciales a la nube.
- Limpieza de contenido en pipelines de publicacion: integrado como paso de post-procesado antes de publicar contenido generado, con verificacion factual posterior obligatoria.

## Benchmarks y rendimiento

Datos declarados por el autor (juez ciego de IA, ambos ordenes de presentacion, 93 IDs emparejados por oponente). No estan verificados de forma independiente.

| Comparacion (BF16) | Victorias Byline | Victorias rival | Empates | Desacuerdos de orden |
|---|---|---|---|---|
| vs Cadence-9B | 77 | 12 | 0 | 4 |
| vs Smaug-Humanizer 12B | 88 | 4 | 0 | 1 |
| vs Qwen3.5-9B original | 69 | 15 | 0 | 9 |

| Precision factual vs Qwen3.5-9B original | Recuento |
|---|---|
| Victorias Byline | 31 |
| Victorias Qwen | 46 |
| Empates | 10 |
| Desacuerdos de orden | 6 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 17,9 GB de pesos, por lo que requiere GPU de 24 GB o mas para inferencia comoda.
- VRAM estimada en GGUF Q8_0 (9,53 GB): cabe en GPU de 12-16 GB.
- VRAM estimada en GGUF Q4_K_M (5,68 GB): cabe en GPU de 8 GB, con margen para contexto adicional.
- GPU recomendadas: A100 o H100 para BF16 en produccion; RTX 4090 (24 GB) para BF16 ajustado o Q8_0; RTX 3090, RTX 4080 y RTX 4070 Ti para Q8_0; RTX 3060 12 GB y similares para Q4_K_M.
- Cabe en GPU de consumo: si, en configuracion Q4_K_M y Q8_0.
- Opciones de despliegue: vLLM (etiqueta `vllm` en la model card), transformers, llama.cpp, Ollama y LM Studio mediante los GGUF del repositorio `strangelab/byline-9b-humanizer-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Byline-9B | 8,95B | no disponible | Humanizacion de prosa en ingles | Apache 2.0 | HF (safetensors y GGUF) |
| Cadence-9B | 9B (declarado) | no disponible | Reescritura de estilo | no disponible | HF |
| Smaug-Humanizer 12B | 12B (declarado) | no disponible | Humanizacion | no disponible | HF |
| Qwen3.5-9B | 9B | no disponible | Modelo base generalista | no disponible | HF |
| Stet-9B | 9B (declarado) | no disponible | Correccion de estilo con verificacion | no disponible | HF |

Segun los datos del autor, Byline supera a Cadence-9B (77-12), a Smaug-Humanizer 12B (88-4) y al Qwen3.5-9B original (69-15) en calidad de escritura evaluada por juez ciego, pero pierde frente al Qwen original en precision factual (31-46). Stet-9B se presenta como alternativa mas ligera para correccion con verificacion separada contra la fuente.

## Limitaciones y advertencias

- Precision factual inferior al modelo base: en la evaluacion del propio autor, el Qwen3.5-9B original gano 46 comparaciones de exactitud factual frente a 31 de Byline, con 10 empates. Verificar siempre nombres, cifras y calificaciones contra la fuente.
- Solo ingles: la model card declara unicamente `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion en reescrituras densas: el autor advierte explicitamente de revisar pasajes largos y densos contra el texto original.
- Sesgo de evaluacion: los benchmarks proceden de un conjunto propietario y un juez de IA del propio autor, sin verificacion independiente ni metricas academicas estandar.
- Enfoque estrecho: no esta disenado para razonamiento general, codigo, matematicas ni tareas de agente; su uso fuera de la reescritura de prosa no esta respaldado por la documentacion.
- Longitud de contexto no documentada: limita la planificacion de cargas con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene revisar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/byline-9b-humanizer
- GGUF (Q4_K_M y Q8_0): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Alternativa Stet-9B: https://huggingface.co/strangelab/stet-9b
- Medicion y limitaciones del autor: https://huggingface.co/strangelab/byline-9b-humanizer/blob/e1cf3caf145b3d26da300cb03098de0d78bfda80/README.md
