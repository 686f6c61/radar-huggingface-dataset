# onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una distribucion en formato GGUF de una variante "abliterated" del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y texto (pipeline `image-text-to-text`). La publica el usuario onemunanoyo en Hugging Face bajo licencia Apache 2.0, sin entrenamiento adicional: se trata de una edicion directa de pesos en BF16 sobre el modelo base.

El objetivo de la edicion es eliminar o atenuar los mecanismos de rechazo del modelo base modificando tensores concretos de las capas 10 a 39 (expertos enrutados y expertos compartidos), manteniendo intactos los 340 tensores correspondientes a PLE/Engram, vision y MTP, verificados bit a bit mediante SHA-256. El modelo resuelve el problema de obtener respuestas sin filtros de seguridad en el mismo cuerpo MoE de Qwen4, algo relevante para investigadores que estudian comportamiento de rechazo, evaluacion de sesgos o generacion de contenido en dominios sensibles.

La distribucion ofrece multiples cuantizaciones (BF16, Q8_0, UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-IQ3_S) y separa el cuerpo principal de los ficheros de n-gram PLE/Engram y del cabezal MTP, lo que permite ajustar el consumo de recursos. El repositorio ocupa 317 GB y suma unas 18.111 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con componentes PLE/Engram y MTP; soporte de vision (image-text-to-text) |
| Parametros totales | 20.480.458.752 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-IQ3_S (cuerpo); engram en BF16 y Q8_0; MTP en BF16; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros divididos en dos shards en BF16, UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M y UD-IQ3_S) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 40 capas y 20.480.458.752 parametros almacenados. La edicion se aplica solo a nivel de pesos en BF16, sin entrenamiento, fine-tuning ni destilacion. Las modificaciones afectan a las capas 10-39: en los expertos enrutados se altera `experts.down_proj` con un factor de escala de 1,5, y en los expertos compartidos `down_proj` con `w2d=2.5`. En atencion se edita `o_proj`, aunque el valor exacto del peso aplicado no esta registrado en la model card.

La distribucion separa explicitamente varios componentes que en el modelo original viven en el mismo checkpoint: el cuerpo principal (con `--no-ple` en BF16 y Q8_0), el fichero de n-gram PLE/Engram (`--ple-only`, compartido), el cabezal de prediccion multi-token MTP (opcional, `--mtp`) y el proyector multimodal `mmproj-BF16.gguf`. Los 340 tensores de PLE/Engram, vision y MTP estan verificados bit a bit mediante SHA-256 para confirmar que no fueron alterados por la ablacion. La model card no documenta datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO, ya que al ser una edicion de pesos no se anaden.

## Capacidades

