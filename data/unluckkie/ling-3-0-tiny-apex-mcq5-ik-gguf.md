# Unluckkie/Ling-3.0-tiny-APEX-MCQ5-IK-GGUF

## Resumen
Ling-3.0-tiny es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por inclusionAI, con 7.900 millones de parametros totales y 1.300 millones de parametros activos por token. Emplea una arquitectura hibrida que combina capas de atencion con compresion MLA (Multi-head Latent Attention) y capas SSM de estilo Mamba, lo que reduce drasticamente el coste de memoria del contexto: solo 6 de sus 24 bloques usan atencion. Esta ficha cubre la publicacion de Unluckkie, una suite de cuantizaciones GGUF personalizadas para el motor `ik_llama.cpp` que aplican una metodologia propia denominada APEX + MCQ5.

El problema que resuelve esta publicacion es el de ofrecer versiones comprimidas del modelo base que conserven la mayor parte de su capacidad de razonamiento a un coste de almacenamiento muy reducido, protegiendo selectivamente las capas y tensores mas sensibles (router del MoE, expertos compartidos, primeras y ultimas capas). Segun los datos del autor, la variante IK-Balanced ocupa 4,0 GB con una perdida de perplejidad del 2,7 % frente a la referencia Q6_K, y la ventana nativa de 131K tokens apenas anade 0,84 GiB de cache KV en BF16.

Es relevante ahora porque demuestra que un MoE hibrido de casi 8.000 millones de parametros puede ejecutarse en hardware de consumo con contexto completo y sin degradacion significativa, siempre que se use el runtime adecuado. La licencia MIT del modelo base facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida SSM/MLA (6 capas de atencion MLA de 24 bloques, resto SSM estilo Mamba) |
| Parametros totales | 7.893.392.800 (7,9B) |
| Parametros activos | 1,3B |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantizacion | IQ2_KS, IQ3_KS, IQ3_XXS, IQ4_KS, IQ4_KSS, IQ5_KS, Q6_K, Q6_K_R4, Q8_0, Q8_0_R8 (variantes APEX/MCQ5) |
| Idiomas soportados | Ingles (segun model card y tags) |
| Licencia | MIT |
| Formato de pesos | GGUF (requiere `ik_llama.cpp`, no compatible con `llama.cpp` estandar, Ollama ni LM Studio) |

## Arquitectura y entrenamiento
El modelo base Ling-3.0-tiny es un transformer MoE hibrido: de sus 24 bloques, solo 6 (los indices 3, 7, 11, 15, 19 y 23) emplean atencion con compresion MLA, mientras que el resto son capas SSM de estilo Mamba con estado recurrente de tamano fijo. Cada capa MLA comprime su cache KV a `kv_lora_rank (512) + rope_dim (64) = 576` elementos, lo que se traduce en aproximadamente 6,75 KiB por token en BF16 y unos 0,84 GiB para la ventana completa de 131K. El modelo dispone de 128 expertos enrutados mas expertos compartidos, con 1,3B de parametros activos por token.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La publicacion de Unluckkie no reentrena el modelo: aplica una estrategia de cuantizacion en capas con seis reglas declaradas. El router del MoE (`ffn_gate_inp`, `exp_probs_b`) se mantiene sin cuantizar en F16; los expertos compartidos (siempre leidos) se conservan en Q8_0 o IQ6_K; las capas iniciales y finales reciben mayor precision (gradiente APEX); los expertos enrutados se comprimen de forma agresiva segun su profundidad; y las capas de normalizacion y routers permanecen en F32. La variante IK-R4R8-IQ5KS introduce tensores `Q6_K_R4` para atencion y FFN denso, `Q8_0_R8` para expertos compartidos, `IQ5_KS` en los bloques 1-7 e `IQ4_KS` en los bloques 8-23.

## Capacidades
- Generacion de texto conversacional y de proposito general en ingles.
- Razonamiento y resolucion de problemas con soporte de cadenas de razonamiento largas gracias a la ventana de 131K tokens.
- Procesamiento de contexto extenso a coste de memoria minimo por la arquitectura hibrida SSM/MLA.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso
- Despliegue en hardware de consumo: la variante IK-Balanced (4,0 GB) permite ejecutar un MoE de 7,9B en equipos con CPU moderna o GPU de gama media, usando `ik_llama.cpp` con soporte de kernels `_KS`.
- Analisis de documentos largos: la ventana de 131K tokens con solo 0,84 GiB de cache KV permite procesar contratos, informes o bases de codigo extensas sin truncar el contexto.
- Asistentes conversacionales locales: el modelo puede mantener dialogos multi-turno prolongados con baja huella de memoria, adecuado para aplicaciones de escritorio o embebidas.
- Prototipado e investigacion: la licencia MIT y el reducido tamano de las cuantizaciones facilitan experimentar con arquitecturas MoE hibridas en entornos academicos.
- Servicio de inferencia en CPU: los kernels `_KS` de `ik_llama.cpp` estan optimizados para velocidad en CPU, lo que permite servir el modelo sin GPU dedicada.
- Generacion de texto en pipelines por lotes: el bajo coste por token activo (1,3B) reduce el computo frente a modelos densos de tamano equivalente, util para tareas de clasificacion, resumen o extraccion a gran escala.
- Educacion y demostraciones: el modelo sirve para ilustrar el funcionamiento de MoE hibridos y tecnicas de cuantizacion selectiva en cursos y talleres.

