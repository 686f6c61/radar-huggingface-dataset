# PrometheusML1256/LFM3-1.7B-GWS-C3-QAD-CEP-KLT-affine-4.8bpw

## Resumen

LFM3-1.7B-GWS-C3-QAD-CEP-KLT-affine-4.8bpw es una cuantizacion derivada del modelo LiquidAI/LFM3-1.7B, publicado por el usuario PrometheusML1256 en Hugging Face. Se trata de un archivo GGUF de 1.036.712.160 bytes (988,687 MiB) que codifica los pesos en un formato propietario denominado GWS-C3 (Gauge-Whitened Spectral Water) a una tasa media de 4,797 bits por peso (bpw). El modelo base pertenece a la familia LFM3 de Liquid AI, con aproximadamente 1.728 millones de parametros atados, y la cuantizacion se presenta como una reconstruccion exacta del grafo BF16 del modelo original, sin re-cuantizacion con perdida.

La relevancia de esta publicacion reside en su enfoque tecnico: combina tecnicas de asignacion de bits basadas en sensibilidad de Fisher (metodo Water), transformadas de Hadamard y KLT, codificacion trellis con rANS condicional y transformaciones de gauge (GWS) aplicadas antes de la codificacion. El autor declara que el resultado alcanza una divergencia KL media de 0,016076 nats por token y un 93,6% de top-1 en un protocolo de 2.046 tokens, superando a cuantizaciones de 5 bits del modelo LFM3 Omni 2B.

