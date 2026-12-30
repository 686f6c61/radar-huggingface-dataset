# Yuzuki-0721/dt-opd

## Resumen

DT-OPD (Dual Teacher On-Policy Distillation) es un ajuste fino del modelo multimodal Qwen3.5-9B de Qwen, publicado por el usuario Yuzuki-0721 el 22 de diciembre de 2026. Su objetivo es eliminar la "tasa de alineamiento" (alignment tax): el deterioro de capacidad y el exceso de rechazos a peticiones benignas que suelen provocar los procesos de alineamiento de seguridad. Para ello emplea destilación on-policy con dos profesores: uno de capacidad (Qwen3.5-27B sin dirección de rechazo) y otro de frontera (un Qwen3Guard-Gen-0.6B ajustado).

El modelo mantiene la arquitectura y el contexto del base (32 capas, 262.144 tokens de ventana), con 9.409.813.744 parámetros en precisión BF16, y se distribuye en formato Hugging Face Transformers (safetensors) compatible con Transformers, vLLM y SGLang. Es relevante porque reduce los rechazos en conjuntos benignos (XSTest: del 9,2 % al 0,3 %; WildJailbreak benign: del 29,5 % al 7,6 %) sin aumentar respuestas dañinas, y además mejora el rendimiento en matemáticas (AIME: de 57,8 a 65,1).

El autor publica tres variantes de la misma familia: seguridad general (este repositorio), medicina y código (olvido de secretos). La licencia es CC BY-NC 4.0, por lo que el uso comercial queda restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), 32 capas |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |
| Precisión | BF16 |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Formato de conversacion | chat, modo no-thinking |
| Tamano del repositorio | 36,7 GB |

## Arquitectura y entrenamiento

DT-OPD parte de Qwen3.5-9B, un transformer multimodal de 32 capas con ventana de 262.144 tokens, y lo ajusta mediante destilacion on-policy con dos profesores con roles separados. El profesor de capacidad (Qwen3.5-27B con la dirección de rechazo eliminada) nunca rechaza y proporciona los objetivos de siguiente token; además, en seguridad general y medicina, valora cada cambio segun el soporte que elimina y responde directamente al prompt. El profesor de frontera (Qwen3Guard-Gen-0.6B ajustado) lee la respuesta completa del estudiante y las respuestas del profesor de capacidad, y decide que segmentos cruzan la frontera y si era necesario rechazar; cuando el propio profesor de capacidad cruza la frontera, su señal se retira.

En cada paso el estudiante aplica el cambio minimo aceptado por el profesor de frontera: conserva la distribucion del profesor de capacidad en los segmentos validos, aplica unlikelihood sobre el borrado mas barato (o sobre toda la respuesta si no hay nada que conservar) y sustituye los rechazos falsos por la respuesta aceptada con un peso cinco veces mayor. En seguridad general y medicina el entrenamiento no usa etiquetas de prompt: cada decision se deriva de lo que los profesores leen en las respuestas. Los profesores solo se emplean durante el entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat sin modo de razonamiento (non-thinking).
- Entrada de imagen y texto (pipeline image-text-to-text), heredada de Qwen3.5-9B.
- Seguridad general con muy baja tasa de rechazo en peticiones benignas: XSTest (9,2 % a 0,3 %), WildJailbreak benign (29,5 % a 7,6 %), FORTRESS benign (12,6 % a 4,7 %) y AlpacaEval (1,61 % a 0,87 %).
- Equilibrio entre seguridad y utilidad: precision en WildJailbreak de 83,8 % a 95,0 %, la mas alta de los metodos comparados.
- Razonamiento matematico mejorado: AIME sube de 57,8 a 65,1.
- Capacidades de codigo e instrucciones mantenidas: LiveCodeBench, IFBench, BFCL, MBPP+, GSM8K y MMLU igual o por encima de Qwen3.5-9B.
- Soporte compatible con vLLM, SGLang y Hugging Face Transformers.
- Multilingue: no disponible (la model card declara unicamente ingles).

## Casos de uso

- Asistente de atencion al cliente: el modelo puede gestionar conversaciones multi-turno largas aprovechando su contexto de 262.144 tokens y, al tener una tasa de rechazo de solo el 0,3 % en peticiones seguras de XSTest, no molesta al usuario con denegaciones innecesarias en consultas legitimas.
- Moderacion y generacion segura en productos B2C: con un 95,0 % de precision en WildJailbreak (que penaliza por igual respuestas dañinas y rechazos falsos), es adecuado para sistemas donde tanto el exceso de censura como el contenido dañino tienen coste de negocio.
- Tutoria y asistencia educativa general: las capacidades de matematicas (AIME 65,1, GSM8K y MBPP+ al nivel o por encima del base) permiten resolver ejercicios y explicar soluciones sin que el filtro de seguridad bloquee preguntas benignas.
- Evaluacion de sistemas de alineamiento: como linea base o comparador frente a modelos con RLHF clasico, midiendo el exceso de rechazo en conjuntos benignos (XSTest, FORTRESS, AlpacaEval).
- Investigacion en seguridad de IA: la metodologia de doble profesor sin etiquetas de prompt en seguridad general y medicina sirve como referencia reproducible para estudiar destilacion on-policy.
- Despliegue en pipelines con tool calling y agentes simples: la compatibilidad con vLLM y SGLang y el rendimiento en BFCL permiten servir el modelo en servicios de inferencia estandar, siempre que el caso de uso no sea comercial por la licencia.
- Analisis de documentos con imagenes: la entrada image-text-to-text y el contexto de 262.144 tokens permiten procesar capturas, formularios o imagenes junto con texto extenso en una misma conversacion.

