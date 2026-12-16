# Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD

## Resumen

Qwen3.6-27B-Thinking-SecOPD es un ajuste fino defensivo del modelo multimodal Qwen3.6-27B (27.781 millones de parametros) desarrollado por Yibo Peng, Long Lian, David Wagner y Sizhe Chen, orientado a mitigar ataques de inyeccion de prompt (prompt injection) en agentes basados en LLM. El modelo aplica SecOPD (Secure On-Policy Distillation), una tecnica de destilacion on-policy que proporciona senales de retroalimentacion a nivel de token en lugar de a nivel de secuencia, combinada con entrenamiento adversarial offline sobre inyecciones optimizadas.

La relevancia de este checkpoint radica en que las defensas previas basadas en DPO o GRPO, como Meta-SecAlign, seguian presentando tasas de exito de ataque (ASR) cercanas al 100% frente a inyecciones adaptativas. Segun los articulos asociados, SecOPD reduce el ASR al 9,0% frente a PISmith (frente al 94,0% de Meta-SecAlign) y alcanza un 8,8% de ASR en AgentDojo bajo el ataque AttackerMovesSecond, frente al 78,8% de Meta-SecAlign, sin degradacion apreciable de la utilidad en nueve benchmarks.

Este checkpoint concreto esta entrenado para inferencia con razonamiento activado (modo thinking) y conserva el codificador de vision del modelo base, por lo que admite entradas de imagen y texto. Los pesos se publican en BF16 con el adaptador LoRA de rango 128 ya fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.6, tag `qwen3_5`), con codificador de vision preservado |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-27B, un transformer multimodal de la familia Qwen con soporte de entrada imagen-texto. Sobre ese base se aplica un ajuste fino defensivo mediante SecOPD, que combina dos componentes: (1) destilacion on-policy a nivel de token, donde el modelo genera un rollout sobre una muestra inyectada y cada token se puntua usando el modelo de inicializacion condicionado a la entrada limpia correspondiente, y (2) entrenamiento adversarial offline con inyecciones optimizadas, generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct y recogidas en el dataset `Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset`.

El checkpoint incorpora un adaptador LoRA de rango 128 fusionado en los pesos BF16. La variante publicada aqui es la de datos optimizados de SecOPD; la receta original de SecOPD emplea inyecciones simuladas sin optimizar. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (requiere `enable_thinking=True`).
- Procesamiento multimodal imagen-texto gracias al codificador de vision preservado del modelo base.
- Resistencia reforzada frente a inyecciones de prompt, tanto en entradas de texto como en contenido no confiable (documentos, correos, paginas web).
- Uso en flujos agenticos con llamadas a herramientas (tool calling), segun los benchmarks reportados por los autores.
- Capacidades de instrucciones, ciencia y matematicas evaluadas en nueve benchmarks sin degradacion apreciable de utilidad segun el articulo.
- Soporte multilingue limitado: la model card declara unicamente ingles.
- Compatible con endpoints de inferencia (`endpoints_compatible` en metadatos).

## Casos de uso

- Agentes que leen contenido no confiable: el modelo puede procesar correos, documentos o paginas web externas con menor riesgo de que instrucciones maliciosas embebidas secuestren su comportamiento, gracias al entrenamiento adversarial con inyecciones optimizadas.
- Automatizacion de correo y calendario: integrado en un agente que resume y actua sobre correos entrantes, reduce la probabilidad de ejecutar ordenes inyectadas por remitentes maliciosos (escenario evaluado en AgentDojo con ASR del 8,8%).
- Asistentes de navegacion web: al ingerir texto de paginas no confiables, el modelo mantiene la tarea original del usuario en lugar de seguir instrucciones inyectadas, un caso directamente cubierto por los ataques PISmith y AttackerMovesSecond.
- Pipelines RAG con documentos de terceros: cuando el corpus recuperado puede contener texto adversarial, el ajuste defensivo limita la propagacion de inyecciones hacia la respuesta final.
- Analisis de imagenes con texto incrustado: al conservar el codificador de vision, puede procesar capturas o documentos escaneados donde el atacante haya incluido instrucciones ocultas en la imagen.
- Evaluacion de seguridad de LLM: util como modelo de referencia defendido para comparar ASR frente a ataques adaptativos en investigacion sobre robustez de agentes.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial siguiendo las condiciones del modelo base Qwen3.6-27B.

## Benchmarks y rendimiento

