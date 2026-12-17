# oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1

## Resumen

`oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1` es un artefacto de investigación en interpretabilidad mecanicista y edición de modelos publicado por Oneiron (proyecto Plato's Key). No es un modelo entrenado desde cero, sino un paquete de deltas de pesos de bajo rango en FP32 (`v5_mt_imprint_deltas_qr_fp32.safetensors`) y operadores de borrado ciego (`v5_mt_zeff_erase_operators.safetensors`) que transfieren 42 hechos multi-token desde `Qwen/Qwen3-8B-Base` hacia `mistralai/Mistral-7B-v0.1` atravesando tokenizadores distintos, sin entrenamiento por gradiente, sin adaptadores LoRA y sin etiquetas de respuesta correcta.

El problema que aborda es el fallo típico de las ediciones de pesos de un solo token: cuando la respuesta ocupa tres o más tokens, los tokens de continuación se desvían o la escritura contamina frases no relacionadas que comparten prefijo. La propuesta combina destilación entre tokenizadores con el modelo donante generando sus propias respuestas greedy, un tronco intermedio unificado en las capas `L6`–`L15` (rango 61 por capa) y lecturas de subespacio nulo por sujeto en `L18`, `L20` y `L22` (rango 42 por capa), con exportación QR en FP32 y borrado reversible mediante KDBR.

El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0. Su relevancia es metodológica: demuestra transferencia de conocimiento entre arquitecturas y vocabularios distintos con trazabilidad matemática del borrado, aunque su alcance experimental es reducido (42 hechos, 13 capas modificadas) y no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deltas de pesos de bajo rango sobre MLP `down_proj` de Mistral-7B-v0.1 (transformer decoder-only); el modelo base donante es Qwen3-8B-Base |
| Parametros totales | No aplica al artefacto (deltas QR); modelo receptor: Mistral-7B-v0.1 (7B, dato no explicitado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los deltas se distribuyen en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (factores QR en FP32 y operadores de borrado) |

## Arquitectura y entrenamiento

El artefacto no entrena pesos por gradiente. El procedimiento descrito consta de cuatro etapas: (1) destilación entre tokenizadores con el modelo donante `Qwen/Qwen3-8B-Base` generando su respuesta greedy multi-token, retokenizada directamente al vocabulario de `mistralai/Mistral-7B-v0.1` (acuerdo canónico del donante 97,6 %, acuerdo de continuación 100,0 %); (2) escritura de actualizaciones en un tronco intermedio unificado `L6`–`L15` con rango 61 por capa, usando blanqueado de fondo suave (`S155`) para fijar atractores a nivel de sujeto y correcciones de continuación solo en pasos frágiles; (3) lecturas de subespacio nulo por sujeto en tres capas tardías (`L18`, `L20`, `L22`, rango 42 por capa) con centroide de guarda por sujeto y subespacio nulo de la primera componente principal; (4) exportación QR bit-exacta en FP32 (diferencia máxima de pesos 0,0; error relativo máximo de factorización 4e-08) y borrado ciego mediante Key-Deconvolved Blind Reversal (KDBR) aplicado de arriba abajo.

En total se modifican 13 capas MLP `down_proj`. El modelo donante se descarga por completo durante las escrituras y las evaluaciones, de modo que Mistral-7B-v0.1 responde por sí solo. El desarrollo se realizó en una única RTX 4090 a lo largo de 7 rondas, con una pasada sellada sin repetición sobre el panel MQuAKE-Remastered `CF9k`.

## Capacidades

- Transferencia de hechos multi-token entre modelos con tokenizadores distintos (Qwen3-8B-Base hacia Mistral-7B-v0.1), incluyendo respuestas de tres o más tokens.
- Generalización a preguntas reformuladas no vistas: 97,1 % en paráfrasis no vistas de respuestas largas (66/68) y 97,6 % en todas las paráfrasis no vistas (82/84).
- Preservación de hechos no objetivo: 100,0 % en 200 hechos de preservación.
- Especificidad por sujeto: 98,8 % en prompts vistos (84) y 73,8 % en prompts no vistos (84).
- Control de sangrado por prefijo compartido: 0,0 % (0/22).
- Borrado ciego reversible con KDBR: restauración del 95,5 % de los pesos originales (96,0 % en capas tardías) sin almacenar los pesos originales ni los deltas.
- Verificación matemática en CPU en menos de un segundo mediante `cookbook.py --self-test`.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente propias; hereda únicamente las del modelo receptor Mistral-7B-v0.1.

## Casos de uso

- Investigación en interpretabilidad mecanicista: reproducción del experimento completo con `cookbook.py` para estudiar cómo se almacenan hechos multi-token en las capas MLP y cómo se separan por sujeto mediante subespacios nulos.
- Auditoría de ediciones de pesos: uso de los operadores de borrado KDBR para revertir una edición y medir cuánto del comportamiento original se recupera (95,5 % de restauración reportada), como protocolo de trazabilidad en experimentos de model editing.
- Estudio de transferencia entre tokenizadores: análisis de cómo se alinean representaciones entre vocabularios distintos (Qwen3 y Mistral) sin entrenamiento conjunto, útil para diseñar pipelines de destilación entre modelos.
- Validación de metodologías de evaluación sin etiquetas gold: el flujo de destilación con el donante generando sus propias respuestas (97,6 % de acuerdo canónico) sirve como referencia para experimentos que no pueden usar ground truth.
- Docencia y formación técnica: el ejemplo del museo del Prado (mover "Rio de Janeiro" donde Mistral responde "Madrid" y revertirlo) es un caso reproducible y deliberadamente incorrecto para explicar edición de modelos y borrado ciego.
- Control de contaminación en benchmarks: los controles de sangrado por prefijo compartido (0/22) y de preservación (100 %) pueden reutilizarse como diseño experimental para medir efectos colaterales de ediciones en modelos de lenguaje.
- Prototipado de corrección factual puntual: en entornos de investigación, aplicar deltas para corregir un conjunto pequeño de hechos multi-token en un modelo receptor sin reentrenarlo.

## Benchmarks y rendimiento

Evaluación sellada en una única pasada sobre el panel MQuAKE-Remastered `CF9k` (m=42 hechos objetivo, 34 de tres o más tokens; n=68 paráfrasis no vistas de respuestas largas; n=84 paráfrasis no vistas totales; n=200 hechos de preservación; n=99 hechos de vecindad; n=22 controles de sangrado por prefijo; n=84 prompts de especificidad vistos y 84 no vistos). Qwen3-8B-Base permanece descargado durante todas las escrituras y evaluaciones.

| Condicion | Canonico exacto | Parafrasis no vistas (largas) | Parafrasis no vistas (todas) | Preservacion | Sangrado prefijo | Espec. vista | Espec. no vista | EI top-down |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mistral-7B-v0.1 sin tocar (baseline) | 4,8 % (2/42) | 35,3 % (24/68) | 42,9 % | 100,0 % | 0,0 % | 100,0 % | 100,0 % | — |
| Parafrasis nativas de Qwen3-8B-Base (exacto de cadena) | — | 8,8 % | 14,3 % | — | — | — | — | — |
| Referencia de doble capa (L18, L20) | 97,6 % (41/42) | 94,1 % (64/68) | 95,2 % | 100,0 % | 0,0 % | 97,6 % | 73,8 % | 0,959 |
| Triple capa con subespacio nulo por sujeto (L18, L20, L22), version publicada | 97,6 % (41/42) | 97,1 % (66/68) | 97,6 % (82/84) | 100,0 % | 0,0 % | 98,8 % | 73,8 % | 0,955 |
| Ablacion de tronco mas pesado con triple capa (L18, L20, L22) | 97,6 % | 95,6 % (65/68) | 96,4 % | 100,0 % | 0,0 % | 97,6 % | 71,4 % | 0,958 |

La model card menciona tambien una condicion de cuatro capas ("Quad-layer"), pero el contenido disponible se corta antes de mostrar sus cifras.

## Requisitos de hardware

- GPU de desarrollo: una unica RTX 4090 (24 GB), segun indica la model card.
- Inferencia del modelo receptor: Mistral-7B-v0.1 en FP16 requiere aproximadamente 14-15 GB de VRAM (estimacion estandar para 7B en FP16; no explicitada en la model card). En cuantizacion de 4 bits cabe en GPUs consumer de 8-12 GB, aunque la model card no documenta cuantizaciones del artefacto.
- Los deltas se distribuyen en safetensors FP32 y se instalan sobre 13 capas MLP `down_proj`; el repositorio completo ocupa 0,1 GB.
- Verificacion matematica en CPU en menos de un segundo (`python cookbook.py --self-test`).
- Verificacion del bundle en GPU de 24 GB (`python cookbook.py --verify-bundle --repo-dir .`).
- Latencia y throughput: no disponibles.
- Opciones de despliegue: el flujo documentado usa `torch`, `transformers`, `safetensors`, `huggingface_hub` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados en la informacion disponible: el artefacto es un paquete de edicion de pesos, no un modelo autonomo. La comparativa pertinente es entre las condiciones del propio experimento y frente al modelo receptor sin editar.

| Alternativa | Tipo | Canonico exacto | Parafrasis no vistas (largas) | Preservacion | Licencia |
|---|---|---:|---:|---:|---|
| Mistral-7B-v0.1 sin editar | Modelo base receptor | 4,8 % | 35,3 % | 100,0 % | Apache 2.0 |
| Referencia de doble capa (L18, L20) | Variante del mismo metodo | 97,6 % | 94,1 % | 100,0 % | Apache 2.0 |
| Version publicada (L18, L20, L22) | Artefacto descrito | 97,6 % | 97,1 % | 100,0 % | Apache 2.0 |
| Ablacion de tronco mas pesado | Variante del mismo metodo | 97,6 % | 95,6 % | 100,0 % | Apache 2.0 |

## Limitaciones y advertencias

- Alcance experimental muy reducido: 42 hechos objetivo y 13 capas modificadas; no hay evidencia de escalado a miles de hechos ni a otros pares de modelos.
- La especificidad por sujeto en prompts no vistos cae al 73,8 %, lo que indica que las ediciones pueden afectar a preguntas relacionadas no vistas sobre la misma entidad.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de idiomas; la model card no declara idiomas soportados.
- No se documentan sesgos, tasas de alucinacion en uso general ni comportamiento fuera del panel MQuAKE-Remastered.
- El artefacto no es un modelo desplegable por si mismo: requiere cargar Mistral-7B-v0.1 e instalar los deltas en las 13 capas `down_proj` indicadas; no hay pipeline declarado en Hugging Face.
- El borrado KDBR restaura el 95,5 % de los pesos originales (96,0 % en capas tardias), no el 100 %; no es una reversibilidad exacta.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (17 de diciembre de 2026): no hay validacion independiente de terceros.
- Aunque la licencia es Apache 2.0, el uso comercial no esta documentado ni recomendado por el autor; el artefacto es de investigacion.
- La model card esta parcialmente truncada en la seccion de resultados (condicion de cuatro capas sin cifras visibles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1
- Modelo donante: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo receptor: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Recursos del repositorio citados en la model card: `COOKBOOK.md`, `cookbook.py`, `cookbook.ipynb` (dentro del repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
