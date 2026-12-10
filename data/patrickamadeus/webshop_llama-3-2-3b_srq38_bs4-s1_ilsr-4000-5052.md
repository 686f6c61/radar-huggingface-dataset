# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.4000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.4000.5052 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio extraído del paso 4.000 de un entrenamiento de 5.052 pasos, correspondiente a la ejecución identificada como `srrwsq38_s1`, brazo `SRreal`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegación y compra en entornos web simulados), aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los pesos en safetensors, y se distribuye bajo la licencia Llama 3.2. No es un modelo de propósito general publicado con documentación completa, sino un artefacto de investigación: el autor solo publica los pesos (sin estado del optimizador) y remite a la carpeta `resume/` del repositorio para la configuración exacta de entrenamiento, hashes del dataset y commit de git.

Su relevancia es limitada fuera del contexto de reproducción de experimentos: no tiene descargas ni likes, no declara pipeline ni idiomas soportados, y la model card es mínima. Resulta útil para quien quiera reproducir o auditar el experimento concreto, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 4.000 de 5.052 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.606.752.256 parámetros. No se trata de una arquitectura nueva ni de una variante MoE; el checkpoint conserva la estructura del modelo original y solo modifica los pesos mediante ajuste fino.

El entrenamiento se realizó durante 5.052 pasos y este checkpoint corresponde al paso 4.000, con un tamaño de batch aparente de 4 (según el sufijo `bs4-s1`) y una ejecución identificada como `srrwsq38_s1`, brazo `SRreal`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. El autor indica que solo se publican los pesos y que la configuración exacta, los hashes del dataset y el commit de git están en la carpeta `resume/` del repositorio, por lo que cualquier dato adicional debe consultarse allí.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Llama 3.2 3B Instruct, sujetos a la posible degradación o especialización introducida por el ajuste fino.
- Capacidad de seguir instrucciones (instruction tuning) procedente del modelo base.
- Posible especialización en tareas de tipo WebShop (navegación y compra en entornos web), inferida del nombre del modelo, aunque no confirmada en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base lo soporta, pero no se confirma en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el modelo base Llama 3.2 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero este checkpoint no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o auditar la ejecución `srrwsq38_s1` a partir del paso 4.000, usando la configuración y los hashes de dataset de la carpeta `resume/` del repositorio del autor.
- Evaluación de ajuste fino sobre Llama 3.2 3B: sirve para comparar el comportamiento del modelo ajustado frente al base en tareas de instrucción, midiendo el efecto de 4.000 pasos de entrenamiento.
- Experimentos de agentes en entornos web simulados: si el ajuste está orientado a WebShop, puede emplearse como política de un agente que navega un catálogo y ejecuta acciones de compra en un simulador.
- Investigación sobre degradación de capacidades: útil para estudiar cómo un ajuste fino prolongado afecta a las capacidades originales del modelo base (olvido catastrófico, alineación, etc.).
- Base para posteriores ajustes: al ser un checkpoint intermedio, puede servir como punto de partida para continuar el entrenamiento o aplicar técnicas adicionales (DPO, RLHF) en un pipeline de investigación.
- Docencia y análisis de checkpoints: permite ilustrar el formato de publicación de pesos intermedios, la gestión de licencias Llama 3.2 y la trazabilidad mediante hashes y commits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a GGUF para las soluciones basadas en llama.cpp.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.4000.5052 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente disponible |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128.000 tokens | MIT | Hugging Face, ampliamente disponible |

La comparación con el modelo base es la más directa: este checkpoint añade 4.000 pasos de ajuste fino sobre Llama 3.2 3B Instruct, pero carece de la documentación, benchmarks y soporte del modelo original. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (Llama 3.2 frente a Apache 2.0 y MIT) y la ausencia de datos de rendimiento publicados para este checkpoint.

## Limitaciones y advertencias

- La model card es mínima: no declara idiomas, pipeline, benchmarks ni composición del dataset, lo que impide evaluar su calidad de forma rigurosa.
- Al ser un checkpoint intermedio (paso 4.000 de 5.052), no representa el estado final del entrenamiento y puede presentar un rendimiento inferior al del modelo completamente entrenado.
- Riesgo de olvido catastrófico: el ajuste fino sobre un modelo de 3B puede degradar capacidades generales del modelo base, especialmente en razonamiento y matemáticas.
- Riesgo de alucinación heredado del modelo base, potencialmente agravado por la especialización en tareas de entorno web.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Llama 3.2.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial, política de uso aceptable y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Sin descargas ni validación comunitaria: no hay evidencia de uso real ni de evaluación por terceros.
- No se distribuyen cuantizaciones ni formato GGUF, por lo que el despliegue en llama.cpp u Ollama requiere conversión previa.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.4000.5052
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
