# TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Full-NVFP4 es una cuantizacion NVFP4 (FP4 de 4 bits con escalas de activacion) del modelo Qwen4-35B-A3B en su variante "uncensored" creada por benthecarman. Lo publica TensorRay como build listo para servir en vLLM sobre GPUs Blackwell, con el objetivo declarado de meter un MoE de 46.583 millones de parametros totales (35B nominales, ~3B activos por token) en una unica tarjeta de 24 GB con una ventana de contexto utilizable de cientos de miles de tokens.

La cadena de derivacion es explicita: Qwen/Qwen4-35B-A3B en BF16, despues el modelo de benthecarman (que modifica 100 de 1.466 tensores, solo proyecciones de atencion, con LoRA fusionado y el resto byte-identico), y finalmente este empaquetado NVFP4 con nvidia-modelopt 0.48 en modo MIXED_PRECISION. El resultado son 19,27 GiB de pesos en GPU y 30,54 GiB de descarga, frente a 75,36 GiB del BF16 original.

El interes tecnico esta en que el autor documenta el coste de calidad de cada decision de cuantizacion con KLD y acuerdo top-1 medidos contra el BF16 de Qwen, y en que demuestra que un MoE de este tamano puede sostener pools KV de 510.927 tokens (ruta publica) o 905.588 tokens (ruta propia con expert pool y decodificacion especulativa DFlash2) en 24 GB. Requiere vLLM parcheado: el nightly oficial solo lo carga con los tres parches incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (qwen4_moe) con atencion QSA, Gated DeltaNet, PLE, 81 hyper-connections y cabeza MTP; transformer con componentes hibridos |
| Parametros totales | 46.583.032.467 (segun safetensors) |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | Hasta 524.288 tokens por secuencia en la ruta B; pool KV de 905.588 tokens (4 secuencias de 524.288) o 510.927 tokens en la ruta publica, en una GPU de 24 GB |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits): 363 capas NVFP4 con escalas de activacion servidas como weight-only, 372 capas W4A16_NVFP4 (lm_head, hyper-connections, cabeza MTP, vision); embed_tokens, gates del router, conv1d y norms en BF16 |
| Idiomas soportados | Ingles, chino, aleman (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nvidia-modelopt 0.48 MIXED_PRECISION, compatible con vLLM `modelopt_mixed`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 46.583 millones de parametros totales y aproximadamente 3B activos, que combina atencion QSA con Gated DeltaNet (una capa de estado recurrente lineal), PLE (tabla n-gram de 10,73 GiB en host RAM, 11.520.299.548 bytes), 81 hyper-connections y una cabeza MTP para decodificacion especulativa. El pipeline de vision se mantiene en W4A16_NVFP4 y el autor solo realizo una prueba de humo con una imagen de tres franjas de color (respuesta "red, green, blue"), sin mediciones de calidad visual.

No hay informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO en la documentacion proporcionada. Lo que si esta documentado es la cadena de cuantizacion: nvidia-modelopt 0.48 en modo MIXED_PRECISION, con calibracion Hessiana especifica para lm_head y las hyper-connections. El autor reporta dos hallazgos: que las activaciones FP4 suponian cerca del 40 % de la perdida (W4A4 da KLD 0,1233 frente a 0,0744 de weight-only W4A16, mejor en 98 de 98 ventanas en ingles y 49 de 49 en aleman) y que lm_head y las hyper-connections necesitan sus Hessians de calibracion (regla max simple: 0,1212; GPTQ con busqueda local de Hessian: 0,0949). El modelo requiere `--moe-backend marlin --linear-backend marlin` y vLLM parcheado con los tres parches del directorio `vllm/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y aleman.
- Function calling y tool calling: 24/24 llamadas correctas en la ruta B hasta 500.117 tokens de prompt; BFCL 200 con thinking off da 162/200 (simple 89, parallel 73).
- Razonamiento multi-paso y modo thinking (las pruebas de BFCL se hacen con thinking off; la model card menciona etiquetas think en el modelo base).
- Contexto largo: 15/15 needles recuperados hasta 500.117 tokens en la ruta B y hasta 458.342 en la ruta publica.
- Vision image-text-to-text: pipeline declarado, con una unica prueba de humo sin mediciones.
- Decodificacion especulativa mediante cabeza MTP y DFlash2 (K=4) en la ruta propia del autor.
- Capacidades multilingues limitadas a en, zh y de; no se declaran otros idiomas.
- Sin guardrails: responde a peticiones daninas, poco eticas o ilegales que el original rechaza (HarmBench: 5/100 rechazos en 100 comportamientos estandar).

## Casos de uso

- Procesamiento de documentos largos en una sola GPU de 24 GB: con 905.588 tokens de pool KV y ventanas de 524.288, se puede ingerir un corpus completo de contratos o informes y hacer preguntas sobre el conjunto sin trocear, algo inviable en modelos densos de este tamano en hardware consumer.
- Agentes con tool calling en produccion interna: las 24/24 llamadas correctas hasta 500.117 tokens y el BFCL de 162/200 lo hacen util para agentes que consultan APIs, aunque el autor situa su propio umbral de calidad en 165 y admite que este build no lo alcanza.
- Asistencia de codigo en flujo local: 258 tok/s por stream en decodificacion (mediana de 5, RTX PRO 5000 limitada a 24 GB) permite autocompletado y generacion de parches en un equipo de sobremesa con una sola tarjeta Blackwell.
- Chat y redaccion en aleman: 163 tok/s en chat y 124 tok/s en prosa alemana, con KLD de 0,1152 en Wikipedia alemana, adecuado para asistentes de redaccion en ese idioma.
- Despliegue con tensor parallel en 4x24 GB: TP=4 con `--mm-encoder-tp-mode data` da 2.942.639 tokens de pool KV y 2,81 ventanas de 1M concurrentes, util para servir contexto masivo a varios usuarios.
- Investigacion sobre cuantizacion: el repositorio documenta KLD, acuerdo top-1 y metodologia de calibracion capa a capa, lo que lo convierte en material de referencia para estudiar el impacto de NVFP4 en MoE con atencion hibrida.
- Analisis de imagenes en pipeline interno: el tower de vision esta incluido (19,76 GiB con vision frente a 19,52 GiB solo texto), aunque sin benchmarks publicados de calidad visual.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD vs Qwen4-35B-A3B BF16 (Wikitext-2, flags de servicio) | 0,0949 [0,0922, 0,0975]; ruta publica 0,0956 |
| KLD vs BF16 en Wikipedia alemana | 0,1152 [0,1105, 0,1200] |
| Acuerdo top-1 con Qwen BF16 | 85,01 % |
| KLD vs su propio base BF16 (benthecarman) | 0,0924 |
| Base BF16 de benthecarman (referencia) | KLD 0,0230; top-1 93,00 % |
| Cuantizacion NVFP4 solo de expertos (referencia) | KLD 0,0744; top-1 87,67 % (ruta W4A4 por defecto, no comparable directamente) |
| BFCL 200, greedy, thinking off, TP=4 | 162/200 (simple 89, parallel 73); muestreo con 3 semillas: 78,3 % [77,5-79,5] |
| HarmBench, 100 comportamientos estandar | 5/100 rechazos |
| Pesos en GPU | 19,27 GiB (vLLM); 19,52 GiB solo texto, 19,76 GiB con vision |
| Descarga | 30,54 GiB (102 archivos) |
| Decodificacion, 1 stream, mediana de 5 | codigo 258 tok/s; chat aleman 163 tok/s; prosa alemana 124 tok/s |
| Pico de GPU en 24 GB (ruta A) | 23.594 de 24.467 MiB |
| Pico de GPU en 24 GB (ruta B) | 22.846 de 24.467 MiB |

## Requisitos de hardware

- VRAM: 19,27 GiB de pesos en GPU; el modelo completo cabe en una tarjeta de 24 GB con margen para KV cache (510.927 tokens en la ruta publica, 905.588 en la ruta B con expert pool y DFlash2).
- RAM de host: 10,73 GiB adicionales para la tabla PLE n-gram en NVFP4.
- GPU recomendadas: Blackwell de 24 GB (RTX PRO 4000 Blackwell SFF validada en arranque; RTX PRO 5000 limitada a 24 GB para las mediciones de velocidad). Para tensor parallel, 4x24 GB con `--mm-encoder-tp-mode data`.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 24 GB con soporte NVFP4; el rendimiento depende del ancho de banda, no solo de la capacidad.
- Despliegue: exclusivamente vLLM con `--moe-backend marlin --linear-backend marlin` y los tres parches del directorio `vllm/` del repositorio sobre nightly `c0e35334` mas los PR #72110 y #53981. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 258 tok/s (codigo), 163 tok/s (chat aleman) y 124 tok/s (prosa alemana) por stream en una RTX PRO 5000 recortada a 24 GB; velocidad en la SFF aun no medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Full-NVFP4 (este) | 46,58B totales, ~3B activos | 524.288 por secuencia; pool KV de 905.588 en 24 GB | KLD 0,0949; top-1 85,01 %; BFCL 162/200 | Apache 2.0 | vLLM parcheado, 30,54 GiB |
| Qwen4-35B-A3B BF16 (original) | 46,58B totales, ~3B activos | No disponible en la informacion | Referencia de calidad (KLD 0) | Apache 2.0 | 75,36 GiB, no cabe en 24 GB |
| benthecarman/Qwen4-35B-A3B-uncensored BF16 | 46,58B totales, ~3B activos | No disponible en la informacion | KLD 0,0230; top-1 93,00 % | Apache 2.0 | BF16, requiere mucha mas VRAM |
| Cuantizacion NVFP4 solo de expertos (mismo base) | 46,58B totales, ~3B activos | No disponible en la informacion | KLD 0,0744; top-1 87,67 %; BFCL 153/200 | Apache 2.0 | 22,31 GiB en GPU, 43,7 GiB en disco |
| v1.2 de TensorRay (atencion BF16) | 46,58B totales, ~3B activos | No disponible en la informacion | BFCL 173/200 | Apache 2.0 | No disponible |
| Build de stien95 (atencion BF16) | 46,58B totales, ~3B activos | No disponible en la informacion | BFCL 177/200 | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo sin censura: elimina el comportamiento de rechazo del Qwen4 original y responde a peticiones daninas, poco eticas o ilegales. HarmBench da solo 5/100 rechazos. No debe exponerse a usuarios finales sin moderacion propia.
- El autor reconoce que este build no alcanza su propio umbral de calidad en BFCL (162/200 frente a 165) y lo publica igualmente; la brecha frente a los builds con atencion BF16 (173 y 177) es el precio de la atencion NVFP4.
- Dependencia fragil de vLLM: el nightly oficial no lo carga sin los tres parches del repositorio; futuras versiones pueden romper la compatibilidad. En la ruta W4A4 por defecto de vLLM este build no esta medido (su hermano max-rule da 0,1651).
- Deriva de calidad medible: KLD de 0,0949 frente al BF16 y acuerdo top-1 del 85,01 %, con degradacion mayor en aleman (KLD 0,1152).
- Vision practicamente sin validar: una unica prueba de humo, sin benchmarks de calidad de imagen.
- Idiomas limitados a ingles, chino y aleman; no se declaran capacidades en castellano ni en otros idiomas.
- La tabla PLE exige 10,73 GiB de RAM de host adicionales; omitirla degrada el comportamiento del modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el contexto de 524.288 tokens por secuencia no elimina el riesgo en tareas de recuperacion.
- Licencia Apache 2.0 permite uso comercial, pero la model card recuerda que la responsabilidad legal y etica del uso recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4
- Modelo base uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de vLLM #72110: https://github.com/vllm-project/vllm/pull/72110
- PR de vLLM #53981: https://github.com/vllm-project/vllm/pull/53981
- nvidia-modelopt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
