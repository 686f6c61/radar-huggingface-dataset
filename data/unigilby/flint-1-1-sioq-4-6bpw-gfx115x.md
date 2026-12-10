# unigilby/Flint-1.1-SiOQ-4.6bpw-gfx115x

## Resumen

Flint-1.1-SiOQ-4.6bpw-gfx115x es una cuantizacion empaquetada del modelo base RecursiveSI/flint-v1.1, un transformer de tipo mezcla de expertos (MoE) con 39.785 mil millones de parametros totales. La publica el usuario unigilby bajo licencia Apache-2.0 y esta dirigida especificamente a APUs AMD Strix Halo (arquitectura gfx1151, RDNA 3.5) con memoria unificada de 128 GiB. El paquete no contiene ficheros safetensors: usa el formato propietario SIOQ0001 v0.8.0, un contenedor de pesos con mmap de copia cero y kernels HIP nativos para la ISA grafica de AMD.

El problema que resuelve es el de servir un modelo MoE de casi 40.000 millones de parametros en hardware de consumo integrado sin GPU discreta, manteniendo una fidelidad numerica alta respecto al BF16 original. Para ello aplica una receta de cuantizacion mixta de 4.62 bits por peso (bpw) en disco: INT4 con Hadamard en las capas MoE enrutadas de 256 expertos e INT8 en atencion densa, expertos compartidos y lm_head, con normas, sesgos y embeddings en BF16 nativo.

La relevancia actual del paquete es doble: por un lado demuestra que un MoE de este tamano cabe en 21.4 GiB y se carga en 1.3 segundos en un APU Strix Halo; por otro, incluye un borrador especulativo (incoai/Flint-DFlash2) que eleva el decodificado codicioso a 93.2 tok/s con paridad exacta de 1024/1024 tokens frente al modelo sin cuantizar. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados; 49 capas segun la comparacion KL |
| Parametros totales | 39.785 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en la configuracion de servicio verificada (`--ctx 262144`) |
| Tipos de cuantizacion | SiOQ 4.62 bpw: HINT4_U4_LINEAR (INT4 con Hadamard) en MoE enrutado, HINT8_G128 (INT8 por grupos de 128) en atencion densa, expertos compartidos y lm_head, BF16 nativo en normas, sesgos y embeddings; cache KV en Q8_g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | SIOQ0001 v0.8.0 (`.sioq`), sin ficheros safetensors; 2 shards alineados a pagina de 4 KiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados y 49 capas, segun la descripcion de la pasada forward completa empleada en la medicion de divergencia KL. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base RecursiveSI/flint-v1.1 y no se reproducen en esta ficha. El modelo es de razonamiento con modo thinking siempre activo (etiquetas think por defecto).

La innovacion tecnica de este paquete es la pila SiOQ (Silicon-Optimized Quantization): un formato de pesos con mmap de copia cero y empaquetado de precision mixta orientado a maximizar el ancho de banda de memoria por generacion de ISA. La cuantizacion se hace directamente desde BF16 a INT8 con transformada de Hadamard (HINT4 y HINT8), y los kernels usan WMMA `iu8` nativos de gfx1151 con un contrato de 0 ULP entre M=1 y M=5. El paquete incluye ademas un borrador especulativo externo, incoai/Flint-DFlash2, cuantizado a Q4 en carga, y una cache de prefijo en disco (`.sioq-kv`) con recarga en frio de 10.80 a 16.66 ms para 4K tokens.

## Capacidades

