# TensorFold/GLM-5.3-TFQ-Ultra-4.50bpw

## Resumen

GLM-5.3-TFQ-Ultra-4.50bpw es una cuantizacion del modelo base zai-org/GLM-5.3, un transformer de tipo mezcla de expertos (MoE) desarrollado por Z.AI. La version aqui descrita la publica TensorFold, un proyecto de cuantizacion que aplica su propio formato TFQ (TFP6, un esquema nativo de int8 con signo sin tablas de busqueda) para reducir el peso en disco y en memoria del checkpoint original en FP8. El resultado es un modelo de 744B parametros totales que cabe en 408,31 GiB, frente a los 703,72 GiB del checkpoint FP8 original, lo que supone una reduccion del 42 por ciento.

El problema que resuelve esta cuantizacion es el de hacer viable el despliegue de un modelo MoE de gran tamano en hardware de gama alta pero asequible: 512 GB de memoria unificada en Apple Silicon (Mac Studio), 8 GPU de 80 GB (H100 o A100) o 3 aceleradores AMD MI300X de 192 GB. La arquitectura del modelo base es GlmMoeDsaForCausalLM, con 78 capas de backbone (L00 a L77, de las cuales L00-L02 son densas y L03-L77 son MoE con 256 expertos enrutados y 1 experto compartido por capa), dimension oculta H = 6144, dimension intermedia I = 2048 y un vocabulario de 154.880 tokens. Se conserva ademas una capa L78 de prediccion multi-token (MTP) sin cuantizar.

La relevancia actual de esta ficha radica en que combina un modelo de codigo y razonamiento de ultima generacion con un formato de cuantizacion que preserva casi por completo la fidelidad del original (KL global de 0,025232 en modo A8) y mantiene intactas todas las capas no MoE, incluidas las de atencion MLA/DSA y los embeddings. El checkpoint se publico en diciembre de 2026 y esta pensado para inferencia en produccion sobre hardware tanto CUDA como ROCm y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GlmMoeDsaForCausalLM), 78 capas de backbone: L00-L02 densas y L03-L77 MoE con 256 expertos enrutados + 1 compartido por capa; capa L78 MTP |
| Parametros totales | 25.723.054.080 (dato de safetensors del repo); el modelo base completo se describe como de 744B en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ 4.50 bpw (TFP6, int8 con signo nativo, zero-LUT); modo A8 (activaciones int8 con Hadamard 128x128) y modo A16 (activaciones BF16); expertos enrutados entre 3,5 y 6,0 bpw con media combinada de 4,5052 bpw; tensores no MoE sin cuantizar |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | glm-5.3 (licencia propia del modelo base, etiquetada como "other") |
| Formato de pesos | safetensors para los tensores no MoE; shards propietarios .tffp6 para los 75 shards MoE; requiere el runtime TFQ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion MLA/DSA (mecanismo de atencion con compresion latente y atencion dispersa, segun la nomenclatura DSA del checkpoint). La red tiene 78 capas: tres densas al principio (L00-L02) y 75 capas MoE (L03-L77), cada una con 256 expertos enrutados y un experto compartido, con dimension oculta de 6144 y dimension intermedia de 2048. El vocabulario es de 154.880 tokens y se conserva una capa adicional L78 de prediccion multi-token (MTP) que actua como cabeza especulativa opcional de 9,34 GiB.

La cuantizacion de TensorFold aplica un reparto de tasas de bits por experto basado en el jacobiano temperado de SwiGLU (MCKP con potencia 0,75 y suelo del 10 por ciento de la mediana), asignando entre 3,5 y 6,0 bpw a los expertos enrutados; las capas de borde L03 y L77 reciben 5,0 bpw y los 225 tensores de expertos compartidos se mantienen a 6,0 bpw. El proceso de calibracion es secuencial en dos etapas con 192 secuencias de 1.024 tokens (196.608 tokens en total, con el prefijo [gMASK]<sop>), usando pesos de Kish w² y un pulido de coordenadas en dos pasadas. Se cuantizan 57.825 matrices MoE (75 capas x 256 expertos x 3 tensores gate/up/down, mas los compartidos) directamente desde FP8 con bloques nativos de 128x128. Todos los tensores no MoE (25,92 GiB, incluidas las capas densas, la atencion MLA/DSA, los routers, las normas, los embeddings, el lm_head y la capa MTP) permanecen sin tocar en sus dtypes originales. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas matematicos, con fidelidad de cuantizacion medida del 97,48 por ciento en Top-1 y 99,98 por ciento en Top-5 para el dominio de matematicas.
- Generacion de codigo, con fidelidad del 97,37 por ciento en Top-1 y 99,99 por ciento en Top-5 para el dominio de codigo.
- Decodificacion especulativa mediante la capa MTP L78 opcional (9,34 GiB), que puede activarse o descartarse segun el presupuesto de memoria.
- Ejecucion nativa en int8 con signo (TFP6) sin tablas de busqueda, con soporte de activaciones int8 (Hadamard 128x128) o BF16.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles en esta variante (pipeline text-generation).

## Casos de uso

