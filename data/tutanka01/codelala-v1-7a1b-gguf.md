# Tutanka01/CodeLALA-v1-7A1B-GGUF

## Resumen

CodeLALA-v1-7A1B es un ajuste fino (post-entrenamiento) del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B, publicado por el desarrollador Mohamad El Akhal bajo el alias Tutanka01. Se trata de un modelo bilingüe inglés-francés orientado a la generación de código Python, distribuido exclusivamente en formato GGUF con cuantización Q6_K (6,29 GB). El modelo conserva la arquitectura híbrida Mamba-3 más atención con mezcla de expertos (MoE) del modelo base, con 6.775.272.608 parámetros totales y aproximadamente 1.000 millones de parámetros activos por token.

El objetivo del ajuste es reducir la verbosidad de las respuestas sin sacrificar precisión en tareas de programación. Según la model card, en modo de razonamiento "medium" el modelo recorta el uso de tokens a la mitad (mediana de 975 a 481 tokens por turno) manteniendo la puntuación en MBPP+ (68,7 %, 103/150) bajo un presupuesto de 4.096 tokens, con menos truncamientos y cero bucles de repetición en las pruebas de estabilidad bilingües.

Es relevante ahora porque demuestra una vía práctica de optimización de eficiencia en inferencia (menos tokens por turno implica menor latencia y menor coste) sobre arquitecturas híbridas SSM-atención, y porque su empaquetado GGUF facilita el despliegue local. La contrapartida es que requiere un fork específico de llama.cpp, ya que la arquitectura Mamba-3 no está soportada en el llama.cpp upstream ni en Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 (SSM) + atención con mezcla de expertos (MoE) |
| Parametros totales | 6.775.272.608 (aprox. 6,8B) |
| Parametros activos | Aprox. 1B por token (MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de servidor (`-c 32768`); valor máximo nativo no disponible |
| Tipos de cuantizacion | Q6_K (única publicada en este repo); Q4_K_M y Q8_0 planificadas |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Olala-v1.0-mini-7A1B: un transformer híbrido que combina capas de espacio de estados Mamba-3 con capas de atención, organizadas como mezcla de expertos con aproximadamente 1.000 millones de parámetros activos sobre 6,8 mil millones totales. Esta configuración busca reducir el coste computacional por token manteniendo la capacidad de un modelo de mayor tamaño.

El ajuste fino se realizó mediante DPO (optimización directa de preferencias) sobre políticas en línea con verificación de ejecución de código Python, complementado con RPO (probablemente *rejection preference optimization* u objetivo equivalente; la model card no lo desarrolla). Durante el entrenamiento se congelaron las dinámicas recurrentes de Mamba-3 (`in_proj_dyn`), de modo que los 614 escalares nativos en F32 y los pesos de `in_proj_dyn` se conservan idénticos byte a byte respecto al checkpoint base. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset más allá de que las 378 tareas de `evalplus/mbppplus` quedaron estrictamente excluidas.

## Capacidades

- Generación de código Python: función principal del modelo, evaluada sobre MBPP+.
- Razonamiento configurable mediante el parámetro `reasoning_effort` con modos al menos "medium" (recomendado) y "disabled".
- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Bilingüe inglés-francés, con pruebas de estabilidad en ambos idiomas.
- Eficiencia de tokens: salidas más concisas que el modelo base en modo "medium".
- Compatibilidad con API OpenAI (`/v1/chat/completions`) mediante llama-server del fork OVHai-LLM.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistencia de programación Python en local: el modelo genera funciones y fragmentos de código con una mediana de 481 tokens por respuesta en modo "medium", adecuado para autocompletado y generación de utilidades en entornos de desarrollo sin conexión.
- Servidor de inferencia compatible con OpenAI: se puede desplegar con `llama-server` y consumir desde clientes que usen la API de chat completions, integrándolo en herramientas internas de desarrollo.
- Reducción de coste y latencia en pipelines de generación: al recortar aproximadamente un 50 % los tokens de salida respecto al base, encaja en escenarios donde el coste por token o el tiempo de respuesta es crítico.
- Entornos francófonos de desarrollo: su soporte bilingüe EN/FR permite asistencia de código para equipos que trabajan en francés, con pruebas de estabilidad sin bucles en ambos idiomas.
- Prototipado en Apple Silicon: con más de 100 tok/s reportados en chips de Apple vía el fork de llama.cpp, sirve para experimentación local en portátiles y estaciones Mac.
- Evaluación e investigación de arquitecturas híbridas SSM-MoE: útil para estudiar el comportamiento de modelos Mamba-3 con cuantización GGUF y para reproducir los experimentos de eficiencia de tokens descritos.
- Fine-tuning posterior o destilación: al estar bajo Apache-2.0 y con pesos GGUF, puede servir como base para ajustes adicionales orientados a otros lenguajes (la hoja de ruta menciona TypeScript, Rust y SQL para v2).

## Benchmarks y rendimiento

Evaluación determinista (temperatura 0.0, `max_tokens` 4096) sobre las primeras 150 tareas de `evalplus/mbppplus`.

| Modelo | Modo | MBPP+ (estricto) | MBPP | MBPP+ (finish == stop) | Tokens mediana | Tokens media | Truncamientos (4096) | Bucles (8 pruebas) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Olala base | medium | 68,7 % (103/150) | 76,7 % (115/150) | 88,0 % (103/117) | 975 | 1.722 | 33/150 | 1/8 |
| CodeLALA-v1 | medium (recomendado) | 68,7 % (103/150)* | 76,0 % (114/150) | 80,5 % (103/128) | 481 (-50,7 %) | 1.041 (-39,5 %) | 20/150 | 0/8 |
| Olala base | disabled | 62,7 % (94/150) | 70,7 % (106/150) | 83,7 % (77/92) | 795 | 1.835 | 58/150 | no disponible |
| CodeLALA-v1 | disabled | 56,0 % (84/150) | 62,0 % (93/150) | 56,0 % (84/150) | 37 (-95,3 %) | 52 (-97,2 %) | 0/150 | no disponible |

\*Excluyendo 2 timeouts transitorios del servidor durante la evaluación: 69,6 % (103/148). En las 88 tareas resueltas por ambos modelos en modo "medium", la mediana de longitud cae de 888 a 441 tokens (-50,3 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 6,29 GB; con overhead de contexto (hasta 32.768 tokens) se recomienda al menos 8-10 GB de memoria. La naturaleza MoE con ~1B parámetros activos reduce el coste computacional, pero los pesos completos deben residir en memoria.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) deberían acomodar el modelo con contexto amplio; A100 y H100 quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.), aunque el contexto máximo puede requerir más memoria.
- Despliegue: exclusivamente mediante el fork OVHai-LLM/llama.cpp (`llama-server`, `llama-cli`). No es compatible con llama.cpp upstream, Ollama ni LM Studio según la model card.
- Latencia y throughput: más de 100 tok/s reportados en Apple Silicon con el fork. No se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | MBPP+ (estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CodeLALA-v1-7A1B | 6,8B | ~1B | hasta 32.768 (config. servidor) | 68,7 % (medium) | Apache-2.0 | GGUF Q6_K, runtime fork |
| Olala-v1.0-mini-7A1B (base) | 6,8B | ~1B | no disponible | 68,7 % (medium) | Apache-2.0 | safetensors y GGUF oficial |
| Alternativas de código de ~7B (p. ej. CodeLlama-7B, Qwen2.5-Coder-7B) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación cuantitativa con otros modelos de código de tamaño similar. La comparación más directa y documentada es con su modelo base, sobre el que CodeLALA-v1 iguala MBPP+ en modo "medium" con la mitad de tokens, pero retrocede 6,7 puntos en modo "disabled".

## Limitaciones y advertencias

- Precisión en respuestas completas: en las respuestas no truncadas en modo "medium", CodeLALA-v1 obtiene 103/128 (80,5 %) frente a 103/117 (88,0 %) del base; el empate global en MBPP+ se debe a menos truncamientos, no a mayor precisión por respuesta.
- Regresión en modo "disabled": cae 6,7 puntos en MBPP+ (56,0 % frente a 62,7 % del base). Se recomienda usar `reasoning_effort="medium"`.
- Alcance limitado a Python: no se han evaluado otros lenguajes; la hoja de ruta prevé TypeScript, Rust y SQL para v2.
- Idiomas: solo inglés y francés; no hay soporte documentado de castellano.
- Compatibilidad de runtime: requiere el fork de llama.cpp de OVHai-LLM; no funciona en llama.cpp upstream, Ollama ni LM Studio, lo que limita su portabilidad.
- Riesgo de alucinación: no se documenta explícitamente, pero es un modelo de 6,8B con ~1B activos, por lo que la verificación de código generado en producción es imprescindible.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime fork.
- Evaluación determinista: los benchmarks se obtuvieron con temperatura 0.0; el rendimiento con muestreo oficial (T=0.8) aún no se ha publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tutanka01/CodeLALA-v1-7A1B-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- GGUF oficial del modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-GGUF
- Fork de llama.cpp requerido: https://github.com/OVHai-LLM/llama.cpp
- Conjunto de evaluación EvalPlus (MBPP+): https://github.com/evalplus/evalplus
