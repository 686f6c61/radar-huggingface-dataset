# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.53bpw-hb5-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.53bpw-hb5-ng8 es una cuantización en formato EXL3 (ExLlamaV3) con niveles híbridos de 3,53 bits por peso (bpw) publicada por el usuario TeamUNLa en Hugging Face. El modelo subyacente es Qwen4-35B-A3B, un modelo causal de lenguaje con codificador de visión perteneciente a la serie abierta Qwen4, desarrollado por el equipo Qwen, y orientado a inferencia eficiente en despliegues locales y autoalojados.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un bloque híbrido que alterna capas, junto con una mezcla de expertos (MoE) de 256 expertos y 3B parámetros activos de 35B totales. La ventana de contexto nativa es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo con activación dispersa. El pipeline declarado es image-text-to-text, por lo que soporta entradas multimodales de imagen y texto.

El interés de esta publicación concreta radica en el nivel de compresión: EXL3 a 3,53 bpw con escalado híbrido (h5) y grupos de n-grama (ng8) permite desplegar un modelo de 35B en hardware de consumo con GPUs modernas, manteniendo compatibilidad con el ecosistema de Transformers y motores de inferencia como vLLM, SGLang o TokenSpeed. La revisión AntiOverthink indica que el fine-tuning busca reducir la verbosidad en modo de razonamiento, aunque no se documentan detalles del proceso en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parámetros totales | 35B + 20B de n-gram embedding + 2B de MTP (según model card del modelo base) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | EXL3, 3,53 bpw, niveles híbridos h5, grupos n-grama ng8 |
| Idiomas soportados | No disponible (campo no informado en Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), compatible con Transformers; family tag exl3 |
| Tamaño del repo | 38,9 GB |
| Capas | 40 |
| Dimensión oculta | 2048 |
| Vocabulario / Embeddings | 248.320 tokens (padded); n-gram embedding 10.000.000 bigramas/trigramas en capa 2 |
| Atención dispersa | 16 cabezas Q, 2 KV, dim 256, RoPE 64, índice MQA con 4 Q y 1 K, presupuesto 512 bloques o 2048 tokens |
| Gated DeltaNet | 32 cabezas lineales V, 16 QK, dim 128 |
| Gated Residual | 4 ramas, rango de cuello de botella 256 |
| MTP | 1 capa, entrenada con múltiples pasos |

## Arquitectura y entrenamiento

El bloque arquitectónico principal alterna capas según el patrón 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). El Gated DeltaNet aporta atención lineal de bajo coste para secuencias largas, mientras que la Qwen Sparse Attention con índice MQA de 4 cabezas de consulta y 1 cabeza clave compartida aplica un presupuesto de 512 bloques (2048 tokens), manteniendo un coste de caché reducido y habilitando el contexto nativo de 1.048.576 tokens. El MoE cuenta con 256 expertos (8 enrutados más 1 compartido) y dimensión intermedia de 512 por experto.

La model card del modelo base menciona que el desarrollo incluyó preentrenamiento y postentrenamiento, con mejoras en eficiencia de tokens (rondas de interacción más cortas y pensamiento más conciso en todos los niveles de esfuerzo). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso específico de RLHF o DPO. Se menciona un módulo MTP (Multi-Token Prediction) de 1 capa actualizado el 2026-12-07 para acelerar la generación sin modificar los pesos principales. La versión AntiOverthink-Preview de TeamUNLa añade un ajuste cuyo propósito es mitigar el sobrepensamiento en las salidas de razonamiento; los detalles del procedimiento no están documentados.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 1M de tokens.
- Razonamiento con niveles de esfuerzo separados (según la model card del modelo base).
- Capacidades de visión a partir del pipeline image-text-to-text y el codificador de visión.
- Uso de herramientas y agentes de largo horizonte (capacidades destacadas del modelo base).
- Programación y generación de código, con especial énfasis en desarrollos visuales, frontend, modelado 3D y videojuegos según la model card.
- Eficiencia de tokens en tareas de razonamiento gracias al ajuste AntiOverthink (reducción de la verbosidad en las etiquetas think).
- Decodificación acelerada mediante módulo MTP.
- Multilingüe: no confirmado; los idiomas soportados no están informados.
- No se documenta soporte explícito de tool calling ni function calling en los datos disponibles, aunque la model card menciona herramientas integradas ofrecidas a través de la API oficial Qwen Cloud.

## Casos de uso

