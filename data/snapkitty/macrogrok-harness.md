# Snapkitty/macrogrok-harness

## Resumen

macrogrok-harness es un repositorio de codigo, no un modelo de pesos entrenado, publicado por el usuario Snapkitty en Hugging Face bajo la libreria `custom`. Se trata de un arnes (harness) escrito en Rust que orquesta la ejecucion de los denominados macro-modelos de punto fijo MACROGROK y de un transformer propio llamado Transformer-X sobre CUDA, con kernels de atencion implementados con Tensor Cores WMMA, gestion explicita de memoria KV y un bucle de recuperacion aumentada (RAG) contra la API de Tavily.

El proyecto no distribuye pesos neuronales: no hay safetensors, GGUF ni ficheros de checkpoint en la informacion disponible. Lo que se publica es infraestructura de inferencia e investigacion: un host en Rust (tokio, cudarc 0.11, reqwest, half) que carga un transformer, ejecuta proyecciones QKV, atencion con Tensor Cores y MLP, y encadena busquedas externas cuando detecta una llamada a herramienta en formato JSON. La parte MACROGROK es un port en Rust de un simulador de punto fijo en formato Q1.14/Q3.12 que replica la semantica de un ejemplo en ensamblador.

Su relevancia es de nicho: sirve como banco de pruebas para tecnicas de atencion con WMMA, tiling de FlashAttention con softmax en linea, uso de TMA y mbarrier en Hopper, y para experimentar con atencion dispersa o hibrida mediante un hook en el kernel `attention_tc.cu`. No es un modelo utilizable para tareas generativas de proposito general sin aportar los pesos y la configuracion del transformer, que no se incluyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Transformer-X) con atencion Tensor Core WMMA; harness en Rust + kernels CUDA; modulo MACROGROK de punto fijo Q1.14/Q3.12 |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el KV-cache `AttentionMemory` se dimensiona como `[layers, heads, max_seq, head_dim]`; el valor de `max_seq` no se especifica) |
| Tipos de cuantizacion | no disponible; el harness usa precision `half` en entradas y `float` como acumulador en CUDA, y formatos de punto fijo Q1.14 y Q3.12 en MACROGROK |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license: BSL-1.1 / AGPL-3.0 / MPL-2.0, con licencia comercial propietaria alternativa; patent pending (BEL ESPRIT D ACCORD TRUST HOLDINGS INC.) |
| Formato de pesos | no disponible; el repositorio contiene codigo Rust y CUDA (`.cu`, `.ptx`), no pesos |

## Arquitectura y entrenamiento

El harness combina un host en Rust asincrono (tokio) con kernels CUDA compilados mediante `cudarc` 0.11 y `nvcc -arch=sm_80`. La atencion se implementa con instrucciones Tensor Core WMMA de 16x16x16 (con ruta `mma.sync` disponible), tiling de FlashAttention con softmax en linea, mascara causal, reducciones `__shfl_xor` para maximo y suma, y escritura de resultados en `half` a traves de memoria compartida. Para `head_dim` mayor que 16 (tipicamente 64 o 128) se aplica tiling externo en el eje de dimension de cabeza, tanto en la reduccion QK^T como en AV. El repositorio incluye ademas un fichero PTX para TMA y mbarrier en Hopper (`cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes`).

El modulo MACROGROK implementa en Rust un arnes de inferencia de 4 entradas en punto fijo que replica la semantica de `MACROGROK/examples/infer4.asm`: acumulacion `Q1.14*Q1.14>>4` en Q3.24, desplazamiento `>>12`, suma de sesgo en Q3.12, saturacion, umbral y actualizacion de estado `(3*STATE+TARGET)/4`. Se incluyen vectores de test en `src/macrogrok/tests`. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, porque el repositorio no entrena ningun modelo.

## Capacidades

- Ejecucion de inferencia de un transformer propio con atencion acelerada por Tensor Cores y KV-cache explicito (contiguo o paginado).
- Bucle de agente con llamada a herramientas: si la salida del transformer contiene un JSON de tool call, se invoca Tavily y se inyecta el resultado en el contexto para continuar la generacion.
- Recuperacion aumentada (RAG) asincrona contra la API de Tavily con `search_depth=advanced`.
- Hook de atencion dispersa o hibrida dentro de `attention_tc.cu`, permitiendo insertar mascara de esparsidad, estado lineal o IndexPool antes o despues del WMMA.
- Simulacion de inferencia en punto fijo Q1.14/Q3.12 con vectores de prueba, orientada a validar semantica de macro-modelos.
- Soporte de TMA y mbarrier en arquitecturas Hopper mediante PTX.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio ni soporte multilingue, porque el repositorio no incluye pesos que las respalden.

