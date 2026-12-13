# Quetzalllllllll/Qwen4-Apus-GGUF

## Resumen

Qwen4-Apus-GGUF es una cuantizacion GGUF en 3 bits del modelo Qwen4-Apus, publicada por el usuario Quetzalllllllll. El modelo base es una variante "looped" construida sobre Qwen4-35B-A3B (arquitectura MoE del equipo Qwen, licencia Apache-2.0) que incorpora pesos de bucle de Jason Titus y una tabla PLE (per-layer embedding) procedente de la version abliterated de SC117. El resultado es un modelo que repite sus capas intermedias tres veces por token, lo que incrementa el computo efectivo sin aumentar el numero de parametros almacenados.

El paquete esta pensado para ejecutarse en llama.cpp con un parche especifico que anade soporte para bucles de capas (`qwen4exp-loop.patch`) mas una correccion del autor (`fix_post_arch.py`). El autor reporta que funciona en un MacBook con Apple Silicon de 24 GB de memoria unificada, con un rendimiento de aproximadamente 49 tok/s a una pasada y 29 tok/s a tres pasadas en conversacion.

La relevancia de esta ficha es doble: por un lado documenta un experimento de inferencia con bucles de capas sobre un MoE de gran tamano comprimido a 3 bits; por otro, advierte de que el modelo sin el arnes de seguridad del autor puede ejecutar comandos de shell destructivos, lo que lo hace inadecuado para produccion sin salvaguardas. El autor indica explicitamente que la generacion 1.2 no ha sido evaluada con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (loop) sobre Qwen4-35B-A3B |
| Parametros totales | 23.412.746 (segun safetensors del repo base; el modelo base se describe como 35B-A3B, dato no verificado en esta ficha) |
| Parametros activos | no disponible (el nombre del modelo base sugiere A3B, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | IQ3_XXS (3 bits, imatrix calculada sobre datos propios del modelo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos del bucle bajo MIT, ver `LICENSE-loop-MIT.txt`) |
| Formato de pesos | GGUF (`Qwen4-Apus-IQ3_XXS.gguf`, 14.3 GB); pesos de bucle en GGUF (`looped-qwen4-v2.2-loop.gguf`) |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) del equipo Qwen. Sobre esa base, el autor aplica el metodo de bucle de Jason Titus (v2.2), que repite las capas intermedias tres veces por token mediante el flag `--loop 3` en llama.cpp. La tabla PLE (per-layer embedding) procede de la release de SC117 y no ha sido modificada por el entrenamiento del autor; se lee de forma perezosa desde disco, por lo que su impacto en RAM es minimo.

El modelo conserva la capa MTP (multi-token prediction) del modelo base, lo que permite usar decodificacion especulativa con `--spec-type draft-mtp` cuando se ejecuta a una sola pasada. Ademas, incorpora decodificacion especulativa por n-gramas (`--spec-type ngram-mod`) que redacta candidatos a partir del texto ya presente en el contexto, con aceleraciones notables en tareas de reescritura o repeticion de codigo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Una innovacion tecnica destacable es el uso de capas recurrentes que no pueden rebobinar, lo que obliga a mantener checkpoints de prompt (`-cms 512 -cram 3072`) para evitar que peticiones secundarias (por ejemplo, un generador de titulos de un editor) fuercen al modelo a releer todo el prompt. El modelo requiere un parche de llama.cpp (commit `4066b9d` mas `qwen4exp-loop.patch` y `fix_post_arch.py`) porque el llama.cpp estandar no ejecuta el bucle.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32768 tokens.
- Razonamiento y reescritura de codigo, con aceleracion mediante decodificacion especulativa por n-gramas cuando el texto se repite.
- Soporte de vision si se anade el proyector multimodal de SC117 (`mmproj-BF16.gguf`) con el flag `--mmproj`.
- Decodificacion especulativa con capa MTP a una pasada (`--spec-type draft-mtp`).
- Ejecucion de comandos de shell y uso de herramientas, aunque el autor advierte que sin el arnes de seguridad puede ejecutar comandos destructivos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte explicito de function calling ni de razonamiento multi-paso mas alla de lo que permita el modelo base.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo cabe en 24 GB de memoria unificada y ofrece unos 29 tok/s a tres pasadas, suficiente para autocompletado y reescritura de fragmentos en un IDE sin conexion a la nube.
- Reescritura y refactorizacion de codigo repetitivo: la decodificacion por n-gramas acelera varios ordenes de magnitud las tareas en las que el modelo repite o reescribe codigo ya presente en el contexto.
- Prototipado de agentes con bucles de razonamiento: las tres pasadas por token permiten explorar tecnicas de computo recurrente sin reentrenar, util para investigacion en inferencia adaptativa.
- Experimentacion con cuantizacion extrema: el IQ3_XXS con imatrix propia sirve para estudiar la degradacion de un MoE de gran tamano comprimido a 3 bits en hardware de consumo.
- Procesamiento de documentos largos: la ventana de 32768 tokens y los checkpoints de prompt permiten mantener conversaciones largas con peticiones secundarias sin recargar el contexto completo.
- Evaluacion de seguridad en agentes: el arnes de Apus (puerta de consentimiento para comandos destructivos, notas de proyecto, busqueda y memoria) permite estudiar el comportamiento de un modelo con acceso a shell en un entorno controlado.
- Vision en local: con el proyector mmproj se pueden procesar imagenes junto a texto en un equipo de 24 GB, util para prototipos de OCR o descripcion de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la generacion 1.2 no ha sido evaluada y remite a la model card principal para los objetivos y las cifras de la generacion 1.1. Los unicos datos de rendimiento son de velocidad en un MacBook M5 de 24 GB con la cuantizacion IQ3_XXS:

| Metrica | Valor |
|---|---|
| Velocidad en chat a 1 pasada | ~49 tok/s |
| Velocidad en chat a 3 pasadas | ~29 tok/s |
| Reescritura de codigo con n-gram drafting | varias veces mas rapida (sin cifra concreta) |

## Requisitos de hardware

- VRAM/RAM estimada: el autor reporta funcionamiento en un Apple Silicon con 24 GB de memoria unificada usando IQ3_XXS (14.3 GB) mas la tabla PLE (11.5 GB leida de forma perezosa desde disco).
- GPU recomendadas: no se especifican GPU discretas; el caso documentado es Apple Silicon de 24 GB. Para CUDA se requeriria compilar llama.cpp con el parche y disponer de memoria suficiente para los pesos mas el contexto.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 24 GB o mas (RTX 3090/4090), aunque no se aporta confirmacion del autor.
- Opciones de despliegue: llama.cpp compilado en el commit `4066b9d` con `qwen4exp-loop.patch` y `fix_post_arch.py`; se usa `llama-server`. No se menciona soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: ~49 tok/s a 1 pasada y ~29 tok/s a 3 pasadas en M5 de 24 GB; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-Apus-GGUF | 23.412.746 (safetensors del repo base) | 32768 | Apache-2.0 (bucle MIT) | GGUF en HF | Requiere parche de llama.cpp y tabla PLE externa |
| Qwen4-Apus (base) | no disponible | no disponible | Apache-2.0 | HF | Modelo original sin cuantizar; incluye arnes de seguridad |
| Qwen4-35B-A3B (upstream) | 35B totales, A3B activos (segun nombre) | no disponible | Apache-2.0 | HF | Modelo MoE del equipo Qwen sin bucle |
| Qwen4-35B-A3B-abliterated (SC117) | no disponible | no disponible | Apache-2.0 | GGUF en HF | Version abliterated; aporta la tabla PLE y el mmproj |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sin el arnes de Apus puede ejecutar comandos de shell destructivos si se le instruye para ello; el autor lo advierte explicitamente en la model card.
- La generacion 1.2 no ha sido evaluada con benchmarks; no hay evidencia publicada de calidad, sesgos o alucinacion para esta version.
- Requiere un parche no oficial de llama.cpp y una correccion adicional; sin `fix_post_arch.py` la carga a una pasada divide por cero porque el GGUF conserva la capa MTP.
- Depende de una tabla PLE externa (11.5 GB) alojada en el repo de SC117; si desaparece o cambia, el modelo no se puede ejecutar tal cual.
- Las capas recurrentes no pueden rebobinar, lo que obliga a configurar checkpoints de prompt y complica el uso con peticiones concurrentes.
- Licencia Apache-2.0 para los pesos, pero los pesos del bucle son MIT; hay que respetar ambas. No se documentan restricciones adicionales de uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del ingles sin evaluacion.
- El modelo base es una variante abliterated en su origen PLE, lo que puede afectar a la calibracion de rechazos y a la seguridad del modelo.
- El numero de parametros reportado en safetensors (23.412.746) no concuerda con la nomenclatura 35B-A3B del modelo base; conviene verificar el recuento real antes de planificar despliegues.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Quetzalllllllll/Qwen4-Apus-GGUF
- Modelo base: https://huggingface.co/Quetzalllllllll/Qwen4-Apus
- Arnes de Apus en Hugging Face: https://huggingface.co/Quetzalllllllll/Qwen4-Apus/tree/main/harness
- Arnes de Apus en GitLab: https://gitlab.com/anylogmogger/apus-harness
- Tabla PLE y mmproj (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
