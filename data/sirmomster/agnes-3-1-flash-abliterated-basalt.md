# SirMomster/Agnes-3.1-Flash-abliterated-Basalt

## Resumen

Agnes-3.1-Flash-abliterated-Basalt es un empaquetado experimental en formato Basalt de un checkpoint comunitario de Agnes-3.1-Flash, un modelo de mezcla de expertos (MoE) de Agnes AI / Sapiens AI. El paquete lo publica SirMomster y transforma el checkpoint abliterated de genomechan (ya en BF16) y la version NVFP4 de sakamakismile en un unico archivo de 37,8 GB consumible por el motor de inferencia Basalt.

El modelo resuelve el problema de llevar un MoE multimodal de gran tamano a un formato de un solo archivo con cuantizacion heterogenea: expertos enrutados en NVFP4 sin calibrar, torre de vision, drafter MTP y tabla n-gram IQ4_NL, entre otras 19 secciones. Es relevante porque permite ejecutar localmente un MoE abliterated con contexto de 262.144 tokens sobre el motor Basalt, aunque se trata de una publicacion de prueba ("first upload, mainly a test") sin evaluacion exhaustiva.

El autor declara que el paquete compila correctamente y funciona en sus pruebas, con benchmarks limitados que no mostraron perdida clara, y advierte de que no esta afiliado ni es un lanzamiento oficial de los autores del modelo base. Los pesos no se han modificado respecto al checkpoint de origen: la conversion es de formato y reempaquetado de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con drafter MTP (multi-token prediction) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (perfil de expertos aprendido 48x256 - 48 expertos, top-k no indicado) |
| Longitud de contexto | 262.144 tokens (configurado con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (sin calibrar), int8 en denso y cabeza, FP8 en hyper-connections, IQ4_NL en tabla n-gram, KV cache int8 |
| Idiomas soportados | Ingles, chino, japones |
| Licencia | Apache-2.0 (pesos); MIT para Basalt y parches |
| Formato de pesos | Basalt (`.basalt`, archivo unico de 37,8 GB); parches en formato git patch |
| Pipeline | image-text-to-text (multimodal imagen-texto) |
| Tamano del archivo | 37.825.693.734 bytes (35,228 GiB), sha256 `017e9701917e784ea851f77ceb0a8cd344a38f25a387f5beb139e9227283d2d1` |
| Libreria | basalt |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con torre de vision, drafter MTP, hyper-connections (en `hc_fp8`) y una tabla n-gram en formato GGUF IQ4_NL (11.232 GiB). El perfil de expertos aprendido `qwen4exp-48x256.prof` (48 expertos de dimension 256) es requerido por el servidor y proviene del lanzamiento de pierpaolo. El paquete consta de 19 secciones: tokenizer, `dense_i8`, expertos enrutados NVFP4 (20,250 GiB), tabla n-gram, `mtp/*`, torre de vision, `head_i8`, `hc_fp8` y metadatos, con protocolo de chat `agnes`.

El entrenamiento, los datos de entrenamiento (numero de tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada; el autor no los detalla y remite al modelo base Agnes-AI/Agnes-3.1-Flash. La cadena de derivacion es: Agnes-AI/Agnes-3.1-Flash (original) -> genomechan/Agnes-3.1-Flash-abliterated (checkpoint BF16 abliterated) -> sakamakismile/Agnes-3.1-Flash-abliterated-NVFP4 (checkpoint NVFP4) -> este paquete Basalt. La conversion se hace con Basalt en el commit `eda2743a1` mas `patch/agnes-flash.patch` de pierpaolo y el parche adicional `fused-nvfp4-experts.patch` de SirMomster, que lee los tensores fused de expertos NVFP4 de ModelOpt (`gate_up_proj` / `down_proj`) sin reescribir pesos. Pipeline completo: base pack -> denso int8 -> cabeza int8 + hyper-connections FP8 -> deduplicacion a una copia. Los expertos NVFP4 no estan calibrados.

## Capacidades

- Generacion de texto y procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y respuestas de chat con protocolo `agnes`.
- Decodificacion especulativa mediante drafter MTP (`--spec 8`, 8 tokens especulativos).
- Contexto largo de hasta 262.144 tokens con KV cache en int8.
- Multilingue en ingles, chino y japones.
- Mezcla de expertos con enrutado dinamico (48 expertos, dimension 256).
- Visión dinamica (`--vision dynamic`) para procesar imagenes.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de reduccion de rechazos (abliterated) heredada del checkpoint de genomechan.

## Casos de uso

- Analisis de imagenes con descripcion y razonamiento: el modelo acepta entrada imagen-texto y mantiene contextos de 262.144 tokens, adecuado para documentos extensos con figuras y preguntas encadenadas.
- Asistentes multilingues en ingles, chino y japones: el soporte declarado de tres idiomas permite atender usuarios de esos mercados sin modelos separados.
- Generacion y procesamiento de texto de contexto muy largo: 262.144 tokens permiten cargar informes, codigo o transcripciones completas y consultar detalles sin recortes.
- Despliegue experimental en local con motor Basalt: el archivo unico `.basalt` de 35,2 GiB se sirve con `bin/basalt serve` y soporta decodificacion especulativa para reducir latencia.
- Investigacion sobre abliteration y cuantizacion NVFP4: sirve como referencia reproducible de conversion a un solo archivo y de lectura de expertos fused NVFP4.
- Prototipos de generacion asistida limitada por politicas: el checkpoint abliterated reduce rechazos, aunque cualquier uso comercial debe evaluar requisitos legales y de seguridad propios.
- Evaluacion de tecnicas de cuantizacion heterogenea: comparar calidad entre el BF16 abliterated, la version NVFP4 y este paquete Basalt en tareas de vision-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica solo que ejecuto benchmarks limitados que parecieron normales, sin perdida clara, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 35,228 GiB; junto con la tabla n-gram IQ4_NL (11,232 GiB) y el resto de secciones el repo suma 37,8 GB. Para servir con contexto completo (262.144 tokens) y KV cache int8 se requiere bastante mas que los pesos; no hay cifra oficial en la informacion.
- GPU recomendadas: hardware con al menos 40-80 GB de VRAM; no se especifica modelo concreto (A100, H100, etc. no disponible).
- Consumer GPU: no cabe en GPUs de consumo por el tamano de 35,2 GiB de pesos mas estado auxiliar.
- Despliegue: motor Basalt en el commit `eda2743a1` con `patch/agnes-flash.patch` aplicado; comandos: copiar `profiles/qwen4exp-48x256.prof` a `data/profiles/` y ejecutar `bin/basalt serve Agnes-3.1-Flash-abliterated-NVFP4.basalt --kv int8 --max-context 262144 --ple-io ram --vision dynamic --spec 8`.
- Opciones alternativas (vLLM, llama.cpp, Ollama, TGI): no disponible para este formato; el paquete depende del motor Basalt.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-abliterated-Basalt (este) | MoE multimodal, NVFP4 + int8 + FP8 | 262.144 | en, zh, ja | Apache-2.0 (MIT parches) | Archivo `.basalt` en HF, motor Basalt |
| Agnes-AI/Agnes-3.1-Flash | MoE multimodal (original) | no disponible | no disponible | Apache-2.0 | Checkpoint base en HF |
| genomechan/Agnes-3.1-Flash-abliterated | MoE multimodal BF16 abliterated | no disponible | no disponible | Apache-2.0 | Checkpoint BF16 en HF |
| sakamakismile/Agnes-3.1-Flash-abliterated-NVFP4 | MoE multimodal NVFP4 | no disponible | no disponible | Apache-2.0 | Checkpoint NVFP4 en HF |

## Limitaciones y advertencias

- Publicacion experimental de primera carga, sin evaluacion exhaustiva; pueden existir errores de conversion.
- Expertos NVFP4 sin calibrar; el impacto en calidad no esta medido con rigor.
- Abliteration heredada: reduce rechazos y no incorpora salvaguardas adicionales; evaluar el uso y cumplimiento normativo antes de produccion.
- Repositorio con 0 descargas y 0 likes registrados; sin comunidad que valide el paquete.
- Contexto e idiomas limitados a en, zh, ja; sin datos para castellano ni otras lenguas.
- Dependencia de un commit concreto del motor Basalt (`eda2743a1`) y de parches aplicados manualmente; la reproducibilidad exige seguir `patch/NOTES.md`.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Licencia Apache-2.0 en pesos y MIT en parches con avisos incluidos; el autor no se responsabiliza ni esta afiliado a Agnes AI, genomechan, sakamakismile ni pierpaolo.

## Enlaces

- Hugging Face: https://huggingface.co/SirMomster/Agnes-3.1-Flash-abliterated-Basalt
- Repositorio de documentacion y parches: https://github.com/SirMomster/Agnes-3.1-Flash-abliterated-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Checkpoint abliterated BF16: https://huggingface.co/genomechan/Agnes-3.1-Flash-abliterated
- Checkpoint NVFP4 de entrada: https://huggingface.co/sakamakismile/Agnes-3.1-Flash-abliterated-NVFP4
- Lanzamiento Basalt de referencia: https://huggingface.co/pierpaolo/Agnes-3.1-Flash-Basalt
