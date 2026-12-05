# TensorFold/GLM-5.3-TFQ-Ultra-4.50bpw

## Resumen

GLM-5.3-TFQ-Ultra-4.50bpw es un checkpoint cuantizado del modelo zai-org/GLM-5.3, un transformer de mezcla de expertos (MoE) de 744 mil millones de parametros desarrollado originalmente por Z.AI. Esta version, publicada por TensorFold, aplica la tecnica propietaria TFQ (TensorFold Quantization) en su variante Ultra a 4,50 bits por peso, reduciendo el peso en disco desde los 703,72 GiB del checkpoint FP8 original hasta 408,31 GiB, un 42 por ciento menos, manteniendo una fidelidad casi sin perdidas segun las metricas del autor.

El modelo conserva la arquitectura completa del original: 78 capas de backbone (tres densas y 75 MoE con 256 expertos enrutados mas uno compartido por capa), atencion MLA/DSA, vocabulario de 154.880 tokens y una capa adicional de prediccion multi-token (MTP) sin cuantizar. La cuantizacion se aplica exclusivamente a las 57.825 matrices MoE, dejando intactos embeddings, routers, normas, atencion y cabecera de lenguaje en sus tipos originales.

Es relevante ahora porque permite ejecutar un modelo de escala frontier en hardware de gama alta pero accesible: una Mac Studio de 512 GB de memoria unificada o un nodo de 8 GPUs de 80 GB. El formato TFP6 decodifica directamente a int8 nativo sin tablas de busqueda, lo que facilita su ejecucion en CUDA, ROCm y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GlmMoeDsaForCausalLM), 78 capas: L00-L02 densas, L03-L77 MoE con 256 expertos enrutados + 1 compartido, atencion MLA/DSA, capa L78 MTP |
| Parametros totales | 25.723.054.080 (segun safetensors del repo); el modelo base se describe como 744B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Ultra 4,50 bpw (TFP6 zero-LUT int8 nativo); modo A8 con Hadamard 128x128 y modo A16 en BF16 |
| Idiomas soportados | en, zh |
| Licencia | glm-5.3 (other) |
| Formato de pesos | safetensors (shards TFP6 `.tffp6` para MoE + safetensors para no-MoE) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer MoE con 78 capas de backbone: las tres primeras (L00-L02) son densas y las 75 restantes (L03-L77) son MoE con 256 expertos enrutados y un experto compartido por capa, con dimension oculta H = 6144 e intermedia I = 2048. Emplea atencion MLA/DSA y un vocabulario de 154.880 tokens. Incluye una capa L78 de prediccion multi-token (MTP) para decodificacion especulativa. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este checkpoint es el proceso de cuantizacion TFQ. Las 57.825 matrices MoE se cuantizan directamente desde FP8 nativo en bloques de 128x128 mediante un metodo calibrado secuencial en dos etapas con Hessian-LDLQ-H ponderado por w² por experto, usando 196.608 tokens de calibracion. Se aplica una asignacion de tasas MCKP sobre el jacobiano temperado de SwiGLU (power = 0.75, suelo del 10 por ciento en la mediana, rango 3,5-6,0 bpw en expertos enrutados, capas de borde L03/L77 a 5,0 bpw y las 225 matrices del experto compartido a 6,0 bpw, resultando 4,5052 bpw de media combinada en MoE). El formato TFP6 decodifica directamente a int8 con signo sin tablas de busqueda, lo que permite ejecucion pura en ALU. Los tensores no-MoE (25,92 GiB, incluyendo capas densas, atencion, routers, normas, embeddings, lm_head y capa MTP) permanecen sin tocar en sus tipos originales.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo, con fidelidad Top-1 del 97,37 por ciento y Top-5 del 99,99 por ciento segun la evaluacion del autor.
- Razonamiento matematico, con Top-1 del 97,48 por ciento y Top-5 del 99,98 por ciento.
- Razonamiento multi-paso y soporte de agentes, heredado del modelo base (no verificado en esta ficha).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales: no disponibles (pipeline text-generation).
- Decodificacion especulativa mediante capa MTP (L78) sin cuantizar.
- Ejecucion en CUDA, ROCm y Apple Silicon (memoria unificada).

## Casos de uso