## Benchmarks y rendimiento
Los datos disponibles son de perplejidad (PPL) medida sobre `wiki.test.raw` con `n_ctx=512` y 100 fragmentos, comparada contra una linea base Q6_K:

| Cuantizacion | Tamano | PPL | Perdida vs Q6_K | Composicion |
|---|---|---|---|---|
| Q6_K (referencia) | 6,9 GB | 6,822 | 0,0 % | Referencia sin comprimir |
| IK-Quality | 4,3 GB | 6,945 | +1,8 % | `IQ4_KS` expertos + `Q8_0` compartidos + `IQ6_K` atencion |
| IK-R4R8-IQ5KS | 4,8 GB | pendiente | pendiente | `Q6_K_R4` atencion y FFN denso, `Q8_0_R8` compartidos, `IQ5_KS`/`IQ4_KS` enrutados |
| IK-Balanced | 4,0 GB | 7,008 | +2,7 % | `IQ4_KSS` expertos + `IQ6_K` compartidos |
| IK-Compact | 3,7 GB | 7,084 | +3,8 % | `IQ3_KS` / `IQ3_XXS` expertos |

El autor indica que las builds por debajo de 3,5 GB superaron una PPL de 8,4 y que los 128 expertos enrutados requieren al menos 3 bits de precision para conservar capacidad logica. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La velocidad de decodificacion de referencia del modelo base en BF16 es de 194 tok/s.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,0 GB para IK-Balanced, 4,3 GB para IK-Quality, 4,8 GB para IK-R4R8-IQ5KS y 3,7 GB para IK-Compact, mas la cache KV (unos 0,84 GiB para los 131K tokens en BF16).
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano de las cuantizaciones, caben en GPUs de consumo como RTX 3060 de 12 GB o superiores, aunque el runtime objetivo es `ik_llama.cpp`, optimizado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM para las variantes de 4-5 GB.
- Opciones de despliegue: exclusivamente `ik_llama.cpp`; no es compatible con `llama.cpp` estandar, Ollama, LM Studio ni TGI.
- Latencia y throughput: el autor incluye una seccion de rendimiento medida en un Intel i5-8250, pero el contenido esta truncado en la informacion disponible. La referencia del modelo base en BF16 es de 194 tok/s de decodificacion.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, se puede comparar con el propio modelo base y con otras cuantizaciones del mismo:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.0-tiny (BF16) | 7,9B | 1,3B | 131K | MIT | safetensors |
| Ling-3.0-tiny IK-Balanced | 7,9B | 1,3B | 131K | MIT | GGUF (4,0 GB) |
| Ling-3.0-tiny IK-Quality | 7,9B | 1,3B | 131K | MIT | GGUF (4,3 GB) |

Comparativa con modelos de otras familias: no disponible.

## Limitaciones y advertencias
- Requiere obligatoriamente `ik_llama.cpp`; los tensores `IQ2_KS`, `IQ3_KS`, `IQ4_KS`, `IQ4_KSS`, `IQ5_KS`, `Q6_K_R4` y `Q8_0_R8` no cargan en `llama.cpp` estandar, Ollama ni LM Studio.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en las cuantizaciones mas agresivas (IK-Compact pierde un 3,8 % de PPL frente a Q6_K).
- Las cuantizaciones por debajo de 3,5 GB degradan la calidad por encima de una PPL de 8,4, segun las pruebas del autor.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en ingles puede reflejar sesgos culturales y linguisticos de ese corpus.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-tiny.
- Los benchmarks de la variante IK-R4R8-IQ5KS estan pendientes; no se debe asumir su calidad sin medicion.
- El contenido de la seccion de rendimiento del autor esta truncado, por lo que no se pueden verificar las cifras de latencia y throughput en CPU.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Unluckkie/Ling-3.0-tiny-APEX-MCQ5-IK-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Runtime requerido (`ik_llama.cpp`): https://github.com/ikawrakow/ik_llama.cpp
- Referencia de datos del modelo (tinyleague): https://tinyleague.com
