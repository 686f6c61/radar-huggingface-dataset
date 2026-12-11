# SKOPION-Intelligence/skopion-verdict-27b-v15.0-native

## Resumen

SKOPION Verdict 27B v15.0 Native-Sovereign es un modelo de decisión y evaluación (llm-as-a-judge y reward model) desarrollado por SKOPION-Intelligence, orientado a la clasificación de texto y a la emisión de veredictos auditables en entornos regulados. Está diseñado específicamente para casos de cumplimiento normativo europeo: KRITIS (infraestructuras críticas), NIS-2, DORA y el Reglamento Europeo de IA (EU AI Act), con mecanismos de abstención conformal cuando la confianza del modelo no alcanza los umbrales de seguridad definidos.

La arquitectura combina un backbone transformer de 27 000 millones de parámetros fusionado mediante SLERP (alpha = 0.85) con una cabeza MLP residual de decisión (`verdict_head.pt`), entrenada de forma determinista en bfloat16 sobre asignaciones de HPC académico europeo. El modelo opera sin adaptadores PEFT, en modo standalone, y declara invariancia al orden de los candidatos evaluados (A,B frente a B,A) gracias a una función de pérdida simétrica S4.

El repositorio publicado en Hugging Face es una release solo de metadatos: contiene la model card, la telemetría de evaluación de 56 suites, la auditoría energética (julios por decisión) y los manifiestos de verificación SHA-256, pero no los pesos neuronales. Estos se distribuyen bajo la licencia SKOPION Sovereign KRITIS & Enterprise Audit License v1.0 a entidades verificadas de infraestructura crítica europea y a organismos de investigación, previa solicitud a través de los sitios oficiales del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP (alpha = 0.85) y cabeza MLP residual de decisión (`verdict_head.pt`) |
| Parametros totales | 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (nativo), INT8 (edge), INT4 (pico); invariancia de decisión declarada entre las tres |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | SKOPION Sovereign KRITIS & Enterprise Audit License v1.0 (licencia propia, no open source) |
| Formato de pesos | Safetensors BF16 nativo (54,8 GB de huella de memoria) y `verdict_head.pt`; los pesos no se publican en el repositorio de Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer de 27B parámetros cuyos pesos se han fusionado mediante SLERP (Spherical Linear Interpolation) con un factor alpha de 0.85, técnica habitual para combinar modelos fine-tuneados sin degradación de capacidades. Sobre ese backbone se añade una cabeza MLP residual de decisión entrenada de forma determinista en bfloat16, lo que da lugar a una ejecución standalone sin PEFT ni adaptadores externos. El entrenamiento se realizó en asignaciones aprobadas de HPC académico europeo, aunque la model card no detalla el volumen de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica más destacable es la calibración de abstención conformal (split-conformal con alpha = 0.01), que emite de forma determinista el token `[ABSTAIN_HUMAN_REVIEW]` cuando la no conformidad supera los límites de seguridad, en línea con los requisitos del Anexo IV del EU AI Act. Además, la función de pérdida simétrica S4 garantiza invariancia al orden de los candidatos evaluados, y el modelo declara una ganancia de calibración fuera de distribución de +6,66 puntos porcentuales (de 91,67 % a 98,33 %) sin reglas heurísticas externas.

## Capacidades

- Clasificación de texto y emisión de veredictos binarios o multietiqueta en tareas de evaluación y auditoría.
- Evaluación como juez (llm-as-a-judge) con invariancia al orden de presentación de los candidatos (A,B frente a B,A).
- Reward modeling para pipelines de alineamiento y selección de respuestas.
- Abstención conformal determinista: emite `[ABSTAIN_HUMAN_REVIEW]` cuando la confianza no cumple el umbral calibrado.
- Cumplimiento normativo especializado en KRITIS, NIS-2, DORA y EU AI Act (Anexo IV).
- Soporte multilingüe en inglés, alemán y polaco, con un paquete de decisión específico para polaco.
- Invariancia de decisión entre cuantizaciones BF16, INT8 e INT4 (acuerdo exacto del 100 % en 250 sondas de calibración).
- No se declaran capacidades de generación libre, visión, audio ni tool calling.

## Casos de uso