No obstante, el modelo no es directamente utilizable con llama.cpp estandar: requiere un parche del loader y una extension Python incluida en el repositorio. El numero de descargas registrado es 0 y el de likes es 1, lo que indica que se trata de una publicacion muy reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B; se mencionan modulos de atencion con q_proj, k_proj, v_proj, ShortConv conv.in_proj y FFN SwiGLU con w1, w2, w3) |
| Parametros totales | 1.036.711.710 parametros de pesos completos (metadatos Hub); 1.728.801.536 parametros atados segun la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propietario GWS-C3 con QAD, CEP, KLT y calibracion affine a 4,797 bpw; no compatible con Q4_K_S, Q5_K ni Q6_K de llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor con tensor `water_c3.payload` y archivo interno `WCP3`); sin archivos safetensors |
| Tamano del archivo | 1.036.712.160 bytes (988,687 MiB) |
| Tamano del repositorio | 7,6 GB |
| Biblioteca | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no describe la arquitectura completa del modelo base LiquidAI/LFM3-1.7B, pero si detalla los componentes sobre los que actua la cuantizacion: proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`), un modulo `ShortConv` con `conv.in_proj` y un bloque FFN con estructura SwiGLU (`w1`, `w2`, `w3`). La presencia de `ShortConv` sugiere una arquitectura hibrida que combina mecanismos de atencion con convoluciones cortas, algo coherente con la familia LFM (Liquid Foundation Models) de Liquid AI, aunque la model card no lo confirma explicitamente.

El proceso de cuantizacion consta de varias etapas. Primero se aplica GWS (Gauge-Whitened Spectral Water), un front-end de gauge que absorbe escalados de coordenadas en los pesos BF16 antes de la codificacion: gauge de norma de operador `s_op` sobre columnas de entrada de atencion y `conv.in_proj`, gauge `s_ffn` sobre `w1` y `w3`, gauge SwiGLU `d_swiglu` que escala filas de `w3` por `d` y columnas de `w2` por `1/d`, y water-filling por frecuencia de filas en la tabla de embeddings atada `s_emb`. Despues, el metodo Water asigna un multiplicador de Lagrange global `mu` y elige para cada unidad de tensor el punto de operacion que minimiza el error cuadratico medido mas `mu / w_u` veces los bits almacenados, donde `w_u` es una sensibilidad de Fisher medida con sondas de activacion isotropicas. Las opciones por unidad incluyen poda a cero, almacenamiento BF16 sin perdida, RHT ECTCQ y KLT ECTCQ. La codificacion de entropia usa ECTCQ de 256 estados (`nu = 8`) con cosets de Ungerboeck, codificador Viterbi, re-estimacion de conteos de Krichevsky-Trofimov y ajuste de escala por minimos cuadrados, con payloads en rANS condicional y tablas de simbolos de 16 bits. El archivo GGUF almacena directamente los payloads trellis comprimidos y los sidecars exactos, de modo que la reconstruccion al estado BF16 atado es bit a bit.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible; el modelo base es LFM3-1.7B, no la variante Omni.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: no se mencionan modos de pensamiento, audio ni vision en la model card.

## Casos de uso

- Investigacion en cuantizacion de modelos: el repositorio incluye el codigo del decodificador, el codec nativo, una DLL y el parche `llama_water_c3.patch`, lo que permite reproducir el pipeline GWS-C3 y comparar metricas de KLD y top-1 frente a otras tecnicas de cuantizacion como Water o AtomicChat AD.
- Evaluacion de metodos de asignacion de bits: el archivo `water_c3_accounting.json` contiene el desglose de tamano, componentes, decodificacion, comparacion y pruebas de estres, util para estudiar el compromiso entre tasa de bits y fidelidad de reconstruccion.
- Despliegue en entornos con restricciones de memoria: con 988 MiB de pesos, el modelo cabe en GPUs de consumo y en CPU, siempre que se aplique el parche del loader y la extension Python necesarios.
- Generacion de texto en ingles en aplicaciones de baja latencia: el modelo base de 1,7B parametros es adecuado para tareas de generacion corta, aunque no hay datos de throughput publicados.
- Banco de pruebas para comparar cuantizaciones exactas frente a re-cuantizaciones con perdida: la model card enfatiza que no se convierte ningun peso a formatos de bloque GGUF, lo que lo hace util como referencia de reconstruccion bit a bit.
- Estudio de transformaciones de gauge en redes neuronales: las transformaciones `s_op`, `s_ffn`, `d_swiglu` y `s_emb` documentadas permiten analizar como el escalado de coordenadas afecta a la energia de error de cuantizacion.
- Prototipado de pipelines de decodificacion personalizada: la extension Python y el codec nativo sirven como base para integrar formatos GGUF no estandar en herramientas propias.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de divergencia KL y top-1 medida sobre el archivo GGUF liberado mediante llama.cpp, en un protocolo de 2.046 tokens:

| Cuantizacion | Modelo | Tasa / formato | KLD media (nats) | Top-1 |
|---|---|---:|---:|---:|
| Esta release, GWS-C3-QAD-CEP-KLT-affine exact | LFM3 1.7B | 4,797 bpw GGUF personalizado | 0,016076 | 93,6% |
| OhRats Water 5-bit | LFM3 Omni 2B | 5 bit | 0,044 | 90,2% |
| AtomicChat AD-Q4_K_M | LFM3 Omni 2B | AD-Q4_K_M | 0,087 | 84,6% |
| AtomicChat AD-Q5_K_M | LFM3 Omni 2B | AD-Q5_K_M | 0,037 | 90,3% |

Las filas de OhRats y AtomicChat son cifras externas de comparacion sobre LFM3 Omni 2B, no archivos de LFM3 1.7B, y los protocolos de evaluacion pueden diferir entre publicadores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en formato GWS-C3 (988,687 MiB), mas la memoria necesaria para el contexto y las activaciones, no especificada.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 2 GB de VRAM deberia poder cargar los pesos, aunque no se han publicado pruebas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM, sujeto a la disponibilidad del loader parcheado.
- Opciones de despliegue: llama.cpp con el parche `llama_water_c3.patch` y la extension Python `runtime/water_c3_llama_ext/`; no es compatible con llama.cpp estandar, vLLM, Ollama ni TGI sin adaptaciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-GWS-C3-QAD-CEP-KLT-affine-4.8bpw | 1,036.711.710 (1,728.801.536 atados) | No disponible | 0,016076 nats / 93,6% | Apache 2.0 | GGUF personalizado con loader parcheado |
| OhRats Water 5-bit (LFM3 Omni 2B) | No disponible (familia 2B) | No disponible | 0,044 nats / 90,2% | No disponible | Cuantizacion Water de 5 bits |
| AtomicChat AD-Q4_K_M (LFM3 Omni 2B) | No disponible (familia 2B) | No disponible | 0,087 nats / 84,6% | No disponible | GGUF AD-Q4_K_M |
| AtomicChat AD-Q5_K_M (LFM3 Omni 2B) | No disponible (familia 2B) | No disponible | 0,037 nats / 90,3% | No disponible | GGUF AD-Q5_K_M |

La comparacion procede de la tabla incluida en la model card; los modelos de referencia son de la familia LFM3 Omni 2B y sus protocolos de evaluacion pueden no ser identicos.

## Limitaciones y advertencias

- El archivo GGUF no es un formato estandar: llama.cpp sin parche no puede decodificarlo. Es necesario aplicar `llama_water_c3.patch` y ejecutar la extension Python incluida.
- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base es de 1,7B parametros, lo que suele implicar mayor propension a errores factuales que modelos mayores.
- Limitaciones de idioma: solo se declara soporte de ingles (`language: en`).
- Longitud de contexto: no disponible, lo que impide valorar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero la licencia del modelo base LiquidAI/LFM3-1.7B deberia verificarse por separado.
- El repositorio incluye una imagen QR de donaciones cripto (EVM); no afecta al uso del modelo, pero conviene tenerlo en cuenta al auditar el contenido.
- El numero de descargas es 0 y el de likes es 1: la publicacion es muy reciente y carece de validacion independiente de la comunidad.
- La model card afirma resultados state-of-the-art frente a cuantizaciones de 5 bits de un modelo de 2B, pero la comparacion no es homogenea en tamano de modelo ni en protocolo de evaluacion.
- No se han publicado benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) para esta release.

## Enlaces

- Hugging Face: https://huggingface.co/PrometheusML1256/LFM3-1.7B-GWS-C3-QAD-CEP-KLT-affine-4.8bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
