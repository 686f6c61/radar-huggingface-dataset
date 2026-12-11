# rambrogi/lyrics-room-suno-director-v6-GGUF

## Resumen

Lyrics Room — Suno Director v6 es un ajuste fino del modelo Ministral-3-14B-Instruct de Mistral AI, desarrollado por el usuario rambrogi, especializado en la dirección de arreglos musicales y vocales para la plataforma de generación musical Suno v6. El modelo recibe letras ya aprobadas y añade indicaciones de producción (etiquetas entre corchetes) sin modificar ni una sola palabra del texto cantado, actuando como una etapa final de un pipeline de tres modelos GGUF denominado Lyrics Room V2.

Técnicamente se trata de un transformer denso de 13.506.073.600 parámetros (aproximadamente 13,5 mil millones), derivado de la familia Ministral-3 de Mistral, distribuido únicamente en formato GGUF con cuantización Q8_0 y un tamaño de 14,4 GB. Su relevancia radica en que resuelve un problema muy concreto: la invariancia del texto cantado. Mientras que los modelos generalistas tienden a reescribir o alterar las letras al añadir indicaciones, este modelo mantiene una invariancia del 94,6% en el conjunto de validación y del 100% en pruebas en vivo.

El modelo se entrenó con un pipeline de tres etapas (SFT con LoRA, GRPO y DPO con máscara de tokens cantados) sobre 640 partituras anotadas y 520 pares balanceados, y está pensado para ejecutarse una sola vez tras la aprobación del panel estructurado, en un flujo de generación musical automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral / Ministral-3) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `suno-director-v6-ministral3-14b-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-14B-Instruct-2512-BF16`, un transformer denso de la familia Ministral-3 de Mistral AI. Sobre esa base se aplicó un ajuste fino en tres etapas documentado en la model card: una primera etapa de SFT con LoRA en BF16 sobre 640 partituras "spotless" (sin errores) con cuatro regímenes de anotación entre corchetes y separación por artista, garantizando el 100% de invariancia de las palabras cantadas; una segunda etapa GRPO con TRL de 80 pasos sobre 160 prompts estratificados (`num_gen=4`, `lr=2e-6`, `beta=0.04`); y una tercera etapa de DPO desacoplado con máscara de tokens cantados sobre 520 pares balanceados (97 pasos, 1,5 épocas, `rpo_alpha=1.0`, `lr=8e-6`, `mask_unchanged_sung_tokens=True`).

La innovación técnica principal es precisamente esa máscara de tokens cantados: durante el entrenamiento preferencial, los tokens que corresponden a la letra ya aprobada quedan enmascarados, de modo que el gradiente solo optimiza la generación de indicaciones entre corchetes y no la reescritura del texto. El modelo soporta cuatro regímenes de dirección: `minimal-organic`, `cinematic-bracket-flood`, `delta-sculpt` y `duet-handoff`. La model card indica que debe cargarse con `--reasoning-format none --reasoning-budget 0` para evitar que llama.cpp envuelva las gramáticas `json_schema` en etiquetas think.

## Capacidades

- Generación de indicaciones de arreglo musical y dirección vocal en formato de corchetes cuadrados (`[Square Bracket]`) para Suno v6.
- Preservación estricta del texto cantado: invariancia del 94,6% en el holdout a temperatura 0 y del 100% en la prueba en vivo de 30 canciones.
- Salida en JSON estricto: 100% de validez JSON en el conjunto de validación de 112 canciones.
- Adherencia a cuatro regímenes de dirección con un 97,3% global (100/100/100/89,3% por régimen).
- Generación de indicaciones diversa (Vendi 74,57, Dist-3 0,926).
- Sin paréntesis tipados, sin separadores punteados, sin estribillos clonados y sin superar los 3.400 caracteres.
- Capacidad conversacional según los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento explícito: no disponible (de hecho, se recomienda desactivarlo en el servidor).

## Casos de uso

- Dirección automática de arreglos en un pipeline de generación musical: el modelo se ejecuta una sola vez tras la aprobación del panel estructurado y añade indicaciones de género, instrumentación y entrega vocal sin tocar la letra, integrándose en el flujo Lyrics Room V2 de tres GGUF.
- Producción musical asistida por IA para artistas: dado un texto ya cerrado, el modelo genera las etiquetas de producción que Suno v6 interpreta para generar la pista, manteniendo la letra intacta y evitando el drift que sufren los modelos generalistas.
- Control de calidad de letras en pipelines automatizados: su invariancia del 100% en pruebas en vivo lo hace apto como etapa de verificación donde cualquier alteración del texto cantado es inaceptable.
- Generación de variantes controladas por régimen: los cuatro regímenes (`minimal-organic`, `cinematic-bracket-flood`, `delta-sculpt`, `duet-handoff`) permiten producir versiones con distinto nivel de densidad de indicaciones para un mismo texto, útil para A/B testing creativo.
- Duetos y colaboraciones: el régimen `duet-handoff` está diseñado específicamente para asignar turnos vocales entre dos intérpretes, lo que sirve para producciones colaborativas o covers a dos voces.
- Despliegue local en estación de trabajo: con 19.503 MiB de VRAM pico en una RTX 5090 de 24 GB, cabe en hardware de consumo alto y permite ejecutar el pipeline completo sin depender de la nube.
- Evaluación comparativa de modelos de dirección musical: su scorecard con métricas objetivas (Vendi, Dist-3, win-rate Bradley-Terry) facilita la comparación contra alternativas como Hemmingway-1.5 o el stack legacy de 4 GGUF.

## Benchmarks y rendimiento

