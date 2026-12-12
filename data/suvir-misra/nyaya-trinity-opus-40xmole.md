# Suvir-Misra/Nyaya-Trinity-Opus-40xMoLE

## Resumen

Nyaya-Trinity-Opus-40xMoLE es un ajuste fino especializado en derecho indio construido sobre el modelo base `arcee-ai/Trinity-Nano-Base` (arquitectura AfmoeForCausalLM). Lo desarrolla el autor independiente Suvir-Misra y combina dos componentes: treinta y nueve LoRAs de dominio legal (procedentes de su propio paquete `Nyayadhish-39-Domain-LoRAs`) y un cuadragésimo LoRA de razonamiento legal con estructura IRAC (Issue, Rule, Application, Conclusion), destilado de conjuntos de datos de razonamiento de modelos tipo Opus y Qwen. El resultado se presenta como un Mixture-of-LoRA-Experts (MoLE) de cuarenta expertos, empaquetado en formato MLX de 4 bits (4,505 bits por peso).

El modelo resuelve un problema concreto: ofrecer razonamiento jurídico estructurado sobre normativa india (CGST, BNS, IPC, NI Act, IBC, RERA, entre otras) con capacidad de abstención explícita cuando la información no está en el contexto recuperado, lo que lo hace apto para flujos de RAG legal. Es relevante porque aplica la técnica MoLE sobre un modelo base pequeño (unos 6.120 millones de parámetros totales) para obtener especialización multidisciplinar sin multiplicar el coste de inferencia.

El checkpoint principal fusionado obtiene 24 de 25 aciertos (96,0%) en su propio benchmark ColdStore de RAG legal multi-dominio y abstención, aunque en benchmarks públicos de examen legal en modo cerrado el rendimiento cae a 22,7% y 14,7%. El repositorio ocupa 6,5 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer AfmoeForCausalLM con Mixture-of-LoRA-Experts (40 expertos) |
| Parametros totales | 6.120.003.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (4,505 bits/peso); safetensors de adaptadores en precision original |
| Idiomas soportados | Ingles (segun model card); dominio normativo en hindi/ingles juridico indio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), adaptadores LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo parte de `arcee-ai/Trinity-Nano-Base`, un transformer de tipo Afmoe cuantizado a 4,505 bits por peso en MLX. Sobre esa base se aplica una arquitectura MoLE: cuarenta adaptadores LoRA de rango 16 y 32 capas que actúan como expertos de dominio. Treinta y nueve de ellos provienen de LoRAs legales especializados por materia (fiscal, penal, mercantil, administrativo, etc.) y el cuadragésimo es un núcleo de razonamiento legal-IRAC destilado de `nohurry/Opus-4.6-Reasoning-3000x-filtered`, `Jackrong/Qwen3.5-reasoning-700x` y corpus de derecho indio de los 39 dominios, con andamiaje de etiquetas think para forzar la estructura IRAC.

El entrenamiento se organiza en etapas. La etapa 5 (lambda = 0,75) produce el adaptador de 32 capas que se fusiona en el checkpoint raíz y alcanza 24/25 en el benchmark ColdStore. La etapa 6 es una variante decontaminada de siete fuentes orientada a preguntas y exámenes legales, disponible en `experts_40mole/`. El repositorio incluye los scripts de entrenamiento y evaluación (`train_40mole_opus_irac.py` hasta `train_general_legal_stage6.py`), lo que permite reproducir el pipeline. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas.

## Capacidades

- Generación de texto y razonamiento jurídico estructurado con formato IRAC (etiquetas think para el razonamiento previo a la respuesta).
- Recuperación aumentada (RAG) sobre corpus legales indios: el modelo está entrenado para responder a partir de contexto recuperado y abstenerse cuando la evidencia es insuficiente.
- Abstención explícita (strict abstention) verificada en el caso CW-9 del benchmark ColdStore.
- Cobertura de 39 dominios del derecho indio: CGST, GSTR-2B, BNS/IPC, NI Act, IBC, Consumer Protection 2019, Arbitration, Electricity Act, RP Act 1951, Admiralty Act 2017, Specific Relief 2018, Hindu Succession, IT Act, Customs, Income Tax, ID Act, RERA/RFCTLARR, Extradition Act, entre otros.
- Razonamiento multi-paso mediante el núcleo Opus-IRAC destilado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: limitado a inglés según la model card; el dominio normativo indio puede incluir terminología en hindi, pero no se declara soporte formal.

## Casos de uso

