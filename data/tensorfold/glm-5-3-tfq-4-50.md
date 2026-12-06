# TensorFold/GLM-5.3-TFQ-4.50

## Resumen

GLM-5.3-TFQ-4.50 es un checkpoint cuantizado del modelo zai-org/GLM-5.3, un transformer de tipo mezcla de expertos (MoE) desarrollado por Z.AI (zai-org) y publicado originalmente en FP8. Esta version la distribuye TensorFold, que aplica su propio formato de cuantizacion TFQ (TensorFold Quantization) en variante TFP6 con precision efectiva de 4,50 bits por peso (bpw). El objetivo es reducir el peso del checkpoint de 703,72 GiB en FP8 a 408,31 GiB, manteniendo una fidelidad casi sin perdidas respecto al modelo original, de modo que quepa en hardware de gama alta pero no de centro de datos masivo: una Mac Studio con 512 GB de memoria unificada u 8 GPU de 80 GB.

El modelo base es un MoE de 744B parametros con 78 capas de backbone (L00-L02 densas y L03-L77 MoE, cada una con 256 expertos enrutados mas un experto compartido), dimension oculta de 6144, dimension intermedia de 2048 y un vocabulario de 154.880 tokens. Incluye ademas una capa L78 de prediccion multi-token (MTP) para decodificacion especulativa. La cuantizacion solo afecta a las matrices MoE; el resto de tensores (capas densas, atencion MLA/DSA, routers, normas, embeddings, lm_head y la capa MTP) se conservan intactos en sus dtypes originales.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion agresiva (4,50 bpw) sobre un modelo enorme y su impacto medido en divergencia KL; por otro, advierte de que el checkpoint tiene cero descargas y cero likes en el momento de la consulta, lo que lo convierte en un artefacto de investigacion mas que en una opcion de produccion consolidada. El pipeline declarado es text-generation y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GlmMoeDsaForCausalLM), 78 capas de backbone + 1 capa MTP |
| Parametros totales | 25.723.054.080 (segun safetensors del repo cuantizado); el modelo base se describe como 744B |
| Parametros activos | no disponible (256 expertos enrutados + 1 compartido por capa; no se indica el numero activo por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 (4,50 bpw, int8 nativo con decodificacion zero-LUT); matrices MoE a 4,4994 bpw enrutados y 6,0 bpw compartidos; resto de tensores sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | other (licencia GLM-5.3, enlazada como LICENSE) |
| Formato de pesos | safetensors para las shards no-MoE; shards MoE en formato propietario `.tffp6` (TFP6) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 78 capas de backbone: las tres primeras (L00-L02) son densas y las 75 restantes (L03-L77) son MoE con 256 expertos enrutados y un experto compartido por capa. La dimension oculta es H = 6144 y la intermedia I = 2048, con un vocabulario de 154.880 tokens. La atencion es de tipo MLA/DSA (mecanismo de atencion lineal/eficiente propio de la familia GLM). Se anade una capa L78 de Multi-Token Prediction (MTP) pensada para decodificacion especulativa, que en este checkpoint se conserva sin tocar.

La cuantizacion de TensorFold se aplica exclusivamente a las 57.825 matrices MoE (75 capas x 256 expertos x 3 tensores gate/up/down, mas 225 tensores de experto compartido). El metodo combina una asignacion de tasas MCKP con Jacobiano SwiGLU temperado (potencia 0,75, suelo del 10% en la mediana, rango 3,5-6,0 bpw, con L03 y L77 a 5,0 bpw y los expertos compartidos a 6,0 bpw), una calibracion secuencial en dos etapas con Hessian-LDLQ-H ponderado por w² de Kish sobre 192 x 1.024 = 196.608 tokens, y un pulido de coordenadas en dos pasadas. El formato TFP6 decodifica directamente a int8 con cero tablas de busqueda (zero-LUT) y soporta ejecucion con activaciones int8 (Hadamard 128x128) o BF16. No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo: la model card reporta fidelidad Top-1 del 97,37% (Top-5 99,99%) en el dominio de codigo respecto al modelo FP8.
- Razonamiento matematico: Top-1 del 97,48% (Top-5 99,98%) en el dominio de matematicas.
- Decodificacion especulativa mediante la capa MTP conservada intacta (L78).
- Ejecucion en Apple Silicon (memoria unificada), CUDA y ROCm, segun los tags del repo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve para reproducir y auditar el metodo TFQ (TFP6, 4,50 bpw) comparando la divergencia KL frente al modelo FP8 en dominios de chat, codigo, matematicas y prosa.
- Despliegue en Mac Studio de 512 GB: el modelo completo (408,31 GiB) cabe en memoria unificada con unos 104-113 GiB de margen para KV cache, lo que permite servir el modelo en una sola maquina de escritorio de gama alta.
- Despliegue en 8 GPU de 80 GB (H100/A100): el checkpoint encaja en 640 GB de VRAM agregada con mas de 230 GiB de margen para KV cache, adecuado para entornos de investigacion con clústeres pequenos.
- Generacion de codigo asistida en local: la fidelidad Top-1 del 97,37% en codigo respecto al original permite usar el modelo para autocompletado y generacion en entornos con requisitos de privacidad donde no se quiere enviar codigo a la nube.
- Razonamiento matematico y resolucion de problemas: con Top-1 del 97,48% en matematicas, es util para tutoria o generacion de soluciones paso a paso en ingles y chino.
- Investigacion sobre atencion eficiente: al conservar intactas las capas MLA/DSA, permite estudiar el comportamiento de estos mecanismos en un modelo de gran escala sin el coste de memoria del FP8.
- Servicio de inferencia con decodificacion especulativa: la capa MTP sin cuantizar posibilita experimentar con decodificacion especulativa para reducir latencia en generacion de texto.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta metricas de fidelidad de la cuantizacion frente al modelo FP8, calculadas con probabilidades FP64 sobre el vocabulario completo de 154.880 tokens en 48 secuencias de 1.024 tokens (49.104 predicciones, 12.276 por dominio):

| Metrica | Valor |
|---|---|
| Divergencia KL global (A8) | 0,025232 |
| Divergencia KL global (A16) | 0,025157 |
| KL en codigo | 0,0144 |
| KL en matematicas | 0,0175 |
| Top-1 en codigo | 97,37% (Top-5 99,99%) |
| Top-1 en matematicas | 97,48% (Top-5 99,98%) |
| SNR de salida MoE por capa (A16) | media 33,32 dB (min 29,59 dB en L41, max 51,52 dB en L09) |
| Integridad de shards | 75/75 verificados XXH64 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 398,95 GiB para el nucleo del modelo (sin la capa MTP) y 408,31 GiB para el checkpoint completo, incluyendo los 9,34 GiB de la capa L78 MTP.
- Mac Studio de 512 GB de memoria unificada: el modelo completo cabe con 104-113 GiB de margen para KV cache.
- 8 GPU de 80 GB (H100 o A100): 640 GB de VRAM agregada con mas de 230 GiB de margen para KV cache.
- 3 GPU AMD MI300X de 192 GB o 5-6 GPU RTX PRO 6000 de 96 GB: encaje con ejecucion int8 nativa zero-LUT.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.); el propio modelo declara `inference: false` en la model card.
- Opciones de despliegue: el formato TFP6 requiere el runtime de TensorFold/TFQ (repositorios en GitHub); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-TFQ-4.50 (este) | 744B (MoE) | no disponible | TFQ TFP6, 4,50 bpw, 408,31 GiB | other (GLM-5.3) | 0 descargas, 0 likes |
| zai-org/GLM-5.3 (base) | 744B (MoE) | no disponible | FP8, 703,72 GiB | GLM-5.3 | modelo de referencia de Z.AI |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- La model card declara `inference: false`; el formato TFP6 requiere el runtime especifico de TensorFold/TFQ, lo que limita la portabilidad frente a GGUF o safetensors estandar.
- La cuantizacion a 4,50 bpw introduce divergencia respecto al modelo FP8 (KL global de 0,0252), con perdida de fidelidad mayor en algunas capas (SNR minimo de 29,59 dB en L41).
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La licencia es "other" (GLM-5.3), con condiciones especificas que deben revisarse antes de uso comercial; no se detallan en la informacion disponible.
- Riesgo de sesgos y alucinaciones inherente al modelo base; no se documentan evaluaciones de seguridad ni de sesgo en la informacion proporcionada.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- El gran tamano (408,31 GiB) excluye el despliegue en hardware de consumo y exige infraestructura de gama alta.
- No se publican benchmarks estandar (MMLU, HumanEval, GSM8K), solo metricas de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/GLM-5.3-TFQ-4.50
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia GLM-5.3: https://huggingface.co/TensorFold/GLM-5.3-TFQ-4.50/blob/main/LICENSE
