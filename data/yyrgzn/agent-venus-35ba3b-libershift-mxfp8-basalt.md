# yyrgzn/Agent-Venus-35BA3B-LiberShift-MXFP8-Basalt

## Resumen

Agent-Venus-35BA3B-LiberShift-MXFP8-Basalt es un empaquetado cuantizado del modelo Agent-Venus-35BA3B (inclusionAI / Venus Team, Ant Group), un modelo MoE de 35 000 millones de parametros totales y 3 000 millones activos derivado de la familia Qwen4-35B-A3B. El paquete ha sido creado por el usuario yyrgzn mediante la herramienta Basalt-Ada y esta compilado para GPUs NVIDIA Ada Lovelace (`sm_89`, serie RTX 40), incluyendo torre de vision, drafter MTP propio, drafter DFlash 2 y vocabulario de borrador en un unico archivo `.basalt` de 75,38 GiB.

El aporte principal es la receta de cuantizacion mixta: expertos enrutados en MXFP8 (tipo 46, codigos E4M3 con una escala de potencia de dos por cada 32 valores), matrices densas en Q8_0, tabla n-gram (PLE) mantenida en BF16 y cabeza de salida en int8 por fila. Ademas, se aplica la edicion LiberShift sobre el checkpoint BF16 antes de convertir, lo que redirige el componente de rechazo hacia una direccion de aceptacion medida en lugar de eliminarlo.

Es relevante ahora porque, frente al empaquetado de referencia que usa la tabla n-gram en Q8_0 (61,9 GB), esta variante prioriza precision en la tabla PLE (unos 19 GB mas de archivo) y ofrece un unico fichero autocontenido con protocolo de chat, API compatible con OpenAI y Anthropic, y capacidad de vision y video, pensado para desplegarse en una RTX 4090 de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (256 expertos enrutados por capa, top 8) sobre bloque Qwen4-35B-A3B; incluye atencion, GDN, QSA, hyper-connections (4 streams, rango 256), torre de vision, drafter MTP y drafter DFlash 2 |
| Parametros totales | 35B (nominal, segun nombre del modelo base) |
| Parametros activos | 3B (nominal, segun nombre del modelo base) |
| Longitud de contexto | Configurable hasta 1 048 576 tokens (`--max-context`); valor por defecto 8 192 |
| Tipos de cuantizacion | Expertos MXFP8 (E4M3, escala potencia de dos por 32 valores); densas Q8_0; hyper-connections int8 (`hc8`); tabla n-gram PLE en BF16; cabeza de salida int8 por fila (`head_i8`); embedding Q8_0; MTP con densos Q8_0/BF16 y expertos Q2_0; DFlash 2 con proyecciones Q8_0/NVFP4 y convoluciones/selector en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh), segun la model card |
| Licencia | Apache-2.0 (heredada del checkpoint base); motor Basalt bajo MIT; metodo LiberShift bajo Apache-2.0; drafter DFlash 2 bajo Apache-2.0 |
| Formato de pesos | `.basalt` (Basalt-Ada, formato version 2, 19 secciones), archivo unico de 80 943 209 098 bytes (75,38 GiB) |

Otras especificaciones del paquete:

| Seccion | Tamano |
|---|---|
| Expertos enrutados | 30,94 GiB |
| gguf (tabla n-gram + embedding) | 41,30 GiB |
| dense | 0,75 GiB |
| vision | 0,84 GiB |
| dflash2 | 0,39 GiB |
| hc8 | 0,35 GiB |
| head_i8 | 0,47 GiB |
| mtp | 0,28 GiB |

SHA-256 del archivo: `06F62DFEB365AEB4CF0E9F95DC695C60D7157813B5B4272BB2BB455A145E7C73`.

## Arquitectura y entrenamiento

El modelo base es Agent-Venus-35BA3B, de inclusionAI (Venus Team, Ant Group), construido sobre Qwen4-35B-A3B. Es una arquitectura MoE con 256 expertos enrutados por capa y seleccion top-8, junto con matrices de atencion, GDN (gated delta net), QSA y mecanismos de hyper-connection (4 streams, rango 256). El paquete anade una torre de vision como parte del pipeline `image-text-to-text` y conserva la capa MTP (multi-token prediction) del checkpoint como drafter propio con su vocabulario de borrador.

