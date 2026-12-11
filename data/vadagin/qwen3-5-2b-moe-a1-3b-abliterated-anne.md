# VADAGIN/Qwen3.5-2B-MoE-A1.3B-abliterated-ANNE

## Resumen

Qwen3.5-2B-MoE-A1.3B-abliterated-ANNE es un checkpoint experimental publicado por el usuario VADAGIN en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un injerto de expertos (expert transplant) sobre el modelo base luvette/Qwen3.5-2B-MoE-A1.3B-abliterated: los expertos considerados débiles del modelo base se sustituyen por expertos del modelo donante orcarouter/Qwen4-35B-A3B-abliterated, comprimidos de dimensión intermedia 512 a 192 y alineados al flujo residual del base mediante mínimos cuadrados en float64.

El resultado es un modelo de arquitectura qwen3_5_moe con 1.888.165.696 parámetros totales (aproximadamente 1,89 mil millones) y 24 capas, 32 expertos por capa y enrutamiento top-12. El repositorio ocupa 3,8 GB y los pesos se distribuyen en un único `model.safetensors` de 3.776.697.000 bytes en FP16.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cirugía de modelos MoE (poda estructurada Wanda, compresión ridge, alineamiento de stream) ejecutada sin GPU y con streaming HTTP del donante; por otro, el propio autor advierte de que la evaluación funcional está pendiente y de que existe una discrepancia no resuelta entre su evaluador y una reimplementación independiente en numpy. Es, por tanto, un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE, 24 capas, 32 expertos, top-12) |
| Parametros totales | 1.888.165.696 (dato safetensors) |
| Parametros activos | no disponible (top-12 de 32 expertos; el autor no publica el recuento activo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, sin texto detallado en la informacion disponible) |
| Formato de pesos | safetensors (FP16), un unico `model.safetensors` de 3.776.697.000 bytes |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 24 capas, 32 expertos por capa, enrutamiento top-12 y dimensión intermedia de 192. Sobre esta base se aplicó un proceso de cuatro etapas documentado por el autor. En la etapa A se perfila el modelo base con 120 secuencias de calibración (gsm8k-train, HumanEval y ARC-Challenge, semilla de barajado 1337) y se clasifican los expertos débiles por utilidad, definida como frecuencia de enrutamiento multiplicada por la norma media de activación. En la etapa B se realiza la cirugía: el donante se transmite por HTTP Range (14,52 GB movidos, sin almacenarlo en disco), cada experto donante se poda de forma estructurada con Wanda (importancia = |h_j| · ||W_down[:,j]||), se comprime de 512 a 192 mediante ridge en float64 ajustado sobre las activaciones del base y se alinea la entrada/salida al flujo residual con mínimos cuadrados (A_in / A_out) para que las estadísticas del experto comprimido coincidan con las del hidden state del base. En la etapa C se escribe la salida en FP16 con parches insertados en los offsets exactos de tensor y se reajustan los enrutadores a partir de las estadísticas de perfilado. La etapa D es una auditoría byte a byte.

No hay entrenamiento adicional ni RLHF/DPO: el proceso es puramente quirúrgico sobre pesos existentes. La auditoría byte a byte sobre los 3,78 GB completos pasa e identifica exactamente 2328 tensores modificados (768 expertos × 3 más 24 enrutadores), con el resto idéntico o solo redondeado de BF16 a F16. La prueba de causalidad en forward (prefijo frente a forward completo) pasa con una diferencia relativa máxima de 3e-6. El autor declara que todo el proceso se ejecutó en CPU, con pico de RAM de aproximadamente 3 GB y sin GPU.

## Capacidades

