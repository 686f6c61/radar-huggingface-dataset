# pscyk/black-gemma

## Resumen

Black Gemma es un conjunto de dos paquetes de vectores de steering por suma contrastiva de activaciones (CAA) para el modelo base `google/gemma-4-E4B-it`, publicado por el usuario `pscyk`. No es un modelo de lenguaje nuevo ni un fine-tuning: el repositorio contiene únicamente los vectores en formato `safetensors` (unos 860 KB, aproximadamente el 0,005 % del tamaño del modelo base) que, aplicados sobre el residual stream de Gemma 4 durante la inferencia, desplazan el registro del modelo hacia un inglés vernáculo conversacional de Miami, sin pesos modificados, sin LoRA y sin system prompt.

La utilidad práctica es doble. Por un lado, es una herramienta de generación de texto con control de estilo y dialecto (variación de registro sin reentrenar). Por otro lado, es un artefacto de interpretabilidad mecanicista: el autor documenta separación lineal del dialecto en las 42 capas del modelo, con Cohen's *d* de 7,09 en la capa 4 y una zona estable de steering entre las capas 20 y 33, lo que lo convierte en un caso de estudio reproducible sobre cómo se representa el registro lingüístico en el residual stream.

Su relevancia ahora es metodológica: demuestra que una dirección de activación extraída con pocos pares contrastivos puede alterar el estilo de un modelo de 4B parámetros de forma controlada y medible, aunque con un umbral de colapso claro (alpha ≥ +5,5 en la capa 29, y alpha ≥ +3,5 en la capa 33).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Gemma 4, 42 capas decoder, hidden_size 2560); el repositorio aporta vectores CAA, no una arquitectura propia |
| Parametros totales | No disponible para el modelo base en la informacion proporcionada; el repositorio contiene 860 KB de vectores |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`caa_vectors_vernacular.safetensors`, `caa_vectors_redial.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un transformer decoder de 42 capas con `hidden_size = 2560` y 18 capas con KV compartida (L24–L41, según la model card). Sobre ese modelo, el autor extrae vectores de dirección mediante suma contrastiva de activaciones (CAA): para cada par de enunciados con el mismo significado pero distinto registro (vernáculo frente a inglés corporativo estándar), se calcula la diferencia de activaciones y se promedia por capa, usando mean pooling sobre los tokens de respuesta únicamente y en `bfloat16`.

El bundle primario (`caa_vectors_vernacular.safetensors`) se extrae de 80 pares de enunciados conversacionales del sur de Estados Unidos y de Miami frente a reescrituras en inglés estándar corporativo/asistente. El bundle de referencia (`caa_vectors_redial.safetensors`) se extrae de 120 pares inglés estándar ↔ AAVE escritos por humanos del benchmark ReDial (ACL 2025, licencia MIT). No hay fine-tuning, ni LoRA, ni RLHF adicional: el único artefacto entrenado son las direcciones de steering.

La configuración recomendada por el autor es la capa 29 (71 % de profundidad, atención completa) con `alpha` entre +2,5 y +3,5, opcionalmente con `preserve_norm=True` a +3,5 para obtener una redacción más limpia. El autor mide una similitud coseno media de 0,783 entre los dos vectores extraídos de forma independiente, con un mínimo de 0,645 en la capa 21 y un máximo global de 0,872 en la capa 35.

## Capacidades

- Generación de texto en inglés con control de registro y dialecto mediante steering en inferencia (sin prompt de sistema).
- Separación lineal del dialecto medida en las 42 capas: 100 % de win-rate leave-one-out en todos los niveles, con Cohen's *d* máximo de 7,09 en la capa 4 y 5,57–5,77 en la banda de steering L20–L33.
- Preservación de contenido técnico al aplicar el steering en la capa 29: la model card reporta ejemplos con explicaciones de TCP/UDP, complejidad algorítmica y consejo de negocio sin colapso (0 % de colapso) en alpha +2,5 a +3,5.
- Ajuste fino del grado de expresión mediante el parámetro `alpha` y del control de norma mediante `preserve_norm`.
- Capacidades funcionales adicionales (tool calling, agentes, visión, audio, modo thinking): no disponibles en la información proporcionada; el modelo base es de la familia instruct (`-it`), pero el repositorio no documenta estas capacidades.

## Casos de uso

- Generación de diálogo con registro coloquial para productos de asistencia al cliente: aplicar el vector en la capa 29 con alpha +2,5 permite que las respuestas mantengan la precisión técnica de la información mientras adoptan un tono conversacional, sin necesidad de reescribir el system prompt en cada sesión.
- Investigación en interpretabilidad mecanicista: el repositorio sirve como caso reproducible para estudiar cómo se codifica el registro lingüístico en el residual stream de un transformer de 42 capas, con métricas de separación por capa y curvas de colapso.
- Evaluación de robustez dialectal: los vectores extraídos de ReDial permiten comparar la dirección de AAVE con la de vernáculo conversacional y medir convergencia de subespacios en espacio residual de 2560 dimensiones.
- Prototipado de personajes y voces en aplicaciones de entretenimiento o narrativa interactiva: el steering por capa y alpha ofrece un control gradual del estilo sin entrenar un adaptador por personaje.
- Auditoría de sesgos y de fidelidad factual: la zona alpha +2,5 a +3,5 en la capa 29 permite comprobar si el cambio de registro altera la exactitud en dominios técnicos, usando los pares de prueba documentados (TCP/UDP, entrevistas de código, consejo de startup).
- Control de estilo en pipelines de generación con `transformers`: al ser un paquete de vectores `safetensors` de 860 KB, se puede integrar en un hook de inferencia sobre el modelo base sin duplicar pesos ni añadir memoria significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval o GSM8K. La model card sí reporta métricas internas de separación y de calidad de generación:

| Metrica | Valor |
|---|---|
| Win-rate leave-one-out (pares vernaculo, L0–L41) | 100,0 % en todas las capas |
| Cohen's d LOO (pico, capa 4) | 7,09 |
| Cohen's d LOO (banda L20–L33) | 5,57–5,77 |
| Cohen's d LOO (ReDial, pico en capa 24) | 2,77 (100,0 % win-rate) |
| Similitud coseno media entre vectores (espacio 2560-d) | 0,783 (min. 0,645 en L21; max. 0,872 en L35) |
| `distinct-2` linea base (alpha 0,0) | 0,950 |
| `distinct-2` capa 29, alpha +2,5 | 0,991 (6,5 marcadores vernacular por 100 palabras) |
| `distinct-2` capa 29, alpha +3,5 con `preserve_norm` | 0,981 (15,9 marcadores por 100 palabras) |
| Colapso capa 29, alpha +2,5 a +3,5 | 0 % |
| Colapso capa 29, alpha +5,5 | 50 % |
| Colapso capa 33, alpha +3,5 | 50 % (`distinct-2 = 0,583`) |

## Requisitos de hardware

- Extracción documentada por el autor en una única GPU NVIDIA L4 de 24 GB, en `bfloat16`, con `transformers 5.27.1` y `enable_thinking=False`.
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada; el repositorio de vectores ocupa 860 KB, por lo que el coste adicional de memoria es despreciable frente a los pesos del modelo base.
- GPU recomendadas: L4 (24 GB) para extracción e inferencia según la model card; no se documentan otras GPU.
- ¿Cabe en GPU de consumo? No disponible; no hay datos de cuantización ni de despliegue en GPUs consumer en la información proporcionada.
- Opciones de despliegue: `transformers` (librería declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El único punto de referencia explícito es el modelo base `google/gemma-4-E4B-it`, frente al cual Black Gemma no cambia parámetros, contexto ni licencia, sino únicamente el registro de salida mediante 860 KB de vectores.

| Modelo | Parametros | Contexto | Tipo de intervencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pscyk/black-gemma` | No disponible (base Gemma 4 E4B) | No disponible | Vectores CAA sobre capa 29 | Apache 2.0 | Hugging Face, `transformers` |
| `google/gemma-4-E4B-it` | No disponible | No disponible | Modelo base instruct | No disponible en la informacion | Hugging Face |
| Alternativas de control de estilo por prompting (sin modelo concreto) | — | — | Cambio de registro via system prompt | — | No disponible |
| Alternativas de steering por LoRA (sin modelo concreto) | — | — | Adaptador de pesos | — | No disponible |

