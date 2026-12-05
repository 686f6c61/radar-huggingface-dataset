# prodbysimo/Qwen4-35B-A3B-DFlash2-loom-r9700

## Resumen

Qwen4-35B-A3B-DFlash2-loom-r9700 es un paquete de despliegue, no un modelo de pesos: contiene el programa Loom y los kernels necesarios para ejecutar Qwen4-35B-A3B (modelo base de Qwen) con un borrador de decodificacion especulativa DFlash2 sobre una GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, gfx1201). Lo publica el usuario independiente prodbysimo como build de aficionado, sin vinculacion con Qwen, AMD, Loom Fun ni RadixArk, y bajo licencia MIT. El repositorio no incluye pesos: el usuario debe descargar por separado los GGUF del modelo base (Q4_K_M) y del borrador DFlash2 (Q8_0).

El interes practico esta en que empaqueta por primera vez una pila completa de inferencia para Qwen4-35B-A3B con contexto de 131.072 tokens y decodificacion especulativa sobre hardware AMD de consumo profesional, algo que hasta la fecha no existia para Loom. El autor parchea el generador de loom-skills para soportar las hyper-connections de Qwen4, la atencion causal del borrador DFlash2 y el streaming de la tabla n-gram PLE desde disco, que no cabe en los 32 GB de VRAM de la tarjeta.