- Generacion de texto conversacional y de codigo, con modo de razonamiento always-on mediante etiquetas think.
- Razonamiento matematico: 68/100 en gsm8k dentro de la suite de calidad del autor.
- Razonamiento de conocimiento general: 50/100 en mmlu en la misma suite.
- Seguimiento de instrucciones: 14/14 en los items completados de la categoria instructions.
- Contexto largo: 8/8 en la categoria long_context, con pruebas de aguja (needles) superadas a 65K y 131K tokens.
- Decodificacion especulativa con borrador externo DFlash2 y paridad exacta de 1024/1024 tokens en modo codicioso.
- Cache KV cuantizada en Q8 con grupos de 32 y cache de prefijo persistente en disco.
- Soporte de gramaticas forzadas (`FLINT_GRAMMAR_FORCE=1`) para salida estructurada.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento en estacion de trabajo local: un desarrollador con un APU Strix Halo puede servir el modelo con 262.144 tokens de contexto y obtener decodificado codicioso de 93.2 tok/s gracias al borrador especulativo, suficiente para iterar sobre problemas de codigo y matematicas sin salir del equipo.
- Analisis de repositorios y documentos largos: la ventana de 262K tokens y las pruebas de aguja superadas a 65K y 131K permiten cargar arboles de codigo o expedientes extensos y hacer preguntas sobre ellos en una sola pasada.
- Procesamiento por lotes con prefijos repetidos: la cache de prefijo en disco `.sioq-kv` recarga 4K tokens en 10.80-16.66 ms, lo que abarata pipelines que reutilizan un mismo system prompt o esquema de instrucciones en muchas peticiones.
- Servicio multiusuario modesto: con 4 asientos concurrentes y decodificado codicioso de 152.5 tok/s agregados, un unico APU puede atender a un equipo pequeno en tareas de generacion de codigo o resumen.
- Extraccion estructurada de datos: el soporte de gramaticas forzadas permite generar JSON u otros formatos validos sin postprocesado, util en pipelines de ingestion documental.
- Evaluacion y experimentacion con cuantizacion: el paquete documenta divergencia KL de 0.0729 en M=1 y 0.0489 en prefill, y 100.0% de acuerdo Top-1 frente al BF16, lo que lo convierte en una referencia reproducible para estudiar el impacto de INT4/INT8 mixto en MoE.
- Prototipado de inferencia sobre ROCm: el codigo de compilacion de `libflint_sioq_hip.so` con hipcc y `--offload-arch=gfx1151` sirve como base para portar la pila a otras ISA AMD.

## Benchmarks y rendimiento

Resultados medidos por el autor en AMD Strix Halo (gfx1151, 128 GiB) con `--ctx 262144 --seats 4` y el borrador DFlash2 en Q4:

| Metrica | Resultado | Protocolo |
|---|---:|---|
| Decodificado T=1.0, c=1 (codigo / chat) | 75.66 / 65.31 tok/s | 3 semillas, top_p=0.95, top_k=20 |
| Decodificado codicioso T=0, c=1, especulativo | 93.2 tok/s | Paridad exacta 1024/1024 tokens |
| Decodificado codicioso T=0, c=4 concurrente | 152.5 tok/s | +37.6% sobre la linea base previa |
| Prefill en frio pp2K / pp8K | 1.583 / 1.250 tok/s | Kernels WMMA `iu8` nativos |
| Carga en frio del modelo | 1.304 s | mmap de copia cero |
| Recarga de prefijo 4K desde NVMe | 10.80-16.66 ms | 66.6-94.6 MiB, `fwht4`/`q8` |
| Suite de calidad de 228 items | 140/228 (61.4%) | T=0, limite de 512 tokens por item |
| gsm8k / mmlu / instructions / long_context | 68/100, 50/100, 14/20, 8/8 | Misma suite |
| Divergencia KL M=1 / prefill | 0.0729 / 0.0489 | Forward completo de 49 capas frente a BF16 FP32 |
| Acuerdo Top-1 | 100.0% | Frente a referencia BF16 |

Nota del autor: el 61.4% global se explica porque la suite trunca a 512 tokens y el modelo razona siempre con etiquetas think; entre los items que emiten respuesta final dentro del limite, la precision es del 94.0%.

## Requisitos de hardware