- Generación de texto conversacional: hereda la pipeline text-generation del base y dispone de `chat_template.jinja`.
- Razonamiento y matemáticas: el conjunto de calibración incluye gsm8k-train, lo que sugiere orientación a problemas aritméticos, aunque no se publican métricas.
- Generación de código: se calibró con HumanEval, indicando cobertura de tareas de programación, sin resultados medidos.
- Conocimiento general y científico: ARC-Challenge forma parte del conjunto de calibración.
- Modelo abliterated: el repositorio incluye `abliteration.json`, por lo que se ha eliminado (o atenuado) la dirección de rechazo del modelo original.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en cirugía de MoE: reproducir o auditar el pipeline de injerto de expertos (perfilado, poda Wanda, compresión ridge 512→192, alineamiento A_in/A_out) sobre modelos Qwen con arquitectura qwen3_5_moe.
- Estudio de compresión de expertos: analizar cómo afecta la reducción de dimensión intermedia de 512 a 192 al comportamiento del enrutador en un modelo de 24 capas y top-12.
- Validación de metodologías de evaluación: el propio autor señala una discrepancia entre su evaluador y una reimplementación numpy (NLL 7,03 frente a 2,0271 sobre el base intacto), lo que convierte este checkpoint en un banco de pruebas para depurar stacks de evaluación.
- Experimentos de abliteration: comparar el comportamiento del modelo base abliterated frente a la variante con expertos trasplantados en tareas de rechazo y seguridad.
- Pruebas de despliegue ligero: con 1,89 mil millones de parámetros totales y pesos FP16 de 3,78 GB, sirve para validar pipelines de inferencia en entornos con recursos limitados antes de escalar a modelos mayores.
- Docencia y divulgación técnica: ilustrar de forma práctica qué es un MoE, cómo se enruta top-12 sobre 32 expertos y qué implica sustituir expertos sin reentrenar.
- Benchmarking de herramientas de auditoría: usar el runner numpy, la auditoría banded y la sonda incluidos en el repositorio ANNE para verificar integridad de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación funcional de NLL y generación está pendiente y que no formula ninguna afirmación de calidad sobre el checkpoint hasta resolver la discrepancia entre evaluadores. Los únicos datos verificados son de integridad: auditoría byte a byte PASS con 2328 tensores modificados y prueba de causalidad PASS con diferencia relativa máxima de 3e-6.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 3,8 GB solo para pesos, más overhead de activaciones, caché KV y contexto; con contexto largo el consumo crece de forma apreciable.
- Cuantización: no se publican variantes GGUF, AWQ ni GPTQ; para reducir VRAM habría que convertir los pesos a 8 o 4 bits por cuenta propia.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) debería alojar los pesos en FP16; en 4 bits cabría en GPUs de 6 GB.
- Despliegue: transformers >= 5.24.1 es requisito explícito por la arquitectura qwen3_5_moe. No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint experimental, la compatibilidad con esos motores no está garantizada.
- Construcción del checkpoint: se realizó íntegramente en CPU con pico de RAM de aproximadamente 3 GB, sin GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| VADAGIN/Qwen3.5-2B-MoE-A1.3B-abliterated-ANNE | 1,89 B totales, 24 capas, 32 expertos top-12 | no disponible | other | Experimental, evaluación funcional pendiente |
| luvette/Qwen3.5-2B-MoE-A1.3B-abliterated (base) | ~2 B (según nombre) | no disponible | no disponible | Modelo base abliterated del que parte el injerto |
| orcarouter/Qwen4-35B-A3B-abliterated (donante) | 35 B totales, ~3 B activos, 40 capas, 256 expertos | no disponible | no disponible | Donante de expertos, mucho mayor |

La comparación cuantitativa de rendimiento no es posible: ninguno de los tres checkpoints publica resultados de benchmarks en la información disponible, y el autor del modelo analizado no emite afirmaciones de calidad.

## Limitaciones y advertencias

- Evaluación funcional pendiente: el autor no hace ninguna afirmación de calidad sobre el checkpoint; espera comportamiento degradado o inusual.
- Discrepancia de medición no resuelta: la reimplementación numpy del forward da NLL 7,03 frente a 2,0271 del evaluador original sobre el modelo base intacto, lo que invalida de momento cualquier comparación de calidad.
- No es una actualización directa del base: el propio autor lo califica de artefacto experimental, no de drop-in replacement.
- Licencia "other": no se detalla el texto de la licencia en la información disponible; verificar antes de cualquier uso comercial.
- Idiomas y contexto: no declarados, por lo que no puede asumirse cobertura multilingüe ni una ventana concreta.
- Sesgos: no documentados; al derivar de un modelo abliterated, es previsible una reducción de los mecanismos de rechazo y un mayor riesgo de generar contenido sensible.
- Riesgo de alucinación: no medido; en un modelo de ~2 B con expertos comprimidos el riesgo es estructuralmente alto.
- Compatibilidad: requiere transformers >= 5.24.1; no hay garantía con otros motores de inferencia.
- Trazabilidad: 0 descargas y 0 likes en el momento de la consulta, sin revisión comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VADAGIN/Qwen3.5-2B-MoE-A1.3B-abliterated-ANNE
- Modelo base: https://huggingface.co/luvette/Qwen3.5-2B-MoE-A1.3B-abliterated
- Modelo donante: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Repositorio ANNE (runner numpy, auditoría banded, sonda): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
