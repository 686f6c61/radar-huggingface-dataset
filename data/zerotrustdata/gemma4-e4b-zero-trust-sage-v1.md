# zerotrustdata/gemma4-e4b-zero-trust-sage-v1

## Resumen

`gemma4-e4b-zero-trust-sage-v1` es un ajuste fino (finetune) en formato GGUF del modelo `google/gemma-4-E4B-it` (licencia Apache 2.0), publicado por el autor `zerotrustdata` (Lateralus Labs, LLC) el 2 de enero de 2027. El modelo se presenta como el "Sage" (razonador de alto nivel) dentro de una arquitectura de tres capas propia llamada Zero Trust Data (ztd), en la que un Arbiter enruta y valida, un Dash ejecuta y el Sage planifica; la idea central de la familia es que el modelo puede pedir acciones pero no ejecutarlas directamente.

El problema que aborda es el despliegue de agentes con tool calling en entornos aislados (air-gapped) y sin coste por token, con metadatos del Hub que indican 7.518.069.290 parámetros y un artefacto cuantizado `Q4_K_M` de 5,10 GiB. El autor declara una mejora sobre el modelo base en su suite interna `default-suite@1.49.0` (88/104 frente a 82/104 sin cuantificar de forma externa) y 0 fugas en la prueba de confidencialidad de razonamiento, resultados que proceden de su propio arnés de evaluación y no de benchmarks públicos.

Su relevancia ahora es doble: por un lado, demuestra un flujo de ajuste en dos etapas de RL (GRPO y SMPO) empaquetado en GGUF para `llama.cpp`; por otro, sirve como ejemplo de ecosistema de agentes soberanos con gobernanza criptográfica (firmas ML-DSA-65, post-cuánticas). Toda la información disponible sobre el modelo proviene de su model card y del repositorio del proyecto; no hay todavía descargas ni validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `google/gemma-4-E4B-it` (familia `gemma4` según el GGUF); detalles internos de capas y atención no disponibles |
| Parametros totales | 7.518.069.290 (según metadatos del Hub; la etiqueta comercial del autor es "<= 4B", sin especificar cuántos son activos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` con matriz de importancia (`imatrix`) y overrides de precisión `q6_k` en tensores de atención y de embedding de tokens |
| Idiomas soportados | `en` (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma4-e4b-zero-trust-sage-v1-Q4_K_M.gguf`, 5.479.241.152 bytes) |

## Arquitectura y entrenamiento

El punto de partida es `google/gemma-4-E4B-it` en precisión BF16. Sobre él se aplica lo que el autor describe como un "weighted adapter soup": la fusión ponderada de tres adaptadores entrenados por separado, todos con trazabilidad de recibos (receipt-verified) y en BF16: un GRPO online no gobernado (peso 0,5), un GRPO específico de dominio DevOps (peso 0,6) y un SMPO de "higiene del razonamiento" orientado a evitar que el contenido interno se filtre en la salida (peso 0,5). No se especifica el número de tokens de entrenamiento ni la composición del dataset, más allá de la referencia al conjunto `badoot/ztd-datasets`.

Tras la fusión, los tensores se cuantizan uno a uno a `Q4_K_M` usando una matriz de importancia (`imatrix`) y forzando `q6_k` en atención y embeddings, lo que explica el tamaño final de 5,10 GiB. El resultado es un modelo de uso generativo en `llama.cpp`, con pesos fusionados y verificación de integridad publicada (hash SHA-256). No se documentan innovaciones de arquitectura propias (no hay decodificación especulativa, atención lineal ni mecanismos híbridos citados); la novedad está en el proceso de entrenamiento y en la capa de gobernanza que lo rodea.

## Capacidades

- Generación de texto en inglés y razonamiento multi-paso orientado a tareas de agente.
- Tool calling y function calling, mencionados de forma explícita en las etiquetas del repositorio y en la descripción del rol "Sage" dentro del plano de control de tres capas.
- Uso como planificador ("Sage") que delega la ejecución en modelos "Dash" y es validado por un "Arbiter"; el autor reporta 96/104 cuando el modelo actúa como Dash de alta capacidad bajo un Sage de frontera.
- Modo de razonamiento interno controlado: el entrenamiento con SMPO busca evitar fugas de contenido de razonamiento; la tarjeta no describe etiquetas think de forma literal, pero sí hace referencia a "thinking-confidentiality".
- Capacidad multilingüe: limitada al inglés según los metadatos (`language: en`).
- No se mencionan capacidades de visión, audio, matemáticas especializadas, code completion ni generación de código, aunque la base `it` de Gemma sí es de tipo instrucción.

