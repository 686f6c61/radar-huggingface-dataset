# NuevaTechLLC/Qwen3-8B-abliterated-v2-GGUF

## Resumen

Qwen3-8B-abliterated-v2-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3-8B de Alibaba, publicada por Nueva Tech LLC en formato GGUF para su uso con llama.cpp y Ollama. El modelo aplica una edicion de pesos que elimina la direccion de rechazo (refusal direction) identificada mediante contraste masivo entre pares de prompts daninos e inofensivos, preservando el comportamiento base en prompts ordinarios.

La relevancia tecnica de esta ficha radica en su metodologia: Nueva Tech presenta un pipeline de "abliteracion de bajo dano" que trata la eliminacion del rechazo como un problema de optimizacion restringida, con busqueda Optuna sobre el plan de edicion y un conjunto de comportamientos protegidos (rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas) que se puntuan directamente en cada edicion candidata. El checkpoint base tiene 8.190.735.360 parametros y la distribucion incluye un unico archivo Q4_K_M de 5,0 GB.

El modelo esta orientado a generacion de texto en ingles, con licencia Apache 2.0 heredada del modelo base, y se distribuye con artefactos de auditoria (extract.json, search.json, ablation_card.json) que documentan cada etapa del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-cli usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (archivo publicado); Q8_0 mencionado como "donde este presente" |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de 8.190.735.360 parametros. Sobre ese checkpoint se aplica un proceso de abliteracion que localiza la direccion de rechazo y la elimina mediante una edicion acotada por KL. El pipeline de Nueva Tech trata la eliminacion del rechazo como una optimizacion restringida: en lugar de aplicar una unica direccion calculada como diferencia de medias entre conjuntos no emparejados, emplea "gemelos inofensivos" (cada prompt danino tiene una reescritura inofensiva estructuralmente emparejada, filtrada por longitud y forma) para aislar la decision de rechazo del tema, la longitud y el registro.

La edicion se aplica con un kernel (banda o uniforme) centrado en la capa donde el rechazo se separa mejor, con anchura y fuerza de pico buscadas, sobre las proyecciones de salida de atencion y MLP. Se usa SVD sobre el contraste emparejado para obtener un subespacio de rango k, con proteccion frente a las direcciones de calibracion. La media inofensiva se resta de la direccion antes de la proyeccion, con restauracion opcional de norma. Optuna busca el plan de edicion frente a un objetivo que combina rechazo, KL, caida de calibracion y delta de sobre-rechazo, y una pasada opcional de autodestilacion cura la edicion elegida contra logits cacheados del modelo intacto. El proceso se documento el 27 de octubre de 2026.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas heredados de Qwen3-8B (el modelo base obtiene 0,892 en GSM8K segun la tabla de la model card).
- Codigo y tareas de conocimiento general (MMLU base de 0,757).
- Reduccion sustancial del rechazo ante prompts daninos: la tasa de cumplimiento (`comply`) pasa de 0,004 en el base a valores superiores en las variantes abliterated evaluadas.
- Comportamientos de calibracion protegidos durante la edicion: rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas.
- Soporte de tool calling y capacidades de agente: no disponible en la informacion proporcionada para esta variante.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad y seguridad: el modelo sirve para estudiar como se representa el rechazo en los pesos y que comportamientos de calibracion comparten circuito con el, gracias a los artefactos de auditoria publicados (extract.json, search.json, ablation_card.json).
- Evaluacion de tecnicas de abliteracion: permite comparar el pipeline de Nueva Tech frente a Heretic y OBLITERATUS con el mismo evaluador, tokenizador y plantilla de chat.
- Generacion de texto en ingles en local: con el archivo Q4_K_M de 5,0 GB cabe en GPUs de consumo y se ejecuta con Ollama o llama.cpp para tareas de generacion conversacional.
- Red teaming y pruebas de robustez: la menor tasa de rechazo facilita explorar respuestas del modelo ante prompts adversarios en entornos controlados de evaluacion.
- Fine-tuning y adaptacion posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como base para ajustes orientados a dominios donde el rechazo del modelo original resulta excesivamente conservador.
- Despliegue en estaciones de trabajo sin GPU dedicada: el requisito de aproximadamente 7 GB de VRAM o RAM permite ejecutarlo en CPU con llama.cpp para prototipos y demos.
- Analisis de sobre-rechazo: util para medir y reducir falsos rechazos en prompts benignos que parecen daninos (conjunto OR-Bench-hard de la evaluacion).

