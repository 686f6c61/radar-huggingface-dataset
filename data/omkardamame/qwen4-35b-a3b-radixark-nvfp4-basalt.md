# omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-RadixArk-NVFP4-Basalt es un paquete cuantizado y autocontenido del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetado por el usuario omkardamame para su motor de inferencia Basalt. Se distribuye como un unico fichero `.basalt` de 46,2 GB (43,0 GiB) que integra pesos cuantizados, torre de vision, cabezas de decodificacion especulativa y una tabla de n-gramas por capa (PLE) almacenada en disco. El objetivo declarado es ejecutar un modelo MoE de 35.000 millones de parametros totales en GPUs consumer Blackwell de 16 GB de VRAM sin degradar en exceso el rendimiento en tool calling.

El modelo base es un Mixture of Experts con 35B parametros totales y 3B activos por token, con capacidades multimodales (pipeline image-text-to-text). La innovacion del paquete RadixArk radica en la cuantizacion NVFP4 calibrada de los expertos enrutados, combinada con proyecciones densas en Q6_K/Q8_0 y hyper-connections en BF16, mas una PLE de 21,8 GB en Q8_0 que se lee directamente desde NVMe sin ocupar VRAM ni RAM.

Es relevante porque demuestra una via practica para desplegar modelos MoE multimodales grandes en hardware de consumo con contexto de hasta 884.736 tokens (int8 KV cache) y decodificacion especulativa integrada. El repositorio no incluye la model card del modelo base ni los idiomas soportados, y la licencia se marca como `other` porque el drafter de RadixArk no incluye fichero de licencia en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, con hyper-connections |
| Parametros totales | 35B (heredado del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B por token (heredado del nombre del modelo base) |
| Longitud de contexto | 884.736 tokens (864K) con KV cache int8 |
| Tipos de cuantizacion | NVFP4 calibrado (expertos enrutados), Q6_K/Q8_0 (proyecciones densas), BF16 (hyper-connections y torre de vision), Q8_0 (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | other (base Apache-2.0; drafter sin fichero de licencia) |
| Formato de pesos | `.basalt` (paquete propietario del motor Basalt) |
| Tamano del fichero | 46.176.597.864 bytes (46,2 GB / 43,0 GiB) |
| SHA-256 | ee4d78e1dddf6905fb0426b62c3d8fc91a5ff3e64a0a642cd7dbeffa0507aee6 |
| Tabla PLE | 21,8 GB en Q8_0, leida desde NVMe (`--ple-io direct`) |
| Drafters incluidos | RadixArk/Qwen4-35B-A3B-Dflash2 (`--spec 8 --suffix-draft 2`) + MTP |
| Torre de vision | BF16, incluida en el paquete |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts multimodal: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por token a costa de requerir el conjunto completo de pesos en memoria o disco. El paquete RadixArk introduce dos elementos diferenciales. Primero, los expertos enrutados se cuantizan a NVFP4 con calibracion (procedente de RadixArk/Qwen4-35B-A3B-NVFP4), mientras que las proyecciones densas se mantienen en Q6_K/Q8_0 y las hyper-connections en BF16 para preservar calidad. Segundo, se incorpora una tabla de n-gramas por capa (PLE) de 21,8 GB en Q8_0 que se lee directamente desde NVMe mediante `--ple-io direct`, sin consumir VRAM ni RAM.

El paquete integra ademas decodificacion especulativa mediante el drafter DFlash 2 de RadixArk (`--spec 8 --suffix-draft 2`) y MTP, con una tasa de aceptacion medida del 80,2% en la configuracion verificada. La torre de vision se mantiene en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card del paquete no los reproduce.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (sin detalle en la model card del paquete).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision BF16; se verifico entrada de 12 MP (`PASS`).
- Tool calling / function calling: evaluado con `bfcl_v4` con un 81,7% de acierto (98/120) en la configuracion verificada.
- Contexto largo: relleno de 820K tokens verificado (`PASS`) con 5.695 t/s de prefill y 133,1 t/s de decode.
- Decodificacion especulativa integrada (DFlash 2 + MTP) con hasta 516,2 t/s de decode medio.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Tool calling en produccion sobre GPU consumer: el paquete mantiene un 81,7% en `bfcl_v4`, lo que permite integrar el modelo como planificador de funciones en agentes ligeros desplegados en una RTX 5070 Ti de 16 GB, con la PLE en NVMe para no saturar VRAM.
- Analisis de documentos largos: con 884.736 tokens de contexto int8, se pueden procesar contratos, expedientes o bases de codigo completas en una sola pasada, usando el prefill de 5.695 t/s medido en el relleno de 820K.
- Procesamiento de imagenes de alta resolucion: la torre de vision BF16 verificada a 12 MP permite clasificar, describir o extraer datos de fotografias, planos o capturas sin reescalado agresivo.
- Asistente local multimodal: al caber en 16 GB de VRAM en GPUs Blackwell consumer, se puede desplegar como asistente de escritorio con vision y contexto largo, manteniendo la PLE en disco para liberar memoria.
- Generacion de codigo asistida con contexto de repositorio: el contexto de 864K tokens permite incluir varios ficheros y el historial de conversacion, y el tool calling habilita integraciones con ejecutores de tests o linters.
- Evaluacion y prototipado de agentes multi-paso: la decodificacion a 516 t/s reduce la latencia en bucles de razonamiento con multiples llamadas a herramientas, adecuado para experimentacion en investigacion.
- Sustitucion de modelos densos en estaciones de trabajo con una sola GPU: el MoE con 3B activos ofrece un coste por token bajo frente a modelos densos de tamano comparable, con el conjunto completo de pesos en NVMe y solo los expertos activos en VRAM.

## Benchmarks y rendimiento

Resultados verificados por el autor en RTX 5070 Ti 16 GB, 30 GiB RAM, N=332, 0 errores HTTP, con el motor `basalt-062-qol-072` (commit `3fd5abe3e`) y la configuracion indicada en la model card.

| Benchmark | Resultado | Control mismo dia |
|---|---|---|
| Total (N=332) | 255/332 (76,8%) | 258/332 (77,7%), p=0,690 |
| bfcl_v4 (120) | 98/120 (81,7%) | 99/120 (82,5%) |
| Decode medio (N=332) | 516,2 t/s (80,2% aceptacion DFlash 2) | no disponible |
| Relleno de contexto 820K | 5.695 t/s prefill / 133,1 t/s decode (PASS) | no disponible |
| Vision 12 MP | PASS | no disponible |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B en la informacion disponible.

## Requisitos de hardware

- VRAM: disenado para 16 GB. La PLE de 21,8 GB se lee desde NVMe (`--ple-io direct`), por lo que no consume VRAM ni RAM; se requiere almacenamiento NVMe rapido.
- GPUs objetivo: RTX 5060 Ti 16 GB, RTX 5070 Ti 16 GB y RTX 5080 16 GB (Blackwell). No se documenta soporte en generaciones anteriores.
- RAM: la configuracion verificada usa 30 GiB de RAM del sistema.
- Cabe en GPU consumer: si, en las tres GPU Blackwell de 16 GB citadas.
- Despliegue: exclusivamente mediante el motor Basalt (`omkardamame/basalt-062-qol-072`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion verificada: `--kv int8 --max-context 884736 --spec 8 --suffix-draft 2 --vision dynamic --ple-row-cache 4194304 --conversation-cache-mib 1024 --conversation-cache-disk-mib 0 --vram-reserve-mib 384 --max-running 1`.
- Latencia y throughput: 516,2 t/s de decode medio (N=332); 5.695 t/s de prefill y 133,1 t/s de decode en relleno de 820K tokens.
- Almacenamiento: fichero de 46,2 GB mas la PLE de 21,8 GB; se recomienda NVMe con suficiente ancho de banda para la lectura directa de la PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RadixArk-NVFP4-Basalt (este) | 35B totales / 3B activos | 884.736 | NVFP4 + Q6_K/Q8_0 + BF16 | other | `.basalt` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 original | Apache-2.0 | safetensors (no confirmado) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 calibrado | no disponible | no disponible |
| Paquete `IQ4_NL` de 34,4 GB (mencionado en la model card) | 35B totales / 3B activos | no disponible | IQ4_NL PLE | no disponible | `.basalt` |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el formato `.basalt` no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue a la implementacion de omkardamame.
- Licencia `other`: el paquete no puede considerarse Apache-2.0 aunque el modelo base lo sea, porque el drafter RadixArk/Qwen4-35B-A3B-Dflash2 no incluye fichero de licencia en Hugging Face. Es necesario aclarar los terminos antes de uso comercial.
- El paquete `IQ4_NL` de 34,4 GB reduce el rendimiento en `bfcl_v4` a 75,8-79,2% frente a 81,7-83,3% del paquete NVFP4; el autor reconoce esta perdida como motivo del mayor tamano de este paquete.
- Los benchmarks son del autor, con N=332 y un unico hardware (RTX 5070 Ti 16 GB); no hay validacion independiente.
- La PLE se lee desde NVMe: un disco lento degradara el throughput de forma significativa.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base en la informacion disponible.
- No se especifican los idiomas soportados, lo que impide garantizar calidad en castellano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- El contexto maximo de 884.736 tokens depende de KV cache int8 y de la configuracion exacta del motor; no se garantiza en otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Expertos NVFP4 calibrados: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (original): https://github.com/jesdga95/basalt
- Motor Basalt (build verificado): https://github.com/omkardamame/basalt-062-qol-072
