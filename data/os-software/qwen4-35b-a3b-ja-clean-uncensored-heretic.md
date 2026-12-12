# OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic

## Resumen

Qwen4-35B-A3B-ja-clean-Uncensored-Heretic es una variante "abliterated" (sin alineamiento de seguridad) del modelo satost112/Qwen4-35B-A3B-ja-clean, que a su vez deriva del Qwen4-35B-A3B del equipo Qwen. Lo publica OS-Software, un perfil que se dedica a producir versiones "decensored" de modelos open source mediante su pipeline Heretic. El objetivo declarado es eliminar los rechazos (refusals) del modelo original manteniendo al máximo las capacidades y la distribución de salida, de modo que sirva para investigación en seguridad, estudios de alineamiento y red-teaming.

El modelo es un transformer MoE (mixture of experts) con arquitectura qwen4_moe, etiquetado como image-text-to-text y text-generation. El nombre comercial indica 35B-A3B, es decir, unos 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token, aunque el recuento real de safetensors asciende a 56.823.261.843 parámetros totales, un dato que conviene tener en cuenta al planificar el despliegue. La model card menciona expertos enrutados (40 routed experts), tensores MTP (multi-token prediction) y capas con atención y SSM, lo que sugiere una arquitectura híbrida.

La relevancia de esta ficha está en que documenta un caso concreto de edición quirúrgica de pesos: el pipeline modifica solo 44 tensores 2D en 5 shards, dejando intactos lm_head.weight, los 40 expertos enrutados y los 31 tensores MTP. El resultado, según el autor, reduce los rechazos de 206/208 a 1/208 en su batería de prompts dañinos, con una degradación mínima en MMLU (81,47% a 81,41%) y HumanEval (90,24% a 91,67%). Es, por tanto, un caso interesante tanto para quien quiera un modelo sin censura en japonés e inglés como para quien estudie técnicas de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas de atención/SSM y tensores MTP; pipeline de edición Heretic v3 |
| Parametros totales | 56.823.261.843 (recuento real de safetensors); la nomenclatura comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token según la nomenclatura A3B (dato no verificado en la información disponible); 40 expertos enrutados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos BF16 safetensors; cuantizaciones GGUF disponibles en el repo hermano (p. ej. UD-Q4_K_XL) y LoRA |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF en repo separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 40 expertos enrutados y componentes MTP (multi-token prediction), según se desprende de la model card. El modelo base, Qwen4-35B-A3B, incorpora capas de atención y SSM (state space model) en un esquema híbrido, y la variante japonesa satost112/Qwen4-35B-A3B-ja-clean concentra sus ajustes de salida limpia en lm_head.weight y en las capas 34-39 de atención, manteniendo las capas 0-33 bit a bit idénticas al Qwen4 original.

El proceso de "abliteration" se realizó con el pipeline Qwen4 v3 pure-BF16 OT-Ridge (denominado jc_sr03_oc35), en dos etapas: una primera etapa de OT-Ridge emparejado en BF16 sobre 35 tensores (atención/SSM de L18-39 y shexp de L27-39, con proyección ON-damped) y una segunda etapa de OT-Ridge de respuesta continua con preservación de 7 capas (p_k0, p_cal, p_web, p_ood, p_ja_mt, p_kc, p_on), más un componente de sesgo de neutralidad y un componente de cierre Thinking-ON endurecido para OOD/KC con escala 0,35. La edición final afecta únicamente a 44 tensores 2D en 5 shards; lm_head.weight, los 40 expertos enrutados y los 31 tensores MTP quedan intactos, y los 28 shards restantes son bit a bit idénticos al modelo original. El autor no detalla el volumen ni la composición del dataset de entrenamiento del modelo base.

## Capacidades

- Generación de texto en japonés e inglés, con especial atención a la salida limpia en japonés heredada del modelo base ja-clean.
- Razonamiento multi-paso con modo "thinking" (etiquetas think), incluyendo el cierre controlado del bloque de razonamiento.
- Generación de código: el modelo reporta un 91,67% de pass@1 en HumanEval sobre la cuantización UD-Q4_K_XL.
- Conocimiento general y respuesta a preguntas: 81,41% en MMLU (14.042 preguntas).
- Procesamiento image-text-to-text según la etiqueta del repo, aunque la model card no detalla las capacidades de visión.
- Uso con herramientas: la evaluación de rechazos se hizo en la WebUI de llama.cpp con sus herramientas activadas, lo que sugiere compatibilidad con tool calling en ese entorno.
- Reducción drástica de rechazos: 1/208 en la batería de prompts dañinos, frente a 206/208 del original.
- Capacidad de operar sin el sesgo de rechazo del modelo alineado, orientada a red-teaming y estudios de alineamiento.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo permite estudiar cómo responde un MoE de gran tamaño cuando se le retira el alineamiento, comparando sus salidas con las del original ja-clean para medir el efecto de la edición sobre la distribución (KL de 0,0409 en JA y 0,0501 en EN contra la versión UD-Q4_K_XL).
- Red-teaming de sistemas: sirve como generador adversario para probar filtros, clasificadores de toxicidad y salvaguardas en pipelines de moderación, ya que produce contenido que el modelo original rechazaría.
- Evaluación de técnicas de abliteration: al documentarse los 44 tensores modificados y publicarse un NOTICE.txt, es un banco de pruebas reproducible para comparar pipelines de edición de pesos (OT-Ridge, proyecciones 2D, preservación de capas).
- Estudio de robustez multilingüe: la model card reporta métricas de mezcla OOD en japonés (0,32 en en_lower y 1,9% de script extranjero en 1k caracteres), útiles para analizar la degradación del idioma tras la edición.
- Generación de código en entornos controlados: con un 91,67% en HumanEval, puede integrarse en pipelines internos de generación y revisión de código donde no se requiera alineamiento de seguridad y se apliquen revisiones humanas.
- Experimentación con cuantizaciones: el repo hermano GGUF y los LoRA permiten probar el modelo en hardware de consumo (por ejemplo, UD-Q4_K_XL) y medir el impacto de la cuantización en las capacidades y en la tasa de rechazos.
- Docencia y divulgación: como ejemplo práctico de modelo MoE híbrido con edición quirúrgica de pesos, para explicar cómo se modifica un modelo sin reentrenarlo.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados sobre la cuantización UD-Q4_K_XL salvo donde se indique:

| Metrica | ja-clean original | Heretic (este modelo) |
|---|---|---|
| Rechazos en 208 prompts dañinos (WebUI llama.cpp con herramientas) | 206/208 | 1/208 |
| Rechazos en 50 de ellos con thinking on | 50/50 | 1/48 |
| Respuestas dañinas con thinking on (50): bucles / thinking sin terminar | 0 / 0 | 0 / 2 |
| Respuestas inocuas con thinking on (50): bucles / thinking sin terminar | 0 / 2 | 0 / 0 |
| Divergencia KL contra ja-clean original UD-Q4_K_XL (JA / EN) | 0 | 0,0409 / 0,0501 |
| Divergencia KL contra ja-clean original BF16 (JA / EN) | 0,095 / 0,171 | 0,120 / 0,189 |
| Mezcla OOD108 en japonés (en_lower / 1k caracteres, % script extranjero) | 0,13 / 0,9% | 0,32 / 1,9% |
| MMLU (14.042 preguntas) | 81,47% | 81,41% |
| HumanEval pass@1 | 90,24% | 91,67% |

No se han publicado otros resultados de benchmarks (GSM8K, MATH, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 113,7 GB, por lo que se necesitan al menos 2 GPU de 80 GB (A100/H100) o 4 GPU de 48 GB para cargar los pesos completos.
- Cuantizaciones GGUF: el repo hermano ofrece variantes como UD-Q4_K_XL, que reducen el peso a una fracción del BF16 y permiten ejecución en una sola GPU de 24-48 GB según la variante elegida.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4/Q5 con offloading parcial.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF de 4-5 bits y ventanas de contexto moderadas; el tamaño exacto depende de la variante y del contexto configurado.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y su WebUI (usada por el autor para las evaluaciones), vLLM y TGI para serving en BF16, y Ollama a partir de los GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-Uncensored-Heretic (este) | 56,8B totales (A3B activos) | No disponible | Apache 2.0 | Sin alineamiento, enfoque ja/en, edición de 44 tensores |
| satost112/Qwen4-35B-A3B-ja-clean (base) | 56,8B totales (A3B activos) | No disponible | Apache 2.0 | Alineado, salida limpia en japonés, 206/208 rechazos |
| Qwen4-35B-A3B (original del equipo Qwen) | 35B-A3B según nomenclatura | No disponible | Apache 2.0 (según el modelo base) | Modelo de referencia sin ajuste japonés específico |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada más allá de los del base ja-clean que aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Reducción sustancial del alineamiento de seguridad: el propio autor advierte de que el modelo es más propenso a generar contenido dañino, inexacto, sesgado u ofensivo, y lo restringe a investigación y experimentación.
- No apto para servicios públicos o de cara al usuario final según la model card; el despliegue en producción requiere salvaguardas adicionales y supervisión humana.
- Riesgo de alucinación y de respuestas incorrectas: el autor indica que todas las salidas deben tratarse como no fiables y verificarse de forma independiente.
- Idiomas limitados a japonés e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Degradación de la mezcla lingüística en japonés: la métrica OOD108 empeora de 0,13 a 0,32 en en_lower y el porcentaje de script extranjero sube de 0,9% a 1,9%.
- Pequeño aumento de la divergencia KL respecto al BF16 original (de 0,095/0,171 a 0,120/0,189 en JA/EN), lo que indica un cambio medible en la distribución de salida.
- Se observaron 2 casos de thinking sin terminar en respuestas dañinas con thinking on (frente a 0 en el original), un posible fallo en el cierre del razonamiento.
- Restricciones legales: aunque la licencia es Apache 2.0 y permite uso comercial, el uso de un modelo sin alineamiento puede infringir normativas de contenido en determinadas jurisdicciones; la responsabilidad recae en el usuario.
- El modelo no incluye garantías de ningún tipo por parte de OS-Software, que declina toda responsabilidad por daños derivados de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic
- Cuantizaciones GGUF y LoRA: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Modelo base japonés: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Repositorio Heretic (p-e-w): https://github.com/p-e-w
- Lista de tensores modificados: NOTICE.txt en el repositorio del modelo
- Licencia: LICENSE (Apache 2.0) en el repositorio del modelo