- VRAM o memoria unificada: 21.414 GiB de pesos `.sioq` en dos shards de 15.92 y 5.49 GiB; el repo completo ocupa 23.0 GB. Requiere un APU con 128 GiB de memoria unificada para operar con contexto de 262K y 4 asientos.
- GPU objetivo: exclusivamente AMD Strix Halo (gfx1151, RDNA 3.5). El `layout_abi` del header es AMD_GFX115X, por lo que el paquete no es portable a NVIDIA ni a otras generaciones AMD sin reempaquetar.
- GPU de consumo: si, cabe en un APU Strix Halo. No es compatible con RTX 4090, A100 ni H100 por el ABI y por los kernels HIP especificos de gfx1151.
- Despliegue: requiere compilar `libflint_sioq_hip.so` desde el repositorio gilby/TensorFold (rama `sioq-v08-release`) con hipcc y `--offload-arch=gfx1151`, junto con la libreria gilby/sioq. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en 1.304 s, decodificado de 65 a 93 tok/s segun modo y 152.5 tok/s con 4 asientos concurrentes; prefill de 1.250 a 1.583 tok/s.
- Borrador especulativo: incoai/Flint-DFlash2 en BF16 ocupa 0.750 GiB y se cuantiza a Q4 en carga con `FLINT_DFLASH_Q4=1`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales conocidas del propio paquete y su base.

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Flint-1.1-SiOQ-4.6bpw-gfx115x | 39.785B totales (MoE 256 expertos) | 262.144 | SIOQ0001 v0.8.0 | Apache-2.0 | AMD Strix Halo gfx1151 |
| RecursiveSI/flint-v1.1 (BF16) | 39.785B totales | no disponible | safetensors BF16 | no disponible | GPU con ~75 GiB de memoria |
| incoai/Flint-DFlash2 | no disponible (borrador, 0.750 GiB BF16) | no disponible | BF16 | Apache-2.0 | Complementario, no autonomo |

No se han identificado en la informacion disponible otros paquetes cuantizados comparables del mismo modelo base ni alternativas MoE de tamano similar con soporte nativo para gfx1151.

## Limitaciones y advertencias

- Portabilidad nula: el `layout_abi=AMD_GFX115X` y los kernels `iu8` WMMA ligan el paquete a Strix Halo (gfx1151). No funciona en otras GPU AMD ni en NVIDIA sin reempaquetar y recompilar.
- Dependencia de una pila propietaria: el formato SIOQ0001 y los repositorios gilby/TensorFold y gilby/sioq no son estandar; la compilacion manual es un requisito y no hay integracion con frameworks de inferencia convencionales.
- Licencia: Apache-2.0 permite uso comercial del paquete, pero la licencia y condiciones del modelo base RecursiveSI/flint-v1.1 no se detallan en la informacion disponible y deben verificarse por separado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el modo de razonamiento always-on puede producir cadenas largas que agoten el presupuesto de tokens antes de emitir respuesta, como muestra el 61.4% de la suite con limite de 512 tokens.
- Idiomas: no hay informacion sobre cobertura linguistica; no se recomienda asumir soporte multilingue.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Rendimiento sensible al hardware: las cifras de throughput y latencia estan medidas en un unico equipo con 128 GiB de memoria unificada y 4 asientos; en configuraciones con menos memoria o contextos mas cortos no se garantizan.
- Madurez: el repositorio registra 0 descargas y 0 likes, y la version del formato (v0.8.0) sugiere una pila en evolucion; conviene fijar revisiones concretas en produccion.
- Cache de prefijo en disco: la recarga de `.sioq-kv` depende de NVMe y de instrucciones SSE4.2 para el CRC de hardware, lo que anade requisitos de plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/Flint-1.1-SiOQ-4.6bpw-gfx115x
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Borrador especulativo: https://huggingface.co/incoai/Flint-DFlash2
- Repositorio TensorFold: https://github.com/gilby/TensorFold
- Repositorio SiOQ: https://github.com/gilby/sioq