- Auditoría de cumplimiento KRITIS: el modelo evalúa pares de configuraciones o declaraciones de infraestructura crítica y emite un veredicto con abstención automática cuando el caso queda fuera de la distribución calibrada, lo que permite derivar a revisión humana los expedientes dudosos.
- Evaluación de proveedores bajo NIS-2 y DORA: se usa como juez para comparar respuestas de cuestionarios de seguridad entre candidatos, con invariancia al orden que evita sesgos de posición en los informes.
- Filtrado de salidas en pipelines de IA generativa: actúa como reward model o clasificador de aceptación/rechazo sobre respuestas de otro modelo antes de que lleguen a producción, con latencia declarada de 78 ms por decisión en BF16.
- Revisión documental multilingüe en Europa central: clasifica y compara documentación en alemán y polaco (paquete de decisión polaco con 100 % declarado en más de 1000 ítems), útil para entidades con operaciones en Alemania y Polonia.
- Despliegue en edge para infraestructura crítica: las variantes INT8 (4,22 GB, 12,8 ms, 3,14 J por decisión) e INT4 (2,25 GB, 11,4 ms, 1,88 J) permiten ejecutar el juicio en nodos compactos o dispositivos Jetson Orin NX sin conexión a la nube.
- Arbitraje automático en sistemas de decisión con requisito de auditabilidad: la emisión determinista de abstención y los manifiestos SHA-256 facilitan la trazabilidad exigida por el Anexo IV del EU AI Act en expedientes regulados.
- Selección de respuestas en pipelines de alineamiento: como reward model con consistencia bilateral del 99,97 %, reduce el ruido introducido por el orden de presentación en la anotación automática de preferencias.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | skopion-verdict-27b-v15.0-native | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Strict-54 External Mean (54 suites) | 94,95 % | 94,26 % | 93,50 % | 74,00 % |
| Strict-52-Verified Mean | 94,95 % | 94,26 % | 93,50 % | no disponible |
| Wave-11 y Wave-12 KRITIS (13 suites, 3900 ítems) | 100,00 % | 100,00 % | 100,00 % | no disponible |
| Consistencia bilateral de posición (35 suites, 5405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | no disponible |
| RewardBench 2 (4-way estricto) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | no disponible |
| Polish 6-Suite Decision Pack (más de 1000 ítems) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

Matriz de perfiles de ejecución declarada por el autor:

| Perfil | Plataforma | Precisión | Memoria | Latencia | Energía (J/decisión) | Strict-54 |
|---|---|---|---|---|---|---|
| 4B pico-INT4 | HP ZGX Nano AI / Jetson Orin NX | INT4 | 2,25 GB | 11,4 ms | 1,88 J | 93,97 % |
| 4B edge-INT8 | Edge compacto / workstation | INT8 | 4,22 GB | 12,8 ms | 3,14 J | 94,02 % |
| 4B native | Nodo HPC de referencia | BF16 | 8,04 GB | 14,6 ms | 3,87 J | 94,04 % |
| Committee v15.0 (cascada 82 % 4B + 18 % 27B) | Nodo HPC de referencia | BF16 | 60,4 GB | 28,4 ms | 8,38 J | 94,86 % |
| 9B native | Nodo HPC de referencia | BF16 | 18,3 GB | 29,5 ms | 8,55 J | 94,25 % |
| 27B native | Nodo HPC de referencia | BF16 | 54,8 GB | 78,0 ms | 26,52 J | 94,95 % |

## Requisitos de hardware

- VRAM estimada para el perfil 27B nativo en BF16: 54,8 GB de huella de memoria, por lo que requiere GPU de 80 GB (A100 80GB, H100 80GB) o reparto multi-GPU.
- GPU recomendadas para el 27B: A100 80GB, H100 80GB o H200; no cabe en GPU de consumo (RTX 4090 con 24 GB) en BF16.
- Alternativas en GPU de consumo: las variantes 4B (INT4 de 2,25 GB, INT8 de 4,22 GB, BF16 de 8,04 GB) y 9B (BF16 de 18,3 GB) sí caben en RTX 4090, RTX 3090 y tarjetas con 16-24 GB.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers` y endpoints; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos públicos impide verificar el soporte real.
- Latencia declarada en BF16 sobre nodo HPC de referencia: 78,0 ms por decisión para el 27B, 29,5 ms para el 9B y 14,6 ms para el 4B.
- Consumo energético declarado: 26,52 J por decisión en el 27B, 8,55 J en el 9B, 3,87 J en el 4B BF16, 3,14 J en INT8 y 1,88 J en INT4.
- La cascada Committee (82 % 4B + 18 % 27B) reduce la latencia a 28,4 ms y la energía a 8,38 J por decisión con un 94,86 % en Strict-54, a costa de 60,4 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Strict-54 | RewardBench 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| skopion-verdict-27b-v15.0-native | 27B | no disponible | 94,95 % | 93,33 % | SKOPION Sovereign KRITIS (propietaria) | Solo metadatos en HF; pesos bajo solicitud |
| baselabs/mammoth-1-27b | 27B | no disponible | 94,26 % | 91,00 % | no disponible | no disponible |
| basal-omni-1.0-ultra-31b | 31B | no disponible | 93,50 % | 89,67 % | no disponible | no disponible |
| basal-omni-pico | no disponible | no disponible | 74,00 % | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene los pesos: es una release solo de metadatos. La reproducibilidad de los resultados requiere solicitar acceso a SKOPION, lo que impide una validación independiente inmediata.
- Todos los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`) en el model-index.
- La licencia SKOPION Sovereign KRITIS & Enterprise Audit License v1.0 no es open source; el uso comercial está restringido a entidades verificadas de infraestructura crítica y a organismos de investigación, previa autorización.
- Cobertura lingüística limitada a inglés, alemán y polaco; no se declaran capacidades para castellano ni para otras lenguas.
- No se especifica la longitud de contexto, lo que dificulta planificar su uso en documentos largos.
- Es un modelo de clasificación y decisión, no un generador: no debe emplearse para generación libre de texto, código, visión ni tool calling.
- Riesgo de alucinación estructuralmente bajo por su naturaleza clasificatoria, pero la model card no documenta sesgos conocidos ni evaluaciones de equidad.
- La abstención conformal depende de que el umbral alpha = 0,01 esté correctamente calibrado para la distribución de producción; una deriva de dominio puede degradar la garantía de cobertura.
- La invariancia de cuantización se declara sobre 250 sondas de calibración bilaterales; no hay evidencia pública de su comportamiento en dominios fuera de ese conjunto.
- No se documentan resultados de latencia o throughput en GPU de consumo para el perfil 27B, solo en nodo HPC de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v15.0-native
- Página del programa de investigación (alemán): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio oficial (Polonia): https://skopion.pl
- Contacto: kontakt@skopion.pl y kontakt@skopion.de
- Dataset de evaluación declarado: SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites (en Hugging Face)
