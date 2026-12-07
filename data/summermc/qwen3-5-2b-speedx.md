# summerMC/Qwen3.5-2B-SpeedX

## Resumen

Qwen3.5-2B-SpeedX es un checkpoint experimental derivado de Qwen/Qwen3.5-2B, publicado por el usuario summerMC (la model card referencia el espacio JLLM), que convierte el backbone de texto del modelo original en una pila completamente recurrente. El Qwen3.5-2B original intercala capas nativas de Gated DeltaNet (GDN) con capas de atencion completa; SpeedX sustituye las seis capas de atencion completa (indices 3, 7, 11, 15, 19 y 23) por capas GDN nativas, de modo que las 24 capas realizan mezcla de tokens de forma recurrente y la decodificacion no necesita cache KV por token.

El objetivo es doble: reducir el coste de memoria de decodificacion a estado de tamano constante, independiente de la longitud de contexto (O(1) frente a O(T) del KV cache), y acelerar la inferencia autoregresiva mediante un runtime propio con kernels GDN nativos, fusion Triton, CUDA Graph persistente y una ruta FP8 opcional. El modelo tiene 1.920.112.384 parametros reales segun safetensors, es solo texto (no incluye la torre de vision del modelo base) y se distribuye con licencia Apache-2.0.

Es relevante ahora porque ejemplifica una linea de trabajo activa: convertir transformers hibridos ya entrenados en modelos de estado recurrente puro mediante destilacion capa a capa, sin reentrenar desde cero. No obstante, el propio autor advierte que se trata de un "smoke distillation" con un calendario de entrenamiento corto, por lo que no debe asumirse paridad de capacidades con el Qwen3.5-2B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido convertido a recurrente puro: 24 capas Gated DeltaNet (GDN), sin capas de atencion completa |
| Parametros totales | 1.920.112.384 (aprox. 1,92B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (se miden rendimientos hasta 16.384 tokens) |
| Tipos de cuantizacion | El autor menciona una ruta de inferencia FP8 experimental; no se documentan GGUF, AWQ, GPTQ ni otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (segun metadatos del modelo base Qwen3.5-2B) |
| Formato de pesos | Safetensors, con codigo remoto personalizado (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El stack de texto original de Qwen3.5-2B sigue un patron de tres capas GDN seguidas de una capa de atencion completa, repetido a lo largo de 24 capas: 18 capas GDN nativas y 6 de atencion completa. SpeedX reemplaza esas seis capas de atencion por el modulo nativo Qwen3_5GatedDeltaNet, resultando en una secuencia GDN -> GDN -> GDN -> GDN en las 24 capas. El estado recurrente sigue la forma S_t = F(S_{t-1}, x_t), de manera que la memoria de decodificacion es aproximadamente O(1) respecto a la longitud de contexto, en contraste con el crecimiento O(T) del KV cache tradicional.

Las capas sustituidas se inicializan a partir de las capas GDN nativas vecinas y se entrenan por destilacion tomando como profesor la salida de la capa de atencion completa original. La funcion de perdida por capa combina un MSE normalizado y una distancia coseno: L = ||y_S - y_T||^2 / (E[y_T^2] + epsilon) + lambda * (1 - cos(y_S, y_T)). Se trata de una destilacion de corta duracion (descrita como smoke distillation), sin RLHF ni DPO documentados, y el autor recomienda destilacion mas larga o preentrenamiento continuado para usos serios. El runtime optimizado incluye kernels GDN nativos, fusion Triton, decodificacion greedy con CUDA Graph persistente y control selectivo de precision con ejecucion FP8.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional, con plantilla de chat aplicable mediante apply_chat_template.
- Razonamiento y conocimiento factual heredados del modelo base, aunque potencialmente degradados por la destilacion corta.
- Decodificacion sin cache KV por token: el estado recurrente tiene tamano fijo, lo que abarata el despliegue con contextos largos.
- Inferencia acelerada mediante runtime propio: CUDA Graph exacto en BF16 y ruta FP8 experimental.
- Compatibilidad con Hugging Face Transformers mediante codigo remoto (trust_remote_code=True).
- No incluye capacidades de vision ni multimodalidad, pese a que el modelo base las tiene.
- No se documenta soporte de tool calling, function calling ni flujos de agente multi-paso.
- No se documenta cobertura multilingue especifica ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Investigacion en modelos recurrentes: banco de pruebas para estudiar mezcla de tokens con estado fijo y comparar el comportamiento frente a capas de atencion completa en la misma familia de modelos.
- Decodificacion de contexto largo con memoria acotada: escenarios donde el coste de KV cache es el cuello de botella (servidores con VRAM limitada, sesiones largas) y se acepta una posible perdida de calidad a cambio de memoria O(1).
- Evaluacion de destilacion capa a capa: reproduccion del pipeline de sustitucion de capas de atencion por GDN usando las capas vecinas como inicializacion y la salida del profesor como objetivo.
- Estudio de cuantizacion en modelos recurrentes: la ruta FP8 experimental del autor sirve como base para medir el impacto de la precision reducida en el estado recurrente.
- Prototipado de runtimes de inferencia: validacion de CUDA Graph persistente, fusion Triton y kernels GDN en un modelo de 1,92B que cabe en una sola GPU.
- Docencia y divulgacion tecnica: ejemplo compacto y ejecutable de las diferencias entre KV cache y memoria recurrente, con cifras de throughput medidas en NVIDIA L4.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en una unica NVIDIA L4 de 22,03 GiB, batch size 1 y decodificacion greedy. No se publican resultados de calidad (MMLU, HumanEval, GSM8K u otros).

| Contexto | Qwen3.5-2B oficial | SpeedX exacto (BF16 + CUDA Graph) | Aceleracion | SpeedX FP8 | Aceleracion |
|---:|---:|---:|---:|---:|---:|
| 256 | 25,90 tok/s | 60,75 tok/s | 2,35x | 79,27 tok/s | 3,06x |
| 1.024 | 26,63 tok/s | 60,58 tok/s | 2,28x | 78,85 tok/s | 2,96x |
| 4.096 | 26,06 tok/s | 60,67 tok/s | 2,33x | 78,47 tok/s | 3,01x |
| 16.384 | 26,46 tok/s | 60,68 tok/s | 2,29x | 78,38 tok/s | 2,96x |

Prefill medido a 16K de contexto en la ruta recurrente exacta optimizada: 10,85k tok/s para el Qwen3.5-2B oficial frente a 13,79k tok/s para SpeedX (ratio aproximado de 1,27x). El autor advierte que estas cifras dependen de su runtime optimizado y no se reproducen necesariamente con model.generate() estandar de Hugging Face.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 3,9 GB solo para pesos (1,92B parametros a 2 bytes), mas estado recurrente y activaciones; el repo ocupa 14,9 GB, lo que sugiere que incluye mas de una variante de pesos.
- VRAM en FP8: alrededor de 2 GB para pesos, segun la ruta experimental del autor.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090); con 6 GB el margen es ajustado en BF16.
- GPU de datacenter validadas: NVIDIA L4 (22,03 GiB) es la unica con mediciones publicadas; A100 y H100 son compatibles por arquitectura pero no hay cifras publicadas.
- Despliegue: Hugging Face Transformers con codigo remoto y una version concreta de transformers instalada desde el commit indicado (e453228), mas kernels>=0.16.0,<0.17, accelerate>=1.1.0 y safetensors>=0.8.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia en L4: 60,7 tok/s (BF16 exacto) y 78,4-79,3 tok/s (FP8) con batch 1; prefill de 13,79k tok/s a 16K de contexto.
- Latencia: no se publican medidas de time-to-first-token absolutas, solo tasas de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Velocidad (L4, batch 1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-SpeedX | 1,92B | No disponible (evaluado hasta 16K) | 24/24 capas GDN recurrentes | 60,7 tok/s BF16; 78,4 tok/s FP8 | Apache-2.0 | Hugging Face, codigo remoto |
| Qwen/Qwen3.5-2B (base) | No disponible en la informacion | No disponible | Hibrida GDN + atencion completa | 25,9-26,6 tok/s | Apache-2.0 | Hugging Face |
| Otras alternativas de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion significativa disponible es exclusivamente con el modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de tamano o tarea comparable. Frente al base, SpeedX ofrece entre 2,28x y 2,35x de aceleracion en BF16 exacto y hasta 3,06x en FP8, a costa de una calidad no cuantificada en los datos disponibles.

## Limitaciones y advertencias

- Destilacion corta (smoke distillation): el autor advierte explicitamente que no debe asumirse que se mantienen las capacidades de razonamiento, conocimiento factual, multilingueismo ni benchmarks del Qwen3.5-2B original.
- Solo texto: la torre de vision del modelo base no esta incluida; cualquier caso de uso multimodal queda fuera de alcance.
- Codigo remoto: requiere trust_remote_code=True; es necesario auditar el codigo del repositorio antes de ejecutarlo en produccion.
- Dependencia de un runtime propietario del autor: las cifras de 60 tok/s y 79 tok/s dependen de kernels GDN, fusion Triton, CUDA Graph persistente y control de precision; la carga estandar de Transformers solo garantiza compatibilidad, no rendimiento.
- Version de transformers fijada a un commit concreto de Git, lo que complica la integracion en entornos con versiones gestionadas.
- Sin datos de benchmarks de calidad publicados: no es posible estimar la degradacion frente al base sin evaluacion propia.
- Sin informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; aplican los del modelo base, potencialmente amplificados por la destilacion.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial, pero el caracter experimental y la ausencia de garantias de calidad desaconsejan su uso en produccion sin evaluacion previa.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue escalado.
- No hay informe tecnico publicado ni resultados de validacion independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerMC/Qwen3.5-2B-SpeedX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Demo (Hugging Face Space): https://huggingface.co/spaces/JLLM/Qwen-speed
- Commit de transformers requerido: https://github.com/huggingface/transformers/commit/e453228ef83ce0d756f7621ef8607220ebf5da6a
- Repositorio de transformers: https://github.com/huggingface/transformers
- Paquete kernels: https://pypi.org/project/kernels/
