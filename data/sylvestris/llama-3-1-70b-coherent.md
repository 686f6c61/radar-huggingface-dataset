# sylvestris/Llama-3.1-70B-Coherent

## Resumen

Llama-3.1-70B-Coherent es un ajuste fino de peso completo (full-weight, en `bfloat16`) del modelo base `meta-llama/Llama-3.1-70B`, publicado por el usuario sylvestris. El problema que aborda es una patología concreta de los modelos base de gran tamaño: la degeneración en bucles de repetición (diálogo literal o párrafos repetidos) cuando se generan continuaciones largas. Según la model card del autor, el Llama-3.1-70B original entra en bucle en el 58,3 % (14/24) de capítulos de 1.000 tokens dentro del dominio y en el 80,0 % (16/20) de continuaciones fuera de distribución (OOD).

El ajuste se realiza mediante entrenamiento con objetivos de verosimilitud negativa (unlikelihood training) sobre los pesos del modelo, manteniendo el 100 % de las capas MLP congeladas (0 ediciones en MLP). El objetivo declarado es preservar el conocimiento del modelo base y la diversidad de voces de autor mientras se elimina el bucle a largo horizonte y se mejora el seguimiento de estado multi-entidad. Es un modelo de continuación puro (base), no un modelo de instrucciones ni de chat.

