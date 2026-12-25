# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover-GGUF es la version cuantizada en formato GGUF del modelo SMOLM2Prover, un modelo de lenguaje de 361,8 millones de parametros especializado en generacion de demostraciones y razonamiento paso a paso (chain of thought) en los dominios de matematicas, calculo y logica. Lo publica el usuario reaperdoesntknow dentro del portafolio de Convergent Intelligence LLC: Research Division, y deriva de un ajuste fino supervisado (SFT) sobre prithivMLmods/SmolLM2-CoT-360M, a su vez basado en la familia SmolLM2 de Hugging Face.

El modelo resuelve un nicho concreto: tareas de prueba matematica y logica donde el resultado final importa menos que la traza de razonamiento intermedia. Su tamano reducido permite ejecutarlo en CPU o en GPU de consumo, y la version GGUF facilita su despliegue con llama.cpp, Ollama o LM Studio sin necesidad de infraestructura de servidor.

Su relevancia actual radica en dos factores: por un lado, el auge de modelos pequenos especializados capaces de razonar con presupuesto computacional minimo; por otro, la disponibilidad de pesos en cuantizacion Q4_K_M de 258 MB, lo que baja la barrera de entrada para experimentar con modelos de prueba formal en entornos locales. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 y Q4_K_M (Q4_K con fallback Q5_0 y capas criticas en Q6_K/Q8_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original) |

Datos arquitectonicos adicionales recogidos en la model card: dimension de embedding de 960, 32 capas, 15 cabezas de atencion de consulta (Q) y 5 de clave-valor (KV) con attention grouped-query (GQA).

## Arquitectura y entrenamiento

El modelo emplea una arquitectura LlamaForCausalLM estandar, es decir, un transformer decoder-only con atencion grouped-query (15 cabezas Q frente a 5 KV), 32 capas y dimension de embedding de 960. Esta configuracion corresponde a la escala de 360 millones de parametros de la familia SmolLM2. La ventana de contexto es de 8192 tokens, suficiente para trazas de prueba de varias decenas de pasos sin truncamiento.

El entrenamiento parte de prithivMLmods/SmolLM2-CoT-360M, un modelo ya ajustado para chain of thought, y aplica un ajuste fino supervisado (SFT) con TRL sobre el dataset AI-MO/NuminaMath-1.5, orientado a matematicas y razonamiento. La model card no detalla el numero exacto de tokens de entrenamiento ni si hubo etapas de RLHF o DPO posteriores. El autor enmarca el desarrollo dentro de su marco teorico propio, Discrepancy Calculus (DISC), que describe el entrenamiento en terminos de operadores de discrepancia y conjuntos de salto, aunque no se aportan metricas cuantitativas del efecto de ese marco sobre el resultado final. La cuantizacion Q4_K_M reduce el peso de 692 MB a 258 MB (63 % menos) con 5,94 bits por peso.

## Capacidades

- Generacion de texto en ingles con trazas de razonamiento paso a paso (chain of thought).
- Resolucion de problemas de matematicas: calculo, algebra elemental y aritmetica.
- Razonamiento logico y construccion de demostraciones o justificaciones formales.
- Generacion de explicaciones intermedias orientadas a "probar" un resultado, no solo a emitir la respuesta.
- Formato conversacional, apto para prompts de chat de un solo turno o pocos turnos.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo thinking con etiquetas think explicitas.

## Casos de uso

