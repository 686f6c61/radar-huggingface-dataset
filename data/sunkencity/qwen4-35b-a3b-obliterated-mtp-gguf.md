# sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-MTP-GGUF es una cuantizacion GGUF del modelo abliterado Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) derivado del Qwen4-35B-A3B oficial del equipo Qwen. La particularidad de esta publicacion es que restaura la cabeza de prediccion multi-token (MTP / NextN) que la abliteracion original habia eliminado, lo que permite emplear decodificacion especulativa nativa en llama.cpp y acelerar la generacion sin alterar la distribucion de salida del tronco abliterado.

El modelo conserva la naturaleza multimodal image-text-to-text del original: incluye torre de vision en un fichero proyector separado (mmproj). Esta pensado para investigadores y desarrolladores que quieren un asistente sin rechazos por defecto, con capacidad de imagen, en un formato que corre en llama.cpp, LM Studio y entornos Apple Silicon con memoria unificada amplia.

La relevancia actual reside en que es, segun el autor, el unico GGUF abliterado de Qwen4-35B-A3B en el Hub que incluye los tensores MTP, lo que habilita decodificacion especulativa sobre un tronco sin censura. El repo ocupa 96,7 GB y acumula 1.706 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con cabeza MTP/NextN y torre de vision |
| Parametros totales | 446.571.248 (dato de safetensors del repo; la nomenclatura del modelo indica 35B-A3B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | ~3B por token (segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de llama.cpp; no se especifica el maximo oficial) |
| Tipos de cuantizacion | Q8_0 (~56 GB), Q4_K_M (~34 GB); proyector de vision en Q8_0 (0,6 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con aproximadamente 3B de parametros activos por token sobre un total nominal de 35B, segun la nomenclatura Qwen4-35B-A3B. Incorpora una cabeza de prediccion multi-token (MTP / NextN) compuesta por 1.565 tensores `mtp.*`, que constituye una capa MoE completa con 256 expertos. Esta cabeza se dequantizo desde Qwen/Qwen4-35B-A3B-FP8 (block-FP8 a BF16, bloques 128x128) y se injerto en el tronco abliterado de OBLITERATUS, cuyo config ya declaraba `num_mtp_layers: 1` pero carecia de los pesos. La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp master, con exportacion nativa de tensores MTP/NextN.

No hubo finetuning ni edicion de pesos mas alla del injerto: el tronco es byte-identico a la abliteracion de OBLITERATUS (dequantizado) y la cabeza es byte-equivalente a la del release oficial (dequantizada). La torre de vision no fue tocada por la abliteracion: los 333 tensores `model.visual.*` son identicos byte a byte a los del Qwen4-35B-A3B original (verificado por SHA-256), y el proyector publicado procede sin modificar de ggml-org/Qwen4-35B-A3B-GGUF. El autor valida que injertar una cabeza MTP de un modelo censurado sobre un tronco sin censura es seguro porque la decodificacion especulativa es draft-then-verify: la cabeza solo propone tokens y el tronco verifica cada uno, de modo que la distribucion de salida es matematicamente identica a ejecutar el tronco solo; la cabeza unicamente afecta a la tasa de aceptacion y, por tanto, a la velocidad.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento de imagen (image-text-to-text): descripcion de capturas de pantalla y localizacion de elementos de interfaz, segun pruebas del autor con el fichero Q8_0 en LM Studio sobre Apple Silicon.
- Decodificacion especulativa mediante cabeza MTP/NextN en builds de llama.cpp que la soporten.
- Funcionamiento como MoE rapido incluso sin especulacion, gracias a los ~3B parametros activos por token.
- Compatibilidad con LM Studio y llama.cpp; el autor cita tambien un build hermano para vLLM (sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP).
- Comportamiento sin rechazos (abliterated/uncensored): responde a solicitudes que modelos alineados rechazan.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo responde a peticiones que modelos alineados rechazan, lo que permite estudiar comportamientos, sesgos y fallos de alineacion en un entorno controlado con pesos abiertos.
- Asistencia sin filtros para usuarios adultos: el autor lo orienta a usuarios que quieren un asistente sin "teatro de rechazo", en ingles y con capacidad de imagen.
- Analisis de capturas de pantalla e interfaces: con el proyector de vision cargado, el modelo describe imagenes y localiza elementos de UI, util para automatizacion de pruebas de interfaz o documentacion de productos.
- Despliegue local en Apple Silicon: el Q8_0 (~56 GB) encaja en Macs de 128 GB de memoria unificada y el Q4_K_M (~34 GB) en maquinas de 48 GB, lo que permite inferencia privada sin servicios en la nube.
- Aceleracion de inferencia con MTP: en llama.cpp con soporte de especulacion, la cabeza MTP eleva la velocidad de decodificacion; el autor reporta 174 a 242,7 tok/s en el build FP8 hermano para vLLM.
- Prototipado multimodal offline: al ser GGUF y funcionar en LM Studio, sirve para experimentar con entrada de imagen y texto en local sin dependencias de API.
- Evaluacion comparativa de abliteraciones: permite contrastar el tronco sin censura frente al original con la misma cabeza MTP, ya que la distribucion de salida es identica y solo cambia la velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta datos de velocidad y de calidad cualitativa del build hermano FP8 para vLLM:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion sin cabeza MTP (vLLM, build FP8 hermano) | 174 tok/s |
| Velocidad de decodificacion con cabeza MTP injertada (vLLM, build FP8 hermano) | 242,7 tok/s |
| Bateria de calidad (12 tareas) | Identica con y sin cabeza injertada |
| Prueba de rechazos (refusal gauntlet) | Identica con y sin cabeza injertada |

## Requisitos de hardware

- VRAM/memoria estimada: Q8_0 ~56 GB de pesos; Q4_K_M ~34 GB; proyector de vision 0,6 GB adicional.
- GPU recomendadas: no especificadas por el autor; por tamano, el Q8_0 requiere GPUs de 64 GB o mas (A100 80 GB, H100) o Macs con 128 GB de memoria unificada; el Q4_K_M encaja en maquinas de 48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en ninguna de las dos cuantizaciones publicadas; se requeriria una cuantizacion menor no incluida en el repo.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type mtp`), LM Studio, y build hermano para vLLM en FP8.
- Latencia y throughput: 242,7 tok/s con MTP y 174 tok/s sin MTP en el build FP8 hermano para vLLM; en llama.cpp no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTP | Vision | Licencia | Notas |
|---|---|---|---|---|---|---|
| sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF | 35B-A3B (nominal) | 32.768 en ejemplo | Si | Si (mmproj) | Apache 2.0 | Unico GGUF abliterado con MTP segun el autor |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B-A3B (nominal) | No disponible | No (tensores eliminados) | Si | Apache 2.0 | Abliteracion sin cabeza MTP |
| Qwen/Qwen4-35B-A3B | 35B-A3B (nominal) | No disponible | Si | Si | No disponible | Modelo oficial alineado |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B (nominal) | No disponible | Si | Si | No disponible | Release oficial en FP8, fuente de la cabeza MTP |

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina los comportamientos de rechazo; respondera a solicitudes que modelos alineados rechazan. Uso bajo responsabilidad del usuario, orientado a investigacion, red teaming y adultos; no apto para menores ni contextos donde la salida sin filtro pueda causar dano.
- Solo ingles: el tag de idioma es `en`; no se declara soporte multilingue.
- Riesgo de alucinacion: no se documenta mitigacion especifica; al ser un modelo abliterado, la fiabilidad factual no esta garantizada.
- Discrepancia de parametros: el dato de safetensors del repo (446,6 M) no concuerda con la nomenclatura 35B-A3B; conviene verificar antes de planificar recursos.
- Vision parcialmente probada: el Q8_0 se probo con imagenes en LM Studio; el Q4_K_M no se ha probado con imagenes.
- MTP dependiente del build: las builds de llama.cpp sin soporte MTP ignoran los tensores y el modelo funciona como MoE normal; la ortografia de los flags puede variar entre versiones.
- Contexto no confirmado: el valor 32.768 aparece solo como ejemplo de comando; no se especifica el maximo oficial.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones eticas del aviso del autor siguen siendo relevantes para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF oficial con proyector de vision: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Build hermano FP8 con MTP para vLLM: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