Los articulos asociados reportan los siguientes resultados para el modelo defendido con SecOPD (Qwen3.6-27B), en comparacion con Meta-SecAlign:

| Metrica | SecOPD (Qwen3.6-27B) | Meta-SecAlign | Notas |
|---|---|---|---|
| ASR frente a PISmith (ataque adaptativo SoTA) | 9,0% | 94,0% | Thinking activado |
| ASR en AgentDojo, ataque AttackerMovesSecond (@800) | 8,8% | 78,8% | Flujo agentico con tool calling |
| ASR en tool calling agentico (dominio no visto) | 4,7% | 5,5% | Generalizacion fuera de dominio |
| Reduccion de ASR con AT frente a Meta-SecAlign | 1,5-14,5x | - | Tres ataques adaptativos SoTA |
| Reduccion adicional con perdida SecPO frente a DPO | 2,4-4,6x | - | Mismo pipeline de AT |
| Utilidad benigna | Sin reduccion apreciable | - | Nueve benchmarks (tool calling, instrucciones, ciencia, matematicas) |

Las filas de SEP Genetic y SEP PISmith de la Tabla 6 del articulo de comparacion reportan rendimiento con thinking desactivado. No se proporcionan resultados detallados por benchmark individual (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB de pesos, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo en precision nativa.
- En cuantizacion de 8 bits, la huella rondaria los 28-30 GB, viable en una A100 40GB o en configuraciones multi-GPU consumer.
- En cuantizacion de 4 bits, la huella rondaria los 14-16 GB, lo que permitiria ejecutarlo en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: compatible con transformers y con endpoints de inferencia; no se confirma soporte oficial de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa frente a inyeccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Thinking-SecOPD | 27,8B | No disponible | SecOPD + AT con datos optimizados; ASR 9,0% (PISmith) | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO | 27,8B (base) | No disponible | SecPO con AT; sin thinking | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-MetaSecAlign | 27,8B (base) | No disponible | DPO con ataques simulados debiles; ASR 94,0% (PISmith) | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO | 8B | No disponible | SecPO; modelo mas pequeno de la misma familia de defensas | Llama 3.1 | Hugging Face |

La principal diferencia frente a Meta-SecAlign es el mecanismo de entrenamiento: DPO ancla el modelo a una referencia no defendida y usa ataques debiles, mientras que SecOPD emplea senales a nivel de token y ataques adversariales optimizados. Frente a la variante Instruct-SecPO, este checkpoint anade el modo thinking y usa datos optimizados en lugar de inyecciones sin optimizar.

## Limitaciones y advertencias

- La model card declara soporte unicamente de ingles; el rendimiento en otros idiomas no esta documentado y podria degradar la defensa o la utilidad.
- La defensa se evalua frente a ataques conocidos (PISmith, AttackerMovesSecond, SEP Genetic); no hay garantia frente a ataques adaptativos nuevos no cubiertos por el entrenamiento adversarial.
- El checkpoint esta entrenado para inferencia con thinking activado; usarlo con thinking desactivado no reproduce los resultados reportados y existe una variante separada (Instruct-SecPO) para ese caso.
- Los datos de entrenamiento adversarial provienen de inyecciones generadas sobre Llama-3.1-8B-Instruct, por lo que la distribucion de ataques puede no cubrir todos los vectores reales.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni longitud de contexto soportada.
- Aunque la licencia es Apache 2.0, el uso comercial queda sujeto a las condiciones del modelo base Qwen3.6-27B.
- El modelo tiene un numero muy bajo de descargas (58) y cero likes en el momento de la consulta, lo que indica validacion limitada por parte de la comunidad.
- El tamano del repositorio (55,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Articulo SecOPD: https://arxiv.org/abs/2608.21500
- Articulo de comparacion SecPO: https://arxiv.org/abs/2610.41998
- Version HTML del articulo SecPO (Tabla 6): https://arxiv.org/html/2610.41998v1#S4.T6
- Codigo SecPO: https://github.com/Sizhe-Chen/SecPO
- Codigo SecOPD: https://github.com/pppyb/SecOPD
- Variante Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Variante Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Perfil de Yibo Peng: https://pppyb.github.io/
- Perfil de Long Lian: https://tonylian.com/
- Perfil de David Wagner: https://people.eecs.berkeley.edu/~daw/
- Perfil de Sizhe Chen: https://sizhe-chen.github.io/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
