# ZedHez/Nemotron-3.5-Bolt-74B-A9B-24GB-Text-Basalt

## Resumen

Nemotron-3.5-Bolt-74B-A9B-24GB-Text-Basalt es un paquete de cuantizacion en formato `.basalt` del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB`, publicado por el usuario ZedHez para el motor de inferencia Basalt, orientado especificamente a GPUs Blackwell (RTX 5090). El modelo subyacente es un transformer hibrido con atencion Mamba2 y mezcla de expertos (MoE), con 74.000 millones de parametros totales y 9.000 millones activos, disenado para generacion de texto multilingual.

El valor del paquete es de ingenieria de sistemas: elimina 9,90 GiB de relleno de ceros en las capas MoE mediante un layout de expertos con dimensiones exactas por capa, aplica cuantizacion NVFP4_PLANES en las proyecciones densas y de Mamba, e integra un drafter especulativo LiLiCorr (DFlash-2) con aceptacion media del 75% en prompts de dominio. El resultado son 20,54 GiB en disco que caben completos en la VRAM de una unica RTX 5090 (0 capas en CPU), con velocidades de decodificacion medidas de 451,1 tok/s en prompt canonico y 590,8 tok/s en prompts de dominio a 16K de contexto.

Es relevante ahora porque demuestra que un modelo MoE de 74B puede ejecutarse integramente en una GPU de consumo Blackwell cuantizado a ~2 bits para expertos sin degradar la fidelidad (KLD, perplejidad y acuerdo top-1 medidos), usando decodificacion especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion Mamba2 y mezcla de expertos (MoE) |
| Parametros totales | 74B (denominacion del modelo base) |
| Parametros activos | 9B (denominacion del modelo base) |
| Longitud de contexto | 32.768 tokens (benchmark de recuperacion hasta 32K; 16K en pruebas de velocidad); ventana nominal del base no disponible |
| Tipos de cuantizacion | Paquete `.basalt`: NVFP4_PLANES en proyecciones densas y Mamba + expertos IQ2_XXS sin relleno; GGUF oficial equivalente en 20,51 GiB |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano y japones (segun metadatos de la model card) |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); GGUF disponible por separado en la release oficial |
| Tamano en disco | 20,54 GiB (22,06 GB), repartido en un unico fichero `.basalt` |
| Anchura de expertos | Latent MoE con 1.024 dimensiones; 240-496 expertos reales por capa con anchura intermedia de 1.536-2.560 |
| Decodificacion especulativa | Incluida: drafter LiLiCorr (DFlash-2, convolucion dinamica, attention sinks, scorer de lattice en TF32/cuBLAS), `--spec` por defecto 8 |
| Libreria | basalt |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB` emplea una arquitectura hibrida que combina capas de atencion Mamba2 (SSM, state space model) con capas de mezcla de expertos. La denominacion "Bolt" corresponde a una arquitectura de tipo puzzle en las capas MoE: cada capa dispone de entre 240 y 496 expertos reales, con anchuras intermedias variables de 1.536 a 2.560 dimensiones. El modelo tiene 74B parametros totales con 9B activos por token, lo que ubica la computacion efectiva en el rango de un modelo denso pequeno. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card del paquete de cuantizacion no las documenta.