## Limitaciones y advertencias

- El steering no está entrenado: es una dirección extraída de 80 pares (vernáculo) y 120 pares (ReDial). Puede no generalizar a otros dominios o variantes regionales no incluidas en los pares.
- Existe un umbral de colapso claro: alpha ≥ +5,5 en la capa 29 provoca un 50 % de colapso, y la capa 33 colapsa ya con alpha +3,5 (`distinct-2 = 0,583`). No se recomienda usar capas cercanas al unembedding.
- El estilo inducido puede incluir distorsión fonética en capas tardías (la model card la señala explícitamente en la capa 33 a partir de alpha +2,5).
- Solo se declara soporte de inglés (`en`); no hay evidencia de comportamiento en otros idiomas.
- No hay información sobre licencia del modelo base Gemma 4 en la información proporcionada; la declaración `apache-2.0` corresponde al repositorio de vectores, y conviene verificar la licencia de `google/gemma-4-E4B-it` antes de uso comercial.
- Riesgo de alucinación del modelo base: el steering no lo mitiga ni lo evalúa más allá de los ejemplos cualitativos mostrados.
- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) ni datos de cuantización, latencia o throughput.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de investigación, no un modelo con validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pscyk/black-gemma
- Modelo base: `google/gemma-4-E4B-it` (referenciado en el repositorio)
- Benchmark ReDial (ACL 2025): https://github.com/fangru-lin/redial_dialect_robustness_fairness
