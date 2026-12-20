# Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF es una cuantizacion GGUF hibrida publicada por el usuario Plebestrian sobre el modelo base SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF, que a su vez deriva de ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B orientado a razonar con menos tokens. El modelo es un Mixture of Experts (MoE) de 35B parametros totales con aproximadamente 3B activos por token, segun la nomenclatura A3B, y ha sido sometido a un proceso de abliteracion sobre 78 tensores de las capas 8 a 33 para eliminar el comportamiento de rechazo.

La variante D8H sustituye las proyecciones densas, la cabeza de salida y la capa MTP por tensores Q8_0 reconstruidos a partir de los pesos BF16 originales, manteniendo el resto en IQ3_S con asignacion GSQ-RCO. El objetivo declarado es acelerar la inferencia en GPUs Pascal como la Tesla P100, donde los tensores densos en Q8_0 rinden mejor que los de baja precision. El autor reporta aproximadamente 90 tokens por segundo en chat y 117 tokens por segundo escribiendo codigo sobre una unica P100 de 16 GB con el motor Strata a 256k de contexto, lo que supone entre un 14 y un 19 por ciento mas de velocidad que el IQ3_S original de SC117.

Es relevante ahora porque demuestra una tecnica practica de cuantizacion mixta orientada a hardware antiguo de datacenter, con metadatos detallados de evaluacion y un parche de motor publicado, aunque se trata de un proyecto de aficionado con verificaciones parciales y sin garantia de calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (SSM + atencion) con capa MTP para decodificacion especulativa; inferida de los tensores `ssm_out`, `attn_output` y `blk.40` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmacion en la model card) |
| Longitud de contexto | 256k (configuracion de referencia usada por el autor con Strata) |
| Tipos de cuantizacion | IQ3_S para el cuerpo, Q8_0 para proyecciones densas, cabeza de salida, capa MTP y `blk.2.ffn_down_exps`; PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `other` / `mixed-per-file` (Apache 2.0 citada en el disclaimer, secciones 7 y 8) |
| Formato de pesos | GGUF (dos shards por variante: D8H y Q8_0 de referencia) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B, un transformer MoE con componentes de espacio de estados (SSM) y atencion, mas una capa MTP (multi-token prediction) usada para decodificacion especulativa. Los tensores presentes en el repo (`attn_qkv_gate`, `attn_q`, `attn_output`, `ssm_out`, `ffn_down_exps`, `blk.40`) confirman esa mezcla. El fine-tune Swift de UkisAI reduce el numero de tokens de razonamiento respecto al Qwen4 original, y la cuantizacion GSQ-RCO de ISTA-DASLab aplica asignacion de tipos por capa con un perfil de expertos y un vocabulario de borrador reutilizables.

La abliteracion de SC117 edita 78 tensores en las capas 8 a 33: 26 `ssm_out`/`attn_output`, 26 proyecciones down del experto compartido y 26 proyecciones down de expertos enrutados. La variante D8H de Plebestrian sustituye 74 proyecciones densas, la cabeza de salida (`output.weight`, de Q6_K a Q8_0), `blk.2.ffn_down_exps` (de IQ2_S a Q8_0) y la capa MTP `blk.40` (de Q4_K a Q8_0) por tensores Q8_0. Esos Q8_0 se reconstruyeron aplicando la edicion de SC117 (dos direcciones por capa y tipo de tensor, invertidas a fuerzas 1,75 y 1,50) sobre los pesos BF16 de Swift, un metodo validado contra el LoRA publicado de SC117 para Qwen4 regular pero solo parcialmente comprobable en Swift. El autor advierte que en `blk.27.attn_output` y `blk.33.ssm_out` las direcciones pueden estar unos 20 grados desviadas, lo que haria la edicion de esos dos tensores aproximadamente un 45-50 por ciento incorrecta. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y codigo, con velocidades reportadas de 90 y 117 tokens por segundo respectivamente en una P100.
- Razonamiento con modo de pensamiento reducido (herencia del fine-tune Swift), con etiquetas think en la salida.
- Edicion de archivos de codigo de gran tamano: el autor mide un 14 por ciento de mejora frente al IQ3_S base editando un archivo de 30k tokens.
- Decodificacion especulativa mediante la capa MTP `blk.40`, compatible con el vocabulario de borrador `draft_vocab_en_code.bin`.
- Perfil de expertos precalculado (`expert-profile-scream.bin`) para enrutamiento optimizado en Strata.
- Comportamiento sin rechazo por abliteracion: responde a peticiones que otros modelos rechazan.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en GPU de datacenter antigua: sobre una Tesla P100 de 16 GB con Strata a 256k de contexto, el modelo genera codigo a unos 117 tokens por segundo, lo que permite usarlo como autocompletado o chat de programacion sin depender de GPUs modernas.
- Edicion de archivos grandes en flujos de refactorizacion: la ventana de 256k y la mejora medida del 14 por ciento frente al IQ3_S base al editar un archivo de 30k tokens lo hacen adecuado para tareas de modificacion de codigo en repositorios medianos en una sola pasada.
- Despliegue en infraestructura con Pascal: el formato Q8_0 en capas densas aprovecha mejor el ancho de banda de memoria de la P100 que los tensores de baja precision, por lo que encaja en servidores heredados con varias P100 y sin tensor cores.
- Investigacion sobre abliteracion y cuantizacion mixta: el repo incluye un Q8_0 de referencia reconstruido y metricas de divergencia KL, lo que permite estudiar el impacto de la abliteracion y de la cuantizacion sobre el comportamiento de rechazo.
- Experimentos de decodificacion especulativa: la capa MTP en Q8_0 y el vocabulario de borrador publicado permiten probar tecnicas de speculative decoding en motores compatibles con GGUF.
- Evaluacion comparativa de motores de inferencia: el parche `strata-local-fixes.patch` y los datos de TESTING.md facilitan reproducir las mediciones de rendimiento en P100 y RX 6600 XT para comparar motores.
- Base para fine-tunes sin censura en entornos controlados: al estar abliterado y ser un MoE de 35B con 3B activos, sirve como punto de partida para ajustes especificos donde se requiera evitar rechazos, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de velocidad y divergencia KL frente al IQ3_S de SC117 y al Q8_0 reconstruido:

| Metrica | D8H frente a IQ3_S de SC117 | Contexto |
|---|---|---|
| Velocidad en chat | +16 por ciento | P100 16 GB, Strata, 256k |
| Velocidad escribiendo codigo | +19 por ciento | P100 16 GB, Strata, 256k |
| Edicion de archivo de 30k tokens | +14 por ciento | P100 16 GB, Strata, 256k |
| Media de velocidad | +16 por ciento | P100 16 GB, Strata, 256k |
| Distancia a Q8_0 abliterado (KL) | ~5 por ciento mas cerca | Referencia Q8_0 reconstruido |
| RX 6600 XT | -8,5 por ciento frente a IQ3_S de SC117 | GPU con dp4a |

## Requisitos de hardware

- VRAM estimada: el shard principal D8H ocupa 17,8 GB y el segundo shard 41 GB (tabla PLE en BF16), por lo que la carga completa ronda los 58,8 GB; en una P100 de 16 GB el autor lo ejecuta con el motor Strata, lo que implica offload o carga parcial no detallada.
- GPU recomendadas: Tesla P100 de 16 GB es el objetivo declarado; en GPUs con `dp4a` o tensor cores (por ejemplo RX 6600 XT) el D8H es un 8,5 por ciento mas lento que el IQ3_S de SC117, por lo que alli conviene usar los cuantos GSQ-RCO originales o de mayor precision.
- Cabe en consumer GPU: no disponible de forma directa; el tamano de 17,8 GB del shard principal excede los 16 GB de una RTX 4090, por lo que requeriria offload o cuantizaciones adicionales no publicadas.
- Opciones de despliegue: Strata (motor de referencia, con parche `strata-local-fixes.patch`), llama.cpp y Ollama por compatibilidad GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: ~90 tokens por segundo en chat y ~117 tokens por segundo en codigo sobre una P100 de 16 GB a 256k de contexto con Strata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H (este) | 56,4B totales, ~3B activos por nombre | 256k | +16 por ciento en P100 frente a IQ3_S de SC117; -8,5 por ciento en RX 6600 XT | mixed-per-file / Apache 2.0 | Hugging Face, 2.452 descargas |
| SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | mismo modelo base | no disponible | linea base de velocidad y KL | no disponible | Hugging Face |
| Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF | mismo esquema D8H sobre Qwen4 regular | no disponible | misma receta, sin fine-tune Swift | no disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | modelo base sin cuantizar | no disponible | sin abliterar | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterado: responde a peticiones que otros modelos rechazan, incluido contenido potencialmente danino, peligroso o ilegal; el autor declina toda responsabilidad sobre las salidas.
- La reconstruccion Q8_0 de los tensores abliterados es propia del autor y solo se valido parcialmente; en `blk.27.attn_output` y `blk.33.ssm_out` el error de direccion puede ser de unos 20 grados, con edicion erronea del 45-50 por ciento.
- El Q8_0 de referencia no tiene pruebas de capacidad propias, solo mediciones de tasa de rechazo.
- Mediciones realizadas en una unica maquina y con scripts mayoritariamente generados con Claude sin revision linea por linea; los resultados pueden no generalizarse.
- El rendimiento empeora en GPUs con `dp4a` o tensor cores (un 8,5 por ciento mas lento en RX 6600 XT), por lo que no es la opcion recomendada fuera de Pascal.
- Licencia `mixed-per-file`: cada archivo puede tener condiciones distintas; revisar `LICENSES/README.md` antes de uso comercial.
- Idiomas soportados no documentados; el vocabulario de borrador y las pruebas del autor se centran en ingles y codigo.
- El segundo shard contiene la tabla PLE en BF16 (41 GB), lo que condiciona el despliegue en memoria.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Proyecto de aficionado; ni SC117 ni UkisAI han respaldado estos archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF
- Modelo base (abliterado GSQ-RCO): https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base original (Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante D8H sobre Qwen4 regular: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Licencias del repo: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF/blob/main/LICENSES/README.md
- Detalles de pruebas: TESTING.md en el mismo repositorio de Hugging Face