El paquete de ZedHez introduce tres innovaciones tecnicas respecto al GGUF oficial. Primera: `experts.layout` v7 almacena las dimensiones exactas de cada capa MoE en lugar de rellenar a 512x2.560, eliminando 9,90 GiB (38,4%) de ceros y dejando los expertos en 15,88 GiB con los mismos bits IQ2_XXS que el GGUF oficial. Segunda: un drafter especulativo LiLiCorr portado de forma nativa (cabecera de convolucion dinamica DFlash-2, attention sinks por cabeza, scorer de lattice de dos capas en TF32 con cuBLAS y recorrido de lattice float4 paralelo), con una aceptacion de borrador medida del 75% de media en prompts de dominio (84% prosa, 78% matematicas) y 65% en el prompt canonico. Tercera: las proyecciones densas y `ssm_in`/`ssm_out` de Mamba usan NVFP4_PLANES (con los bits de Mamba copiados bit a bit del GGUF oficial), mientras que el flujo denso mueve aproximadamente 4,5 veces menos bytes por token que Q8_0. El paquete tambien corrige un bug de signo en `ssm_a` que hacia degenerar el paquete anterior en un bucle de salida repetida.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento, codigo y matematicas: la evaluacion de fidelidad del paquete cubre WikiText, codigo y matematicas (6.144 tokens cada uno) con KLD, perplejidad y acuerdo top-1.
- Recuperacion en contexto largo: evaluacion needle-in-a-haystack de 4K a 32K tokens sobre una unica RTX 5090.
- Decodificacion especulativa integrada: drafter LiLiCorr incluido en el mismo fichero (sin descarga adicional de borrador), con exactitud verificada token a token frente a `--spec 0`.
- Servidor HTTP compatible con la API de OpenAI (prueba superada).
- Modo solo texto: este paquete NO incluye el encoder de vision RADIO del modelo base; las capacidades de texto estan intactas.
- Capacidades adicionales (tool calling, function calling, agentes, multi-step reasoning, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 74B en una unica GPU de consumo: con 20,54 GiB en disco y carga integra en VRAM en una RTX 5090 (0 capas en CPU, 0 expertos en RAM), es adecuado para desarrolladores que quieren ejecutar un modelo de 74B/9B activos en hardware de escritorio Blackwell sin servidores.
- Generacion de codigo y prosa con baja latencia: a 16K de contexto y decodificacion greedy, mide 451,1 tok/s en prompt canonico y 590,8 tok/s en prompts de dominio (prosa, codigo, matematicas), aproximadamente 1,5-1,6 veces mas rapido que el GGUF oficial con LiLiCorr en la misma GPU.
- Procesamiento de documentos largos y Q&A sobre contexto extenso: el benchmark needle-in-a-haystack de 4K a 32K tokens valida la recuperacion en contexto largo, util para analisis de contratos, informes o bases de conocimiento.
- Servicio de chat compatible con clientes OpenAI: el paquete ha pasado la comprobacion de servidor HTTP compatible con OpenAI, por lo que puede exponerse detras de clientes existentes sin adaptadores propios.
- Investigacion en cuantizacion de MoE: el layout `experts.layout` v7 y el port nativo de LiLiCorr sirven como referencia reproducible para estudiar cuantizacion NVFP4 + IQ2_XXS y decodificacion especulativa en modelos Mamba2/MoE.
- Evaluacion comparativa de motores de inferencia: el paquete incluye un dataset de benchmarks propio que permite reproducir las comparativas Basalt frente a llama.cpp/GGUF sobre las mismas GPU, prompts y condiciones.
- Despliegue multilingue regional: cubre ingles, espanol, frances, aleman, italiano y japones, adecuado para atencion al cliente o generacion de contenido en esos mercados (sin datos de calidad por idioma publicados).

## Benchmarks y rendimiento

Los datos disponibles miden velocidad, memoria y fidelidad en una unica RTX 5090 (GPU 3), contexto de 16.384 tokens, decodificacion greedy (`temperature=0`), prompts frescos sin reutilizacion de cache de prefijo:

| Metrica | GGUF oficial (mejor medido) | Este paquete Basalt (mejor medido) | Aceleracion |
|---|---:|---:|---:|
| Decodificacion de prompt canonico fresco (256 tokens greedy) | 279,7 tok/s | 451,1 tok/s | 1,61x |
| Decodificacion en prompts de dominio (prosa/codigo/matematicas) | 396,6 tok/s | 590,8 tok/s | 1,49x |
| Tamano minimo en disco | 20,51 GiB GGUF (+ draft GGUF) | 20,54 GiB (drafter incluido) | mismo tamano |

| Metrica de cobertura | Estado |
|---|---|
| Velocidad, memoria y potencia (prompts frescos sin cache) | Ejecutado: Basalt frente a GGUF oficial en modo plano, DSpark y LiLiCorr |
| Escalado de prefill de 128 a 8K tokens | Ejecutado |
| Fidelidad de salida: KLD sobre vocabulario completo, perplejidad, acuerdo top-1 | Ejecutado (WikiText, codigo y matematicas, 6.144 tokens cada uno) |
| Exactitud de la decodificacion especulativa | Ejecutado: comparacion token a token frente a `--spec 0` |
| Recuperacion needle en contexto largo de 4K a 32K | Ejecutado |
| Benchmarks de capacidad frente a GGUF oficial + LiLiCorr | No ejecutado en esta ficha |
| Carga sostenida de 120 s, potencia y temperatura | Ejecutado |
| Comprobacion de servidor HTTP compatible con OpenAI | Superada |

Aceptacion del drafter especulativo LiLiCorr: 75% de media en prompts de dominio (84% prosa, 78% matematicas) y 65% en el prompt canonico. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete completo ocupa 20,54 GiB (22,06 GB); cabe en una RTX 5090 (32 GB) con carga integra de todos los expertos en VRAM, 0 capas en CPU y 0 niveles de expertos en RAM.
- GPU objetivo: Blackwell (RTX 5090), por el uso de NVFP4 y TF32 cuBLAS en el scorer del drafter.
- GPUs recomendadas: RTX 5090 (unica GPU validada en los benchmarks). No se han medido A100, H100 ni RTX 4090 con este paquete.
- Compatibilidad con consumer GPU: si cabe en RTX 5090; en GPUs con 24 GB (RTX 4090, RTX 3090) el margen es minimo y no hay pruebas publicadas.
- Motor de despliegue: Basalt (libreria `basalt`, formato `.basalt`). Alternativa equivalente: GGUF oficial bajo `llama.cpp` (20,51 GiB + drafter GGUF aparte). No hay soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: 451,1 tok/s en prompt canonico y 590,8 tok/s en prompts de dominio a 16K de contexto en una RTX 5090; se han medido potencia, VRAM delta y RSS del servidor en carga sostenida de 120 s.
- Escalado de prefill medido de 128 a 8K tokens en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-A9B-24GB-Text-Basalt (este) | 74B totales / 9B activos | 32K en benchmark NIAH; 16K en pruebas de velocidad | 451,1 tok/s canonico; 590,8 tok/s dominio en 1x RTX 5090 | OpenMDW-1.1 | `.basalt` (Basalt) |
| Nemotron-3.5-Bolt-74B-A9B-24GB GGUF oficial (ggml-org/NVIDIA) | 74B / 9B activos | No disponible | 279,7 tok/s canonico; 396,6 tok/s dominio en 1x RTX 5090 (+ draft GGUF) | OpenMDW-1.1 | GGUF, `llama.cpp` |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB (base oficial) | 74B / 9B activos | No disponible | No disponible | OpenMDW-1.1 | Checkpoint oficial NVIDIA (incluye encoder de vision RADIO) |
| Paquete Basalt anterior de ZedHez | 74B / 9B activos | No disponible | 33,04 GiB con relleno de ceros; bug `ssm_a` que degeneraba la salida | OpenMDW-1.1 | `.basalt` |

No se dispone de datos de benchmarks de capacidad que permitan comparar con otros modelos de 70B de la misma categoria.

## Limitaciones y advertencias

- Es un paquete solo de texto: no incluye el encoder de vision RADIO del modelo base; cualquier tarea multimodal no es posible.
- La cuantizacion de expertos a IQ2_XXS y las proyecciones densas a NVFP4_PLANES son agresivas; la fidelidad se ha medido con KLD, perplejidad y acuerdo top-1, pero no hay benchmarks de capacidad frente al GGUF oficial, por lo que la degradacion en tareas complejas no esta cuantificada.
- Los benchmarks estan ejecutados en una unica RTX 5090 con contexto de 16K y decodificacion greedy; no hay datos para otras GPU, otros lotes ni decodificacion con muestreo.
- El paquete depende de un formato propietario (`.basalt`) y de la libreria Basalt; no es portable a `llama.cpp`, vLLM u Ollama sin conversion.
- El uso de NVFP4 y del scorer TF32 asume GPU Blackwell; el rendimiento en arquitecturas anteriores no esta validado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada (no hay evaluaciones publicadas).
- Sesgos conocidos: no disponible.
- Calidad por idioma: los seis idiomas figuran en los metadatos, pero no hay datos de evaluacion por idioma.
- Licencia OpenMDW-1.1: permitida por la propia licencia, pero conviene revisar sus terminos (atribucion y condiciones) antes de uso comercial; el licenciamiento del modelo base NVIDIA puede anadir requisitos.
- Los ficheros `basalt_config.json`, `LICENSE` y `SHA256SUMS` acompanan al paquete; verificar las sumas antes de desplegar en produccion.
- El paquete corrige un bug de signo en `ssm_a` presente en la version anterior, que degeneraba la generacion en bucles repetitivos; cualquier derivado del paquete antiguo esta afectado.
- Popularidad y validacion comunitaria bajas: 165 descargas y 1 like, sin historial de uso en produccion.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/ZedHez/Nemotron-3.5-Bolt-74B-A9B-24GB-Text-Basalt
- Modelo base oficial NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB
- Coleccion "Nemotron 3.5 on Basalt (Blackwell)": https://huggingface.co/collections/ZedHez/nemotron-35-on-basalt-blackwell-6b33e9706259c1510fa60581
- Benchmarks y motor Basalt: https://huggingface.co/datasets/ZedHez/Nemotron-3.5-Basalt-Benchmarks
- Releases GGUF de Nemotron 3.5: https://huggingface.co/models?search=Nemotron-3.5
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
