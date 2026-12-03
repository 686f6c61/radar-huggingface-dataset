# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet

## Resumen

Selenite-Qwen3.8-27B-Facet es un checkpoint multimodal comprimido derivado de Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) mediante el pipeline de compresion GeoRefine de Tsotchke Corporation. El modelo conserva las capacidades de texto, imagen y video del modelo padre, pero almacena sus pesos en el formato contenedor unificado autodescriptivo GLC (extension .glcu, cabecera GLC-UNI1), reduciendo el almacenamiento de pesos de 54,713 GB en BF16 a 20,944 GB, un 61,7 % menos (factor 2,6124x) a 5,4726 bits por peso de media sobre 1.184 tensores.

La innovacion principal no es la arquitectura del modelo en si (heredada del Qwen3.8-27B original), sino el runtime de decodificacion: los kernels CUDA de glc-uni-runtime decodifican pesos de ancho de bloque 16 (BW16) directamente durante la multiplicacion matriz-vector, sin materializar matrices BF16 densas en memoria de GPU. Esto mantiene la VRAM residente de pesos en los 20,944 GB comprimidos y permite ejecutar un modelo multimodal de 27B con contexto de 32K en una sola GPU de 24 GB. La verificacion de ida y vuelta confirma reconstruccion bit-exacta en 1.184 de 1.184 tensores.

