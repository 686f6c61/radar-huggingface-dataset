# Soulfate24/AutoRound-ASHQ1_Double-Quantization_Suite

## Resumen

Paretrix Quantization Suite (v3.4.0) es un conjunto de herramientas y recetas de cuantización publicadas por el usuario Soulfate24, distribuidas como repositorio de Hugging Face asociado al modelo base `wepiqx/ASHQ1`. No es un modelo de lenguaje entrenado, sino una metodología empírica de cuantización "activation-aware" orientada a modelos GGUF para llama.cpp, que cubre tanto modelos de decisión como módulos de decodificación especulativa, visión y audio.

La propuesta resuelve el problema clásico de la cuantización uniforme, que aplica una sola familia de bitwidths a toda la red. Paretrix mide la respuesta de cada clase de tensor ante cada tipo de cuantización frente a los logits BF16 del modelo original, y después planifica cada escalón de compresión mediante un problema de mochila exacto (knapsack) que maximiza el retorno de la inversión en calidad.

Cada modelo se despliega en una escalera ("Mod-3 Ladder") de niveles nombrados por su porcentaje de peso GPU respecto al BF16 original, desde Fidelity (48%) hasta Zepto (18%), con reglas de parada basadas en KL-divergence (KLD) y top-p sobre 16.384 tokens. La relevancia actual radica en que ofrece un marco reproducible y auditable para comparar cuantizaciones con métricas empíricas en lugar de intuiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica como modelo: suite de cuantización para modelos GGUF (llama.cpp / gguf-py); no describe aquí la arquitectura del modelo base |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | Régimen de veredicto: ctx 4096 × 8 (32.768 tokens efectivos de evaluación) |
| Tipos de cuantización | Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure como bases; tipos mixtos planificados tipo Paretrix-<Tier>-<XX>pc.gguf |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (engine llama.cpp, gguf-py) |

## Arquitectura y entrenamiento

Paretrix no entrena pesos nuevos: es un sistema de cuantización post-hoc. Su núcleo metodológico descompone el proceso en tres capas. La primera es la matriz de sensibilidad (`model-paretrix.json`), que almacena la respuesta de cada clase de tensor (embeddings, atención, MLP, capas de salida, etc.) ante cada tipo de cuantización, expresada en unidades de σ = KLD(IQ4_XS-imx) − KLD(Q8_0), lo que permite compartir escala entre modelos de distinto tamaño y fidelidad. La segunda es la planificación por knapsack: dado un presupuesto de peso GPU, se resuelve un problema de mochila exacto sobre esas celdas de sensibilidad para asignar tipos de cuantización a cada clase. La tercera es el veredicto por duelo a ctx 4096 × 8 contra el campeón del escalón y contra la línea stock (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), con una pasada local de ±1 notch por clase cuando el campeón se mantiene.

El sistema incorpora un mecanismo de transferencia de conocimiento: lo que mide un modelo, los modelos siguientes de su familia lo heredan como priors. Las métricas de decisión usan KL-divergence (verificación por debajo de un techo de 0,045) y top-p sobre 16.384 tokens con un objetivo de 91,5%, con márgenes basados en errores estándar binomiales (0,31 puntos porcentuales a 91,5%). Los modelos de decisión se evalúan en cambio con dos estrellas (⭐⭐ conserva las respuestas BF16; ⭐ conserva la calidad) y se validan primero en dev set y luego en arena. Las reglas de "earned rungs" solo permiten planificar Femto, Atto y Zepto si el escalón superior está por debajo de ese techo de KLD, lo que la versión 3.4.0 formaliza respecto a versiones anteriores.

## Capacidades

- Cuantización activación-consciente (activation-aware) de modelos GGUF para llama.cpp.
- Soporte de cuantización híbrida por clase de tensor, con asignación óptima por mochila exacta.
- Cuantización con matriz de importancia (imatrix) integrada para bases IQ4_XS-imx y Q6_K-imx.
- Planificación de módulos de decodificación especulativa (drafts) dentro de la misma suite.
- Aplicación a modelos de decisión, visión y audio, no solo a modelos de texto.
- Escalera automática con tiers nombrados y bandas de peso declaradas en el nombre del archivo.
- Verificación automática mediante duelo a régimen de veredicto (ctx 4096 × 8) frente a BF16 y frente a la línea stock.
- Subcomando `Paretrix.py star` para recalcular las estrellas de recomendación en escaleras terminadas.
- Transferencia de matriz entre modelos de la misma familia como priors.
- No se declaran capacidades de generación de texto, código, matemáticas, tool calling ni agentes: la suite es infraestructura de cuantización, no un modelo de razonamiento.

## Casos de uso