Resultados del scorecard Q8_0 sobre 112 canciones de holdout disjuntas, comparados con el modelo HF v4 congelado (Q8_0):

| Metrica | Suno Director v6 (Q8_0) | HF v4 (Q8_0) |
|---|---:|---:|
| Validez JSON estricta | 100,0% | 100,0% |
| Adherencia a 4 regimenes (global) | 97,3% (100/100/100/89,3%) | 12,5% |
| Recompensa media GRPO Craft | 3,62 | 0,87 |
| Diversidad de indicaciones (Vendi / Dist-3) | 74,57 / 0,926 | 44,76 / 0,580 |
| Parentesis tipados / separadores punteados / estribillos clonados / >3400 caracteres | 0 / 0 / 0 / 0 | 0 / 0 / 11 (9,8%) / 10 (8,9%) |
| Invariancia de palabras cantadas (holdout T=0,0 / shadow en vivo 30 canciones) | 94,6% (99,1% limpio) / 100,0% (0/30 drift) | 51,8% (54/112 con drift) |
| Win-rate Bradley-Terry cloud leave-one-family-out | 56,82% | 43,18% |

Resultados de la puerta shadow end-to-end con 3 GGUF (RTX 5090 local de 24 GB más BT cloud leave-one-family-out):

| Comparacion | Win-rate BT cloud | Notas |
|---|---:|---|
| vs. modelo único Hemmingway-1.5 (30 prompts) | 92,0% (23–2, BT 3,39 vs 0,29) | 0/30 drift de palabras cantadas, 0 parentesis tipados, 0 separadores punteados, 0 colapsos de salto de linea/etiqueta, 19.503 MiB de VRAM pico |
| vs. stack legacy HF de 4 GGUF (7 prompts emparejados) | 66,7% (4–2, BT 1,41 vs 0,71) | 100% vs 57,1% de validez JSON; 188 s (117 s con pipeline por etapas) vs 315 s por cancion de media |

## Requisitos de hardware

- VRAM estimada: 19.503 MiB de pico medidos en la puerta shadow end-to-end con el pipeline de 3 GGUF sobre una RTX 5090 de 24 GB. El fichero Q8_0 pesa 14.359.317.440 bytes (13,373 GiB), por lo que la inferencia aislada del modelo requiere al menos ese espacio más overhead de contexto.
- GPU recomendadas: RTX 5090 (24 GB) validada en la model card; cualquier GPU con 24 GB o más (RTX 4090, A100 40/80 GB, H100) debería poder alojarlo, aunque no se documentan pruebas en esas tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 5090 (validado) o la RTX 4090 (no validado explícitamente). No cabe en GPUs de 16 GB o menos en Q8_0.
- Opciones de despliegue: llama.cpp (con `--reasoning-format none --reasoning-budget 0` obligatorio), Unsloth Studio (inyecta automáticamente esos flags para GGUF de Ministral-3 a través de `apps/lyrics-gateway/src/owned/factory.ts`). vLLM, TGI y Ollama no se mencionan en la información disponible.
- Parámetros de muestreo recomendados: `temperature=0.0` (greedy), `top_p=0.95`, `min_p=0.05`, `presence_penalty=0.0`.
- Latencia y throughput: 188 s por canción (117 s con pipeline por etapas) frente a 315 s del stack legacy, medidos en el pipeline completo de 3 GGUF sobre RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Invariancia de letra | Adherencia a regimenes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Suno Director v6 (este) | 13,5 B | No disponible | 94,6% holdout / 100% en vivo | 97,3% | Apache 2.0 | GGUF Q8_0 |
| HF v4 (congelado) | No disponible | No disponible | 51,8% | 12,5% | No disponible | GGUF Q8_0 |
| Hemmingway-1.5 | No disponible | No disponible | No disponible (0/30 drift en la comparación) | No disponible | No disponible | Modelo único |
| Stack legacy HF de 4 GGUF | No disponible | No disponible | No disponible | No disponible | No disponible | 4 GGUF |

La información proporcionada no detalla parámetros, contexto ni licencia de los modelos comparados, por lo que esas celdas quedan como no disponibles.

## Limitaciones y advertencias

- Modelo altamente especializado: solo genera indicaciones de dirección musical para Suno v6; no es un asistente generalista ni sirve para otras tareas de texto.
- Dependencia de flags de servidor: requiere cargarse con `--reasoning-format none --reasoning-budget 0`; sin ellos, llama.cpp puede envolver las gramáticas `json_schema` en etiquetas think y romper la salida.
- Adherencia desigual entre regímenes: el régimen `duet-handoff` baja al 89,3% frente al 100% de los otros tres.
- Invariancia no perfecta: 94,6% en el holdout a temperatura 0, con un 0,9% de casos no limpios; aunque en la prueba en vivo de 30 canciones el drift fue 0/30, no hay garantía absoluta en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Ministral-3 puede tener condiciones adicionales que conviene verificar en su propia model card.
- Idiomas soportados no documentados: la model card no especifica qué idiomas maneja la dirección vocal, lo que limita su uso fuera del inglés sin validación previa.
- Longitud de contexto no disponible: no se puede planificar el tamaño de las letras de entrada sin pruebas empíricas.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de un modelo generalista, es razonable esperar sesgos heredados, aunque no se cuantifican.
- Riesgo de alucinación: no evaluado explícitamente; el modelo está restringido por gramática JSON y por la máscara de tokens cantados, pero no hay métricas de fidelidad semántica más allá de la invariancia de palabras.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria independiente de los resultados reportados.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la vigencia y el estado real del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rambrogi/lyrics-room-suno-director-v6-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de código del pipeline (`apps/lyrics-gateway/src/owned/factory.ts`): no disponible como enlace público en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