## Casos de uso

- Investigacion en kernels de atencion: el codigo sirve para experimentar con tiling de FlashAttention, softmax en linea y reducciones warp en CUDA, comparando la ruta WMMA con `mma.sync` en GPUs Ampere y Hopper.
- Prototipado de atencion dispersa o hibrida: el hook en `attention_tc.cu` permite insertar mascaras de esparsidad o estados lineales antes o despues del WMMA y medir el impacto en latencia y uso de memoria compartida.
- Validacion de macro-modelos en punto fijo: el modulo `macrogrok` con Q1.14/Q3.12 y sus tests permite verificar la semantica de `infer4` frente a la implementacion en ensamblador de referencia.
- Agentes con RAG externo: el bucle Transformer-X detecta tool calls JSON, consulta Tavily e inyecta resultados, util como base para asistentes que necesitan informacion actualizada.
- Banco de pruebas de TMA en Hopper: el fichero `tma_mbarrier.ptx` y las notas sobre `cuda::memcpy_async` permiten estudiar la carga de tensores 2D a memoria compartida de cluster con mbarrier.
- Educacion y formacion: el layout del repositorio (separacion entre host Rust, memoria KV, atencion, transformer y cliente RAG) lo hace util como material didactico para quien quiera entender el ensamblaje de un stack de inferencia completo.
- Base para integracion con modelos propios: quien disponga de pesos y configuracion de transformer compatibles puede usar el harness como runtime alternativo con control explicito de KV-cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no existir pesos ni configuracion de modelo publicados.
- GPU recomendadas: el codigo compila para `sm_80` (Ampere) y contiene rutas especificas para Hopper (TMA, mbarrier), por lo que el objetivo natural son A100 y H100. El uso de Tensor Cores WMMA es compatible con RTX 30xx y 40xx.
- GPU de consumo: no se puede confirmar que quepa en ninguna GPU de consumo concreta sin conocer el tamano del transformer; los kernels WMMA en si son compatibles con tarjetas consumer Ampere o superior.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, ya que el proyecto es un harness propio en Rust con kernels CUDA. El despliegue se realiza con `cargo build --release` y `nvcc -arch=sm_80 -ptx cuda/attention_tc.cu -o attention_tc.ptx`.
- Latencia y throughput: no disponibles.
- Dependencias de red: requiere `TAVILY_API_KEY` para el bucle RAG.

## Comparativa con modelos similares

No disponible. macrogrok-harness no es un modelo de pesos comparable con LLM de la misma categoria; es infraestructura de inferencia. Como referencia de categoria, podria compararse con otros runtimes de atencion optimizada (por ejemplo, implementaciones de FlashAttention o kernels de atencion en CUTLASS), pero la informacion proporcionada no incluye datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se distribuyen pesos ni configuracion de modelo: el repositorio no permite ejecutar inferencia generativa real sin aportar un transformer compatible.
- Ausencia total de datos de entrenamiento, evaluacion o benchmarks; no hay evidencia publicada de calidad de generacion.
- El numero de descargas y likes es cero y el repositorio es de un autor individual, sin validacion externa.
- La licencia es una tri-licencia no estandar (BSL-1.1 / AGPL-3.0 / MPL-2.0) con patente pendiente y una licencia comercial propietaria separada; el uso comercial bajo AGPL implica obligaciones de comparticion de codigo y de red, por lo que conviene revisar el texto de `LICENSE.tri` antes de integrarlo en produccion.
- El bucle RAG depende de un servicio externo de pago (Tavily) y de una clave API, lo que introduce latencia de red y dependencia de terceros.
- El KV-cache se reinicia al desbordar, lo que puede provocar perdida de contexto sin aviso explicito.
- El codigo CUDA esta atado a arquitecturas concretas (`sm_80` y rutas Hopper); no se garantiza portabilidad a otras GPUs sin recompilacion.
- Riesgo de seguridad: el hook de atencion y la inyeccion de resultados de busqueda externa en el contexto pueden ampliar la superficie de inyeccion de prompts si el contenido recuperado no se sanea.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica porque no hay modelo entrenado que evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/macrogrok-harness
- Codigo fuente en GitHub: https://github.com/SNAPKITTYWEST/macrogrok-harness
- Licencia tri-licencia: https://huggingface.co/Snapkitty/macrogrok-harness/blob/main/LICENSE.tri
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
