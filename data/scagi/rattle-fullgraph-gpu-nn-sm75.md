# ScAGI/rattle-fullgraph-gpu-nn-sm75

## Resumen

Rattle Full-Graph Verified GPU Neural Engine (`sm_75` PTX) es una implementación completa de un motor de entrenamiento e inferencia neuronal en PTX generado por el compilador Rattle, desarrollado por ScAGI, que sustituye la totalidad de los operadores de PyTorch (forward, backward y optimizador) por kernels PTX propios compilados para arquitectura Turing (`sm_75`) y despachados directamente a través de `libcuda.so.1`. El modelo publicado incluye pesos en `.safetensors` entrenados íntegramente con estos kernels, con cero operadores de cómputo de PyTorch y sin autograd de PyTorch.

El proyecto resuelve el problema de la brecha entre la verificación formal de software y el runtime de entrenamiento: todos los operadores neuronales (LayerNorm, RoPE, GELU, atención escalada dot-product, cross-entropy, embeddings, GEMM con tiles 16×16, AdamW desacoplado) están formalmente probados con `rattle verdict` sin usar la bandera `--unproved`, produciendo un binario ELF ejecutable y rechazando 8/8 mutantes adversariales. La relevancia actual radica en que demuestra entrenamiento a través de un stack completo verificable formalmente con paridad numérica frente a PyTorch FP32 (diferencias máximas de pérdida del orden de 1e-5 tras 20 pasos AdamW) y mejor rendimiento que PyTorch en GPU consumer.

El modelo publicado es pequeño (1,28M parámetros para la variante causal RoPE y 2,91M para la variante Masked DiffusionBlocks), orientado a inglés, licencia Apache 2.0 y contexto ventana de 64 tokens en los benchmarks reportados. Se trata de artefactos de demostración técnica del motor, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal 4 capas con RoPE (variante LM) y 4×2L Discrete Masked DiffusionBlocks (variante MDM) |
| Parametros totales | 1.281.408 (LM causal) / 2.908.416 (MDM); cabecera W=192, H=384, 6 cabezas, T=64, B=8 en benchmarks |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens en los benchmarks reportados (no se documenta contexto máximo mayor) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32, PTX `sm_75`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina bloques transformer con normalización LayerNorm, atención escalada dot-product (causal en la variante LM y bidireccional en la variante MDM), rotaciones RoPE en 2D mediante rotaciones de Givens, activación GELU, embeddings y cabecera de cross-entropy fusionada (con máscara en MDM). La variante MDM añade bloques de difusión discreta enmascarada con cuatro bloques de dos capas. Todo el grafo —forward, backward y paso de AdamW desacoplado— se ejecuta con 20 kernels PTX emitidos por Rattle, con 0 bytes de pila y 0 derrames de registros bajo `ptxas --gpu-name=sm_75 -O3`, compilados a un PTX de 40.400 bytes.

El entrenamiento se realizó íntegramente en PTX de Rattle, sin operadores de PyTorch ni autograd, durante 20 pasos AdamW (5.172 lanzamientos PTX en LM; 3.080 en MDM). La paridad numérica frente a PyTorch FP32 se validó paso a paso: la pérdida en el paso 1 fue 5,541446 frente a 5,541447 y en el paso 20 fue 2,973065 frente a 2,972969, con diferencia máxima de pérdida 9,58e-05 y diferencia media de pesos 1,10e-06 en LM; en MDM, la diferencia máxima de pérdida fue 4,80e-06 y la media de pesos 2,00e-07. Los operadores individuales fueron probados con errores máximos absolutos en forward entre 4,77e-07 y 1,91e-06, y en backward entre 1,16e-10 y 2,67e-05. La capa de embedding resultó bit-exacta en forward. No se documenta el volumen de tokens ni la composición del dataset de entrenamiento.

## Capacidades

