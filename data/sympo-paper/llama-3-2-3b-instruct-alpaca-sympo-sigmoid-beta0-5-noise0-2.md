# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.2 es un fine-tune de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper como material reproducible del artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint SFT previo (sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y se entrena con SymPO, una variante de optimización de preferencias basada en pérdidas simétricas, sobre los datos de comparación de Alpaca de GPT-4-LLM con un 20 % de etiquetas de preferencia invertidas aleatoriamente.

Su relevancia no es de producto sino metodológica: sirve como referencia empírica de cómo una pérdida simétrica (en concreto la sigmoide) mantiene el rendimiento bajo ruido de etiquetas en el entrenamiento con preferencias, un problema habitual cuando las anotaciones provienen de modelos juez o de anotadores humanos poco fiables. El modelo tiene 3.212.749.824 parámetros, arquitectura transformer decoder-only de la familia Llama 3.2, ventana de contexto de 128 000 tokens según la especificación de Llama 3.2 3B, y se distribuye en safetensors con licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2 3B Instruct; el entrenamiento usó max length 512) |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se publica en bfloat16 y es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible en la model card (Llama 3.2 3B Instruct cubre oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 6,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con normalización RMSNorm, atención con RoPE y GQA, y se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. Sobre esa base se aplica SymPO con pérdida sigmoide, β = 0,5 y recorte de la recompensa implícita β·log(π/π_ref) al intervalo [−20, 20].

Los datos de entrenamiento son los de comparación de Alpaca del proyecto GPT-4-LLM (comparison_data_v2.json): tres respuestas por instrucción puntuadas por GPT-4, formando pares con la mejor y la peor respuesta (se descartan empates). Se reservan 2000 prompts como test. El ruido se introduce invirtiendo las etiquetas elegida/rechazada de forma independiente con probabilidad 0,2 (semilla 0), lo que equivale a un 20 % de pares corruptos. Hiperparámetros: 1 época, learning rate 5e-6, 150 pasos de warmup, AdamW, batch size 64, max length 512, max prompt length 256, precisión bfloat16, semilla 0.

La innovación técnica es el uso de una pérdida simétrica en la optimización de políticas con preferencias ruidosas: a diferencia de DPO estándar, la pérdida sigmoide simétrica es insensible en expectativa al ruido simétrico de etiquetas, de modo que el óptimo de la política no se desplaza cuando una fracción de los pares está invertida. El recorte de la recompensa implícita actúa como estabilizador numérico del entrenamiento.

## Capacidades

- Generación de texto conversacional en formato chat con la plantilla de Llama 3 (el tokenizer conserva el chat template original).
- Razonamiento de propósito general y respuesta a instrucciones, heredados de Llama 3.2 3B Instruct y reforzados con el ajuste SFT sobre Alpaca.
- Generación de código y matemáticas básicas a nivel de un modelo de 3B; no hay evaluación publicada específica en esta ficha.
- Soporte multilingüe limitado a los idiomas cubiertos por Llama 3.2 3B Instruct (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Capacidad de tool calling y function calling heredada del formato de Llama 3.2 Instruct, aunque no verificada en este checkpoint.
- No dispone de modo thinking explícito, visión, audio ni otras modalidades.
- No es un modelo de agentes multi-paso diseñado específicamente; su uso previsto es experimental y de evaluación de métodos de preferencia.

## Casos de uso

- Reproducción de experimentos de preferencia con ruido: el checkpoint permite replicar la curva de rendimiento de SymPO frente a DPO con un 20 % de etiquetas invertidas, usando el código de nissymori/SymPO y el split de test de 2000 prompts.
- Estudio de robustez de pérdidas simétricas: comparar la pérdida sigmoide con β = 0,5 frente a otras pérdidas simétricas o valores de β en el mismo conjunto de datos, manteniendo constantes el resto de hiperparámetros.
- Evaluación de métodos de alineación en entornos académicos: servir como línea base de un fine-tune de 3B con preferencias ruidosas para comparar con DPO, IPO o KTO en las mismas condiciones.
- Generación de respuestas de referencia en pipelines de anotación: el modelo puede producir candidatos para instrucciones Alpaca que luego se puntúan con un juez, aprovechando su contexto de 128 000 tokens aunque el entrenamiento se hizo con 512.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3,2B en bfloat16 (unos 6,4 GB de pesos), cabe en una GPU consumer de 8-12 GB en cuantización de 4 bits para pruebas de inferencia conversacional.
- Docencia y divulgación: ejemplo reproducible de cómo el ruido en etiquetas de preferencia afecta al ajuste por RLHF/DPO y cómo una pérdida simétrica lo mitiga, con código y datos públicos.
- Integración en transformers y TGI: el checkpoint es compatible con text-generation-inference y endpoints, por lo que puede servirse como endpoint de pruebas para comparar respuestas antes y después del ajuste SymPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica unos 8-10 GB para contextos moderados.
- En cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): alrededor de 2-2,5 GB de pesos, apto para GPUs consumer de 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para serving en producción; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia local en bfloat16 o cuantizado.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bfloat16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento de preferencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.2 | 3,21B | 128 000 (heredado) | SymPO sigmoide, β = 0,5, 20 % ruido | Llama 3.2 Community | Hugging Face, 0 descargas |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | 128 000 (heredado) | Solo SFT sobre Alpaca | Llama 3.2 Community | Hugging Face (checkpoint base de este modelo) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128 000 | RLHF oficial de Meta | Llama 3.2 Community | Hugging Face |
| Un modelo DPO equivalente sobre los mismos datos | 3,21B | 128 000 | DPO con 20 % de ruido | Llama 3.2 Community | No disponible como checkpoint en la información proporcionada |

La comparación con DPO es la más relevante metodológicamente, pero no se ha localizado un checkpoint DPO entrenado exactamente con el mismo split y nivel de ruido. El modelo base SFT y el Instruct original permiten aislar el efecto del ajuste SymPO.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos de Llama 3.2 3B Instruct y de los datos Alpaca generados por GPT-4; no se ha realizado ninguna evaluación de sesgo específica en este checkpoint.
- Riesgo de alucinación: propio de un modelo de 3B; el ajuste con preferencias sobre respuestas de GPT-4 puede reforzar respuestas plausibles pero incorrectas.
- Contexto de entrenamiento limitado: aunque la ventana nominal es de 128 000 tokens, el entrenamiento usó max length 512 y max prompt length 256, por lo que el comportamiento en contextos largos no está validado tras el ajuste.
- Idiomas: la model card no declara idiomas; el soporte multilingüe depende íntegramente de Llama 3.2 3B Instruct y no se ha evaluado tras el ajuste SymPO.
- Licencia: Llama 3.2 Community License con la Acceptable Use Policy asociada; el uso comercial está permitido con condiciones (incluida la atribución "Built with Llama" y el cumplimiento de la política de uso aceptable). No es una licencia open source permisiva tipo Apache 2.0 o MIT.
- Naturaleza experimental: es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta; no está pensado para producción sin validación previa.
- Datos de entrenamiento con ruido sintético: el 20 % de etiquetas invertidas es una simulación; el rendimiento con ruido real de anotadores puede diferir.
- No se han publicado benchmarks del checkpoint, por lo que no hay evidencia cuantitativa de su calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.2
- Checkpoint SFT base: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
