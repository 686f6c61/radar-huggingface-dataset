# unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm12x

## Resumen

Flint-DFlash2-SiOQ-5.2bpw-sm12x es un drafter especulativo (modelo borrador para decodificación especulativa) cuantizado por el usuario unigilby a partir de incoai/Flint-DFlash2. No es un modelo generativo autónomo: su función es proponer tokens candidatos que un modelo objetivo verifica, acelerando la decodificación sin alterar la distribución de salida. El paquete está empaquetado en el formato propietario SiOQ (Silicon-Optimized Quantization) v0.8.0, un contenedor de pesos con mmap de copia cero diseñado para maximizar el ancho de banda de memoria por generación de ISA.

El modelo está orientado específicamente a hardware NVIDIA Blackwell, en concreto a la GPU DGX Spark GB10 (sm_121a) y a estaciones de trabajo con arquitecturas sm_12x. Emplea una receta de precisión mixta que combina capas lineales en NVFP4 nativo, codebooks INT8 simétricos y normas en BF16, todo empaquetado en un único fichero de 250,22 MiB con 67 tensores y 402,56 millones de parámetros, lo que resulta en 5,21 bits por peso (bpw). El drafter está criptográficamente vinculado mediante SHA-256 al modelo objetivo unigilby/Flint-1.1-SiOQ-L0-sm12x, lo que garantiza que solo funciona con ese target concreto.

Su relevancia radica en que demuestra una aceleración verificable de la decodificación especulativa con paridad exacta byte a byte respecto a la inferencia sin drafter: en modo greedy alcanza 140,86 tok/s frente a 103,8 tok/s del modelo objetivo en solitario, manteniendo 4/4 coincidencias exactas de 0 bytes. La licencia Apache 2.0 y el tamaño reducido del artefacto lo hacen atractivo para despliegues en hardware Blackwell con requisitos estrictos de latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter especulativo (DFlash2) cuantizado en formato SiOQ; sin detalle de capas en la información disponible |
| Parámetros totales | 402,56 M (67 tensores) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible para el drafter (el target sirve hasta 262.144 tokens según el comando de ejemplo) |
| Tipos de cuantización | NVFP4 en lineales GPU, INT8 simétrico en codebooks, BF16 en normas; 5,21 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 v0.8.0 (fichero único `flint-dflash2.sioq`, layout_abi=NV_SM12X); 0 ficheros safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del drafter más allá de su pertenencia a la familia DFlash2 de incoai. Se trata de un modelo borrador de decodificación especulativa: genera secuencias candidatas de tokens que el modelo objetivo Flint-1.1-SiOQ-L0-sm12x verifica en paralelo, aceptando únicamente las que coinciden con su propia distribución. El proceso de verificación garantiza que la salida final sea idéntica a la del target sin drafter, lo que se confirma empíricamente con paridad exacta de 0 bytes en 4 de 4 pruebas greedy.

El entrenamiento original corresponde a incoai/Flint-DFlash2 (revisión 39b0a7f7a12a14461b9eac8d90a9fcec24168889); no se dispone de datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. La innovación técnica del artefacto es la cuantización SiOQ: un stack de empaquetado y kernels que combina NVFP4 nativo para las lineales, codebooks INT8 para preservar fidelidad numérica y BF16 en las normas, con un SNR mínimo de 20,42 dB y medio de 21,37 dB respecto al BF16 original. El contenedor es un fichero alineado a página de 4 KiB con mmap de copia cero, un 3,07 veces más pequeño que el BF16 upstream (0,750 GiB). El vínculo criptográfico `drafter_target_sha256` (0fb0b36d…) coincide exactamente con el hash de pesos del target, lo que impide emparejarlo con otro modelo.

## Capacidades