- Generación de texto causal en inglés en modelos pequeños (1,28M parámetros) con ventana de 64 tokens.
- Modelado de lenguaje mediante difusión discreta enmascarada (MDM) en la variante de 2,91M parámetros con atención bidireccional.
- Entrenamiento completo en GPU sin autograd de PyTorch, con optimizador AdamW desacoplado fusionado.
- Operadores verificados formalmente: LayerNorm, RoPE, GELU, atención escalada dot-product causal y bidireccional, cross-entropy fusionada con máscara opcional, embeddings, transformaciones de layout QKV/cabezas y GEMM con tiles 16×16.
- Guardas de finitud y recorte de gradientes; el paso AdamW capturó 4/4 inyecciones de fallos NaN/±Inf.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Validación de compiladores y verificadores formales en pipelines de aprendizaje profundo: usar los binarios ELF y las pruebas `rattle verdict` como caso de referencia para comprobar que un stack de entrenamiento completo pasa verificación formal sin `--unproved` y rechaza mutantes adversariales.
- Investigación en entrenamiento sin autograd: reproducir las 20 iteraciones AdamW con 0 operadores de PyTorch para medir paridad numérica frente a referencias FP32 y estudiar la propagación de errores en operadores individuales.
- Pruebas de reproductibilidad en GPU consumer: la ventana de 64 tokens y los modelos de 1,28M y 2,91M parámetros caben holgadamente en una GTX 1650 (VRAM pico de 109,03 MB y 125,88 MB respectivamente), lo que permite experimentos completos de entrenamiento en hardware de gama baja.
- Referencia para benchmarking de kernels PTX en Turing: las 20 plantillas PTX con 0 derrames de registros y 0 bytes de pila sirven como base para escribir y comparar kernels propios frente a implementaciones de PyTorch.
- Formación y docencia en sistemas: el conjunto de operadores verificados (LayerNorm, RoPE, GELU, SDPA, AdamW) con pruebas de propiedades y errores máximos sirve como material didáctico para enseñar correspondencia entre algoritmos matemáticos y código GPU.
- Integración en entornos de compilación con `libcuda.so.1`: los kernels se despachan sin runtime de PyTorch, lo que facilita su inclusión en servicios escritos en C/C++ o Rust que necesiten primitivas de red neuronal verificadas sin arrastrar marcos de aprendizaje profundo.
- Auditoría de seguridad numérica: las guardas de gradientes y la captura de fallos NaN/Inf permiten usar el motor como banco de pruebas para estrategias de detección de fallos en entrenamiento.

## Benchmarks y rendimiento

Comparativa medida en NVIDIA GeForce GTX 1650 (`sm_75`), 20 s de entrenamiento, 3 semillas (8201–8203), W=192, H=384, 6 cabezas, T=64, B=8:

| Tarea y arquitectura | Motor | Parámetros | Pasos medios (20 s) | ms/paso | Throughput | VRAM pico | BPB test retenido | Operaciones PyTorch |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 4L Causal RoPE LM | 100 % Rattle PTX (sin autograd) | 1.281.408 | 757,0 | 26,45 (+10,1 %) | 19.359,0 tok/s | 109,03 MB | 2,8954 ± 0,0036 | 0 |
| 4L Causal RoPE LM | PyTorch de referencia | 1.281.408 | 687,0 | 29,13 | 17.578,1 tok/s | 88,03 MB | 2,9235 ± 0,0138 | 100 % |
| 4×2L Discrete MDM | 100 % Rattle PTX (sin autograd) | 2.908.416 | 1.226,3 | 16,32 (+19,1 %) | 31.383,2 tok/s | 125,88 MB | 3,9080 ± 0,0617 | 0 |
| 4×2L Discrete MDM | PyTorch de referencia | 2.908.416 | 1.030,3 | 19,43 | 26.358,7 tok/s | 125,35 MB | 3.9852 ± 0.0511 | 100 % |

La ventaja medida es de 10,1 % en velocidad por paso en la variante LM y 19,1 % en la variante MDM, con ganancias de calidad de 0,0281 y 0,0772 bpb en 3/3 semillas respectivamente. La VRAM pico del motor PTX es ligeramente superior en LM (109,03 MB frente a 88,03 MB) por el prealocado de búferes persistentes de gradiente y momento y por guardar cachés explícitas por capa; en MDM es prácticamente idéntica (125,88 MB frente a 125,35 MB).

Paridad operador a operador (máximo error absoluto, forward/backward):

| Operador | Error máx. forward | Error máx. backward | Verificación especial |
|---|---:|---:|---|
| LayerNorm | 1,91e-06 | dx 2,86e-06; dg 2,67e-05; db 2,29e-05 | media/varianza/raíz `.rn.f32` exactas |
| RoPE | 4,77e-07 | 2,38e-07 | rotación Givens 2D exacta |
| GELU | 4,77e-07 | 1,91e-06 | sin desbordamiento en x = ±50 |
| SDPA causal | 4,77e-07 | dQ 1,25e-06; dK 1,16e-06; dV 9,54e-07 | softmax desplazado por máximo y máscara causal |
| SDPA bidireccional MDM | 8,34e-07 | dQ 7,15e-07; dK 5,36e-07; dV 5,96e-07 | atención bidireccional completa |
| Cross-entropy (sin máscara / con máscara MDM) | 4,77e-07 / 1,91e-06 | 1,16e-10 / 4,66e-10 | pérdida y gradiente (p − 1_y)/N fusionados |
| Embedding | 0,0e+00 (bit-exacta) | 9,54e-07 | gradiente por scatter-add atómico |
| AdamW (5 pasos consecutivos) | 3,58e-07 | — | detectó 4/4 fallos NaN/±Inf inyectados |