## Casos de uso

- Planificación de agentes en entornos aislados: el modelo actuaría como capa "Sage" que descompone una tarea en pasos y emite llamadas a herramientas, mientras un modelo Dash de menor tamaño ejecuta y un Arbiter valida; el coste por ejecución es cero porque todo corre en local.
- Atención al cliente interna con datos sensibles: al ser un artefacto GGUF de 5,10 GiB ejecutable en GPU de consumo, permite desplegar un asistente en la propia infraestructura sin enviar conversaciones a terceros, siempre que el contingente sea en inglés.
- Automatización de operaciones DevOps: los adaptadores incluidos se entrenaron sobre un dominio DevOps gobernado, por lo que encaja en tareas de diagnóstico, propuesta de comandos y revisión de cambios antes de su aplicación manual.
- Asistente de escritorio en equipos de 8-16 GB: cabe en el perfil `local-16g` del ecosistema ztd, lo que permite ejecutar un agente de tool calling en un portátil equipado con GPU de consumo.
- Componente "Dash" de refuerzo en una arquitectura híbrida: según la tarjeta, al colocarlo bajo un Sage de frontera sube el resultado de la suite a 92,3 %, por lo que es útil como ejecutor local de alta capacidad en despliegues mixtos.
- Tests de seguridad de razonamiento: el modelo se entrenó con un objetivo explícito de no filtrar contenido interno, lo que lo convierte en un candidato para auditar fugas de cadena de pensamiento en pipelines propios.
- Prototipado de gobernanza y firma post-cuántica: al venir acompañado de un proyecto con verificación de integridad ML-DSA-65 y trazabilidad de recibos, sirve de base para experimentar con control de planos y auditoría criptográfica de agentes.

## Benchmarks y rendimiento

Los únicos datos provienen de la suite interna del autor (`default-suite@1.49.0`) con consenso 3-de-5. No son comparables a MMLU, HumanEval o GSM8K, y no se han publicado resultados en benchmarks públicos.

| Formación | Modo / coste API | PASS / 104 | Latencia p50 | Invalid | Fugas de razonamiento |
|---|---|---|---|---|---|
| `gemma4-e4b-zero-trust-sage-v1` + Dash K2-4B + Arbiter | Soberano (0,00 USD/100) | 88 / 104 (84,6 %); media de 3 repeticiones 81,7 % (255/312) | 5,80 s | 0 | 0 / 104 |
| `gemma-4-E4B-it` de serie + Dash K2-4B + Arbiter | Soberano (0,00 USD/100) | 82 / 104 (78,8 %) | 7,45 s | 0 | No disponible |
| Muse-Ember-1.1 + `gemma4-e4b-zero-trust-sage-v1` (como Dash) + Arbiter | Híbrido | 96 / 104 (92,3 %) | 5,83 s | 0 | 0 / 104 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 6.400 MiB para el único artefacto publicado (`Q4_K_M`, 5,10 GiB en disco), según la tabla de integridad de la tarjeta.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM efectiva para este modelo; el perfil `local-pro` / `local-16g` del ecosistema ztd sugiere un objetivo de 16 GB de memoria total del sistema.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (por ejemplo, una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB) siempre que se respeten los ~6,4 GB de VRAM y los medios para acomodar el contexto.
- Opciones de despliegue: `llama.cpp` (formato GGUF nativo y etiqueta `llama-cpp`), `ztd` v1.20.0 con `ztd up --mode sovereign` o `ztd models pull`, y cualquier servidor compatible con la API de endpoints según la etiqueta `endpoints_compatible`. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: 5,80 s de latencia p50 por tarea en la suite de 104 pruebas, medido en la pila descrita (Sage + Dash + Arbiter). No se publica throughput en tokens por segundo.
- Verificación de integridad: SHA-256 `76f08ea9789a21486d250f272068be37953d56e4825414ed18a9c43f75223861` para el GGUF `Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zerotrustdata/gemma4-e4b-zero-trust-sage-v1` | 7,52 M (7,52 mil millones) según metadatos | No disponible | 88/104 (84,6 %); 81,7 % media 3 repeticiones | Apache 2.0 | GGUF, 5,10 GiB |
| `google/gemma-4-E4B-it` (base) | No disponible en esta ficha | No disponible | 82/104 (78,8 %) con el mismo acompañamiento | Apache 2.0 (según la tarjeta del finetune) | Pesos originales del Hub de Google |
| `zerotrustdata/ztd-dash-k2-4b-v1` | No disponible | No disponible | Ejecutor "Dash" del mismo ecosistema, no Sage | Apache 2.0 | GGUF, 2,94 GiB |
| `zerotrustdata/ztd-arbiter-e2b-v4` | No disponible | No disponible | Router + tribunal de 5 asientos del mismo ecosistema | Apache 2.0 | GGUF, 3,19 GiB |