- Atención al cliente multi-turno: con 1.048.576 tokens de contexto el modelo puede mantener conversaciones largas con historial extenso y documentos de cliente adjuntos sin truncar.
- Agentes de largo horizonte en flujos de trabajo: la arquitectura dispersa y el MoE reducen el coste por paso, adecuado para automatizaciones que encadenan decenas de llamadas a herramientas.
- Generación de código frontend y visual: el modelo base reporta mejoras específicas en desarrollo frontend y creative coding, por lo que es apto para asistentes de IDE o pipelines de generación de UI.
- Análisis de documentos e imágenes combinadas: el pipeline image-text-to-text permite catalogar imágenes acompañadas de texto, como contratos escaneados o informes con gráficos.
- Despliegue local en estación de trabajo: la cuantización EXL3 a 3,53 bpw reduce el requisito de memoria, haciendo viable una alternativa autoalojada a APIs comerciales en GPUs de rango alto de consumo.
- Inferencia de alto rendimiento en servidor: compatible con vLLM, SGLang y TokenSpeed, adecuado para servicios que priorizan throughput y coste por token.
- Evaluación de robustez frente al sobrepensamiento: la variante AntiOverthink permite comparar latencia y concisión frente al modelo base en tareas de razonamiento.

## Benchmarks y rendimiento

La model card del modelo base referencia resultados gráficos para: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos se publican únicamente como imagen y no se proporcionan cifras en texto en la información disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | No disponible en texto | Artificial Analysis |
| FrontierCode-AA 2.0 | No disponible en texto | Artificial Analysis |
| AA-Briefcase v1.1 | No disponible en texto | Artificial Analysis |
| AutomationBench-AA | No disponible en texto | Artificial Analysis |
| APEX-Agents v1.1 | No disponible en texto | Mercor leaderboard |
| Work360 | No disponible en texto | Benchmark interno |
| ChartoGraphy | No disponible en texto | Model card (min_pixels 4096×32×32) |

No se han publicado resultados de benchmarks numéricos en la información disponible que puedan transcribirse ni compararse entre modelos.

## Requisitos de hardware

- El repositorio ocupa 38,9 GB; el modelo base declara 35B parámetros + 20B de n-gram embedding + 2B de MTP, por lo que el requisito de memoria para cargar pesos en EXL3 de 3,53 bpw se sitúa en torno a los 15-16 GB de pesos, más overhead de caché KV, activaciones y embeddings. El tamaño exacto no está confirmado en la información disponible.
- Aunque el tamaño reducido de pesos permite cargarse en GPUs de consumo con 24 GB (por ejemplo, RTX 4090 o RTX 5090) en el límite, el n-gram embedding de 10M entradas y la ventana de 1M tokens elevan los requisitos de memoria de activación y caché; no se especifican cifras de VRAM por configuración.
- Para servicio en producción se recomiendan GPUs profesionales (A100, H100 o aceleradores equivalentes) con el fin de sostener la ventana de 1M tokens y el throughput en motores como vLLM, SGLang o TokenSpeed.
- Motores de despliegue recomendados por el autor del modelo base: SGLang, vLLM y TokenSpeed. Compatibilidad con llama.cpp u Ollama no está confirmada; el formato EXL3 requiere el ecosistema ExLlamaV3 y motores que lo integren.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.53bpw-hb5-ng8 | Igual que el base, cuantizado a 3,53 bpw | 1.048.576 | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de otros autores | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos comparables de la misma serie o de cuantizaciones similares en la información proporcionada.

## Limitaciones y advertencias

- Publicación de un usuario externo (TeamUNLa): es una cuantización EXL3 con un ajuste AntiOverthink no documentado. La model card no describe el dataset, el método ni los efectos cuantitativos del ajuste, y no hay descargas ni validaciones de la comunidad.
- El recuento de parámetros está sin verificar, por lo que las estimaciones de memoria deben confirmarse empíricamente antes de desplegar.
- La cuantización a 3,53 bpw en EXL3 reduce la precisión numérica respecto a los pesos originales; el impacto en tareas de razonamiento largo y visión debe validarse con evaluaciones propias.
- Riesgo de alucinación: no se ha publicado información sobre mitigaciones específicas en el modelo base ni sobre evaluaciones de factualidad.
- Idiomas soportados no informados: imposibilita confirmar calidad multilingüe, especialmente fuera de inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del ajuste AntiOverthink y del modelo base deben verificarse en la model card original del autor.
- Funcionamiento en ventana de 1M tokens: la atención dispersa con presupuesto de 512 bloques implica cobertura parcial; el rendimiento efectivo en el extremo superior del contexto no está medido en los datos disponibles.
- El módulo MTP se actualizó el 2026-12-07 para acelerar la generación sin cambios en los pesos principales, pero no se cuantifica la mejora de velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-3.53bpw-hb5-ng8
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Receta de despliegue de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de Mercor APEX-Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