- Decodificación especulativa: propone tokens candidatos verificados por el target, acelerando la generación sin alterar la distribución de salida.
- Paridad exacta greedy: 4/4 pruebas con coincidencia byte a byte entre salida con y sin drafter.
- Modo thinking: el target opera por defecto con etiquetas think, y el drafter lo acompaña en ese modo (el 64,5% del quality suite se midió con razonamiento activo).
- Integración con gramáticas y esquemas JSON: el servidor aplica FLINT_GRAMMAR_VERIFY=1 y alcanza picos de 145,9 tok/s en json_schema.
- Concurrencia: soporta múltiples seats (4 concurrentes medidos, con 209,0 tok/s distintos y 306,0 tok/s compartidos).
- Contexto largo: el target asociado pasa 3/3 pruebas de aguja en 250K y 8/8 en long_context del quality suite.
- No dispone de capacidades propias de generación, visión, audio ni tool calling: su función es exclusivamente la de borrador subordinado al target.

## Casos de uso

- Aceleración de inferencia en DGX Spark GB10: desplegar el par target+drafter con `--dflash` para elevar el throughput de decodificación de 103,8 a 140,86 tok/s en modo greedy, con paridad exacta de salida y sin recalibrar el modelo principal.
- Servicio de chat interactivo de baja latencia: con T=1,0 y c=1 se obtienen 110,40 tok/s en código y 110,87 tok/s en chat, adecuado para asistentes conversacionales donde el tiempo hasta el primer token y la cadencia de streaming son críticos.
- Generación de código en pipelines CI/CD: el modo json_schema alcanza 145,9 tok/s y la verificación gramatical (FLINT_GRAMMAR_VERIFY=1) garantiza salidas estructuradas válidas para herramientas de análisis estático o generación de parches.
- Razonamiento matemático y QA con contexto largo: el quality suite reporta 73/73 en GSM8K y 8/8 en long_context sobre ítems completados, lo que respalda su uso en asistentes de resolución de problemas con documentos extensos (hasta 262.144 tokens de contexto en el target).
- Despliegue multiusuario en estación de trabajo Blackwell: con 4 seats concurrentes se alcanzan 209,0 tok/s en modo distinto y 306,0 tok/s en modo compartido, útil para equipos pequeños que comparten una única GPU GB10 de 128 GiB.
- Prototipado e investigación en decodificación especulativa: el formato SiOQ con mmap de copia cero y el vínculo criptográfico al target facilitan experimentos reproducibles sobre fidelidad de cuantización (SNR 20,42–21,37 dB) y paridad exacta.
- Evaluación de calidad con suite estandarizada: el artefacto incluye el protocolo `quality_suite.py` (digest cb6d38c977a7) con 228 ítems, lo que permite comparar configuraciones de drafter de forma controlada.

## Benchmarks y rendimiento

Medidos en NVIDIA DGX Spark GB10 (sm_121a, 128 GiB) sirviendo el par target+drafter con FLINT_DFLASH_TRIM_VOCAB=65536 y contexto de 262.144 tokens:

| Métrica | Resultado | Notas |
|---|---:|---|
| Decode T=1,0 c=1 (código / chat) | 110,40 / 110,87 tok/s | 3 semillas, top_p=0,95, top_k=20 |
| Decode T=1,0 c=1 e2e | 105,42 / 105,98 tok/s | extremo a extremo |
| Greedy T=0 c=1 con drafter | 140,86 tok/s | paridad 4/4 de 0 bytes |
| Greedy T=0 c=1 sin drafter | 103,8 tok/s | referencia objetivo en solitario |
| Pico greedy (json_schema) | 145,9 tok/s | verificación gramatical activa |
| Pico greedy (VM=8) | 171,0 tok/s | — |
| Greedy concurrente c=4 (distinto / compartido) | 209,0 / 306,0 tok/s | 4 seats |
| Prefill frío pp2K / pp8K / pp32K | 3.847 / 3.493 / 2.557 tok/s | — |
| Quality suite (228 ítems) | 147/228 (64,5%) | 71 ítems truncados por límite de 512 tokens en bloque think abierto |
| Quality suite (ítems completados) | 147/157 (93,6%) | gsm8k 73/73, mmlu 52/62, instructions 14/14, long_context 8/8 |
| SNR de cuantización | 21,37 dB medio / 20,42 dB mínimo | frente a BF16 upstream |
| KL del target | 0,004730 | Top-1 100,0% |

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark GB10 (sm_121a, 128 GiB) o estaciones de trabajo Blackwell sm_12x; el layout_abi NV_SM12X no es compatible con arquitecturas anteriores.
- VRAM del drafter: 250,22 MiB en el fichero SiOQ; el target Flint-1.1-SiOQ-L0-sm12x requiere el grueso de la memoria (no disponible su tamaño exacto en la información proporcionada).
- GPU consumer: no compatible con RTX 4090 ni generaciones Ampere/Ada, ya que el binario se compila con `-gencode arch=compute_121a,code=sm_121a`.
- Despliegue: exclusivamente mediante `libflint_sioq.so` compilado desde gilby/TensorFold (rama sioq-v08-release) y el servidor `flint_openai_server.py`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuración de caché KV: FLINT_KV_CACHE_MAX_GB=8 y directorio de caché persistente; modo KV FLINT_KV_MODE=1 con Quest top-k desactivado.
- Throughput y latencia: ver tabla de benchmarks; el prefill frío cae de 3.847 tok/s (2K) a 2.557 tok/s (32K).

## Comparativa con modelos similares

No se dispone de información sobre otros drafters especulativos cuantizados para sm_12x en la documentación proporcionada. La comparación más directa es contra el propio modelo base sin cuantizar:

| Modelo | Parámetros | Formato | Tamaño | Licencia | Hardware |
|---|---|---|---|---|---|
| Flint-DFlash2-SiOQ-5.2bpw-sm12x | 402,56 M | SIOQ0001 (NVFP4+INT8+BF16) | 250,22 MiB | Apache 2.0 | sm_12x |
| incoai/Flint-DFlash2 (BF16 upstream) | 402,56 M | safetensors BF16 | 0,750 GiB | no disponible | genérico |
| Flint-1.1-SiOQ-L0-sm12x (target) | no disponible | SIOQ0001 | no disponible | Apache 2.0 | sm_12x |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere obligatoriamente el target unigilby/Flint-1.1-SiOQ-L0-sm12x con el hash exacto 0fb0b36d…; cualquier otro target invalida el vínculo criptográfico.
- Dependencia de hardware: solo funciona en sm_121a y sm_12x; no hay kernels para Ampere, Ada ni Hopper, lo que excluye la mayoría de GPUs del mercado.
- Ecosistema cerrado: no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estándar; requiere compilar `libflint_sioq.so` desde el repositorio gilby/TensorFold.
- El quality suite reporta un 64,5% bruto porque 71 de 228 ítems se truncan por el límite fijo de 512 tokens dentro de un bloque think sin cerrar; el dato real sobre ítems completados es 93,6%, pero conviene no comparar el 64,5% con benchmarks de terceros sin contextualizar.
- Riesgo de alucinación: inherente al modelo objetivo; el drafter no lo corrige, solo lo acelera, y la verificación garantiza paridad con el target, no mayor veracidad.
- Idiomas soportados no documentados; la ficha del drafter no especifica cobertura lingüística.
- Sesgos: no documentados en la información proporcionada; al heredar la distribución del target, cualquier sesgo de Flint-1.1 se traslada intacto.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del binario compilado y del hardware Blackwell limita su aplicabilidad práctica en producción fuera de ese nicho.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm12x
- Modelo base (drafter original): https://huggingface.co/incoai/Flint-DFlash2
- Modelo objetivo: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm12x
- Modelo objetivo upstream: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio TensorFold: https://github.com/gilby/TensorFold
- Repositorio SiOQ: https://github.com/gilby/sioq