Sobre el checkpoint BF16 (141 shards) se aplico primero la edicion LiberShift con los parametros `q=0.9775` (objetivo sobre el 2,25% superior de atomos), `gamma=0.6`, direcciones por capa, ranking por eficiencia y thinking desactivado, lo que edito 12 shards. Despues se convirtio con `Basalt-Ada convert.py` usando `--experts-mxfp8 0-39`, `--dense-q8-0`, `--ple-q bf16`, `--head-i8`, drafter `incoai-Qwen4-35B-A3B-DFlash2` y 16 workers. La conversion es solo CPU; el entorno usado fue RTX 4090 de 48 GB, Windows 11, Python 3.12, torch 2.14.1+cu130 y transformers 5.27.1.

El drafter DFlash 2 es el block drafter de incoai, con 5 capas, capas objetivo 19/23/27/31/35, proyecciones en Q8_0/NVFP4 donde caben, y convoluciones y selector en BF16. La decodificacion especulativa verifica los tokens propuestos, de modo que la salida greedy es identica con o sin drafting; `--spec 0` lo desactiva. No se han publicado numeros de KLD ni de perplejidad para este paquete; la receta sigue el pack 8-bit publicado de Basalt-Ada (expertos MXFP8 + proyecciones densas Q8_0), que segun el autor queda mas cerca de BF16 que el pack NVFP4.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento de largo alcance: la prueba end-to-end documenta la resolucion correcta de un problema de teoria de numeros tras razonamiento extenso.
- Codigo y matematicas: herencia de la serie Qwen4-35B-A3B (capacidades declaradas por el modelo base, no verificadas de forma independiente en este paquete).
- Vision: entrada de imagenes y video mediante `--vision dynamic`; imagenes hasta 16 384 tokens fusionados y video hasta 12 288 tokens por defecto.
- Generacion especulativa: drafter MTP propio y drafter DFlash 2 de bloques, con sesgo de longitud `--spec 32` en el ejemplo de ejecucion.
- Contexto largo: hasta 1 048 576 tokens con KV cache int8 (`--kv int8`) y pool de 1 048 576 (`--kv-pool`).
- Serving con API compatible con OpenAI y Anthropic en `127.0.0.1:8090` por defecto.
- Protocolo de chat y tokenizer incluidos dentro del archivo `.basalt`.
- No se menciona soporte de tool calling, function calling ni modo thinking en la informacion disponible; la edicion LiberShift se aplico con thinking desactivado.

## Casos de uso

