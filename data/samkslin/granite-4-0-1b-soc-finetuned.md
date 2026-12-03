# samkslin/granite-4.0-1b-soc-finetuned

## Resumen

Granite 4.0 1B 25k dense blend Q4_0 es un ajuste fino (fine-tuning) del modelo base IBM Granite 4.0 1B, publicado por el usuario samkslin en Hugging Face. El modelo parte de la revisión `6a7381ba1f54d684ff508d991aeb7dc580157103` del repositorio oficial de IBM y aplica dos pasadas de ajuste supervisado (SFT) con todos los parámetros sobre una mezcla filtrada de 25.000 muestras, seguido de una interpolación en FP32 entre pesos entrenados (60%) y originales (40%), redondeo a BF16 y conversión final a GGUF Q4_0 puro. El resultado es un artefacto de 921.998.688 bytes (aproximadamente 0,92 GB) pensado como experimento de despliegue en FPGA.

El interés de esta ficha no reside en una mejora sustancial de capacidades respecto al modelo base, sino en documentar un caso de derivación reproducible con licencia Apache 2.0 y un formato de cuantización poco habitual (Q4_0 puro, sin mezcla de tipos). El autor reporta una calidad ponderada del 81,88% sobre un conjunto de confirmación independiente de 704 ítems y del 86,92% sobre un benchmark público de CPU de 50 ítems, métricas que describen mediciones en software y no deben interpretarse como rendimiento general del modelo.

Con 1.631.750.144 parámetros totales (aproximadamente 1,63 mil millones) y arquitectura densa heredada de Granite 4.0, el modelo se posiciona en la gama baja de modelos de lenguaje, adecuado para entornos con recursos limitados. La información pública disponible sobre esta derivación concreta es escasa: no se detallan idiomas soportados, pipeline ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de IBM Granite 4.0 1B) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF puro); pesos intermedios en BF16 y FP32 durante la interpolación |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `granite-pure-q4_0.gguf`, 921.998.688 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer denso que hereda la arquitectura del IBM Granite 4.0 1B. Sobre esa base, el autor aplica dos pasadas de ajuste fino supervisado con actualización de todos los parámetros (full-parameter SFT) sobre una mezcla filtrada de 25.000 muestras, con semilla 482917. Posteriormente realiza una interpolación en FP32 combinando un 60% de los pesos entrenados con un 40% de los pesos originales, redondea a BF16 y convierte el resultado a GGUF Q4_0 a través de una exportación intermedia mixta Q4_0. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura, sino en el pipeline de cuantización: la producción de un GGUF Q4_0 puro (sin mezcla de tipos por capa) es menos frecuente que las cuantizaciones mixtas habituales, y el autor la justifica por su uso previsto en un experimento de despliegue en FPGA. El tokenizador y la plantilla de conversación se atribuyen a IBM y al equipo Granite, y el modelo se distribuye bajo la misma licencia Apache 2.0 que el upstream.

## Capacidades

- Generación de texto conversacional: el tag `conversational` en el repositorio indica soporte de diálogo multi-turno, heredado de la plantilla de chat de Granite 4.0.
- Razonamiento y generación de texto general: capacidades propias del modelo base Granite 4.0 1B, sin que la derivación documente mejoras específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta derivación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no documenta los idiomas cubiertos.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el modelo es de texto y no se mencionan extensiones multimodales.

## Casos de uso

- Despliegue en FPGA y hardware embebido: el autor declara explícitamente que el uso previsto es un experimento de despliegue en FPGA; el formato Q4_0 puro y el tamaño de 0,92 GB facilitan la carga en memoria de dispositivos con recursos restringidos.
- Prototipado de asistentes conversacionales ligeros: gracias a su tamaño de 1,63 mil millones de parámetros y al tag `conversational`, puede ejecutarse en CPU o en GPU de gama baja para validar flujos de chat antes de migrar a modelos mayores.
- Pruebas de cuantización y pipelines de conversión GGUF: sirve como caso de referencia para estudiar el efecto de una cuantización Q4_0 pura frente a esquemas mixtos, comparando la calidad reportada por el autor con la del modelo base.
- Investigación sobre interpolación de pesos: el pipeline de mezcla 60/40 entre pesos entrenados y originales es reproducible y puede utilizarse como base para experimentos de model merging.
- Evaluación de derivaciones con licencia permisiva: al conservar Apache 2.0, el modelo puede integrarse en productos comerciales internos sin las restricciones de licencias copyleft, siempre que se cumplan las condiciones de atribución.
- Docencia y experimentación académica: su reducido tamaño permite entrenar, ajustar y evaluar variantes en equipos de laboratorio sin acceso a clústeres de GPU de gran escala.

## Benchmarks y rendimiento

El autor reporta únicamente métricas internas de calidad, no benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor | Conjunto |
|---|---|---|
| Calidad ponderada | 81,88% | Confirmación independiente bloqueada de 704 ítems |
| Calidad ponderada | 86,92% | Benchmark público de CPU de 50 ítems |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones del autor sobre conjuntos propios y no son directamente comparables con las de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_0 ocupa 921.998.688 bytes (aproximadamente 0,86 GiB); con overhead de contexto y runtime, se estima un consumo de entre 1,2 y 1,5 GiB, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3050, RTX 4060) debería poder cargar el modelo; también es viable en CPU.
- ¿Cabe en GPU consumer? Sí, con margen amplio, dado el tamaño del archivo.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo Hugging Face. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían conversión.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| samkslin/granite-4.0-1b-soc-finetuned | 1,63 B | no disponible | Apache 2.0 | GGUF Q4_0 | Derivación con SFT e interpolación; métricas internas del autor |
| ibm-granite/granite-4.0-1b | 1,63 B (aprox.) | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base oficial de IBM; referencia para comparar la derivación |
| Qwen2.5-1.5B | 1,54 B | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamaño similar con contexto documentado |
| Llama 3.2 1B | 1,24 B | 131.072 tokens (según documentación pública de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con licencia no Apache |

La comparación con Qwen2.5-1.5B y Llama 3.2 1B se ofrece como referencia de categoría; no se dispone de evaluaciones cruzadas entre estos modelos y la derivación de samkslin.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base, arrastra los sesgos de los datos de entrenamiento de IBM Granite 4.0, no evaluados en esta derivación.
- Riesgo de alucinación: presente como en cualquier modelo de 1,63 mil millones de parámetros; el ajuste fino sobre 25.000 muestras no elimina este comportamiento y las métricas del autor no lo miden.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto efectiva ni los idiomas soportados; no debe asumirse un rendimiento multilingüe sin evaluación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige conservar el aviso de licencia y la atribución a IBM y al equipo Granite; conviene revisar la model card upstream para condiciones adicionales.
- Caveat para producción: las métricas reportadas (81,88% y 86,92%) proceden de conjuntos propios del autor y de un benchmark de 50 ítems, por lo que su validez estadística es limitada; no se han publicado evaluaciones independientes.
- Formato: al distribuirse solo como GGUF Q4_0, no es directamente compatible con frameworks que requieren safetensors (por ejemplo, entrenamiento con Transformers); sería necesario reconvertir o usar el modelo base.
- Uso previsto declarado: experimento de despliegue en FPGA; no hay evidencia de validación en cargas de producción reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samkslin/granite-4.0-1b-soc-finetuned
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-4.0-1b
- Model card upstream fijada (revisión 6a7381ba): https://huggingface.co/ibm-granite/granite-4.0-1b/blob/6a7381ba1f54d684ff508d991aeb7dc580157103/README.md
- Repositorio de llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (runtime GGUF): https://ollama.com
