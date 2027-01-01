# Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB

## Resumen

Selenite-Inkling-2-Mini-Lattice-10.3GB es una compresión cuantizada multimodal del modelo base `thinkingmachines/Inkling-2-Mini` (revisión fijada `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`), publicada por Tsotchke Corporation bajo licencia Apache 2.0. El paquete es autocontenido y ocupa 10,30 GB, lo que supone un 80,5 % (5,12×) menos que la referencia uniforme en BF16 de 16 bits (52,777 GB) y un 47,2 % (1,90×) menos que el fichero mixto original de 19,526 GB. Conserva íntegros los 422 tensores de visión y los 3.072 expertos MoE del modelo base.

La compresión combina cuantización TCVQ-256 y NVFP4 con un proceso de *healing* de 14,99 M de tokens mediante coseno completo «P-only»: se reajustan routers, normas, escalas y proyecciones de atención y densas, mientras los cuantizadores de expertos y los tensores de visión permanecen congelados. El resultado son valores de KL frente a BF16 de 0,014509 con Top-1 del 96,22 % en `raw_64k`, 0,015708 en `raw_16k_exact` y 0,206291 en `replies_64k`, con un desplazamiento moderado de la perplejidad de respuestas (8,628 → 7,801, −9,6 %).

Es relevante para desarrolladores porque permite desplegar un VLM MoE de 26,39 mil millones de parámetros en GPUs de 12 a 16 GB, con rutas de carga tanto en `transformers` (con código propio incluido) como en el runtime nativo `georefine-llamacpp` mediante los GGUF publicados en el repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `inkling2_loop`, texto + visión); el repositorio base no detalla la disposición interna de capas |
| Parametros totales | 26.388.646.440 (modelo base); 3.072 expertos MoE conservados íntegros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; la evaluación se documenta en ventanas de 16k y 64k (`raw_16k_exact`, `raw_64k`, `replies_64k`) y los ejemplos nativos usan `-c 4096` |
| Tipos de cuantizacion | TCVQ-256 (`GGML_TYPE_GEOREFINE_TCVQ256`) y NVFP4 en el checkpoint propio; el base se distribuye en mixta NVFP4/MXFP8 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en este repositorio; GGUF más `mmproj` (Q6) en el repositorio GGUF; `modeling_selenite_inkling2.py` empaquetado con código propio |
| Tamano del paquete | 10,30 GB (80,5 % / 5,12× menor que BF16 uniforme de 52,777 GB) |
| Pipeline | `image-text-to-text` |
| Libreria | `transformers` (requiere soporte `Inkling2Loop`, 5.28.0.dev0 o superior) |
| Revision base fijada | `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 26,39 mil millones de parámetros con torre de visión: el paquete mantiene los 422 tensores de visión y los 3.072 expertos MoE sin tocar. La compresión aplicada es de cuantización (TCVQ-256 / NVFP4) seguida de un *healing* de 14,99 M de tokens con coseno completo en modalidad «P-only», en la que se recorren routers, normas, escalas y proyecciones de atención y densas, manteniendo congelados los cuantizadores de expertos y los pesos de visión. El origen del modelo base (`thinkingmachines/Inkling-2-Mini`) se distribuye como checkpoint mixto NVFP4/MXFP8 de 19,526 GB y se evalúa en BF16 como referencia.

La ficha no documenta la composición del dataset de entrenamiento original, el número de tokens vistos en preentrenamiento ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones de arquitectura más allá de la etiqueta `inkling2_loop` y la naturaleza MoE. Sí se documenta el protocolo de evaluación del cuantizado: KL frente a BF16 con KV en BF16 sobre `raw_64k` (0,014509; Top-1 96,22 %), `raw_16k_exact` (0,015708) y `replies_64k` (0,206291), además de la perplejidad en respuestas (7,801 frente a 8,628 de la referencia, −9,6 %). Existe una variante PTQ (sin entrenamiento posterior a la cuantización) con KL de 0,015763 y Top-1 de 96,03 % en `raw_64k`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat multimodal (requiere `jinja2>=3.1.6`).
- Comprensión de imagen y texto: pipeline `image-text-to-text` con torre de visión completa; el runtime nativo reporta 40 ms de codificación de imagen con `mmproj` Q6.
- Razonamiento aritmético básico en los ejemplos de la model card (multiplicación de dos cifras con respuesta breve).
- Capacidad multilingüe limitada al inglés según el campo `language`.
- Soporte de cuantización agresiva con fidelidad verificada frente al modelo base en BF16 (KL y Top-1 documentados en tres conjuntos de evaluación).
- Rutas de ejecución duales: `AutoModelForImageTextToText` (texto + visión) y `AutoModelForCausalLM` (solo texto, omite los 422 tensores de visión), ambas con `trust_remote_code=True`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo de razonamiento explícito (etiquetas think), audio ni decodificación especulativa.

## Casos de uso

- Asistencia multimodal en GPU de gama media: con unos 12,20 GiB de pico en `georefine-llamacpp` (VLM con `mmproj` Q6) o unos 13,5 GB en la ruta de `transformers`, el modelo cabe en GPUs de 16 GB y permite responder preguntas sobre imágenes capturadas por usuarios finales sin infraestructura de datacenter.
- Clasificación y descripción de imágenes a escala: el pipeline `image-text-to-text` con 40 ms por imagen codificada en el runtime nativo permite etiquetar catálogos, inventarios o archivos fotográficos en lotes sobre una sola GPU de 16 GB.
- Generación de texto en inglés como modelo conversacional en productos internos: la ruta `AutoModelForCausalLM` evita cargar la torre de visión (unos 12,9 GB en PyTorch) cuando solo se necesita texto, reduciendo el consumo de VRAM.
- Evaluación de fidelidad de cuantización como referencia reproducible: los valores de KL frente a BF16 en `raw_64k`, `raw_16k_exact` y `replies_64k` y la variante PTQ sin entrenamiento posterior permiten a equipos de infraestructura comparar métodos de compresión con métricas auditables.
- Despliegue en entornos con restricción de espacio en disco o ancho de banda: el paquete de 10,30 GB frente a los 52,777 GB de BF16 uniforme y los 19,526 GB del checkpoint mixto original reduce el coste de almacenamiento y distribución de forma sustancial.
- Integración en aplicaciones C++/CUDA/Metal: el repositorio GGUF hermano con los cuatro ficheros `.gguf` y `mmproj-Selenite-Inkling-2-Mini-q6.gguf` permite ejecución nativa con pesos TCVQ-256 bit-exactos y una velocidad documentada de 66,2 tokens/s en generación de texto con `-ngl 99 -c 4096`.
- Verificación de integridad en pipelines de despliegue: el repositorio incluye `SHA256SUMS.txt`, lo que permite un control de sumas de comprobación en el aprovisionamiento de nodos de inferencia.

## Benchmarks y rendimiento

Métricas publicadas por el autor frente al modelo base en BF16 (KV en BF16):

| Metrica | Selenite 10.3GB | Selenite 10.3GB-PTQ | Selenite 9.41GB | Selenite 9.42GB-PTQ |
|---|---|---|---|---|
| KL en `raw_64k` | 0,014509 | 0,015763 | 0,019364 | 0,022121 |
| Top-1 en `raw_64k` | 96,22 % | 96,03 % | 95,67 % | 95,32 % |
| KL en `raw_16k_exact` | 0,015708 | no disponible | no disponible | no disponible |
| KL en `replies_64k` | 0,206291 | no disponible | no disponible | no disponible |
| Perplejidad en `replies_64k` (referencia 8,628) | 7,801 | 8,965 | 7,222 | 9,026 |
| Tokens de healing QAT | 14,99 M | 0 | 14,99 M | 0 |
| Tamano del paquete | 10,30 GB | 10,32 GB | 9,41 GB | 9,42 GB |

Rendimiento medido en el runtime nativo `georefine-llamacpp`: 66,2 tokens/s en generación de texto con `-ngl 99 -c 4096`, pico de 11,21 GiB (11.479 MiB en `nvidia-smi`, 10.774 MiB en ggml CUDA0); 12,20 GiB (12.497 MiB) en modo VLM con `mmproj` Q6 y 40 ms de codificación de imagen.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u similares) en la información disponible.

## Requisitos de hardware

- VRAM en la ruta de referencia de `transformers`: aproximadamente 13,5 GB con `AutoModelForImageTextToText` (modelo completo, texto + visión) y aproximadamente 12,9 GB con `AutoModelForCausalLM` (sin torre de visión), ya que la ruta PyTorch desmixtiza los pesos en tensores de trabajo durante la carga.
- VRAM en `georefine-llamacpp` con GGUF: 11,21 GiB (11.479 MiB) de pico en texto con `-ngl 99 -c 4096`; 12,20 GiB (12.497 MiB) de pico en modo VLM con `mmproj` Q6.
- GPU recomendadas: 12 GB o más para la ruta nativa GGUF en modo texto; 16 GB o más para la ruta `transformers` y para la ruta nativa multimodal con visión.
- Cabe en GPUs de consumo de 16 GB (por ejemplo, RTX 4080/4090/5080 del rango 16 GB); no se especifican modelos concretos en la información disponible.
- Opciones de despliegue documentadas: `transformers` con soporte `Inkling2Loop` (5.28.0.dev0 o superior) y `trust_remote_code=True`; runtime nativo `georefine-llamacpp` con formato `GGML_TYPE_GEOREFINE_TCVQ256` y `--jinja` para VLM. No se menciona vLLM, Ollama, TGI ni llama.cpp convencional.
- Dependencias mínimas: PyTorch, `jinja2>=3.1.6` (obligatorio para la plantilla de chat multimodal), `safetensors`, `zstandard` y `pillow`.
- Throughput medido: 66,2 tokens/s en generación de texto con el runtime nativo. No hay cifras de throughput para la ruta `transformers` ni de latencia de extremo a extremo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (VLM MoE de ~26 mil millones de parámetros con cuantización especializada). La única comparación documentada es interna a la colección Selenite:

| Build | Tamano | QAT | KL `raw_64k` | PPL `replies_64k` | Uso recomendado |
|---|---|---|---|---|---|
| Selenite-Inkling-2-Mini-Lattice | 9,41 GB | 14,99 M | 0,019364 | 7,222 | Menor KL por debajo de 9,45 GB |
| Selenite-Inkling-2-Mini-Lattice-PTQ | 9,42 GB | 0 | 0,022121 | 9,026 | Sin QAT por debajo de 9,45 GB |
| Selenite-Inkling-2-Mini-Lattice-10.3GB | 10,30 GB | 14,99 M | 0,014509 | 7,801 | Mayor fidelidad multimodal global (recomendado) |
| Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ | 10,32 GB | 0 | 0,015763 | 8,965 | Mayor fidelidad sin QAT |
| Selenite-Inkling-2-Mini-Lattice-GGUF | Cuatro `.gguf` + `mmproj` | ambos | TCVQ256 bit-exacto | Mismos pesos | Ejecución nativa C++/CUDA/Metal |

Modelo base de referencia: `thinkingmachines/Inkling-2-Mini@fcd43a42`, 26.388.646.440 parámetros, checkpoint mixto NVFP4/MXFP8 de 19,526 GB, con MTP de 635.801.416 B.

## Limitaciones y advertencias

- Solo admite inglés (`language: en`); no hay soporte multilingüe documentado.
- Es una cuantización de un modelo de terceros: los sesgos del modelo base se heredan íntegramente y la model card no documenta análisis de sesgos.
- Riesgo de alucinación no cuantificado: las métricas publicadas miden fidelidad frente al base en BF16 (KL y Top-1), no exactitud factual ni tasa de alucinación.
- La ruta `transformers` requiere `trust_remote_code=True` y el módulo empaquetado `modeling_selenite_inkling2.py` ejecuta código propio; implica confiar en el repositorio al cargar el modelo.
- Requiere `transformers` 5.28.0.dev0 o superior con soporte `Inkling2Loop`, y `jinja2>=3.1.6` de forma obligatoria para la plantilla multimodal; versiones anteriores fallarán.
- En la ruta `transformers` la VRAM residente (~13,5 GB) supera el tamano del repositorio (10,30 GB) por la desmixtización de pesos en carga; planificar el despliegue por VRAM medida y no por tamano en disco.
- El *healing* QAT de 14,99 M de tokens puede introducir un desplazamiento de distribución en respuestas (perplejidad 7,801 frente a 8,628 de referencia, −9,6 %); el autor recomienda la variante PTQ si se quiere evitar cualquier entrenamiento posterior a la cuantización, a costa de KL algo mayor (0,015763 frente a 0,014509).
- La licencia Apache 2.0 permite uso comercial, pero no se documentan avisos adicionales sobre el modelo base (`thinkingmachines/Inkling-2-Mini`) que puedan afectar a la redistribución combinada.
- La ruta nativa depende del runtime `georefine-llamacpp` y del tipo `GGML_TYPE_GEOREFINE_TCVQ256`, no soportados por llama.cpp estándar; el despliegue queda ligado a ese ecosistema.
- El repositorio se publicó el 1 de enero de 2027 con 0 descargas y 0 likes; no hay evidencia externa de adopción ni de validación independiente de las métricas.
- No se documentan capacidades de tool calling, agentes ni contexto exacto máximo; el ejemplo nativo usa `-c 4096` y las evaluaciones llegan a 64k, por lo que el límite real de ventana no está confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante de 9,41 GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice
- Variante de 9,42 GB PTQ: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-PTQ
- Variante de 10,32 GB PTQ: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ
- Variante GGUF: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
