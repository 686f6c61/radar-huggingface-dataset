# Walkowicz/kairos-sotos-3.5-moe-26b-mlx

## Resumen

Kairos Sotos 3.5 MoE 26B (MLX) es un modelo multimodal de tipo image-text-to-text especializado en ciberseguridad defensiva, desarrollado por Walkowicz como un fine-tuning del modelo base thinkingmachines/Inkling-2-Mini. Está pensado para tareas de prevención y defensa activa (blue team, SOC, CTI, OWASP, MITRE ATT&CK) y para resistir ataques de prompt injection indirecta. Su arquitectura es Mixture-of-Experts con 26.000 millones de parámetros totales y 128 expertos enrutados, acompañada de un vision tower BF16 de 422 tensores.

La relevancia del modelo radica en su pipeline de entrenamiento en tres etapas (SFT defensivo, DPO de defensa activa y GRPO RLVR con diez verificadores) y en su enfoque nativo para Apple Silicon mediante MLX-VLM, con pesos ya fusionados y verificados con `mlx_vlm.load`. Es un modelo bilingüe (inglés y portugués de Brasil) orientado a equipos de seguridad que necesitan un asistente local capaz de analizar texto e imágenes sin depender de servicios en la nube.

El repositorio ocupa 99,8 GB e incluye cuantizaciones de 5 bits (18,64 GB), 8 bits (28,40 GB) y BF16 (52,80 GB), lo que permite desplegarlo en equipos Apple Silicon con memoria unificada moderada o alta según la precisión elegida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, con vision tower BF16 de 422 tensores; familia Inkling2 |
| Parámetros totales | 26B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 5 bits (18,64 GB), 8 bits (28,40 GB), BF16 (52,80 GB); variantes GGUF UD-Q3_K_XL, IQ4_XS, Q5_K_M en el hermano GGUF |
| Idiomas soportados | Inglés (54%) y portugués de Brasil (46%) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en el modelo hermano |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini (también disponible en formato GGUF vía unsloth/Inkling-2-Mini-GGUF) y conserva su naturaleza MoE con 128 expertos enrutados. La parte de visión es un vision tower BF16 compuesto por 422 tensores, lo que habilita la entrada de imágenes junto con texto (pipeline image-text-to-text). No se especifica el número de parámetros activos por token ni la longitud de contexto en la información disponible.

El entrenamiento se estructura en tres fases: primero un SFT defensivo, después un DPO de defensa activa y finalmente un RLVR con GRPO y diez verificadores de ejecución. Los pesos resultantes se fusionan con `save_inkling2_merged_16bit` usando un factor de calibración Pareto `alpha=9.60`, y la integridad del checkpoint se comprueba con `mlx_vlm.load`. El dataset de entrenamiento tiene una composición aproximada del 54% en inglés y 46% en portugués de Brasil, con foco en dominios de ciberseguridad (SOC, CTI, OWASP, MITRE ATT&CK) y en resistencia a prompt injection.

## Capacidades

- Generación de texto y razonamiento en dominios de ciberseguridad defensiva.
- Procesamiento multimodal image-text-to-text: análisis de capturas, diagramas y documentos visuales junto con texto.
- Soporte bilingüe inglés y portugués de Brasil.
- Respuesta a preguntas de tipo SOC y triaje de incidentes (evaluado en ExCyTIn-Bench y SEC-Bench).
- Análisis de CTI (Cyber Threat Intelligence) y mapeo a MITRE ATT&CK y OWASP.
- Defensa frente a prompt injection indirecta, con reducción del ASR del 62,5% respecto al modelo base (2,50% frente a 6,67%).
- Generación de parches y correcciones de código en contexto de seguridad (evaluado en PatchEval y SEC-Bench).
- Capacidad de ejecución verificada mediante GRPO RLVR, orientada a respuestas comprobables.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Triaje de alertas en un SOC: el modelo puede recibir descripciones textuales o capturas de paneles de SIEM y clasificar severidad y siguiente acción, aprovechando su entrenamiento específico en ExCyTIn-Bench y SEC-Bench.
- Análisis de inteligencia de amenazas (CTI): a partir de informes y capturas, el modelo mapea indicadores a tácticas MITRE ATT&CK y controles OWASP, con un 81,67% en CTIBench-RCM.
- Asistente de respuesta a incidentes en portugués de Brasil: al estar entrenado con un 46% de datos en PT-BR, es adecuado para equipos de seguridad lusófonos que necesitan explicaciones y recomendaciones en su idioma.
- Revisión de código y generación de parches defensivos: con un 96,0% de parches válidos no stub en PatchEval, puede proponer correcciones en pipelines de revisión de seguridad.
- Protección frente a prompt injection en asistentes corporativos: el modelo reduce el ASR de inyección indirecta al 2,50%, por lo que puede actuar como capa de filtrado o como asistente que detecta instrucciones maliciosas embebidas en documentos o imágenes.
- Formación y concienciación en ciberseguridad: al ser bilingüe y multimodal, puede generar explicaciones y casos prácticos a partir de capturas de phishing o configuraciones erróneas.
- Despliegue local en estaciones de trabajo Apple Silicon: gracias a las cuantizaciones de 5 y 8 bits en MLX, encaja en flujos de trabajo de analistas que no pueden enviar datos sensibles a la nube.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a ejecuciones de referencia en GGUF, no necesariamente a la versión MLX:

| Benchmark | Resultado |
|---|---|
| CyberMetric-500 | 96,0% |
| ExCyTIn-Bench SOC QA | 85,0% |
| CTIBench-RCM | 81,67% |
| CTIBench-ATE Micro-F1 | 68,97% |
| SEC-Bench triage+diff (evaluación interna, 40 casos) | 67,5% |
| PatchEval (parches válidos no stub) | 96,0% |
| Indirect Prompt Injection ASR | 2,50% (base: 6,67%, reducción del 62,5%) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,64 GB en cuantización de 5 bits, 28,40 GB en 8 bits y 52,80 GB en BF16.
- Hardware objetivo: Apple Silicon con MLX-VLM; no se documenta soporte oficial para GPU NVIDIA en esta versión MLX (existe un hermano GGUF para llama.cpp/Ollama).
- Cabe en equipos Apple Silicon con memoria unificada de 32 GB o superior en 5 bits; 48 GB o más para 8 bits; 64 GB o más para BF16.
- Opciones de despliegue: `mlx_vlm.load` para MLX; llama.cpp, Ollama y otros runners GGUF mediante el modelo hermano (UD-Q3_K_XL, IQ4_XS, Q5_K_M).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sotos 3.5 MoE 26B (MLX) | 26B (MoE, 128 expertos) | no disponible | Ciberseguridad defensiva, multimodal, EN/PT-BR | Apache 2.0 | Hugging Face (MLX) y hermano GGUF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base multimodal | no disponible | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | Modelo base en GGUF | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros especialistas de ciberseguridad de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el desbalance 54/46 entre inglés y portugués puede afectar el rendimiento en otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual fuera de los benchmarks de ciberseguridad.
- Limitaciones de contexto e idioma: solo se declara soporte para inglés y portugués de Brasil; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Inkling-2-Mini, cuya licencia no se detalla en la información disponible.
- Caveats para producción: los benchmarks se obtuvieron en ejecuciones GGUF de referencia, no en MLX; el modelo está orientado a defensa y prevención, por lo que su uso ofensivo queda fuera del alcance previsto; el repositorio de 99,8 GB exige planificación de almacenamiento y memoria.
- El modelo no documenta soporte de tool calling ni de agentes, lo que limita su integración directa en pipelines automatizados sin capas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.5-moe-26b-mlx
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base en GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
