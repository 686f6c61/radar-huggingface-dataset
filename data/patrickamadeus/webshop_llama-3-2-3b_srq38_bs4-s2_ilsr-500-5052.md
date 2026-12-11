# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.500.5052 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de los pesos correspondientes al paso 500 de un entrenamiento planificado de 5.052 pasos, dentro de un experimento de investigación sobre aprendizaje por experiencia imaginada (repositorio imagined-experience), en la rama repro/srreal. No es un modelo final ni un producto listo para producción: es un artefacto de investigación que documenta un estado intermedio del entrenamiento.

El modelo hereda la arquitectura y capacidades del Llama 3.2 3B Instruct de Meta, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros con una ventana de contexto de 128.000 tokens. El ajuste fino parece orientado a tareas de tipo WebShop (agentes que navegan entornos de compra simulados), aunque la model card no detalla el dataset ni la metodología más allá de las referencias al repositorio.

Su relevancia es limitada para uso general: al ser un checkpoint parcial (paso 500 de 5.052), el modelo no ha completado su schedule de entrenamiento y no se han publicado evaluaciones. Resulta útil únicamente como material de reproducción para investigadores que quieran inspeccionar el estado intermedio de este experimento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a 8/4 bits mediante herramientas estandar) |
| Idiomas soportados | no disponible en la model card; se heredan los de Llama 3.2 (multilingue, con enfasis en ingles y principales lenguas europeas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B Instruct, un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado por Meta con alrededor de 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO. Este checkpoint concreto es el resultado de un ajuste fino sobre ese modelo base, del cual solo se ha completado el paso 500 de un schedule de 5.052 pasos, con tamaño de batch 4 y semilla/brazo identificado como s2 (arm SRreal).

La model card indica que el entrenamiento forma parte del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, y que el directorio resume/ contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales en este ajuste. Tampoco se documentan innovaciones técnicas específicas más allá del propio marco experimental de "experiencia imaginada" que da nombre al repositorio.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Llama 3.2 3B Instruct.
- Generación de código y resolución de problemas matemáticos básicos a moderados, según las capacidades del modelo base.
- Soporte de tool calling y function calling, tal como se define en la plantilla de chat de Llama 3.2 Instruct.
- Capacidad de seguir instrucciones y mantener roles de sistema, usuario y asistente.
- Capacidades multilingües heredadas del modelo base (no verificadas en este checkpoint).
- Orientación potencial a tareas agénticas de tipo WebShop (navegación de entornos de compra simulados), dado el nombre del checkpoint, aunque no se documenta formalmente.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en este checkpoint.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite a investigadores del repositorio imagined-experience inspeccionar el estado del entrenamiento en el paso 500 y compararlo con estados posteriores, verificando la curva de aprendizaje.
- Estudio de dinámicas de ajuste fino: al ser un checkpoint intermedio con configuración y hashes documentados en resume/, sirve para analizar cómo evolucionan los pesos y las capacidades a lo largo del schedule de 5.052 pasos.
- Evaluación de la metodología de "experiencia imaginada": investigadores pueden medir el rendimiento en tareas WebShop en este punto del entrenamiento para validar si la aproximación SRreal (arm SRreal) produce mejoras tempranas.
- Base para experimentos de continuación de entrenamiento: los pesos pueden cargarse y reanudarse (aunque el estado del optimizador no está incluido), lo que permite explorar variantes del schedule.
- Análisis de degradación o estabilidad: comparar este checkpoint con el modelo base Llama 3.2 3B Instruct permite detectar si el ajuste fino temprano introduce regresiones en capacidades generales.
- Docencia y divulgación: como ejemplo práctico de artefacto de investigación con trazabilidad completa (commit, hashes, configuración) para enseñar buenas prácticas de reproducibilidad en ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica de 9-12 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 2,5-3 GB para pesos.
- GPU recomendadas: NVIDIA A100, H100, L40S para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090, RTX 4080 para FP16 en contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantización; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con accelerate.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3,6B en FP16 sobre una RTX 4090 se pueden esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.500.5052 | 3,6B | 128k (heredado) | llama3.2 | Checkpoint intermedio de investigación, sin evaluaciones |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Modelo final alineado, ampliamente evaluado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Modelo final con benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Modelo final con benchmarks publicados |

La comparación directa no es equitativa: el checkpoint aquí descrito es un estado parcial de entrenamiento sin evaluaciones, mientras que las alternativas son modelos finalizados con rendimiento documentado. Para uso práctico, cualquiera de las alternativas es preferible.

## Limitaciones y advertencias

- Checkpoint incompleto: solo se han completado 500 de 5.052 pasos, por lo que el modelo no ha terminado su schedule de entrenamiento y su comportamiento puede ser inestable o degradado respecto al modelo base.
- Sin evaluaciones publicadas: no hay benchmarks, por lo que se desconoce si el ajuste fino ha mejorado o empeorado las capacidades del modelo base.
- Estado del optimizador no incluido: el directorio resume/ contiene la configuración, pero el estado del optimizador permanece en la máquina de entrenamiento, lo que dificulta la reanudación exacta.
- Riesgo de alucinación: heredado del modelo base Llama 3.2 3B Instruct, con el agravante de que el ajuste fino parcial puede incrementarlo.
- Sesgos conocidos: los del modelo base (sesgos de género, raza, idioma y cultura presentes en los datos de preentrenamiento de Llama 3.2), no reevaluados en este checkpoint.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial (límite de 700 millones de usuarios mensuales para licencia automática, obligación de atribución "Built with Llama" y restricciones de uso aceptable). Al ser un modelo derivado, se heredan estas condiciones.
- Idiomas: no verificados; el ajuste fino podría haber reducido el soporte multilingüe si el dataset era monolingüe.
- No apto para producción: sin pipeline declarado, sin descargas ni validación comunitaria, y con fecha de creación futura en los metadatos (2026-12-10), lo que sugiere que los metadatos pueden no ser fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.500.5052
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