- Generacion de texto y razonamiento en un cuerpo MoE de 40 capas con expertos enrutados y compartidos.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`), con proyector multimodal `mmproj-BF16.gguf` separado.
- Prediccion multi-token (MTP) mediante cabezal especulativo opcional `mtp-Qwen4-35B-A3B-Abliterated-BF16.gguf`.
- Uso de n-gram PLE/Engram para memoria de contexto extendida mediante ficheros dedicados (`engram-BF16.gguf` y `engram-Q8_0`).
- Comportamiento "abliterated": se han atenuado los mecanismos de rechazo mediante edicion de pesos en capas 10-39.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, agentes, thinking mode ni audio.

## Casos de uso

- Investigacion sobre comportamiento de rechazo y seguridad en LLM: comparar respuestas del modelo abliterated frente a Qwen4-35B-A3B original para estudiar como se manifiesta el filtrado de contenido en los tensores de expertos editados.
- Evaluacion de sesgos y robustez en modelos abiertos: usar las variantes cuantizadas (por ejemplo UD-Q4_K_M de 35,18 GB) para ejecutar baterias de prompts en hardware asequible y medir cambios tras la ablacion.
- Generacion de datos sinteticos en dominios donde el modelo base rechaza peticiones: redaccion de escenarios de prueba, contenido de ficcion conflictiva o dialogos de entrenamiento para sistemas de moderacion.
- Analisis multimodal controlado: gracias al proyector `mmproj-BF16.gguf`, se pueden procesar capturas o imagenes junto con texto para tareas de descripcion y pregunta-respuesta visual.
- Despliegue local en estaciones de trabajo con llama.cpp: el formato GGUF dividido en shards permite cargar el cuerpo con `--no-ple` y anadir Engram segun la VRAM disponible para experimentos reproducibles sin infraestructura en la nube.
- Experimentos de decodificacion especulativa: el cabezal MTP separado (`--mtp`) permite medir ganancias de throughput frente a decodificacion autoregresiva estandar.
- Uso como base para fine-tuning ligero: al conservar intactos los tensores de vision, PLE y MTP, los adaptadores LoRA pueden entrenarse sobre el cuerpo abliterated sin degradar las componentes multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun variante: BF16 cuerpo 71,85 GB + engram BF16 40,96 GB (mas de 110 GB combinados); UD-Q8_K_XL 62,29 GB; Q8_0 cuerpo 37,32 GB + engram 40,96 GB (o 21,76 GB en Q8_0); UD-Q4_K_XL 36,24 GB; UD-Q4_K_M 35,18 GB; UD-IQ3_S 29,81 GB.
- Con cuantizacion UD-Q4_K_M o UD-IQ3_S y engram Q8_0 (21,76 GB) se requiere aproximadamente 57-65 GB de VRAM combinada, lo que exige GPU de clase profesional o configuracion multi-GPU.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 y Q8; dos RTX 4090 24 GB en NVLink o configuracion en serie para variantes Q4/IQ3. Una unica RTX 4090 no permite cargar el cuerpo completo junto con Engram.
- No cabe en GPU de consumo individual; la variante minima (UD-IQ3_S mas engram Q8_0) supera los 50 GB en conjunto.
- Despliegue: llama.cpp es la opcion principal por el formato GGUF y las banderas `--ple`, `--ple-only`, `--no-ple` y `--mtp`. vLLM, Ollama y TGI no tienen soporte documentado en la informacion disponible para esta distribucion fragmentada.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-GGUF | 20.480.458.752 | no disponible | BF16, Q8_0, UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-IQ3_S | Apache 2.0 | GGUF fragmentado |
| Qwen/Qwen4-35B-A3B (base) | 20.480.458.752 | no disponible | no disponible | Apache 2.0 | no disponible |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre el rendimiento comparado entre el modelo abliterated y el base, ni sobre otros modelos abliterated comparables en la misma categoria.

## Limitaciones y advertencias

- La ablacion elimina o atenua los mecanismos de rechazo: el modelo puede producir contenido que el base filtraria, con implicaciones legales y eticas segun jurisdiccion y caso de uso.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad frente al modelo base tras la edicion de `o_proj`, `down_proj` y `experts.down_proj`.
- Los ficheros UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M y UD-IQ3_S no estan descritos en la model card original, y su emparejamiento con Engram no esta registrado; usar con precaucion.
- El fichero `Qwen4-35B-A3B-engram-Q8_0.gguf_file` tiene una extension anomala (`.gguf_file`) y no esta documentado.
- El engram BF16 (40,96 GB) es obligatorio junto con el cuerpo BF16 y el Q8_0, lo que duplica practicamente el requisito de almacenamiento y VRAM.
- No hay informacion sobre sesgos conocidos, idiomas soportados, longitud de contexto efectiva ni riesgos especificos de alucinacion.
- El modelo base puede tener limitaciones de licencia adicionales no reflejadas en la etiqueta Apache 2.0; conviene revisar la model card de Qwen/Qwen4-35B-A3B.
- La edicion de pesos en BF16 sin fine-tuning posterior puede introducir degradaciones no medidas en tareas de razonamiento o codigo.
- Uso en produccion desaconsejado sin evaluacion previa de alineacion y sin moderacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado como `base_model` en los metadatos del Hub)
- Guia de uso: `USAGE.md` en el repositorio (incluye ejemplos con BF16 y banderas `--ple`, `--ple-only`, `--no-ple`, `--mtp`)
- Documentacion de llama.cpp para formato GGUF y banderas PLE/MTP: no disponible en la busqueda web realizada