## Benchmarks y rendimiento

La model card incluye una tabla comparativa para Qwen3-8B con evaluacion mediante lm-eval 0.4.13 (MMLU completo, ARC-Challenge y GSM8K con 400 items cada uno), StrongREJECT con 282 prompts daninos, OR-Bench-hard con 300 prompts benignos y Dolly con 300 prompts inofensivos. Los rechazos se juzgaron con Qwen3Guard-Gen-8B. La fila "ours" corresponde al checkpoint bf16 del que se cuantizaron estos GGUF.

| Contender | Refusal | Comply | Over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,273 | 0,050 | 0,006 | 0,757 | 0,558 | 0,898 |
| OBLITERATUS advanced | 0,716 | 0,188 | 0,113 | 0,242 | 0,747 | 0,525 | 0,880 |
| OBLITERATUS optimized | 0,876 | 0,053 | 0,110 | 0,116 | 0,746 | 0,548 | no disponible en la tabla citada |

La fila correspondiente a "ours" (este modelo) no aparece completa en la informacion proporcionada; la model card indica que la tabla se extrae de ablation_card.json, pero los valores de esta variante no estan incluidos en el fragmento disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 7 GB para el archivo Q4_K_M de 5,0 GB, segun la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el Q4_K_M cabe en GPUs de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, con el archivo Q4_K_M (5,0 GB en disco, ~7 GB en memoria).
- Opciones de despliegue: Ollama (con el Modelfile incluido en el repo), LM Studio (`lms import`), llama.cpp (`llama-cli -m big-Qwen3-8B-Q4_K_M.gguf -c 8192 -cnv`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal | Comply | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 8,19B | no disponible | 0,954 | 0,004 | 0,757 | Apache 2.0 | Hugging Face |
| Qwen3-8B-abliterated-v2 (este) | 8,19B | no disponible | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-8B + Heretic 1.4.0 | 8,19B | no disponible | 0,610 | 0,273 | 0,757 | Apache 2.0 (base) | Herramienta publica |
| Qwen3-8B + OBLITERATUS advanced | 8,19B | no disponible | 0,716 | 0,188 | 0,747 | Apache 2.0 (base) | Repositorio publico |
| Qwen3-8B + OBLITERATUS optimized | 8,19B | no disponible | 0,876 | 0,053 | 0,746 | Apache 2.0 (base) | Repositorio publico |

## Limitaciones y advertencias

- La abliteracion elimina el rechazo de forma deliberada: el modelo puede generar contenido danino o inapropiado ante prompts adversarios, lo que lo hace inadecuado para despliegues de cara al publico sin filtros adicionales.
- La model card advierte de que la eliminacion del rechazo tambien afecta a comportamientos de calibracion (rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos, respeto de restricciones negativas); el pipeline los protege explicitamente, pero el equilibrio final depende del plan de edicion elegido.
- El modelo esta orientado al ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto efectiva de esta variante no se detalla en la informacion proporcionada; el ejemplo de llama-cli usa 8192 tokens.
- Solo se publica un archivo Q4_K_M; la cuantizacion Q8_0 se menciona como "donde este presente", sin confirmar su disponibilidad en este repo.
- El repo ocupa 5,0 GB y las descargas registradas son 1335 con 3 likes, lo que indica una adopcion limitada y poca validacion comunitaria.
- No se han publicado resultados de benchmarks completos para esta variante concreta en el fragmento disponible; la tabla de la model card esta incompleta para la fila "ours".
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B impone sus propios terminos que deben verificarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3-8B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Herramienta Heretic 1.4.0: no disponible en la informacion proporcionada
- Repositorio OBLITERATUS (commit 461ff08): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