- Despliegue de modelos en GPU consumer: el usuario elige el tier que quepa en su VRAM (por ejemplo, Mini para modelos de 9B o más en 8 GB) y la escalera garantiza que el tier fue validado con KLD y top-p medidos.
- Servido en producción con vLLM o llama.cpp: los tiers Compact o Quality ofrecen pesos de archivo conocidos y una métrica de fidelidad declarada para decidir entre calidad y latencia sin reentrenar.
- Pipeline de CI/CD para cuantización reproducible: la suite puede ejecutarse sobre nuevos checkpoints y generar el `model-paretrix.json` correspondiente, versionando los planes y sus duelos.
- Ajuste fino posterior (finetune): un finetune puede heredar la caché del modelo original como prior, evitando repetir toda la matriz de sensibilidad.
- Modelos de decisión en producción: la evaluación por estrellas (⭐⭐ y ⭐) sobre dev set y arena permite aceptar o rechazar un tier sin re-entrenar ni re-evaluar manualmente.
- Decodificación especulativa con draft cuantizado: la suite planifica el módulo draft con las mismas reglas de knapsack, manteniendo la aceptación de tokens bajo verificación KLD.
- Modelos de visión y audio embebidos: la suite permite elegir tier según VRAM disponible en dispositivos de borde, donde 8 GB o menos son la restricción dominante.
- Auditoría de cuantizaciones ajenas: el marco de matriz y duelo puede usarse para comparar técnicas de terceros contra la línea stock y el campeón del escalón.

## Benchmarks y rendimiento

| Tier | Ratio | Planificado desde | KLD (OvisOCR3, 0.8B) |
|---|---:|---|---:|
| Fidelity | 48% | Q8_0 | 0,0025 |
| Precision | 42% | Q8_0 · Q6_K-imx | 0,0047 |
| Quality | 36% | Q8_0 · Q6_K-imx | 0,0139 |
| Compact | 33% | Q8_0 · IQ4_XS-imx | 0,0292 |
| Mini | 30% | Q8_0 · IQ4_XS-imx | 0,0527 |
| Nano | 27% | Q8_0 · IQ4_XS-imx | 0,0824 |
| Pico | 24% | Q8_0 | 0,1702 |
| Femto | 21% | Q8_0 | 0,2947 |
| Atto | 19,5% | Q8_0 | — |
| Zepto | 18% | Q8_0 | — |

Datos adicionales reportados en la model card: 33 dominaciones estrictas Pareto; build de llama.cpp 12420; veredicto a ctx 4096 × 8. La referencia Nanbeige4.3-3B tiene Q8_0 en 0,0340 KLD como suelo referencial. No hay MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- La VRAM depende del tier elegido y del tamaño del modelo base; la model card no ofrece cifras absolutas de VRAM para este repositorio.
- Ejemplo declarado: Mini (30% del peso GPU del BF16) está pensado para modelos ≥ 9B en 8 GB de VRAM.
- Mini en 8 GB sugiere que tiers superiores (Quality 36%, Precision 42%, Fidelity 48%) requieren proporcionalmente más VRAM, pero no se publican cifras concretas por GPU.
- El input embedding se mantiene en CPU independientemente de `-ngl`; el output layer se guarda en disco/RAM, nunca en VRAM dentro del presupuesto del tier.
- Despliegue: llama.cpp (build 12420) y gguf-py como engine de referencia; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Suite / técnica | Enfoque | Planificación | Verificación | Licencia |
|---|---|---|---|---|
| Paretrix v3.4.0 | Cuantización híbrida activation-aware | Knapsack exacto por clase de tensor | Duelo a ctx 4096 × 8 + KLD + top-p | apache-2.0 |
| Cuantización uniforme (stock llama.cpp) | Un bitwidth por red | Ninguna | No aplica | MIT (llama.cpp) |
| imatrix clásico | Importancia por tensor | Ninguna | No aplica | MIT (llama.cpp) |
| AWQ / GPTQ | Cuantización activation-aware | Heurística por capa | Perplejidad | Variable |
| No disponible | — | — | — | — |

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: es una suite de cuantización. No debe evaluarse por capacidades generativas propias.
- El techo de KLD (0,045) se calibró en modelos de 1,5B a 15B; su generalización fuera de ese rango de tamaños no está verificada en la información disponible.
- La model card advierte que por encima de KLD ≈ 0,075 las respuestas se degradan aunque el tamaño del modelo sea grande.
- El modelo base `wepiqx/ASHQ1` tiene 0 descargas y 5 likes; no hay evidencia pública de adopción o validación independiente.
- El margen de 18% en el KLD conlleva decisiones límite: 0,0548 se considera dentro del techo y 0,0549 no.
- La escalera se planifica desde Q8_0 y bases stock dentro de ×0,85–1,10; tiers fuera de ese rango no están cubiertos.
- El input embedding permanece en CPU por diseño de llama.cpp; el rendimiento de extremo a extremo depende de esa porción.
- La licencia apache-2.0 se declara en el repo, pero este dato debe verificarse para distribuciones derivadas, ya que la licencia del modelo base puede diferir.
- Los benchs publicados son exclusivamente KLD y top-p sobre 16.384 tokens en OvisOCR3; no hay MMLU, HumanEval ni evaluaciones de tareas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/AutoRound-ASHQ1_Double-Quantization_Suite
- Modelo base: `wepiqx/ASHQ1` (https://huggingface.co/wepiqx/ASHQ1)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Artículos referenciados en tags: arxiv:2604.18556, arxiv:2605.00649, arxiv:2503.01840