Su relevancia ahora es doble: por un lado, ataca un fallo documentado del modelo base sin degradar conocimiento general; por otro, lo hace con una técnica de bajo impacto estructural (MLP congelados), lo que permite comparar directamente contra el modelo base con ediciones mínimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama-3.1-70B), con token latente adicional de planificacion de escena (`<\|beat\|>`, id 128217) |
| Parametros totales | 70B (tamano nominal del modelo base Llama-3.1-70B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la informacion disponible; el ejemplo de despliegue usa `--max-model-len 8192` (heredado de Llama-3.1, que soporta hasta 131.072 tokens en el base, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | `bfloat16` full-weight; el autor cita FP8, AWQ y 4-bit NF4 (BitsAndBytes) como opciones de despliegue |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (repo de 52,5 GB), compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-70B` y se obtiene fusionando los pesos de una variante entrenada denominada `Llama70B_v74_full_ul` (Arm A), disponible en el repositorio `sylvestris/coherent-base-models`. La técnica central es el **unlikelihood training** (entrenamiento con objetivos de verosimilitud negativa): se penalizan las continuaciones degeneradas que reproducen bucles de diálogo o párrafos repetidos, en lugar de reforzar directamente generalizaciones nuevas. Un detalle técnico destacable es que todas las capas MLP permanecen congeladas: las ediciones se concentran en otros componentes, lo que preserva el conocimiento factual y la física técnica contemporánea del modelo base.

Se añade además un token latente de planificación de escena, `<|beat|>` (id 128217, originalmente `<|reserved_special_token_209|>`), registrado como especial y con `vocab_size` fijado en 128.256 para no alterar el vocabulario. El autor describe su uso para puntuar el ritmo de escena y lo relaciona con un sistema denominado "Loom" para ramificación narrativa. No se proporcionan datos detallados sobre el tamaño del corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y continuación de prosa larga con control de bucle a largo horizonte (1.000+ tokens).
- Seguimiento de estado multi-entidad: el autor reporta transmisión de 5–8 restricciones simultáneas (personajes, props, negaciones, citas) más allá de +900 tokens generados.
- Producción de ficción narrativa, incluida ficción histórica, literaria y ciencia ficción dura.
- Dominios técnicos y procedimentales: la model card cita ejemplos de qPCR, Raman, XRF, registros de incidencias de Grafana y perforaciones de crioconcentrados en Europa.
- Separación de voces entre hablantes sin etiquetas (`Eval 2v`), con 77,27 % calibrado o 87,27 % bruto frente al 65,45 % del modelo base.
- Control de ritmo de escena mediante el token latente `<|beat|>` y ramificación narrativa en el sistema Loom.
- Modelo base: no dispone de `chat_template` ni de comportamiento de asistente; no se documenta soporte de tool calling, function calling, agentes ni visión.
- Multilingüismo: no declarado en la información disponible.

## Casos de uso

- Generación de ficción de largo recorrido: el modelo puede escribir capítulos de 1.000+ tokens sin caer en bucles de repetición, algo que el Llama-3.1-70B original falla en el 58,3 % de los capítulos en dominio y el 80,0 % OOD según el autor. Es adecuado para primera redacción de capítulos y borradores de novela.
- Escritura de ciencia ficción dura con jerga técnica: el ejemplo de la model card (perforación de Europa, espectrómetro Raman) ilustra su uso para tramas con física contemporánea, donde el conocimiento del modelo base no se ha degradado al mantener los MLP congelados.
- Sistemas de escritura asistida con planificación de escenas: el token `<|beat|>` permite marcar puntos de ritmo en el prompt para estructurar escenas, útil en herramientas de narrativa interactiva o generadores de guiones.
- Ramificación narrativa interactiva (Loom): el modelo puede generar continuaciones alternativas desde un mismo punto de historia, aprovechando su estabilidad a largo horizonte para no repetir diálogos previos.
- Evaluación y estudio de técnicas de unlikelihood training: sirve como caso de referencia reproducible (pesos completos, MLP congelados) para investigadores que quieran comparar métodos de mitigación de bucles en modelos base de 70B.
- Continuación de documentos largos y transcripciones de diálogo: el modelo acepta prefijos de prosa o transcripciones en bruto sin envoltorio de chat, lo que resulta útil para completar textos técnicos o reproducir conversaciones con varias voces separadas.
- Post-entrenamiento posterior: el autor lo posiciona como "troncal generalista por defecto" para aplicar encima ajustes de instrucciones o SFT, ya que conserva el conocimiento del modelo base sin el problema de bucle.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (evaluaciones propias; no son benchmarks estándar como MMLU o HumanEval):

| Benchmark (definido por el autor) | Llama-3.1-70B-Coherent | Llama-3.1-70B Base | Diferencia |
|---|---|---|---|
| Tasa de bucle `Loop14` en 1.000 tokens, en dominio (24 capítulos) | 0,0 % (0/24) | 58,3 % (14/24) | -58,3 pp |
| Tasa de bucle `Loop14` en 1.000 tokens, OOD (20 continuaciones) | 0,0 % (0/20) | 80,0 % (16/20) | -80,0 pp |
| `Eval 2p-Swap` (intercambio de rol/acción con 3 personajes) | 88,24 % calibrado (98,04 % bruto) | 50,98 % | +37,3 pp |
| `Eval 2p-KV` (selectividad de distractor temprano en KV) | 76,32 % | 44,74 % | +31,6 pp |
| `Eval 2p-Plant` (recuperación del setup plantado) | 71,43 % | 46,94 % | +24,5 pp |
| `Eval 2v` (separación de voces sin etiquetar) | 77,27 % calibrado (87,27 % bruto) | 65,45 % | +11,8 pp |

Evaluaciones ciegas del autor con "Claude Opus 5.5" como juez: 40–0 frente al Llama-3.1-70B base (20/20 barridos 2–0, p = 1,82 × 10⁻¹²), 44–4 frente a Llama-3.1-8B-Coherent y 15–5 frente a Llama-3.1-70B-Coherent-Literary en OOD general. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en `bfloat16` full-weight: 70B de parámetros, aproximadamente 140 GB de VRAM; el autor recomienda 2×80 GB (por ejemplo, 2×A100-80GB o 2×H100-80GB) con tensor parallelism 2 en vLLM.
- Cuantización a FP8 o AWQ: permite reducir requisitos, aunque no se detallan cifras exactas de VRAM en la información disponible.
- Cuantización 4-bit NF4 (BitsAndBytes) con `double_quant`: el autor indica que permite ejecutar en una sola GPU de 40–48 GB (A100-40GB, L40S, A6000).
- Cuantización 8-bit: requiere GPU de 80 GB o más según la model card.
- No cabe en GPU de consumo estándar (RTX 4090 de 24 GB) en 4-bit completo, según los requisitos indicados por el autor.
- Opciones de despliegue: vLLM (`--dtype bfloat16 --tensor-parallel-size 2`), transformers, text-generation-inference (etiqueta presente) y compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativa en un solo equipo de 16–24 GB: el autor remite a Llama-3.1-8B-Coherent.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-70B-Coherent (este) | 70B denso | No especificado (ejemplo con 8192) | llama3.1 | 0,0 % de bucle en 1.000 tokens; +37,3 pp en `2p-Swap` vs base | Hugging Face, 0 descargas, 0 likes en la fecha de consulta |
| Llama-3.1-70B-Coherent-Literary | 70B denso | No especificado | llama3.1 | Especialista literario; perplejidad literaria pre-2020 de 2,3493 frente a 2,3557 del generalista; 0/44 fugas de HTML/EOF | Hugging Face, en el mismo repositorio coherent-base-models |
| Llama-3.1-8B-Coherent | 8B denso | No especificado | llama3.1 | 79,95 % en la suite de coherencia de 8B; cabe en 16–24 GB | Hugging Face |
| meta-llama/Llama-3.1-70B (base original) | 70B denso | 131.072 tokens (estándar Llama 3.1) | llama3.1 | 58,3 % / 80,0 % de tasa de bucle en dominio/OOD | Hugging Face (modelo oficial de Meta) |

No se han identificado en la información disponible comparativas con otros modelos de 70B ajenos a la familia Llama.

## Limitaciones y advertencias

- Es un modelo base de continuación, no un modelo entrenado para instrucciones ni con plantilla de chat; usarlo con formatos de conversación puede producir resultados deficientes.
- Los benchmarks publicados son propios del autor y emplean un juez externo (Claude Opus 5.5), no están disponibles resultados estandarizados como MMLU o HumanEval para comparar de forma objetiva.
- Todos los resultados se centran en coherencia narrativa y seguimiento de estado en prosa; no hay datos sobre razonamiento matemático, código o tareas de conocimiento factual.
- No se documentan sesgos conocidos ni evaluación de alucinación fuera del contexto narrativo; herencia directa de los sesgos de Llama-3.1-70B.
- Idiomas soportados no declarados; la evaluación descrita es en inglés.
- Requisitos de hardware elevados: al menos 2×80 GB en `bfloat16` o 40–48 GB en NF4.
- Licencia Llama 3.1: restricciones para uso comercial sujetas a los términos de la Llama 3.1 Community License (umbral de usuarios mensuales activos y condiciones de redistribución).
- El repositorio presenta 0 descargas y 0 likes en la fecha de consulta, y el modelo se creó ese mismo día; no cuenta con validación de la comunidad.
- La model card describe el token `<|beat|>` con una etiqueta especial; hay que asegurarse de configurar correctamente `vocab_size` y `skip_special_tokens` al integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent
- Repositorio de modelos coherentes y registros de entrenamiento: https://huggingface.co/sylvestris/coherent-base-models
- Carpeta de pesos fuente `Llama70B_v74_full_ul`: https://huggingface.co/sylvestris/coherent-base-models/tree/main/models/llama31-70b-v74/Llama70B_v74_full_ul
- Variante literaria: https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent-Literary
- Variante de 8B: https://huggingface.co/sylvestris/Llama-3.1-8B-Coherent
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-70B