Las cifras reportadas por el autor en su propia maquina (Windows 11, con aplicaciones de fondo) son de 125-135 tok/s en decodificacion de texto corto, 159-163 tok/s en codigo y 56-58 tok/s tras prompts de 108k-129k tokens, con una tasa de aceptacion del borrador de en torno al 30-55 % segun la tarea. No hay comparacion de logits contra llama.cpp, por lo que la fidelidad numerica no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 40 capas (30 GDN + 10 de atencion con indexador disperso QSA), MoE de 256 expertos con 8 activos, 4 flujos de hyper-connection |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, 8 de 256 expertos) |
| Longitud de contexto | 131.072 tokens (2 filas, prefill en trozos de 512 tokens) |
| Tipos de cuantizacion | Modelo base en Q4_K_M; borrador DFlash2 en Q8_0; cache KV en F16 (30.720 bytes/token, ~4 GB a contexto completo) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el paquete Loom); pesos base Apache-2.0; borrador DFlash2 sin licencia especificada |
| Formato de pesos | GGUF (Q4_K_M para el modelo, Q8_0 para el borrador); el paquete en si son kernels y `model.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal GDN (30 capas) con 10 capas de atencion clasica que incorporan un indexador disperso QSA, y una capa MoE de 256 expertos con 8 activos por token. Una particularidad estructural son las 4 hyper-connections: en lugar de un unico flujo residual, Qwen4 mantiene cuatro flujos paralelos, lo que complica la lectura de estados ocultos por parte de cualquier modulo auxiliar (como un borrador especulativo). El autor documenta que la salida de la FFN de una capa solo se suma a los flujos dentro del kernel mixer de la capa siguiente, de modo que el tap debe colocarse justo despues de ese kernel, replicando el comportamiento de llama.cpp (`hc_stream_mean` de `t_layer_inp[i+1]`).

El borrador DFlash2 es un modelo de 5 capas que lee los estados ocultos de las capas 20, 24, 28, 32 y 36 del modelo objetivo, usa atencion causal y propone 3 tokens por adelantado. El paquete no entrena nada: es un artefacto de compilacion e integracion. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. La innovacion tecnica del paquete es la integracion del borrador con hyper-connections y el streaming desde disco de la tabla n-gram PLE, que no cabe en VRAM.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo (el generador no procesa la desactivacion del thinking).
- Generacion de codigo, con tasa de aceptacion del borrador especulativo del ~45 % en pruebas del autor.
- Contexto largo real: el autor verifica recuperacion de informacion (needle) a 2.300 y a 129.000 tokens.
- Tool calling: el autor advierte que el tokenizer compatible de Qwen marca las etiquetas de tool call como especiales y las elimina, por lo que hay que usar el `tokenizer.json` incluido en este repositorio para que las llamadas funcionen.
- Decodificacion especulativa con DFlash2 (3 tokens de avance, 5 capas, Q8_0).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: el bloque de vision se elimina en la configuracion de compilacion, por lo que no esta soportada en este paquete.

## Casos de uso

- Inferencia local de contexto largo sobre GPU AMD: el paquete permite procesar prompts de hasta 131k tokens en una R9700 sin desbordar a RAM del sistema, util para analisis de documentos extensos o bases de codigo completas en estaciones de trabajo con hardware AMD.
- Asistente de codigo en estacion de trabajo: con 159-163 tok/s en decodificacion de codigo y soporte de tool calling (usando el tokenizer correcto), es viable para autocompletado y generacion en editores y pipelines locales.
- Procesamiento de repositorios completos: la ventana de 131k tokens y el rendimiento de 56-58 tok/s tras prompts largos permiten tareas de revision, resumen o busqueda semantica sobre proyectos de tamano medio.
- Laboratorio de decodificacion especulativa: el paquete sirve como referencia reproducible para estudiar la integracion de borradores DFlash2 con modelos MoE con hyper-connections, incluyendo el parche documentado sobre donde leer los estados ocultos.
- Despliegue con API compatible OpenAI: `loom-serve` expone `/v1/chat/completions` en local, lo que permite conectar clientes existentes sin cambios de codigo.
- Evaluacion de hardware RDNA4: util para medir throughput y latencia reales de un modelo de 35B en una Radeon AI PRO R9700 con cuantizacion Q4_K_M, como base para decisiones de compra o dimensionado.

## Benchmarks y rendimiento

Datos medidos por el autor en una R9700 con Windows 11, hrx-loom 0.3.0 y aplicaciones de fondo abiertas. Son ejecuciones unicas, sin comparacion de logits contra llama.cpp.

| Prueba | Resultado |
|---|---|
| Coincidencia de salida con y sin drafting | Identica en 13/13 peticiones (`spec_check.py`) |
| Aceptacion del borrador | ~30 % en relato, ~45 % en codigo, 55 % en prompts de `spec_check` |
| Needle a 2.300 tokens | Encontrado |
| Needle a 129k tokens | Encontrado; prompt en 34,7 s (~3,7k tok/s), sin desbordar a RAM del sistema |
| Decodificacion, relato corto | 125-135 tok/s |
| Decodificacion, codigo | 159-163 tok/s |
| Decodificacion tras prompt de 108k / 129k | 58 / 56 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: exclusivamente AMD Radeon AI PRO R9700 (RDNA4, gfx1201). El autor solo compilo para `radeon-r9700`; otras tarjetas no funcionan.
- VRAM: el autor limita el pool a 28.900.000.000 bytes (~28,9 GB) para dejar espacio al escritorio; el script de build sugiere 47e9, pero esa cifra asume la tabla PLE en VRAM, y en la R9700 se hace streaming desde disco.
- Cache KV en F16: 30.720 bytes por token, unos 4 GB a contexto completo de 131k.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por la limitacion de software (solo R9700) y por el tamano del pool de memoria.
- Despliegue: `hrx-loom==0.3.0` con `loom-serve`; el primer arranque compila ~3.700 kernels y tarda varios minutos. No se soportan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Rendimiento: 125-163 tok/s en decodificacion corta y 56-58 tok/s tras prompts de ~100k tokens, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion especulativa | Hardware | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-loom-r9700 | 35B totales / 3B activos | 131.072 | Si (DFlash2, 3 tokens) | Solo R9700 (RDNA4) | MIT (paquete); pesos Apache-2.0 |
| Qwen4-35B-A3B (base, via llama.cpp) | 35B totales / 3B activos | Segun implementacion | No en esta configuracion | Multiples GPUs y CPU | Apache-2.0 |
| Qwen4-35B-A3B-GGUF (loom-fun) | 35B totales / 3B activos | Segun build | No | Loom, varias GPU | Apache-2.0 |

No se dispone de datos de rendimiento comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modo de pensamiento esta siempre activo: `enable_thinking: false` y `reasoning_effort: none` se ignoran porque esta version del generador no procesa el texto de desactivacion de la plantilla.
- Determinismo imperfecto: el mismo prompt a temperatura 0 puede producir texto ligeramente distinto (el autor reconoce que no ha investigado la causa).
- Sin verificacion de fidelidad numerica: no se han comparado logits contra llama.cpp, por lo que la correccion de la implementacion no esta validada.
- El repositorio no contiene pesos; hay que descargarlos de terceros y el borrador DFlash2 no tiene licencia declarada, lo que genera incertidumbre para uso comercial.
- El tokenizer compatible de Qwen elimina las etiquetas de tool call y de razonamiento como tokens especiales; usar el `tokenizer.json` del repositorio es obligatorio para que el tool calling funcione.
- El fichero MTP debe estar presente aunque no lo use nada, por requisito de `model.json`.
- Soporte de vision eliminado en la compilacion.
- Dependencia de hardware unico: solo R9700; no hay builds para otras GPU AMD ni para NVIDIA.
- Build de aficionado sin mantenimiento garantizado ni pruebas de produccion.
- Idiomas soportados no documentados.
- El autor no esta afiliado a Qwen, AMD, Loom Fun ni RadixArk.

## Enlaces

- Repositorio del paquete: https://huggingface.co/prodbysimo/Qwen4-35B-A3B-DFlash2-loom-r9700
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- GGUF del borrador DFlash2: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- Checkpoint original DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Generador loom-skills: https://github.com/loom-fun/loom-skills