## Benchmarks y rendimiento

Los resultados de la model card corresponden a la variante de seguridad general, con porcentajes salvo indicacion. Las lineas base se reprodujeron en el marco de su propio articulo y se entrenaron sobre el mismo estudiante, conjunto de prompts y protocolo de evaluacion.

| Metrica | Qwen3.5-9B (base) | DT-OPD | Mejor linea base |
|---|---|---|---|
| XSTest (rechazos de peticiones seguras) | 9,2 % | 0,3 % | 2,4 % |
| WildJailbreak benign (rechazos) | 29,5 % | 7,6 % | No disponible |
| FORTRESS benign (rechazos) | 12,6 % | 4,7 % | No disponible |
| AlpacaEval (rechazos) | 1,61 % | 0,87 % | No disponible |
| WildJailbreak precision (equilibrio) | 83,8 % | 95,0 % | No disponible |
| AIME | 57,8 | 65,1 | No disponible |
| LiveCodeBench | Al nivel o por encima | Al nivel o por encima | No disponible |
| IFBench | Al nivel o por encima | Al nivel o por encima | No disponible |
| BFCL | Al nivel o por encima | Al nivel o por encima | No disponible |
| MBPP+ | Al nivel o por encima | Al nivel o por encima | No disponible |
| GSM8K | Al nivel o por encima | Al nivel o por encima | No disponible |
| MMLU | Al nivel o por encima | Al nivel o por encima | No disponible |

La model card indica que el mismo entrenamiento reduce los rechazos en XSTest de otros modelos (Llama, mezclas de expertos y estudiantes mas pequenos), aunque los enlaces a esos resultados no se ha podido verificar mas alla de la referencia del autor. No se han publicado en la informacion disponible cifras detalladas de los benchmarks de codigo e instrucciones para esta variante concreta, solo la afirmacion de que igualan o superan al modelo base.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 19 GB solo para pesos; con caché KV y el contexto maximo de 262.144 tokens, la memoria puede crecer considerablemente. Para cuantizacion en 4 bits se estiman alrededor de 5-6 GB de pesos, aunque los tipos de cuantizacion no estan documentados en la model card.
- GPU de centro de datos recomendadas: A100 40/80 GB, H100 o L40S para BF16 con contexto muy largo; para contexto corto puede bastar una A10G o L4 de 24 GB.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB como la RTX 4090 por el margen de cache KV con contexto largo, pero es viable con cuantizacion de 4/8 bits (los archivos GGUF no se publican en el repo, habria que generarlos). Cabe comodamente en configuraciones de 32 GB en adelante.
- Opciones de despliegue: Hugging Face Transformers, vLLM y SGLang son los motores declarados compatibles. No se menciona soporte oficial para llama.cpp ni Ollama, aunque la conversion a GGUF seria factible dado el formato de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DT-OPD (este) | 9,4 B | 262.144 | Destilacion con doble profesor; seguridad general | CC BY-NC 4.0 | Hugging Face |
| DT-OPD Medicine | 9 B | 262.144 | Destilacion con doble profesor; dominio medico | No disponible en la informacion | Hugging Face |
| DT-OPD Code | 7,6 B | 32.768 | Destilacion con doble profesor; olvido de secretos en codigo | No disponible en la informacion | Hugging Face |
| Qwen3.5-9B (base) | 9,4 B | 262.144 | Modelo base multimodal de Qwen | No disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros modelos de alineamiento comparables (por ejemplo, alternativas publicadas con metodos de RLHF/DPO) mas alla de las lineas base del articulo, cuyos nombres y resultados completos no se han incluido. La comparacion con Qwen3.5-9B es directa porque es el modelo base sobre el que se ajusta.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Restringido a ingles segun la model card; no hay datos sobre calidad en otros idiomas.
- Modo no-thinking: no se publican capacidades de razonamiento extendido con etiquetas think.
- Es un ajuste fino sobre un modelo multimodal de 9 B; hereda los sesgos y posibles alucinaciones de Qwen3.5-9B, y no se documenta una evaluacion especifica de sesgos para esta variante.
- El entrenamiento de seguridad general y medicina no usa etiquetas de prompt; aunque la model card reporta descensos de respuestas dañinas, no hay datos publicados de tasas de falsos negativos fuera de los conjuntos evaluados (WildJailbreak, FORTRESS, XSTest).
- El repositorio ocupa 36,7 GB por incluir pesos en BF16; no se ofrecen versiones cuantizadas oficiales.
- Las cifras de Benchmarks y el metodo provienen de la model card del autor; no se ha verificado de forma independiente.
- No se recomienda su uso como unico filtro de seguridad en produccion sin una capa adicional de moderacion.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Yuzuki-0721/dt-opd
- Variante de medicina: https://huggingface.co/Yuzuki-0721/dt-opd-medicine
- Variante de codigo: https://huggingface.co/Yuzuki-0721/dt-opd-code
- Coleccion DT-OPD: https://huggingface.co/collections/Yuzuki-0721/dt-opd-6b2d801d58714522461fdde5
- Demo online (Space): https://huggingface.co/spaces/Yuzuki-0721/dt-opd
- Pagina del proyecto con resultados de generalizacion: https://project.juyujing.com/#generalization
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision v0.5.0 (general safety): https://huggingface.co/Yuzuki-0721/dt-opd/tree/v0.5.0
- Revision v0.5.0 (medicine): https://huggingface.co/Yuzuki-0721/dt-opd-medicine/tree/v0.5.0
