# thetrung/qwen4-35b-a3b-iq3-xxs-basalt

## Resumen

`thetrung/qwen4-35b-a3b-iq3-xxs-basalt` es un empaquetado en formato `basalt` de una cuantizacion GSQ-RCO IQ3_XXS del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. El paquete lo publica el usuario `thetrung` y esta pensado para servirse exclusivamente en el runtime `basalt`, un fork del ecosistema de inferencia local de ese mismo autor.

El pack integra en un unico archivo `.basalt` de 29.229.916.459 bytes (unos 27,2 GiB) tanto los pesos cuantizados del modelo base como un drafter de bloques DFlash 2 de aproximadamente 430 MB, de modo que la decodificacion especulativa viene incorporada sin descargas adicionales. La cuantizacion mezcla formatos IQ2/IQ3 en los expertos enrutados con Q4_K, Q5_K, Q6_K y Q8_0 en las proyecciones densas, y deja las hiperconexiones en BF16.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 35B en hardware con unos 27 GiB de memoria de video o RAM unificada, con contexto configurable de hasta 180.224 tokens segun la model card, y con aceleracion por decodificacion especulativa verificada de forma exacta. Es un artefacto de nicho, con una descarga y cero likes en el momento de la consulta, y no una release oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con hiperconexiones; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (aproximadamente 35.000 millones) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Hasta 180.224 tokens en el runtime basalt (`--max-context 180224`) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS: expertos enrutados en IQ2/IQ3, proyecciones densas en Q4_K/Q5_K/Q6_K/Q8_0, hiperconexiones en BF16; 20 tensores densos `attn_k`/`attn_v` requantizados a Q8_0 en la v2; drafter con proyecciones en NVFP4 o Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack (`.basalt`), 29.229.916.459 bytes (~27,2 GiB); fuente GGUF GSQ-RCO IQ3_XXS |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card menciona explicitamente "hyper-connections", un mecanismo de conexiones residuales generalizadas que se mantienen en BF16 tras la conversion para no degradar la precision.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras fases de alineamiento. Tampoco se documenta la arquitectura interna detallada (numero de capas, dimension de atencion, numero de expertos por capa). Lo que si se detalla es el proceso de conversion: los pesos provienen del GGUF `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` y se convierten con `tools/convert/convert.py` en modo `--no-vision --compat-bf16`, con verificacion byte a byte de 1.022 tensores. La v2 del pack corrige 20 tensores densos `attn_k`/`attn_v` (bloques 3, 7, ..., 39) requantizandolos de BF16 a Q8_0 y reescribiendo sus filas en `dense.index` con `kind=0`, `code_bits=8`, `group_elems=32`, para que el cargador native-dense del motor los acepte; se verifico con una replica del gate (250/250 tensores elegibles pasan).

La innovacion tecnica principal del pack es el drafter DFlash 2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) incrustado como seccion `dflash2`. Los borradores se verifican de forma exacta, por lo que el redondeo de las proyecciones del drafter (NVFP4 donde las dimensiones encajan, Q8_0 en el resto) afecta a la velocidad y no a la salida generada.

## Capacidades

- Generacion de texto autoregresiva en modo texto, sin soporte de vision: la model card indica que el GGUF de origen no contiene tensores de vision.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan resultados que las cuantifiquen.
- Decodificacion especulativa integrada mediante el drafter DFlash 2, con verificacion exacta de los borradores.
- Contexto largo: el runtime admite `--max-context 180224` tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Soporte multilingue: no disponible; la model card no declara idiomas.
- Tool calling, function calling y uso como agente: no disponible; no se documenta en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Cuantizacion agresiva de expertos (IQ2/IQ3) que permite cargar el modelo en aproximadamente 27 GiB.

## Casos de uso

