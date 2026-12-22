# Scotland/Muse-Glimmer-1.5-30B-LLMRQ3

## Resumen

Muse-Glimmer-1.5-30B-LLMRQ3 es una cuantizacion de 3 bits del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario Scotland. Se trata de un artefacto de inferencia empaquetado para `llm-rs`, un motor escrito en Rust puro con soporte CUDA, y no de un modelo entrenado desde cero: el trabajo del autor consiste en comprimir el backbone de texto de 27,9B parametros (52 capas) y un drafter especulativo DFlash-2 de 5 capas (2,77B) mediante el esquema propietario `llmrquant` v2 (`LQ3_64`/`LQ3_64T`, 3,25 bits por peso con rotacion Walsh-Hadamard-32).

La relevancia practica es clara: el resultado cabe integramente en una unica GPU de 16 GB (12,4 GB para el backbone mas 1,63 GB para el drafter, con 0 capas en host) incluso con una ventana de contexto de 262.144 tokens y cache KV cuantizada a q4. Segun las mediciones del autor en una RTX 5080, se alcanzan 203,1 tok/s de decodificacion en modo greedy con DFlash-2 activo a 256K de contexto, unos 2.601 tok/s de prefill en frio a 5K y una retencion exacta del 100% en la prueba de aguja en pajar a 5K.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque conviene tener presente que los pesos solo son consumibles por `llm-rs`: no hay conversion publicada a GGUF ni a safetensors cuantizados estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con atencion SWA-2048 en capas locales y Global NoPE en capas globales; drafter DFlash-2 de 5 capas con difusion por bloques en paralelo y selector Viterbi |
| Parametros totales | 27,85B en el backbone de texto; 2,77B en el drafter DFlash-2 (30,62B en total) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | `LQ3_64` y `LQ3_64T` a 3,25 bpw (Hadamard-32) para el backbone; `LQ4_64` a 4,25 bpw para el LM head y el drafter; `Q8_0` para los codebooks del selector; cache KV en q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.llmrq` (formato propietario de `llm-rs`); no se publican safetensors ni GGUF |
| Tamano en disco | 11,71 GB (backbone) + 1,59 GB (drafter) = 13,3 GB totales; factor de compresion 4,76x y 3,49x frente a BF16 |
| Requisito de VRAM | 12,4 GB + 1,63 GB en GPU de 16 GB, con 0 capas en host |

## Arquitectura y entrenamiento

El backbone es un transformer denso de 52 capas y 27,85B parametros con una mezcla de atencion local de ventana deslizante de 2048 tokens (SWA-2048) y capas globales sin codificacion posicional (Global NoPE), lo que explica su capacidad de sostener 256K de contexto con un coste de cache razonable. El LM head tiene dimensiones 202.048 x 6.656 y se mantiene en `LQ4_64` para no degradar la distribucion de salida. El componente DFlash-2 es un drafter de 5 capas que genera bloques de 16 tokens en paralelo mediante difusion por bloques y un selector Viterbi con codebooks `Q8_0`; se usa como modelo asistente para decodificacion especulativa.

El entrenamiento original del modelo base no esta documentado en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es el proceso de cuantizacion: una unica pasada en GPU con `llm-rs --convert` sobre los safetensors BF16 de origen, aplicando rotacion Walsh-Hadamard-32 en linea (`fwht32`) para repartir los valores atipicos en bloques de 32 elementos antes de una cuantizacion asimetrica 3-bit de 8x64 (208 bytes por cada 512 pesos). En prefill, `llm-rs` rota las activaciones una vez por capa en lugar de rotar los pesos desquantizados, lo que permite alimentar GEMMs de Tensor Core a plena tasa con `CUBLAS_COMPUTE_16F`. La proyeccion `down` del SwiGLU usa el layout transpuesto `LQ3_64T` en orden neuron-major, lo que habilita la verificacion con Tensor Core sin spills y el salto dinamico de SwiGLU durante la decodificacion especulativa.

La fidelidad de pesos frente al BF16 de origen, medida en 16 capas muestreadas en profundidad y en el LM head completo, es de coseno medio 0,98564 y SQNR de 15,42 dB para el backbone (16,94% de RMSE relativo), y de coseno 0,99629 y SQNR 21,30 dB para el LM head. La perplejidad a 5K es de 1,0506 en FP16 frente a 1,0516 en FP32, sin deriva apreciable de prefill.

## Capacidades

- Generacion de texto autoregresiva con ventana de 262.144 tokens.
- Razonamiento con soporte de modo de pensamiento nativo: la model card menciona el token especial `<|start|>assistant to=self` para trazas de razonamiento.
- Tool calling nativo con el formato ATEM de Muse-Glimmer.
- Decodificacion especulativa acelerada con el drafter DFlash-2, que acepta 6,20 a 6,67 tokens por pasada en los escenarios medidos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el modelo base parece incluir una torre de vision, pero esta release la omite explicitamente para maximizar el margen de contexto en GPUs de 16 GB, por lo que no hay soporte multimodal en estos pesos.
- Compatibilidad de API con clientes OpenAI y Anthropic (`/v1/chat/completions` y `/v1/messages`), lo que permite conectar OpenCode, Claude Code, Cursor, Cline y Open WebUI.
- Recuperacion de informacion en contexto largo: 100% de exactitud en la prueba de aguja en pajar a 5K segun el autor.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con 203,1 tok/s de decodificacion greedy a 256K de contexto en una RTX 5080 y compatibilidad directa con Cursor, Cline y Claude Code, el modelo puede gestionar sesiones de edicion sobre repositorios completos sin salir de la maquina ni enviar codigo a la nube.
- Atencion al cliente multi-turno con contexto largo: la ventana de 262.144 tokens permite mantener el historial completo de una conversacion y documentacion de producto en el mismo prompt, con una cache KV en q4 que cabe en 12,4 GB.
- Analisis de documentos extensos y contratos: el 100% de recall en la prueba de aguja a 5K y el prefill de 2.601 tok/s a 5K hacen viable procesar expedientes largos y responder preguntas concretas sobre ellos en una sola pasada.
- Agentes autonomos con tool calling: el soporte nativo de ATEM y de razonamiento con etiquetas think, combinado con la API compatible con OpenAI, permite construir bucles de agente con llamadas a funciones sin adaptadores adicionales.
- Despliegue en hardware de consumo: al caber en 16 GB con 0 capas en host, es una opcion para prototipos y demos en una unica GPU consumer, algo inusual en un modelo de 30B.
- Servidor de inferencia self-hosted en Rust: `llm-rs serve` expone endpoints OpenAI y Anthropic con una sola dependencia binaria, util para entornos con requisitos estrictos de cadena de suministro o de auditoria de dependencias.
- Evaluacion de tecnicas de cuantizacion extrema: el paquete incluye mediciones de fidelidad por capa y de perplejidad que lo convierten en una referencia practica para estudiar el impacto de 3,25 bpw con rotacion Hadamard.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una RTX 5080 de 16 GB (`sm_120a`):

| Modo | Contexto | KV Cache | VRAM (objetivo + drafter) | Capas en GPU | Prefill en frio | Decodificacion | Tiempo por pasada |
|---|---:|---|---:|---:|---:|---:|---:|
| 1 token simple (CUDA Graph) | 262.144 | q4 | 11,2-12,4 GB | 52 / 52 | 2.489-2.859 tok/s | 61,1-66,4 tok/s | ~16 ms |
| DFlash-2 (`--dflash`) | 8.192 | q4 | 11,2 + 1,63 GB | 52 / 52 | 2.859 tok/s (4K) | 190,7 tok/s (6,20 tok/pasada) | 32,5 ms |
| DFlash-2 (`--dflash`) | 262.144 | q4 | 12,4 + 1,63 GB | 52 / 52 | 2.601 tok/s (5K + ingesta) | 203,1 tok/s (6,67 tok/pasada) | 32,8 ms |

Fidelidad de pesos frente al BF16 de origen:

| Componente | Formato | Bits/peso | Coseno medio | RMSE relativo | SQNR |
|---|---|---:|---:|---:|---:|
| LM Head (`output.weight`) | `LQ4_64` | 4,25 bpw | 0,99629 | 8,61% | 21,30 dB |
| Atencion (`q`, `k`, `v`, `gate`, `o`) | `LQ3_64` | 3,25 bpw | 0,98563 | 16,94% | 15,42 dB |
| SwiGLU MLP (`gate`, `up`) | `LQ3_64` | 3,25 bpw | 0,98562 | 16,95% | 15,42 dB |
| SwiGLU MLP (`down`, transpuesto) | `LQ3_64T` | 3,25 bpw | 0,98567 | 16,92% | 15,43 dB |
| Backbone de 52 capas (global) | `LQ3_64` / `LQ3_64T` | 3,25 bpw | 0,98564 | 16,94% | 15,42 dB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La perplejidad a 5K es de 1,0506 en FP16 frente a 1,0516 en FP32.

## Requisitos de hardware

- VRAM estimada: 12,4 GB para el backbone con cache KV q4 a 256K y 1,63 GB adicionales si se activa el drafter DFlash-2; 11,2 GB para el backbone con contexto de 8K.
- GPU recomendadas: el autor valida en RTX 5080 de 16 GB (`sm_120a`). Cualquier GPU con 16 GB o mas y soporte CUDA deberia poder ejecutarlo, aunque no hay mediciones publicadas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en tarjetas de 16 GB como la RTX 5080; en una RTX 4090 de 24 GB queda margen adicional para contexto o cache de mayor precision.
- Opciones de despliegue: exclusivamente `llm-rs`, disponible como binario precompilado en GitHub Releases o compilando con `cargo build --release` (sin dependencias externas de crate). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, y no existen conversiones a GGUF.
- Latencia y throughput: 32,5 a 32,8 ms por pasada con DFlash-2, 61,1 a 66,4 tok/s en decodificacion de un token sin drafter, 190,7 a 203,1 tok/s con drafter, y 2.489 a 2.859 tok/s de prefill en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motores soportados |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LLMRQ3 (esta ficha) | 27,85B + 2,77B drafter | 262.144 | `LQ3_64` 3,25 bpw propietaria | Apache 2.0 | Solo `llm-rs` |
| Muse-Glimmer-1.5-30B (BF16 de origen) | 27,85B | 262.144 | BF16 | No disponible en la informacion | Ecosistema estandar de transformers |
| Muse-Glimmer-1.5-30B-assistant (drafter) | 2,77B | No disponible | BF16 | No disponible en la informacion | Ecosistema estandar de transformers |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas de calidad. La ventaja diferencial de esta release es el empaquetado en 16 GB con contexto de 256K y decodificacion especulativa integrada; su principal desventaja es la dependencia de un unico motor.

## Limitaciones y advertencias

- La cuantizacion a 3,25 bpw introduce un RMSE relativo del 16,94% en el backbone; aunque el coseno medio es 0,98564, no hay evaluaciones de calidad de tarea (razonamiento, codigo, matematicas) que confirmen que la degradacion sea despreciable en uso real.
- Los pesos solo son consumibles por `llm-rs`; no hay conversion a GGUF, safetensors ni ningun formato estandar, lo que limita la portabilidad y crea dependencia de un proyecto mantenido por un unico autor.
- La torre de vision del modelo base se omite en esta release, por lo que no hay capacidades multimodales.
- Los idiomas soportados no estan documentados; no hay garantia de rendimiento fuera del ingles.
- El drafter DFlash-2 anade 1,63 GB de VRAM y requiere pasar `--dflash`; sin el, la decodificacion cae a 61-66 tok/s.
- Los benchmarks publicados proceden de una unica configuracion (RTX 5080, `sm_120a`) y no han sido replicados por terceros.
- Riesgo de alucinacion inherente a un modelo base de 30B sin datos publicados de alineacion; no se documenta si hubo RLHF o DPO.
- La licencia Apache 2.0 del artefacto no aclara explicitamente las condiciones del modelo base subyacente, que aparecen como "no disponible" en la informacion proporcionada; conviene verificar la licencia de `meta-models/Muse-Glimmer-1.5-30B` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Scotland/Muse-Glimmer-1.5-30B-LLMRQ3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter asociado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor `llm-rs` en GitHub: https://github.com/gtasnail/llm-rs
- Binarios precompilados de `llm-rs`: https://github.com/gtasnail/llm-rs/releases
- Discord del proyecto: https://discord.gg/mDRRBzGXsM
- Contacto del autor: kyle@llm-rs.com