No se proporcionan resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 109,03 MB de pico para el modelo LM de 1,28M parámetros y 125,88 MB para el modelo MDM de 2,91M parámetros, medidos en GTX 1650 con lote B=8 y longitud T=64.
- GPU objetivo: arquitectura Turing `sm_75`, validada en NVIDIA GeForce GTX 1650. Los kernels PTX están emitidos específicamente para `sm_75`; no se documenta compatibilidad con otras arquitecturas.
- Cabe en cualquier GPU consumer con al menos ~130 MB de VRAM libre y soporte `sm_75` (GTX 1650, GTX 1660, RTX 2060, entre otras). No se requiere precisión mixta ni cuantización.
- Despliegue: el motor no depende de PyTorch para el cómputo; los kernels se despachan a través de `libcuda.so.1` desde PTX emitido por Rattle. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Velocidad medida en GTX 1650 durante entrenamiento: 26,45 ms/paso (LM, ~19.359 tok/s) y 16,32 ms/paso (MDM, ~31.383 tok/s). No se documenta latencia de inferencia pura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Rattle Full-Graph `sm_75` (este) | 1,28M / 2,91M | 64 tokens | Apache 2.0 | Motor PTX verificado formalmente, entrenamiento sin autograd | safetensors en Hugging Face; binarios ELF y PTX en el repositorio del proyecto |
| Implementaciones PyTorch de referencia | 1,28M / 2,91M | 64 tokens | Permisiva (PyTorch) | Stack estándar con autograd | Referencia medida en los benchmarks del propio proyecto |
| Otros modelos consumer pequeños (p. ej., GPT-2 124M, SmolLM) | 100M+ | 1.024 tokens o más | Variable | Transformers convencionales | Hugging Face |

La categoría directa de este proyecto es el motor de entrenamiento e inferencia, no el modelo predictivo: el valor diferencial frente a los transformers convencionales de tamaño similar no está en la calidad de las predicciones (los modelos de 1–3M parámetros con 64 tokens son demostradores), sino en la verificación formal del grafo y en el rendimiento en Turing.

## Limitaciones y advertencias

- Se trata de un proyecto de demostración técnica: los modelos de 1,28M y 2,91M parámetros con contexto de 64 tokens no son aptos para aplicaciones de producción de NLP de propósito general.
- Modelo entrenado únicamente en inglés (`en`); no se documenta cobertura multilingüe.
- Los kernels PTX están especializados para `sm_75` (Turing); el uso en Ampere, Ada, Hopper o arquitecturas posteriores no está documentado y puede requerir recompilación.
- El repositorio de Hugging Face tiene tamaño declarado de 0,0 GB, 0 descargas y 0 likes en el momento de redacción; la información disponible no detalla el contenido exacto de los archivos de pesos.
- La copia de la model card disponible se interrumpe antes de listar el directorio completo de las pruebas (`proofs/PROOF_RECEIPT.json` aparece parcialmente), por lo que el inventario exacto de archivos y los hashes completos no se pueden reproducir aquí.
- No hay datos sobre sesgos, tasas de alucinación ni evaluación de robustez fuera de las pruebas e inyecciones de fallos descritas.
- La ventaja de rendimiento declarada se midió exclusivamente en GTX 1650 y contra PyTorch FP32; no se documentan resultados en otra GPU ni frente a motores de inferencia optimizados.
- El CAD-CDYLIB del proyecto se enlaza con `--unproved` (según la propia model card), aunque el binario ELF independiente supera la verificación completa sin esa bandera; conviene verificar esta distinción antes de reutilizar artefactos.
- La licencia Apache 2.0 permite uso comercial, pero se debe revisar la atribución y las condiciones de redistribución de los artefactos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/rattle-fullgraph-gpu-nn-sm75
- Repositorio y pruebas: no disponibles en la información proporcionada (referencias internas en la model card a `proofs/fullgraph_gpu_nn.rt`, `proofs/FullGraphGpuNnBounds.antt`, `ptx/emit_fullgraph_v3_proved.rt` y `proofs/PROOF_RECEIPT.json`)