- Inferencia local de un MoE de 35B en una unica GPU de 32 GB o en un Mac con memoria unificada de 32 GB o mas: el pack ocupa unos 27,2 GiB, por lo que cabe en RTX 5090 (32 GB), A6000 (48 GB) o Apple Silicon de gama alta, con margen para la cache KV si se usa `--kv nvfp4`.
- Servicio de generacion de texto con contexto muy largo: la ventana de hasta 180.224 tokens permite procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin troceado.
- Evaluacion de la decodificacion especulativa DFlash 2: el pack permite medir la ganancia de throughput del drafter frente a la decodificacion autoregresiva estandar en el runtime basalt, con la garantia de que la salida es identica.
- Prototipado de pipelines de agentes con requisitos de memoria ajustados: al activar solo unos 3B de parametros por token, el coste por token es bajo comparado con un modelo denso de 35B, lo que facilita iterar en local.
- Reproduccion y auditoria de cuantizaciones: el proceso de conversion esta documentado con comandos exactos, verificacion byte a byte y un sha256 publico (`79f059d66e379db44b94b34b07e986728d707ea510f8f54b4c51a7b67d9a6067`), lo que permite reconstruir el pack y comprobar su integridad.
- Investigacion sobre formatos de empaquetado: el formato `.basalt` con secciones (`dense`, `dflash2`) y un `dense.index` con filas de 19 campos sirve como caso de estudio de diseno de contenedores de pesos cuantizados con rollback de secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27,2 GiB para los pesos (29.229.916.459 bytes), mas la cache KV. Con `--kv nvfp4` el consumo adicional de la cache se reduce, pero no se proporciona una cifra concreta para 180.224 tokens de contexto.
- GPU recomendadas: RTX 5090 (32 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB). En GPUs de 24 GB el pack no cabe completo en VRAM.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con margen ajustado; no en RTX 4090 de 24 GB salvo con offload parcial a RAM del sistema.
- Opciones de despliegue: exclusivamente el runtime `basalt` (`./bin/basalt serve --model Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS.basalt`), compilado desde `https://github.com/thetrung/basalt` con `make`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card advierte de que los packs autoconvertidos corren mas lento que los packs oficiales optimizados de basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thetrung/qwen4-35b-a3b-iq3-xxs-basalt | 35B totales, ~3B activos | Hasta 180.224 tokens (runtime basalt) | Sin benchmarks publicados | Apache-2.0 | Hugging Face, formato `.basalt`, 1 descarga |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible en la informacion | No disponible | Apache-2.0 (segun el pack) | Hugging Face, pesos completos |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | No disponible en la informacion | No disponible | Apache-2.0 (segun el pack) | Hugging Face, formato GGUF |

La comparativa se limita a los tres artefactos citados en la model card; no se dispone de datos de benchmarks ni de contexto de los dos primeros para establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- Sin datos de benchmarks: no hay ninguna cifra publicada de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento real de la cuantizacion IQ3_XXS frente al modelo base es desconocido.
- Cuantizacion muy agresiva: los expertos enrutados en IQ2/IQ3 introducen perdida de precision que puede degradar tareas sensibles como matematicas, codigo o razonamiento de varios pasos.
- Solo texto: el pack se convirtio con `--no-vision` y el GGUF de origen no lleva tensores de vision; cualquier capacidad multimodal del modelo base Qwen4-35B-A3B queda fuera.
- Dependencia total del runtime basalt: no es un GGUF ni safetensors estandar; sin el motor `basalt` el archivo no es utilizable, y el propio autor advierte de que los packs autoconvertidos son mas lentos que los oficiales.
- Idiomas no declarados: la model card no especifica cobertura linguistica, por lo que no se puede garantizar un buen comportamiento multilingue.
- Repositorio de nicho: 1 descarga y 0 likes en el momento de la consulta, sin comunidad que haya validado el artefacto; el sha256 publicado ayuda a verificar integridad, pero no calidad.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el drafter tienen autores distintos (`Qwen/Qwen4-35B-A3B` y `RadixArk/Qwen4-35B-A3B-Dflash2`) cuyas condiciones conviene revisar por separado.
- Riesgo de alucinacion: no cuantificado para este pack; es una caracteristica general de los modelos de lenguaje sin datos especificos que la mitiguen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetrung/qwen4-35b-a3b-iq3-xxs-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime basalt: https://github.com/thetrung/basalt