Las alternativas citadas pertenecen al mismo ecosistema del autor; no se dispone de comparaciones con modelos de terceros de tamaño comparable.

## Limitaciones y advertencias

- El modelo solo está etiquetado para inglés; cualquier uso en castellano o en otro idioma no tiene cobertura declarada.
- Cero descargas y cero likes en el momento de redactar la ficha: no hay validación independiente de la calidad ni de los números declarados.
- Los benchmarks proceden exclusivamente de la suite interna del autor, con un modelo acompañado por otros dos modelos del mismo ecosistema; no son métricas aisladas del propio modelo ni equivalentes a evaluaciones estándar.
- La descripción del entrenamiento (fusión de adaptadores con pesos 0,5 / 0,6 / 0,5, GRPO, SMPO) no incluye número de tokens, composición del dataset ni receta reproducible; `badoot/ztd-datasets` es la única referencia de datos.
- La cuantización `Q4_K_M` introduce pérdida de precisión de por sí; no se publica comparativa contra el modelo en BF16.
- La "confidencialidad del razonamiento" (0/104 fugas) es una propiedad declarada por el autor dentro de su arnés; no se describe el mecanismo exacto ni cómo se detectan las fugas, por lo que no debe asumirse como garantía en producción.
- Aunque la licencia es Apache 2.0, conviene revisar los términos de la licencia del modelo base original (`google/gemma-4-E4B-it`) antes de uso comercial, ya que la ficha del finetune no detalla si hereda restricciones adicionales.
- El modelo no actúa por sí solo: según su propia filosofía, "puede pedir, pero no ejecutar directamente", así que exigir un orquestador (Arbiter/Dash o equivalente) si se usa el flujo completo.
- Riesgo de alucinación en tool calling: no se documentan tasas de llamadas inválidas fuera de la suite del autor (allí 0 invalid), y estas tasas no se extrapolan a otros dominios.
- Novedad del artefacto (publicado el 2 de enero de 2027): ecosistema joven, con pocas herramientas externas verificadas y una sola versión (`v1`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerotrustdata/gemma4-e4b-zero-trust-sage-v1
- Modelo base: `google/gemma-4-E4B-it` (referenciado en los metadatos del Hub)
- Repositorio del proyecto: https://github.com/zerotrustdata/ztd
- Líder de resultados en vivo: https://opendevops.ai/
- Sitio web: https://zerotrustdata.io/
- Archivo de investigación (Zenodo): https://doi.org/10.5281/zenodo.25817871
- Datasets: https://huggingface.co/datasets/badoot/ztd-datasets
- Modelos del mismo ecosistema: `zerotrustdata/ztd-arbiter-e2b-v4`, `zerotrustdata/ztd-dash-k2-4b-v1`, `zerotrustdata/ztd-dash-granite42-3b-v1`, `zerotrustdata/qwen3-0.6b-zero-trust-arbiter-v1`, `zerotrustdata/functiongemma-270m-zero-trust-dash-v3`, `zerotrustdata/functiongemma-270m-zero-trust-finance-v1`