- Razonamiento matematico de largo alcance en produccion o investigacion: con hasta 1 048 576 tokens de contexto y KV cache int8, el modelo puede sostener cadenas de razonamiento extensas sobre un problema antes de responder, como se comprobo con el problema de teoria de numeros de la prueba end-to-end.
- Asistente multimodal local en estacion de trabajo: el paquete incluye torre de vision y soporte de video, por lo que se puede servir un asistente image-text-to-text sin dependencias externas en una RTX 4090 de 48 GB.
- Evaluacion de modelos agenticos derivados de Qwen4: al integrar drafter DFlash 2 y MTP, es util como banco de pruebas de decodificacion especulativa en GPUs Ada, comparando throughput con `--spec 32` y `--spec 0` manteniendo salida greedy identica.
- Sustitucion de API en desarrollos existentes: la API compatible con OpenAI y Anthropic permite apuntar clientes existentes a `127.0.0.1:8090` sin reescribir integraciones.
- Analisis de documentos largos y transcripciones: el contexto configurable hasta 1M tokens y el pool de KV de 1M entradas permiten procesar lotes de documentos o conversaciones extensas en un unico fichero.
- Entornos con aislamiento de red o datos sensibles: un unico `.basalt` autocontenido (pesos, tokenizer, protocolo de chat, vision y drafters) simplifica el despliegue en maquinas aisladas.
- Investigacion sobre edicion de comportamiento: el paquete es un ejemplo reproducible de la edicion LiberShift (top 2,25%, `gamma=0.6`) sobre un checkpoint MoE BF16 de 35B, util para comparar con el punto mas conservador de Qwen4-35B-A3B (top 2%, `gamma=0.3`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no midio KLD ni perplejidad para este paquete. La unica verificacion funcional reportada es: integridad de las 19 secciones por SHA-256, metadatos (expertos MXFP8 en capas 0-39, filas PLE en BF16, presencia de DFlash 2 y MTP) y una ejecucion end-to-end en RTX 4090 de 48 GB con respuesta correcta a un problema de teoria de numeros (log `ada-av4mx8ls-20261227T135615.txt`).

## Requisitos de hardware

- Archivo de 75,38 GiB; la model card recomienda una RTX 4090 de 48 GB (variante de VRAM extendida) y el entorno de conversion se ejecuto en esa misma GPU.
- Memoria RAM adicional: con `--ple-io ram` la tabla n-gram BF16 ocupa unos 38,1 GiB de RAM; sin esa opcion se lee desde SSD.
- GPUs soportadas: tarjetas NVIDIA Ada Lovelace (`sm_89`), es decir, serie RTX 40. Requiere el fork Ada de Basalt (el formato `bf16` para PLE no esta disponible en el build Basalt-RTX40, que solo ofrece `iq4_nl` y `q8_0`).
- No cabe en GPUs consumer de 16 o 24 GB en esta configuracion; el propio autor indica la variante de 48 GB.
- Despliegue: `basalt.exe serve` con el archivo `.basalt`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Parametros de servicio de ejemplo: `--kv int8 --max-context 524288 --kv-pool 1048576 --max-running 4 --drafter dflash2 --spec 32 --port 8090 --vision dynamic`.
- Latencia y throughput: no disponibles; solo se indica que el drafting verificado no altera la salida greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-LiberShift-MXFP8-Basalt (este) | 35B totales / 3B activos (nominal) | Hasta 1 048 576 tokens | Sin benchmarks publicados; integridad verificada y prueba funcional en RTX 4090 48 GB | Apache-2.0 | `.basalt` 75,38 GiB (PLE en BF16); Basalt-Ada, `sm_89` |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MXFP8-Basalt | No disponible en la informacion (familia 35B-A3B) | No disponible | No disponible | No disponible | `.basalt` 61,9 GB; misma receta salvo tabla n-gram en Q8_0 |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos (nominal) | No disponible | No disponible | Apache-2.0 | Checkpoint BF16 (sin cuantizar) |
| Qwen4-35B-A3B (Qwen team) | 35B totales / 3B activos (nominal) | No disponible | No disponible | No disponible | Modelo base de la familia |

## Limitaciones y advertencias

- El comportamiento de rechazo del checkpoint ha sido editado deliberadamente mediante LiberShift; el autor incluye un aviso de seguridad indicando que se proporciona bajo su responsabilidad y que el componente de rechazo se redirige, no se elimina. Esto lo hace inadecuado como modelo de proposito general sin controles adicionales.
- El punto `q/gamma` usado (top 2,25%, `gamma=0.6`) se copia del empaquetado Swift-Qwen4-35B-A3B y no se barrio sobre este checkpoint; el autor senala el punto top 2%, `gamma=0.3` como alternativa mas conservadora.
- No es un lanzamiento oficial de Qwen: es un derivado de Agent-Venus-35BA3B y, por tanto, de Qwen4-35B-A3B.
- No hay medidas de calidad (KLD, perplejidad, benchmarks) que permitan cuantificar la perdida respecto a BF16; la verificacion se limita a integridad, metadatos y una prueba funcional.
- La dependencia del build Basalt-Ada para `sm_89` limita el despliegue a GPUs Ada Lovelace; opciones de inferencia alternativas no estan documentadas.
- El requisito de 38,1 GiB de RAM para `--ple-io ram` es elevado y, sin esa opcion, la lectura de la tabla n-gram desde SSD puede afectar a la latencia.
- Idiomas declarados solo en y zh; no hay informacion sobre rendimiento en castellano.
- El modelo solo tiene 0 likes y unas 2 188 descargas en el momento de la consulta; el ecosistema comunitario de validacion es reducido.
- Riesgo de alucinacion inherente a modelos de lenguaje: no hay datos especificos para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyrgzn/Agent-Venus-35BA3B-LiberShift-MXFP8-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Empaquetado de referencia: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Documentacion del pack 8-bit para qwen4-35b-a3b: https://github.com/KurrynDev13/Basalt-Ada/blob/main/docs/model-file/qwen4-35b-a3b.md#the-8-bit-pack
- Metodo LiberShift: https://github.com/akumaburn/LiberShift
- Drafter DFlash 2 (incoai): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
