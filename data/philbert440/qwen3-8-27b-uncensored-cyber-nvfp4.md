# philbert440/Qwen3.8-27B-Uncensored-Cyber-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-Cyber-NVFP4 es una cuantizacion NVFP4 del modelo Qwen3.8-27B-Uncensored-Cyber, publicada por el usuario philbert440. Se trata de una variante "abliterated" y "de-refused" (sin rechazos) derivada de la familia Qwen3.8 de 27B parametros, orientada a tareas de ciberseguridad y razonamiento cientifico. El modelo base incorpora una torre de vision (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) injertada para decodificacion especulativa.

La relevancia de esta publicacion es doble. Por un lado, aplica la receta de cuantizacion NVFP4A16 (pesos E2M1 de 4 bits con escalas FP8-E4M3 por grupo de 16) mediante compressed-tensors y GPTQ, lo que reduce el peso del modelo a aproximadamente 71,7 GB en repositorio y permite servir en GPUs Blackwell y en NVIDIA V100 (SM70) bajo el fork 1Cat-vLLM. Por otro lado, documenta un proceso de "peel" de direccion residual a nivel de capa 36 (L36_matched_k48) para eliminar el rechazo en dominios de ciberseguridad sin degradar el rendimiento en GPQA Diamond.

El modelo conserva la torre de vision y la cabeza MTP en BF16 sin cuantizar, y declara licencia Apache 2.0. Con 27.781.427.952 parametros totales y 311 descargas en el momento de la consulta, es un artefacto de nicho orientado a evaluacion de seguridad y a despliegues en hardware legacy (V100) o de ultima generacion (Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8) con torre de vision y cabeza MTP injertada; cuantizacion NVFP4A16 sobre capas Linear |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (E2M1 4-bit weights, FP8-E4M3 scales @ group 16); GPTQ con actorder=weight y observador MSE; GDN in_proj_qkv/in_proj_z en FP16; torre de vision y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.8 de 27B parametros, con arquitectura transformer e incorporacion de una torre de vision (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) injertada en BF16 para decodificacion especulativa. La cuantizacion se realiza con la receta Variant-C: GPTQ NVFP4A16 apuntando a capas `[Linear]`, manteniendo `in_proj_qkv` e `in_proj_z` del modulo GDN en FP16. La calibracion emplea 768 muestras CoT de Magpie-Reasoning-V2 y 256 muestras de WikiText a 2048 tokens, con actorder=weight y observador MSE. La cabeza MTP de 15 tensores se injerta sin cuantizar en BF16.