- Despliegue de un modelo de escala 744B en un unico nodo de 8 GPUs de 80 GB: el checkpoint completo ocupa 408,31 GiB, dejando mas de 230 GiB de margen para cache KV, lo que permite servir conversaciones de contexto largo sin fragmentar el modelo entre nodos.
- Inferencia local en Mac Studio de 512 GB: los 408,31 GiB caben residentes en memoria unificada con 104-113 GiB de margen para KV, habilitando un asistente de codigo privado sin dependencia de la nube.
- Generacion de codigo en produccion: la fidelidad Top-1 del 97,37 por ciento en codigo respecto al modelo FP8 permite integrarlo en pipelines de CI/CD para revision y autocompletado con degradacion minima.
- Asistencia matematica y razonamiento tecnico: el 97,48 por ciento de Top-1 en matemáticas lo hace adecuado para tutoria, verificacion de derivaciones y resolucion de problemas paso a paso.
- Atencion al cliente bilingue ingles-chino: el soporte nativo de ambos idiomas y la naturaleza conversacional del modelo base permiten gestionar dialogos multi-turno en mercados asiaticos.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible del metodo TFQ Ultra, con shards verificados XXH64 y metricas KL documentadas, para estudiar el impacto de la cuantizacion a 4,50 bpw en modelos MoE de gran escala.
- Evaluacion comparativa de fidelidad: los modos A8 (Hadamard int8) y A16 (BF16) permiten medir el compromiso entre velocidad y precision en el mismo checkpoint.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL global (A8) | 0,025232 |
| KL global (A16) | 0,025157 |
| KL en codigo | 0,0144 |
| KL en matematicas | 0,0175 |
| Codigo Top-1 / Top-5 | 97,37 % / 99,99 % |
| Matematicas Top-1 / Top-5 | 97,48 % / 99,98 % |
| SNR de salida MoE (A16, media de 75 capas) | 33,32 dB (min 29,59 dB en L41, max 51,52 dB en L09) |
| Integridad de shards | 75/75 OK, verificado XXH64 |

La evaluacion se realizo sobre 48 secuencias retenidas de 1.024 tokens (49.104 predicciones, 12.276 por dominio) en chat, codigo, matematicas y prosa, comparando probabilidades FP64 sobre el vocabulario completo de 154.880 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 408,31 GiB completos (398,95 GiB sin la capa MTP); nucleo no-MoE de 25,92 GiB en dtypes originales y 382,37 GiB en shards TFP6.
- GPU recomendadas: 8x H100 o A100 de 80 GB (640 GB agregados, mas de 230 GiB de margen KV); 3x AMD MI300X de 192 GB; 5-6x RTX PRO 6000 de 96 GB.
- Apple Silicon: Mac Studio de 512 GB de memoria unificada, con 104-113 GiB de margen para KV.
- No cabe en GPUs de consumo individuales (RTX 4090 de 24 GB, etc.).
- Opciones de despliegue: el formato TFP6 requiere el runtime TFQ; no es compatible directamente con llama.cpp, Ollama, vLLM o TGI sin conversion. La model card indica `inference: false`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-TFQ-Ultra-4.50bpw | 744B (MoE) | no disponible | 4,50 bpw TFQ | glm-5.3 | Hugging Face (0 descargas) |
| zai-org/GLM-5.3 (base FP8) | 744B (MoE) | no disponible | FP8 nativo (703,72 GiB) | glm-5.3 | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: KL global de 0,0252 y SNR minimo de 29,59 dB en la capa L41, con perdida de fidelidad concentrada en las capas intermedias.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en dominios fuera de la calibracion (chat, codigo, matematicas, prosa).
- Licencia `glm-5.3` (other): es necesario revisar el archivo LICENSE del modelo base para confirmar condiciones de uso comercial.
- El formato TFP6 requiere el runtime TFQ propietario; no hay soporte en las herramientas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- La model card declara `inference: false`, por lo que puede requerir pasos adicionales de configuracion para ejecutarse.
- El checkpoint tiene 0 descargas y 0 likes, sin validacion independiente de la comunidad.
- El dato de parametros totales de safetensors (25,7B) no concuerda con la descripcion de 744B del modelo base; conviene verificar la integridad del repo antes de usarlo en produccion.
- El consumo de 408 GiB de memoria limita el despliegue a hardware de gama muy alta.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/GLM-5.3-TFQ-Ultra-4.50bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Organizacion Z.AI: https://huggingface.co/zai-org
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/GLM-5.3-TFQ-Ultra-4.50bpw/blob/main/LICENSE
