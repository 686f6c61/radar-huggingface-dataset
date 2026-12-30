# sabiyarn/sabiyarn-abl-m5_s100

## Resumen

`m5_s100` es un modelo de lenguaje tipo GPT de 50,87 millones de parámetros publicado por el usuario `sabiyarn` en Hugging Face. No es un modelo pensado para producción, sino una pieza de un experimento de ablación controlado: comparar el efecto de entrenar con texto humano frente a texto traducido por traductores propios en tres lenguas africanas (suajili, yoruba y luganda) dentro de un único modelo. Se entrenó durante 1,0 mil millones de tokens (7.629 pasos de 131.072 tokens), con semilla 0 para inicialización, orden de datos y evaluación.

El tokenizador es un BPE a nivel de byte con 24.576 piezas, entrenado sobre el texto humano de las tres lenguas. En esta ejecución (`s100`, con cuota de texto traducido del 100 %) la práctica totalidad del corpus de la etapa 2 es traducción: 85,9 M de tokens en suajili, 144,3 M en yoruba y 160,3 M en luganda, frente a apenas 44.233 tokens humanos en suajili y cero en las otras dos. El repositorio ocupa 0,1 GB y no incluye pipeline declarado.

Su relevancia es metodológica: aporta métricas de bits por byte (BPB) en conjuntos de test y desarrollo, tanto humanos como traducidos, que permiten medir la brecha entre dominio traducido y dominio humano en lenguas de bajos recursos. El autor advierte además de que los traductores derivan de Gemma, por lo que el modelo queda sujeto a los términos de uso de Gemma y la revisión legal sobre redistribución está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) |
| Parametros totales | 50.868.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 131.072 tokens por paso) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | suajili (sw), yoruba (yo), luganda (lg) |
| Licencia | other (sujeta a los Gemma Terms of Use) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 50,87 M de parámetros con tokenizador BPE a nivel de byte de 24.576 piezas, entrenado sobre el texto humano de suajili, yoruba y luganda. El entrenamiento cubre 1,0 B de tokens repartidos en 7.629 pasos de 131.072 tokens cada uno, con semilla 0 fijada para la inicialización, el orden de los datos y la evaluación. No se documentan detalles de capas, cabezas de atención, función de activación ni si hubo fases de ajuste fino con RLHF o DPO.

La etapa 2 combina texto humano y texto traducido. El texto humano procede de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia, cada fuente bajo sus propios términos, y fue decontaminado frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. El texto traducido lo generaron traductores propios ajustados a partir de corpus en inglés (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de relatos); el autor indica que no se empleó traducción automática de terceros ni texto escrito por LLM. La composición de esta ejecución concreta es de 85.931.759 tokens traducidos y 44.233 humanos en suajili, 144.305.072 traducidos y 0 humanos en yoruba, y 160.313.496 traducidos y 0 humanos en luganda.

## Capacidades

- Generación de texto autoregresiva en suajili, yoruba y luganda.
- Modelado de lenguaje y estimación de probabilidad (métrica de bits por byte) sobre texto en esas tres lenguas.
- Evaluación controlada de la diferencia entre dominio traducido y dominio humano.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni otras modalidades.
- Capacidad multilingüe limitada a las tres lenguas del entrenamiento; no hay indicación de cobertura fuera de ellas.

## Casos de uso

- Investigación en transferencia entre lenguas de bajos recursos: el modelo sirve como punto de comparación (`s100`) frente a otras cuotas de texto traducido de la misma ablación, manteniendo fijos semilla, tokenizador y presupuesto de tokens.
- Medición de la brecha dominio traducido frente a dominio humano: las métricas de BPB en test y dev humanos y traducidos permiten cuantificar cuánto se degrada el modelo al pasar de texto traducido a texto nativo.
- Validación de pipelines de traducción propios: al entrenarse solo con salida de los traductores del autor, el modelo puede usarse para detectar artefactos sistemáticos de esos traductores mediante comparación de perplejidad por conjunto.
- Experimentos de tokenización para lenguas africanas: el BPE de 24.576 piezas entrenado sobre texto humano de las tres lenguas sirve para estudiar la eficiencia de compresión y su efecto en el BPB.
- Línea base reproducible en trabajos académicos: al fijar semilla 0 y publicar la composición exacta de tokens, permite replicar resultados y comparar arquitecturas o recetas de datos con un coste de cómputo bajo (50,9 M de parámetros, 0,1 GB).
- Estudio de decontaminación de corpus: el modelo puede evaluarse sobre los conjuntos empleados para filtrar (FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA, XStoryCloze) para comprobar la eficacia del proceso.

## Benchmarks y rendimiento

El autor publica únicamente bits por byte (menor es mejor):

| Conjunto | swh | yor | lug |
|---|---|---|---|
| Test humano reservado | 1,3448 | 1,7136 | 2,6519 |
| Dev humano reservado | 1,2750 | 1,6893 | 1,8890 |
| Test traducido reservado | 0,9615 | 0,7173 | 0,9579 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,2 GB en fp32 (50,87 M de parámetros × 4 bytes) y unos 0,1 GB en bf16/fp16; con cuantización a 8 bits bajaría a unos 50 MB y a 4 bits a unos 25 MB, aunque los formatos GGUF no están publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1060, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: al publicarse solo en safetensors con librería pytorch, la vía directa es PyTorch con `transformers` o código propio; no hay pesos GGUF publicados para llama.cpp ni Ollama, y no se documenta integración con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| `sabiyarn/sabiyarn-abl-m5_s100` | 50,87 M | no disponible | other (Gemma Terms of Use) | sw, yo, lg | safetensors en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (ablaciones de traducción para suajili, yoruba y luganda con presupuesto de 1 B de tokens). Las referencias de datos citadas por el autor (AfriMMLU, AfriXNLI, MasakhaNEWS, Belebele, FLORES+, SIB-200) son conjuntos de evaluación, no modelos comparables.

## Limitaciones y advertencias

- El modelo está entrenado casi exclusivamente con texto traducido en esta ejecución (solo 44.233 tokens humanos en suajili y ninguno en yoruba ni luganda), por lo que su comportamiento en texto humano nativo puede diferir notablemente, como reflejan los BPB más altos en conjuntos humanos.
- Sesgos conocidos: no se documentan, pero al derivar los datos de traducción de corpus en inglés y de traductores basados en Gemma, es esperable transferir sesgos del inglés y artefactos de traducción.
- Riesgo de alucinación: no evaluado en la información disponible; con 50,87 M de parámetros y 1 B de tokens, la calidad de generación es limitada y el modelo no está destinado a uso en producción.
- No se especifica la longitud de contexto soportada en inferencia, aunque el entrenamiento usó secuencias de 131.072 tokens por paso.
- Cobertura lingüística restringida a las tres lenguas entrenadas; no hay evidencia de generalización a otras.
- Restricciones de licencia: la licencia es `other`; el autor advierte de que los traductores derivan de Gemma y que el modelo queda sujeto a los Gemma Terms of Use, con revisión legal pendiente sobre redistribución.
- Términos de MADLAD-400 aún no confirmados según el propio autor.
- Uso comercial: no está claro ni confirmado por el autor; debe tratarse como no apto para producción sin revisión legal.
- Sin pipeline declarado en el Hub, sin pesos GGUF y con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/sabiyarn/sabiyarn-abl-m5_s100)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- Repositorio de código y diseño (`cpt_2026-11/translation_ablation/DESIGN.md`): no disponible como enlace público en la información proporcionada.
