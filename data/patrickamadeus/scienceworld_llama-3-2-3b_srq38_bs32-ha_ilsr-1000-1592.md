# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1000.1592

## Resumen

`scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1000.1592` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. No se trata de un modelo nuevo entrenado desde cero, sino de un punto intermedio de un entrenamiento planificado de 1.592 pasos del que se publican los pesos correspondientes al paso 1.000. El nombre codifica detalles del experimento (learning rate, batch size, arm del run), lo que lo situa en el contexto de investigación sobre "imagined experience" que el autor mantiene en el repositorio `github.com/patrickamadeus/imagined-experience`.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only de 3.606.752.256 parámetros. Al derivar del modelo Instruct, hereda su capacidad de seguir instrucciones y su ventana de contexto, aunque el autor no documenta cambios en la arquitectura ni en el tokenizador. La relevancia de esta publicación es acotada: es un artefacto de investigación reproducible (incluye hashes de dataset y commit de git en `resume/`), no un modelo orientado a producción ni a uso generalista.

El propósito declarado es servir como snapshot reproducible de un experimento de entrenamiento, no como un modelo final optimizado. Por ello, la información pública es mínima: no hay descripción del dataset de ajuste, ni de la tarea concreta, ni resultados de evaluación. Cualquier uso más allá de la reproducción del experimento debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero el autor no lo confirma) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | No disponibles (heredados del modelo base, no documentados por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y las innovaciones habituales de la familia Llama 3.2. El autor no introduce modificaciones arquitectónicas; el checkpoint es un fine-tuning del modelo Instruct, por lo que mantiene el tokenizador, las dimensiones y el comportamiento estructural del original.

El entrenamiento es un ajuste fino de 1.592 pasos planificados, del cual se publican los pesos del paso 1.000. El nombre del modelo indica un learning rate de 3e-8 (SRq38), batch size 32, y un "arm" etiquetado como SRreal dentro de la rama `repro/srreal` del repositorio `imagined-experience`. No se documenta el dataset utilizado (solo se mencionan hashes en `resume/`), ni el número de tokens, ni si hubo RLHF, DPO o alguna técnica de alineación adicional. Tampoco se especifica la innovación técnica del experimento más allá de la referencia al repositorio. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto e instrucciones: hereda la capacidad de seguir instrucciones del Llama-3.2-3B-Instruct.
- Razonamiento y matemáticas: capacidad básica esperable en un modelo de 3B, sin datos de evaluación que la confirmen.
- Generación de código: soportada por el modelo base, no verificada en este checkpoint.
- Tool calling / function calling: no documentado por el autor; el modelo base lo soporta parcialmente, pero no hay confirmación para este fine-tuning.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; se heredan del modelo base, pero el ajuste fino puede haber alterado el equilibrio idiomático.
- Capacidades especiales: no se declaran thinking mode, visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint incluye configuración exacta, hashes de dataset y commit de git en `resume/`, lo que permite reproducir el estado del entrenamiento en el paso 1.000. Es su uso principal y el único claramente respaldado por el autor.
- Estudio de dinámicas de fine-tuning: comparar los pesos del paso 1.000 con el modelo base y con el paso final permite analizar cómo evoluciona el ajuste a lo largo del entrenamiento.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, puede servir como inicialización para experimentos que no requieran partir del modelo Instruct original.
- Evaluación de robustez en modelos de 3B: útil para probar cómo un fine-tuning específico afecta a sesgos, alucinación o degradación idiomática respecto al base.
- Docencia y divulgación: ejemplo práctico de publicación de checkpoints intermedios con trazabilidad de configuración.
- Pruebas de pipelines de inferencia: al ser un modelo de 3B en safetensors, sirve para validar despliegues con vLLM o TGI antes de usar modelos mayores.

No se recomienda su uso en producción, atención al cliente ni generación de código crítica, dado que no hay evaluación publicada y el checkpoint es intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización 8-bit: alrededor de 4 GB; en 4-bit, en torno a 2,5-3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 en contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida), Ollama (previa conversión). El repo solo incluye safetensors, por lo que la conversión es responsabilidad del usuario.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38 (este) | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128k | llama3.2 | Hugging Face (oficial) | Modelo base, evaluado y documentado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa permisiva con benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa con licencia permisiva y evaluación pública |

La comparación con el modelo base es la más directa: este checkpoint no aporta mejoras documentadas y carece de la evaluación oficial de Meta. Frente a Qwen2.5-3B o Phi-3.5-mini, la diferencia clave es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia total de benchmarks.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 1.592): no representa el estado final del entrenamiento y puede tener un rendimiento inferior al modelo base en tareas generales.
- No hay evaluación publicada: se desconoce si el fine-tuning mejora, mantiene o degrada las capacidades del Llama-3.2-3B-Instruct.
- Dataset de ajuste no documentado: imposible evaluar sesgos introducidos o el dominio de especialización.
- Riesgo de alucinación: heredado del modelo base y potencialmente alterado por el fine-tuning, sin datos que lo cuantifiquen.
- Idiomas no documentados: el ajuste fino puede haber reducido el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- Sin cuantizaciones oficiales: el usuario debe convertir los pesos a GGUF u otros formatos si quiere desplegar en hardware limitado.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso.
- No apto para producción sin una evaluación previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1000.1592
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
