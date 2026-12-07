# Roland2531/Huihui-Qwen3.8-27B-abliterated-RDNA

## Resumen

Huihui-Qwen3.8-27B-abliterated-RDNA es una distribucion de pesos cuantizados en formato GGUF del modelo Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (con los mecanismos de rechazo atenuados) del Qwen3.8 de 27B. La publica el usuario Roland2531 y esta especificamente calibrada para inferencia nativa sobre GPUs AMD con arquitectura RDNA mediante el motor propietario RDNA-QuantKit, no para llama.cpp estandar.

El repositorio incluye dos cuantizaciones calibradas sobre cuatro dominios (WikiText-2, multi-dominio, PyDoc y OOD-Tech): Q3G-PERM de 3 bits (9,88 GiB, 3,206 bpw, KLD medio de 0,1396) y S4-8b de 2 bits con vector quantization 4D (7,05 GiB, 2,305 bpw, KLD de 0,3200). Ademas incorpora un sidecar MTP-Q4I de 208,9 MiB para decodificacion especulativa sin perdida (MTP3 + FR-Spec).

El modelo base tiene 26.895.998.464 parametros (unos 26,9 mil millones) y esta pensado para ejecutarse en GPUs de consumo AMD RDNA4 como la RX 9070, con presupuestos de VRAM de 8 a 16 GB. Su relevancia radica en ofrecer una via practica para correr un modelo de ~27B en hardware AMD de gama alta sin depender de CUDA ni de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8); cuantizacion RDNA-GGUF v3 con codebook gaussiano permutado y vector quantization 4D |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 64K (mencionado para el formato S4-8b); el ejemplo de servidor usa MaxCtx 16384 |
| Tipos de cuantizacion | Q3G-PERM (3 bits, 3,206 bpw) y S4-8b (2 bits, 2,305 bpw); sidecar MTP-Q4I |
| Idiomas soportados | chino (zh), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF personalizado (requiere RDNA-QuantKit v2.18.2+; no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27B parametros, derivado de Qwen3.8 y sometido a un proceso de "abliteration" que elimina o atenua las capas de rechazo del modelo original. Sobre esa base, el autor aplica una cuantizacion calibrada en cuatro dominios con un codebook gaussiano permutado para el formato Q3G-PERM y vector quantization 4D de 2 bits para S4-8b. El proceso de calibracion busca minimizar la divergencia KL respecto a la referencia BF16, con resultados de KLD medio de 0,1396 y 0,3200 respectivamente.

La innovacion tecnica principal es el sidecar MTP-Q4I, que implementa decodificacion especulativa multi-token (MTP3) junto con FR-Spec, descrita como sin perdida (lossless) con K=3. Esto permite acelerar la generacion sin degradar la calidad. El motor de inferencia RDNA-QuantKit esta escrito especificamente para HIP/ROCm sobre RDNA y soporta KV cache con copy-on-write de memoria fija y seleccion automatica de GPU discreta con `--device auto`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en chino, ingles y japones.
- Razonamiento y respuesta a instrucciones (modelo de tipo chat).
- Generacion de codigo y matematicas (capacidades heredadas del Qwen3.8 base, aunque no se detallan en la model card).
- Modo "abliterated": menor tendencia a rechazar peticiones, lo que afecta al comportamiento en dominios sensibles.
- Decodificacion especulativa acelerada mediante el sidecar MTP-Q4I.
- Soporte de contexto largo (hasta 64K en el formato S4-8b).
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en GPUs AMD RDNA4 (RX 9070 y similares): el formato S4-8b de 7,05 GiB cabe en GPUs de 8-12 GB de VRAM, permitiendo correr un modelo de ~27B en hardware de consumo AMD sin CUDA.
- Despliegue con contexto largo: el formato S4-8b esta pensado para contextos de hasta 64K, util para analisis de documentos extensos o conversaciones prolongadas.
- Servidor de chat local: el script `start_rdna_server.ps1` levanta un servidor en el puerto 8090 con contexto configurable, adecuado para prototipos y uso personal.
- Aceleracion de generacion en produccion ligera: el sidecar MTP-Q4I reduce la latencia mediante decodificacion especulativa lossless con K=3.
- Experimentacion con modelos sin censura: la variante abliterated permite estudiar comportamiento del modelo en dominios donde el original rechazaria peticiones.
- Evaluacion de tecnicas de cuantizacion: los formatos Q3G-PERM y S4-8b con metricas KLD publicadas sirven para comparar estrategias de compresion en hardware AMD.

## Benchmarks y rendimiento

| Formato | Tamano | bpw | KLD medio (4 dominios) | WikiText-2 PPL (BF16 5,19) | Multi-Dominio PPL (BF16 8,34) | PyDoc PPL (BF16 1,70) | OOD-Tech PPL (BF16 2,78) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3G-PERM | 9,88 GiB | 3,206 | 0,1396 | 5,56 | 8,89 | 2,01 | 3,02 |
| S4-8b | 7,05 GiB | 2,305 | 0,3200 | 6,79 | 10,11 | 2,45 | 3,50 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q3G-PERM requiere 16 GB o mas; S4-8b cabe en GPUs de 8-12 GB.
- GPU recomendadas: AMD RDNA4, en particular RX 9070; el motor usa HIP/ROCm y `--device auto` para seleccionar la GPU discreta.
- No compatible con GPUs NVIDIA/CUDA ni con llama.cpp estandar; requiere RDNA-QuantKit v2.18.2+ (Windows x64) y ROCm7-Comgr-DLL para uso offline.
- Opciones de despliegue: RDNA-QuantKit con `start_rdna_server.ps1`; soporta `--cpu-embd` para descargar embeddings a CPU y liberar VRAM.
- Latencia y throughput: no disponibles; el sidecar MTP-Q4I ofrece aceleracion por decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-RDNA | ~26,9 B | hasta 64K | Apache 2.0 | GGUF personalizado, solo RDNA-QuantKit |
| Qwen3.8-27B (base) | ~27 B | no disponible | Apache 2.0 | safetensors, ampliamente disponible |
| Huihui-Qwen3.8-27B-abliterated (sin cuantizar) | ~27 B | no disponible | Apache 2.0 | pesos originales, requiere hardware mayor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El formato GGUF es personalizado y no se puede cargar con llama.cpp, Ollama ni vLLM estandar; requiere el motor RDNA-QuantKit, lo que limita la portabilidad.
- Solo funciona en GPUs AMD RDNA con ROCm/HIP; no hay soporte CUDA.
- La variante abliterated reduce los rechazos del modelo, lo que puede producir contenido inapropiado o inseguro en produccion.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva (especialmente en S4-8b con KLD 0,3200).
- Idiomas limitados a chino, ingles y japones; no se garantiza calidad en castellano.
- El sidecar MTP-Q4I debe descargarse y configurarse por separado para obtener la aceleracion.
- La licencia Apache 2.0 permite uso comercial, pero el motor RDNA-QuantKit tiene su propio repositorio y condiciones que conviene revisar.
- No hay informacion sobre sesgos especificos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Roland2531/Huihui-Qwen3.8-27B-abliterated-RDNA
- Repositorio del motor: https://github.com/ruina37520198-a11y/RDNA-QuantKit
- Releases del motor (v2.18.2+): https://github.com/ruina37520198-a11y/RDNA-QuantKit/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