- Asistente de estudio de matematicas en local: el modelo puede generar la resolucion paso a paso de ejercicios de calculo y algebra en un portatil sin GPU dedicada, usando la version Q4_K_M de 258 MB con llama.cpp.
- Generacion sintetica de trazas de razonamiento: util para crear datasets de entrenamiento con cadenas de pensamiento sobre problemas de NuminaMath, filtrando y revisando las salidas por su formato estructurado.
- Prototipado de tutores conversacionales: la ventana de 8192 tokens permite mantener el enunciado y varios pasos intermedios en contexto, aunque el uso multi-turno largo no esta validado en la model card.
- Validacion rapida de prompts de prueba formal: investigadores que quieran comparar estrategias de prompting (zero-shot frente a few-shot con CoT) sin coste de API, con un modelo de 360 M ejecutable en CPU.
- Integracion en pipelines de generacion de ejercicios: el modelo puede producir variantes de problemas y sus justificaciones, que luego se validan con un modulo simbolico externo.
- Educacion en entornos sin conexion: al ser un GGUF de 258 MB, se puede distribuir en dispositivos modestos (Raspberry Pi, portatiles antiguos) para practicas de logica en aula.
- Base para experimentos de destilacion o ajuste fino posterior: por su tamano y licencia Apache 2.0, es adecuado como punto de partida para investigacion academica de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, GSM8K, MATH, HumanEval ni evaluaciones especificas de prueba matematica o logica, ni comparativas cuantitativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada en inferencia: en torno a 0,3 GB para la version Q4_K_M (pesos de 258 MB mas cache KV) y aproximadamente 0,7-1 GB para la version F16 (692 MB de pesos). La cache KV para 8192 tokens con 5 cabezas KV y 32 capas es pequena (del orden de decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; incluso GPU integradas modernas (Intel Iris Xe, Apple Silicon) ejecutan el modelo sin problema.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales y en gran parte del hardware de hace una decada (GTX 1050, RTX 2060, RTX 3060, RTX 4090, Apple M1/M2/M3, etc.).
- Opciones de despliegue: llama.cpp (binario llama-cli), Ollama (via Modelfile), LM Studio, y el modelo original en transformers con safetensors. No hay evidencia de soporte en vLLM o TGI, que estan mas orientados a modelos mayores.
- Latencia y throughput: no disponible de forma publicada; por el tamano, la inferencia en CPU moderna debe rondar decenas de tokens por segundo con Q4_K_M, pero el dato no esta documentado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMOLM2Prover-GGUF | 361,8 M | 8192 | Prueba matematica y logica con CoT | Apache 2.0 | GGUF en HF |
| prithivMLmods/SmolLM2-CoT-360M | 360 M aprox. | no disponible | CoT generalista (modelo base) | no disponible | safetensors en HF |
| SmolLM2-360M-Instruct (HuggingFace) | 360 M | 8192 | Instrucciones generales | Apache 2.0 | safetensors y GGUF en HF |
| Qwen2.5-0.5B-Instruct | ~500 M | 32 000 | Instrucciones y razonamiento general | Apache 2.0 | safetensors y GGUF en HF |

SMOLM2Prover-GGUF se distingue de los dos SmolLM2 por la especializacion en prueba matematica y logica, aunque su tamano es identico; frente a Qwen2.5-0.5B gana en ligereza pero pierde en contexto (8192 frente a 32 000) y probablemente en capacidad multilingue, ya que solo soporta ingles. No se dispone de datos de benchmark que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo de 360 M: la probabilidad de alucinacion en problemas matematicos complejos es alta; las trazas de razonamiento pueden contener pasos plausibles pero incorrectos. Conviene validar con un verificador simbolico o con revision humana.
- Solo ingles: no hay soporte documentado de castellano ni de otros idiomas, por lo que su uso en productos en espanol requiere prompts en ingles o ajuste adicional.
- No es un modelo de proposito general: fuera de matematicas, logica y prueba formal su utilidad es limitada.
- Ventana de contexto de 8192 tokens: insuficiente para demostraciones largas o conversaciones multi-turno extensas.
- Riesgo de sesgos heredados del corpus NuminaMath-1.5 y del modelo base SmolLM2; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero conviene revisar la licencia del modelo base y del dataset si se redistribuye.
- La model card no documenta el numero de tokens de entrenamiento ni la composicion del dataset de SFT, lo que dificulta reproducir el ajuste.
- Las referencias al marco Discrepancy Calculus (DISC) provienen del propio autor y no cuentan con validacion independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original en transformers: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
- Paper del marco teorico (DOI): https://doi.org/10.57967/hf/8194
- Paper "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Paper "Three Teachers to Dual Cognition" (DOI): https://doi.org/10.57967/hf/8184
- Modelo relacionado SMOLM2Prover: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