- Asistencia de programacion en produccion: el modelo conserva un 97,37 por ciento de Top-1 en codigo respecto al original, por lo que puede emplearse como generador de codigo en pipelines de CI/CD, autocompletado en IDE o revision automatizada de parches, siempre que se despliegue en un nodo con 8 GPU de 80 GB o un Mac Studio de 512 GB.
- Razonamiento matematico y verificacion simbolica: con un 97,48 por ciento de Top-1 en el dominio de matematicas, es adecuado para resolver problemas de algebra, calculo o demostraciones asistidas en entornos de investigacion, ejecutando el checkpoint en modo A16 para maxima fidelidad.
- Atencion al cliente bilingue (ingles y chino): el modelo soporta ambos idiomas de forma nativa, lo que permite construir asistentes conversacionales multi-turno para mercados angloparlantes y sinofonos con un unico despliegue.
- Despliegue en estaciones de trabajo Apple Silicon: al caber en 512 GB de memoria unificada con 104-113 GiB de margen para la cache KV, es viable ejecutar el modelo de forma local en un Mac Studio para tareas de prototipado, investigación o generacion de codigo sin depender de la nube.
- Servicio de inferencia en cluster con GPU AMD: los 408,31 GiB caben en 3 aceleradores MI300X de 192 GB, lo que permite ofrecer el modelo como API interna en infraestructura ROCm sin necesidad de recurrir a NVIDIA.
- Generacion de documentacion tecnica y prosa: la fidelidad de cuantizacion en el dominio de prosa (KL 0,0144 medido) permite usar el modelo para redactar documentacion, articulos o resumenes largos en ingles y chino con una degradacion minima respecto al checkpoint FP8.
- Experimentacion con decodificacion especulativa: la capa MTP L78 sin cuantizar permite probar tecnicas de speculative decoding sobre el modelo cuantizado, midiendo la ganancia de throughput frente al coste de 9,34 GiB adicionales.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad de cuantizacion (KL y Top-k sobre log-probabilidades FP64), no benchmarks de capacidad como MMLU o HumanEval.

| Metrica | Resultado |
|---|---|
| KL global (A8) | 0,025232 |
| KL global (A16) | 0,025157 |
| KL en codigo | 0,0144 |
| KL en matematicas | 0,0175 |
| Top-1 en codigo | 97,37 por ciento |
| Top-5 en codigo | 99,99 por ciento |
| Top-1 en matematicas | 97,48 por ciento |
| Top-5 en matematicas | 99,98 por ciento |
| SNR de salida MoE por capa (A16) | media 33,32 dB (minimo 29,59 dB en L41, maximo 51,52 dB en L09) |
| Reduccion de tamano frente a FP8 | 42 por ciento (408,31 GiB frente a 703,72 GiB) |
| Verificacion de integridad | 75/75 shards OK, XXH64 verificado |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 408,31 GiB para el checkpoint completo (398,95 GiB sin la capa MTP L78). El nucleo MoE cuantizado ocupa 382,37 GiB y los tensores no MoE sin tocar suman 25,92 GiB.
- GPU recomendadas: 8 GPU de 80 GB (H100 o A100) con mas de 230 GiB de margen para cache KV; 3 GPU AMD MI300X de 192 GB; 5 o 6 GPU RTX PRO 6000 de 96 GB.
- Apple Silicon: cabe integramente en un Mac Studio de 512 GB de memoria unificada, con 104-113 GiB de margen para KV.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) ni en configuraciones de 1 a 4 GPU de 80 GB.
- Opciones de despliegue: requiere el runtime TFQ (repositorio github.com/ashhart/TFQ) y TensorFold (github.com/ashhart/TensorFold); compatible con CUDA, ROCm y Apple Silicon. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-TFQ-Ultra-4.50bpw (este) | 744B (MoE) | no disponible | TFQ TFP6, safetensors + .tffp6 | glm-5.3 | Hugging Face, 123 descargas |
| zai-org/GLM-5.3 (base FP8) | 744B (MoE) | no disponible | FP8, 703,72 GiB | glm-5.3 | Hugging Face (modelo oficial) |
| Otras cuantizaciones de GLM-5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas de otros autores con las que comparar parametros, contexto o rendimiento de forma rigurosa.

## Limitaciones y advertencias

- La licencia glm-5.3 es una licencia propia del modelo base; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que la model card la etiqueta como "other".
- El modelo solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta garantizado.
- La cuantizacion introduce una degradacion medible: KL global de 0,0252 y SNR medio de 33,32 dB en las salidas MoE, con un minimo de 29,59 dB en la capa L41, lo que puede afectar a tareas de alta precision.
- El checkpoint requiere un runtime especifico (TFQ) y no es compatible con los formatos y motores de inferencia habituales (GGUF, vLLM, llama.cpp), lo que limita su portabilidad.
- El modelo base puede alucinar y presentar sesgos; no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- El despliegue exige hardware de gama muy alta (8 GPU de 80 GB o 512 GB de memoria unificada), lo que restringe su uso a entornos con presupuesto elevado.
- La capa MTP L78 es opcional y anade 9,34 GiB; desactivarla reduce el margen de memoria pero elimina la decodificacion especulativa.
- El repo tiene 123 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/GLM-5.3-TFQ-Ultra-4.50bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Organizacion Z.AI en Hugging Face: https://huggingface.co/zai-org
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/GLM-5.3-TFQ-Ultra-4.50bpw/blob/main/LICENSE