El modelo es relevante para desarrolladores e investigadores que necesitan desplegar un modelo multimodal grande en hardware de gama alta de consumo o en una unica GPU de datacenter de 24-48 GB, manteniendo la fidelidad numerica del padre. La licencia es Apache-2.0 y el runtime de decodificacion (C17, CUDA, HIP y Eshkol v1.4.0) tambien se publica bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.8-27B: atencion GQA con 16 capas de atencion completa, 4 cabezas KV, dimension de cabeza 256; torre visual model.visual.*) |
| Parametros totales | 27B (segun el nombre del modelo base; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (presupuesto KV documentado a 32K, 128K y 262K) |
| Tipos de cuantizacion | BW16 (block-width 16, 5,4726 bits por peso de media) en formato GLC; KV cache comprimida con codec glc_kv_cache group-32 K4/V4 (3,56x de reduccion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor GLC unificado (.glcu, cabecera GLC-UNI1); runtime nativo glc-uni-runtime; compatible con transformers y endpoints_compatible |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una compresion del checkpoint Qwen/Qwen3.8-27B. La arquitectura subyacente es la del padre, un transformer multimodal con atencion de consultas agrupadas (GQA) descrita en la model card con 16 capas de atencion completa, 4 cabezas KV y dimension de cabeza 256, mas una torre visual (model.visual.*) de 333 tensores sin comprimir. De los 1.184 tensores totales, 400 matrices de pesos del lenguaje (capas L00 a L63) se almacenan en BW16, mientras que 451 tensores de normas, embeddings y adaptadores del lenguaje, y los 333 tensores de vision, quedan sin comprimir.

La innovacion tecnica es el pipeline GeoRefine y su runtime: los kernels CUDA BW16 decodifican los pesos comprimidos durante la GEMV (multiplicacion matriz-vector), evitando expandir a BF16 en VRAM. La verificacion de calidad se hizo con metricas de supervivencia de caracteristicas raras de autoencoders dispersos (SAE) en FP32 sobre 131.070 tokens de sonda: 63 de 63 capas decisorias superaron el umbral pre-registrado de 0,975, con supervivencia minima de 0,9787 (capa L1), mediana de 0,9881 y media de 0,9889; la capa L64 registro 0,9458 como telemetria no decisoria. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF/DPO en el modelo padre.

## Capacidades

- Generacion de texto conversacional y razonamiento (pipeline image-text-to-text).
- Procesamiento de imagen: la torre visual se conserva sin comprimir (333 tensores model.visual.*).
- Procesamiento de video: la model card afirma preservar la capacidad de video del padre.
- Contexto largo: presupuestos KV documentados hasta 262.144 tokens.
- Compatibilidad con transformers y con endpoints (tag endpoints_compatible).
- Decodificacion con KV cache comprimida (codec K4/V4) integrada en el runtime.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Despliegue multimodal en una sola GPU de 24 GB: con contexto de 32K el footprint combinado de pesos y KV es de 21,548 GB, por lo que cabe en tarjetas como la RTX 4090 o la L4, algo imposible con el padre BF16 (56,860 GB).
- Analisis de documentos con imagenes y contexto largo: la ventana de hasta 262K tokens y la torre visual permiten procesar informes escaneados, tablas y figuras en una unica pasada sin trocear el documento.
- Inferencia de contexto muy largo en GPU de 32-48 GB: a 262K tokens el footprint es de 25,776 GB, lo que permite resumir o consultar corpus extensos en una A100 de 40 GB o una RTX 6000 Ada.
- Servicio conversacional de bajo coste: el kernel BW16 decodifica a 0,1034 ms por operacion (1,37x mas rapido que cuBLAS BF16 en A100), lo que reduce el coste por token frente a servir el padre en BF16.
- Pipelines de vision-lenguaje en produccion: al ser compatible con transformers y endpoints, se integra en servicios existentes que ya consumen modelos image-text-to-text.
- Verificacion de integridad en entornos regulados: los digests SHA-256 de cada archivo (SHA256SUMS y trackb_glcu_pack_receipt.json) permiten auditar el artefacto antes de cargarlo.
- Investigacion sobre compresion de pesos: los receipts de SAE y de roundtrip permiten reproducir y comparar metodos de cuantizacion a ~5,5 bits por peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos medidos que si se publican son de fidelidad de compresion y de rendimiento de kernels:

| Metrica | Valor medido | Ambito |
|---|---|---|
| Supervivencia SAE en capas decisorias | 63 de 63 aprobadas (umbral >= 0,975) | L1-L63, 131.070 tokens, FP32 |
| Supervivencia SAE minima | 0,9787 | Capa L1 |
| Supervivencia SAE mediana | 0,9881 | L1-L63 |
| Supervivencia SAE media | 0,9889 | L1-L63 |
| Roundtrip bit-exacto | 1.184 de 1.184 tensores (640,24 s) | 400 BW16 lenguaje, 451 sin comprimir, 333 vision |
| Kernel CUDA BW16 decode | 0,1034 ms (1,37x mas rapido que cuBLAS BF16) | GEMV bw16_gsr64, NVIDIA A100 |
| Kernel CUDA GLC-KV fused GQA | 0,99175 similitud coseno, 3,58e-7 error maximo | K4/V4 group-32, geometria GQA de Qwen3.8-27B (3,56x reduccion KV) |

## Requisitos de hardware

- VRAM de pesos: 20,944 GB (footprint comprimido residente, sin expansion a BF16).
- VRAM con contexto de 32K: 21,548 GB combinados de pesos y KV; cabe en una GPU de 24 GB.
- VRAM con contexto de 128K: 23,360 GB; cabe en una GPU de 24 GB con margen ajustado o en 32 GB.
- VRAM con contexto de 262K: 25,776 GB; requiere GPU de 32 GB o 48 GB.
- Comparativa con el padre BF16: 54,713 GB solo en pesos; a 32K necesita 80 GB o dos GPU de 48 GB.
- GPU recomendadas: A100 (validada para los kernels), arquitecturas CUDA 80, 86, 89, 90 y 120 segun el build de CMake; consumer viable en RTX 4090 (24 GB) a 32K.
- Despliegue: runtime nativo glc-uni-runtime (C17, CUDA, HIP, Eshkol v1.4.0) compilado con CMake; tambien compatible con transformers y endpoints.
- Latencia: kernel BW16 decode de 0,1034 ms en A100; no se publica throughput agregado (tokens/s) en la informacion disponible.
- Nota: las cifras excluyen scratch de activaciones y overhead de contexto CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y compresion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Facet | 27B | hasta 262K | GLC .glcu, 20,944 GB (5,4726 bpw) | Apache-2.0 | Hugging Face, runtime propio |
| Qwen/Qwen3.8-27B (padre) | 27B | hasta 262K (segun presupuestos KV del padre) | BF16, 54,713 GB | no disponible en la informacion | Hugging Face |
| Alternativas de 27B multimodal con cuantizacion estandar (GGUF/AWQ) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros modelos de la misma categoria no puede completarse con la informacion proporcionada; solo se dispone de los datos del padre y del propio checkpoint comprimido.

## Limitaciones y advertencias

- Dependencia del runtime: los pesos .glcu requieren glc-uni-runtime (kernels CUDA/HIP) para decodificarse sin expansion; fuera de ese runtime no hay garantia de carga eficiente.
- La compresion no es matematicamente identica en activaciones: el roundtrip es bit-exacto en pesos, pero la supervivencia SAE es 0,9787-0,9889 en capas decisorias, por lo que puede haber deriva sutil en caracteristicas raras.
- La capa L64 queda por debajo del umbral (0,9458) y se documenta solo como telemetria; su impacto real no se cuantifica.
- Las cifras de VRAM excluyen scratch de activaciones y overhead de contexto CUDA, por lo que el consumo real en produccion sera superior.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- No se publican benchmarks de tareas estandar, por lo que el rendimiento cualitativo frente al padre no esta cuantificado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo padre, no documentados aqui.
- El modelo tiene muy poca traccion (22 descargas, 2 likes) y fue creado el 2026-12-02, por lo que la validacion por la comunidad es practicamente inexistente.
- Verificar siempre la integridad con sha256sum -c SHA256SUMS antes de cargar el archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime GeoRefine glc-uni-runtime: https://github.com/Tsotchke-Corporation/GeoRefine/tree/release/v1.1.1/glc-uni-runtime
- Repositorio GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
