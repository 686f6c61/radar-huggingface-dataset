# qhoenix/shchi-31b

## Resumen

shchi-31b es un modelo de lenguaje de 31.273.088.876 parámetros (31,3 mil millones) creado por el usuario qhoenix mediante la técnica de model soup: la media aritmética de los pesos de dos fine-tunes distintos del modelo karpo-decision-31B, que a su vez se construye sobre la arquitectura Gemma 4 31B-it. No hay entrenamiento adicional: cada tensor, incluido el readout lineal, se calcula como promedio al 50 % de los dos modelos padre, en float32 y almacenado en bfloat16. El modelo se presentó a la pista Generalist de REAX (subred 92 de Bittensor), ronda 2, lo que lo sitúa en el ecosistema de modelos de decisión evaluados de forma competitiva.

Su relevancia es acotada y muy específica: no es un modelo de propósito general entrenado desde cero, sino un experimento de fusión de pesos orientado a tareas de decisión y clasificación (decision-model), heredando la configuración, el tokenizer y la plantilla de chat del primer padre. Con solo 9 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de investigación más que de un modelo listo para producción. La licencia Apache-2.0 facilita su reutilización y estudio.

La información pública disponible es escasa: no se han publicado idiomas soportados, pipeline, benchmarks ni detalles sobre los datos de entrenamiento de los modelos padre. Esta ficha refleja únicamente lo que consta en la model card y en los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B-it), según la arquitectura del modelo base karpo-decision-31B |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), con readout.safetensors separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del karpo-decision-31B, descrito en su model card como basado en Gemma 4 31B-it, es decir, un transformer decoder-only de aproximadamente 31 mil millones de parámetros. No se dispone de detalles adicionales sobre número de capas, dimensión oculta, mecanismos de atención ni ventana de contexto efectiva, ya que la model card de shchi-31b no los reproduce y no se ha podido verificar la del modelo base.

El entrenamiento de shchi-31b es inexistente en sentido estricto: se trata de un model soup. Cada tensor de los dos padres (draven123/sn92-gen-r2-k6 en la revisión 35f2dafc y whynotBeTop/gemma4-31b-choice-ft en la revisión 772b5276) se promedia con peso 0,5 en float32 y se guarda en bfloat16. El readout lineal también se promedia. La configuración, el tokenizer y la plantilla de chat provienen del primer padre, y el modelo se ejecuta en el entorno de karpo-decision-31B. No consta RLHF, DPO ni ningún otro ajuste posterior; la única "innovación" es la propia técnica de fusión, que busca combinar dos especializaciones sin coste de entrenamiento adicional. El autor indica que es un soup "más simple" que su hermano borscht-31b.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de la base Gemma 4 31B-it a través de los padres.
- Modelo orientado a decisión (decision-model): la línea karpo-decision-31B y los fine-tunes padres están diseñados para tareas de elección/clasificación, no solo generación libre.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Plantilla de chat incluida, heredada del primer padre, lo que permite uso conversacional si el padre la soporta.

## Casos de uso

- Evaluación comparativa en REAX (Bittensor subnet 92): el modelo está pensado para presentarse a la pista Generalist; un investigador puede reproducir la submission y comparar el soup frente a cada padre por separado para medir el efecto de la fusión.
- Investigación sobre model soups: sirve como caso controlado de promedio de pesos al 50 % con readout incluido, útil para estudiar cómo afecta la fusión a la calibración y a la estabilidad de las decisiones.
- Tareas de decisión y clasificación en pipelines internos: al heredar la orientación decision-model, puede emplearse como clasificador o selector de opciones en entornos donde se controle el formato de entrada.
- Base para fine-tuning posterior: al ser Apache-2.0 y safetensors, se puede partir de él para ajustar con LoRA en dominios concretos sin partir de cero.
- Experimentos de destilación o cuantización: su tamaño de 31 B y su formato bf16 lo hacen candidato para probar cuantizaciones propias y medir la degradación respecto al original.
- Estudio de linaje de modelos: el archivo reax-lineage.json documenta la procedencia, lo que facilita auditorías de reproducibilidad en trabajos académicos sobre merging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 62 GB solo para pesos (31,3 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se necesitan 70-80 GB o más según contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 31-35 GB; en 4 bits, en torno a 16-18 GB, aunque no se publican artefactos cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPU de 24-48 GB con paralelismo de tensor. Una RTX 4090 (24 GB) no cabe en bf16; solo cabría con cuantización agresiva no oficial.
- Cabe en GPU de consumo: no en bf16; posiblemente en 4 bits en RTX 3090/4090 con herramientas de cuantización, sin garantías de calidad.
- Opciones de despliegue: vLLM, TGI o transformers con aceleración estándar, siempre que la arquitectura Gemma 4 esté soportada por la versión correspondiente; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shchi-31b (qhoenix) | 31,3 B | no disponible | Apache-2.0 | Hugging Face, 9 descargas | Model soup de dos fine-tunes de karpo-decision-31B |
| draven123/sn92-gen-r2-k6 (padre) | ~31 B | no disponible | no disponible | Hugging Face | Fine-tune de karpo-decision-31B, 50 % del soup |
| whynotBeTop/gemma4-31b-choice-ft (padre) | ~31 B | no disponible | no disponible | Hugging Face | Fine-tune de elección sobre Gemma 4 31B, 50 % del soup |
| karpo-decision-31B (base) | ~31 B | no disponible | no disponible | Hugging Face (MachinePulseAI) | Base común de los padres, arquitectura Gemma 4 31B-it |

No se dispone de datos de rendimiento comparado entre estas variantes; la comparación se limita a procedencia, tamaño y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Gemma 4 y de fine-tunes no auditados, pueden persistir sesgos de los datos originales sin que exista una evaluación publicada.
- Riesgo de alucinación: no cuantificado; un model soup sin entrenamiento adicional puede degradar la coherencia respecto a cada padre si las especializaciones son divergentes.
- Limitaciones de contexto e idioma: no se declara ventana de contexto ni lista de idiomas; no debe asumirse multilingüismo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y licenses/ del repositorio, así como las licencias de los modelos padre, que no se detallan.
- Caveat de producción: es un artefacto de competición con 9 descargas y sin benchmarks; no se recomienda su uso en producción sin una evaluación propia y sin verificar que la arquitectura Gemma 4 esté soportada por el runtime elegido.
- El promedio de pesos no garantiza que se conserven las capacidades de ambos padres; el efecto puede ser una media que no supere a ninguno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qhoenix/shchi-31b
- Padre 1: https://huggingface.co/draven123/sn92-gen-r2-k6
- Padre 2: https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
- Modelo base de los padres: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Linaje: archivo reax-lineage.json dentro del repositorio del modelo
- REAX (Bittensor subnet 92): no disponible como enlace verificado en la información proporcionada