- Asistencia a despachos en fiscalidad indirecta: el modelo cubre CGST sección 74A, GSTR-2B y la sección 17(5) de crédito fiscal, por lo que puede responder consultas sobre cómputo de plazos y elegibilidad de crédito a partir de extractos normativos recuperados por un pipeline RAG.
- Triaje de expedientes penales con migración BNS/IPC: distingue correctamente entre BNS 103 e IPC 302 y entre BNS 318 e IPC 420, lo que permite clasificar hechos y sugerir el artículo aplicable en la transición normativa india.
- Revisión de contratos y arbitraje: con cobertura de la sección 23 del Contract Act y la sección 34 del Arbitration Act, puede señalar causales de nulidad o impugnación de laudos en un flujo de revisión documental.
- Atención al cliente jurídica de primer nivel: al soportar abstención estricta, puede gestionar consultas multi-turno y derivar a un abogado cuando la pregunta excede el contexto recuperado, reduciendo respuestas inventadas.
- Generación de borradores de recursos y escritos: el andamiaje IRAC produce respuestas con estructura Issue-Rule-Application-Conclusion, útil como plantilla para escritos administrativos (por ejemplo, recursos ante RERA o reclamaciones de consumo).
- Evaluación y formación jurídica: la variante de la etapa 6 está orientada a preguntas de examen (CLAT PG, CLAT UG, DJS/DHJS) y puede emplearse como generador de preguntas de práctica o como corrector con razonamiento explicado.
- Automatización de compliance tributario: con cobertura de Income Tax sección 16(ia), Customs secciones 28/125 e ID Act 25F, puede integrarse en pipelines de revisión de deducciones y obligaciones laborales.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ColdStore Legal RAG & Abstention (N=25) | Stage 5 fusionado, lambda=0,75 | 24/25 (96,0%) |
| ColdStore Legal RAG & Abstention (N=25) | 40xMoLE, alpha_opus=0,98, alpha_dom=0,05 | 20/25 (80,0%) |
| adalat-ai/indian-legal-exam-benchmark (N=75) | Stage 6 decontaminado, modo cerrado | 17/75 (22,7%); CLAT PG 4/25, CLAT UG 6/25, DJS/DHJS 7/25 |
| Adherencia IRAC (etiquetas think) en examen | Stage 6 | 75/75 (100,0%) |
| Indian Legal Q&A cerrado (N=75, tres fuentes) | Stage 6 | 11/75 (14,7%); Token-F1 0,120 |
| Adherencia IRAC en Q&A legal | Stage 6 | 71/75 (94,7%) |

No se han publicado resultados de benchmarks comparativos con modelos de referencia (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 6,5 GB en 4 bits MLX, por lo que requiere aproximadamente 7-8 GB de memoria unificada para cargar pesos y algo más para el contexto.
- GPU recomendadas: al ser un formato MLX, el despliegue está orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada de 16 GB o superior). En GPUs NVIDIA no es directamente compatible sin conversión a otro formato.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; en NVIDIA consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) requeriría conversión previa del checkpoint MLX a safetensors estándar y cuantización GGUF/AWQ.
- Opciones de despliegue: `mlx-lm` para Apple Silicon; para otros entornos sería necesario exportar a GGUF (llama.cpp/Ollama) o a safetensors estándar (vLLM, TGI), conversión no documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Nyaya-Trinity-Opus-40xMoLE | 6.120 M | no disponible | Derecho indio (40 expertos MoLE) | Apache 2.0 | MLX 4 bits |
| arcee-ai/Trinity-Nano-Base | no disponible | no disponible | Base generalista | no disponible | safetensors |
| Nyayadhish-39-Domain-LoRAs | no disponible | no disponible | 39 LoRAs legales indios | no disponible | safetensors (LoRA) |

La comparación con alternativas legales indias de propósito general no está disponible en la información proporcionada. El modelo base Trinity-Nano-Base y el paquete de LoRAs del mismo autor son los referentes directos; no se dispone de datos de benchmarks de esos modelos para contrastar.

## Limitaciones y advertencias

- El benchmark principal (ColdStore, 96,0%) es propio del autor, de solo 25 casos y construido por el mismo desarrollador, por lo que no es comparable con evaluaciones independientes.
- El rendimiento en benchmarks públicos de examen legal en modo cerrado es bajo (22,7% en el examen adalat-ai y 14,7% en Q&A legal), lo que indica que el modelo no sustituye a un sistema de recuperación: su utilidad depende críticamente de la calidad del contexto RAG.
- El modelo está entrenado para abstenerse; en producción esto puede producir respuestas negativas ante preguntas que sí tienen respuesta si el contexto recuperado es incompleto.
- Idiomas: solo se declara inglés. El derecho indio opera en inglés e hindi; no hay evidencia de soporte robusto en hindi u otras lenguas.
- Riesgo de alucinación en referencias normativas: aunque el andamiaje IRAC fuerza estructura, no garantiza que los números de artículo o secciones citados existan o estén vigentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Trinity-Nano-Base puede tener condiciones adicionales no verificadas en la información disponible; conviene revisar la licencia del modelo base antes de desplegar.
- El formato MLX limita el despliegue a Apple Silicon; no hay scripts de conversión a GGUF o vLLM documentados en el repositorio.
- El modelo tiene cero descargas y cero likes en Hugging Face en la fecha de consulta, sin validación externa de la comunidad.
- No es asesoramiento jurídico: cualquier salida debe ser revisada por un profesional cualificado antes de su uso en un procedimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suvir-Misra/Nyaya-Trinity-Opus-40xMoLE
- Modelo base: https://huggingface.co/arcee-ai/Trinity-Nano-Base
- Paquete de LoRAs legales del autor: https://huggingface.co/Suvir-Misra/Nyayadhish-39-Domain-LoRAs
- Dataset de razonamiento Opus: https://huggingface.co/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de razonamiento Qwen: https://huggingface.co/Jackrong/Qwen3.5-reasoning-700x
- Benchmark de examen legal: https://huggingface.co/adalat-ai/indian-legal-exam-benchmark
- Dataset IndianLegal-QA: https://huggingface.co/Sakib-Dalal/IndianLegal-QA
- Dataset Indian-Legal-QA-BNS-BNSS-BSA: https://huggingface.co/GSMS-B/Indian-Legal-QA-BNS-BNSS-BSA
- Dataset llama2_indian_law_validation: https://huggingface.co/jizzu/llama2_indian_law_validation