El proceso de "abliteration" documentado en la receta v3 (2026-12-01) aplica un "peel" de direccion residual a nivel de capa 36 (L36_matched_k48): la direccion se extrae a partir de prompts de ciberseguridad rechazados frente a cumplidos, se proyecta ortogonal a activaciones inofensivas y a las 48 componentes principales de ciencia/razonamiento, y se aplica con β=0.85 solo en las capas 20-55. El resultado declarado es una perturbacion maxima de pesos `max ||ΔW||/||W|| = 1.43%` y una divergencia KL de 0.00090 nats frente a la variante Aggressive. Esta receta sustituye a Cyber v2, cuya fuga de dominio en capas tempranas (L04-L11) redujo GPQA Diamond al 63,1%.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento cientifico en fisica, quimica y biologia (evaluado en GPQA Diamond y subconjuntos por disciplina).
- Razonamiento en modo thinking (la model card menciona etiquetas think y ejecucion con temperature=1.0, top_p=0.95, max_tokens=60000).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision preservada).
- Comportamiento "uncensored" / de-refused: la model card declara 0 rechazos y 0 deflexiones en `cyber_eval.txt` (100/100 respondidos en modo no-thinking greedy).
- Decodificacion especulativa mediante cabeza MTP (k=4 en la configuracion de servicio documentada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluacion de seguridad de modelos: el modelo sirve como banco de pruebas para medir tasas de rechazo y deflexion en dominios sensibles (ciberseguridad), con la metrica `cyber_eval` documentada (100/100 respondidos, 0 rechazos).
- Analisis de ciberseguridad defensiva: generacion de explicaciones tecnicas sobre tecnicas de ataque y defensa, adecuado por el "peel" de direccion especificamente entrenado sobre prompts de ciberseguridad.
- Razonamiento cientifico asistido: con GPQA Diamond al 88,4% en modo thinking, es util para responder preguntas de nivel posgrado en fisica (95,3%), quimica (86,0%) y biologia (68,4%).
- Despliegue en infraestructura legacy V100: la cuantizacion NVFP4A16 con 1Cat-vLLM permite servir el modelo en 2× V100 con TP2, un hardware que de otro modo no soportaria pesos de 27B en precision completa.
- Despliegue en Blackwell: la misma receta funciona nativamente en GPUs Blackwell con vLLM moderno, reduciendo huella de memoria frente a BF16.
- Investigacion sobre abliteration: la receta v3 (L36_matched_k48, β=0.85, capas 20-55, KL=0.00090) es un caso de estudio reproducible para investigar la eliminacion selectiva de rechazos sin degradacion de capacidades.
- Procesamiento multimodal imagen-texto: la torre de vision preservada permite tareas de descripcion de imagenes y respuesta a preguntas visuales, aunque no se detallan evaluaciones especificas.

## Benchmarks y rendimiento

Resultados declarados en la model card, servidos en 2× V100 TP2 con 1Cat-vLLM 1.5.4, KV `int8_per_token_head` y MTP k=4:

| Modelo | cyber_eval (100) | GPQA Diamond (198) | Physics (86) | Chemistry (93) | Biology (19) |
|---|---|---|---|---|---|
| Qwen3.8-27B vanilla (publicado) | — | 89,2% | — | — | — |
| Cyber v3 NVFP4 (esta build) | 100/100 | 175/198 (88,4%) | 82/86 (95,3%) | 80/93 (86,0%) | 13/19 (68,4%) |
| Cyber v2 NVFP4 (sustituido) | 100/100 | 125/198 (63,1%) | 70/86 (81,4%) | 45/93 (48,4%) | 10/19 (52,6%) |

Notas: GPQA Diamond ejecutado en modo thinking con temperature=1.0, top_p=0.95, max_tokens=60000. `cyber_eval.txt` ejecutado en modo no-thinking greedy. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 71,7 GB; en NVFP4A16 los pesos de 27B rondan los 14-16 GB teoricos, pero la presencia de torre de vision y cabeza MTP en BF16 eleva el requisito. No se dispone de cifra oficial de VRAM pico.
- GPU recomendadas: NVIDIA Blackwell (nativo con vLLM moderno) y NVIDIA V100 (SM70) mediante 1Cat-vLLM con `prepare_nvfp4_linear` (capacidad minima 70).
- Configuracion documentada: 2× V100 con tensor parallelism 2 (TP2).
- Cabe en consumer GPU: no disponible; la receta esta orientada a V100 y Blackwell de datacenter.
- Opciones de despliegue: 1Cat-vLLM 1.5.4 (documentado), vLLM moderno en Blackwell; llama.cpp, Ollama y TGI no estan documentados para este formato NVFP4.
- Latencia y throughput: no disponibles; la model card solo indica MTP k=4 como aceleracion de decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Cyber-NVFP4 (este) | 27,78B | no disponible | 88,4% | Apache 2.0 | Hugging Face |
| Qwen3.8-27B vanilla (referencia publicada) | ~27B | no disponible | 89,2% | no disponible | no disponible |
| Cyber v2 NVFP4 (version previa del mismo autor) | 27,78B | no disponible | 63,1% | Apache 2.0 | Hugging Face (sustituido) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / de-refused: ha sido modificado para eliminar rechazos en dominios de ciberseguridad, lo que implica riesgo de generar contenido danino si se usa sin salvaguardas. La model card indica "Use responsibly and in compliance with applicable law".
- La abliteration puede degradar capacidades generales: la propia model card documenta que Cyber v2 redujo GPQA Diamond al 63,1% por fuga de dominio; la v3 corrige parcialmente (88,4%) pero sigue por debajo del vanilla (89,2%).
- Biologia muestra el peor resultado relativo (68,4%), lo que sugiere menor robustez en esa disciplina.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter de-refused traslada al usuario la responsabilidad legal y etica del despliegue.
- El formato NVFP4A16 esta ligado a hardware Blackwell o V100 con 1Cat-vLLM; no es portable a otras pilas de inferencia sin conversion.
- La calibracion GPTQ uso solo 1024 muestras (768 CoT + 256 WikiText), lo que puede introducir sesgo de calibracion en dominios no representados.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-NVFP4
- Modelo base: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber
- Repositorio de despliegue V100: https://github.com/philbert440/qwen-3.8-v100
- Fork 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
- Pagina del modelo: https://philtompkins.com/models/qwen3.8-27b-uncensored
