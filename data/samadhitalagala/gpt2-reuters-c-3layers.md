# samadhitalagala/gpt2-reuters-C-3layers

## Resumen

gpt2-reuters-C-3layers es un modelo de lenguaje causal de estilo GPT-2 entrenado desde inicialización aleatoria (sin pesos preentrenados) por el usuario samadhitalagala sobre el conjunto de datos de artículos de Reuters. Se trata de un trabajo académico correspondiente a la asignación CS4681 Assignment 02, cuyo objetivo es demostrar el proceso completo de entrenamiento de un transformer decoder desde cero sobre un corpus especializado de noticias en inglés.

El modelo es deliberadamente pequeño: 36.213.248 parámetros, 3 capas, 8 cabezas de atención y una dimensión de embedding de 512, con una longitud de contexto de solo 256 tokens. Utiliza un tokenizador propio derivado del corpus Reuters (`ingeniumacademy/gpt2-reuters-tokenizer`). Su relevancia es fundamentalmente didáctica y de investigación: sirve como referencia reproducible de entrenamiento desde cero y como modelo ligero para generación de texto en dominio periodístico.

No debe confundirse con un modelo de propósito general: su ventana de contexto, tamaño y naturaleza de entrenamiento lo limitan a tareas acotadas de generación de texto en inglés dentro del dominio de noticias. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo GPT-2 |
| Parametros totales | 36.213.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones publicadas no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Capas / cabezas / dimension de embedding | 3 / 8 / 512 |
| Tokenizador | ingeniumacademy/gpt2-reuters-tokenizer |
| Dataset de entrenamiento | ingeniumacademy/reuters_articles |
| Epocas | 5 |
| Learning rate | 0,0005 (cosine, 5% warmup) |
| Batch size | 32 |
| Tiempo de entrenamiento | 15,1 minutos |
| Perdida de validacion (ppl) | 4,281 (72,3) |
| Perdida de test (ppl) | 4,075 (58,9) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder causal de estilo GPT-2 con 3 capas, 8 cabezas de atención y una dimensión de embedding de 512. Fue entrenado desde inicialización aleatoria, sin partir de pesos preentrenados, lo que lo distingue de los ajustes finos habituales sobre GPT-2. El corpus de entrenamiento es el conjunto de artículos de Reuters (`ingeniumacademy/reuters_articles`), usando título y cuerpo, tokenizado con el tokenizador específico `ingeniumacademy/gpt2-reuters-tokenizer`.

El entrenamiento se realizó durante 5 épocas con un learning rate de 0,0005 y un scheduler cosine con 5% de warmup, batch size de 32 y una duración total de 15,1 minutos, lo que sugiere un uso de hardware modesto (probablemente una única GPU consumer o una GPU en la nube de gama media). No se menciona el uso de RLHF, DPO ni técnicas de alineación; es un modelo puramente de modelado de lenguaje autorregresivo. La pérdida final de validación fue 4,281 (perplejidad 72,3) y la de test 4,075 (perplejidad 58,9), valores consistentes con un modelo pequeño entrenado sobre un corpus limitado y especializado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autorregresiva en inglés, limitada a secuencias de hasta 256 tokens.
- Generación de texto en el dominio de noticias y artículos periodísticos (Reuters), que es el corpus de entrenamiento.
- Continuación de texto y finalización de frases o párrafos cortos.
- Modelado de lenguaje causal: puede usarse para calcular probabilidades de secuencias y para evaluación de perplejidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés; no se reportan capacidades en otros idiomas.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Experimentación académica y docencia: sirve como ejemplo reproducible de entrenamiento de un transformer desde cero, con hiperparámetros y resultados documentados, útil en cursos de aprendizaje automático.
- Generación de titulares o párrafos breves en dominio periodístico: dado su entrenamiento sobre Reuters, puede generar fragmentos de noticias cortos (hasta 256 tokens) con estilo similar al corpus.
- Evaluación comparativa de tokenizadores: al usar un tokenizador propio del corpus, permite estudiar el impacto del tokenizador en la perplejidad y la generación en dominios especializados.
- Prototipado rápido en local: con 36 millones de parámetros y pesos safetensors de 0,4 GB, puede ejecutarse en CPU o en GPU consumer para pruebas de concepto sin infraestructura dedicada.
- Generación de datos sintéticos de bajo coste en dominio noticias: puede producir texto de relleno o ejemplos para pipelines de preprocesamiento, siempre con revisión humana por su limitada calidad.
- Investigación sobre modelos pequeños y eficiencia: permite estudiar el equilibrio entre tamaño, contexto y perplejidad en un régimen de recursos muy reducidos.
- Baseline para ajuste fino posterior: puede servir como punto de partida para experimentos de ajuste en dominios periodísticos específicos, aunque su contexto de 256 tokens limita su aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son las pérdidas de validación y test del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 4,281 |
| Perplejidad de validacion | 72,3 |
| Perdida de test | 4,075 |
| Perplejidad de test | 58,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (36 millones de parámetros en fp32 ocupan aproximadamente 145 MB; en fp16, unos 72 MB), más el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; incluso en Raspberry Pi o entornos CPU-only con llama.cpp.
- Opciones de despliegue: transformers (PyTorch), llama.cpp (previa conversión a GGUF), Ollama (previa conversión), o cualquier runtime compatible con safetensors y arquitectura GPT-2.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia por token debería ser de milisegundos en GPU y decenas de milisegundos en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2-reuters-C-3layers | 36,2 M | 256 | No disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face, OpenAI |
| DistilGPT-2 | 82 M | 1024 | Apache 2.0 | Hugging Face |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face |

La comparación con GPT-2 small y DistilGPT-2 es la más directa por categoría (modelos GPT-2 de pequeño tamaño). El modelo de este análisis es aproximadamente 3,4 veces más pequeño que GPT-2 small y 2,3 veces más pequeño que DistilGPT-2, con un contexto cuatro veces menor (256 frente a 1024). No se dispone de datos de benchmarks comparativos que permitan evaluar su rendimiento relativo frente a estas alternativas; la perplejidad reportada (58,9 en test) no es directamente comparable porque el corpus y el tokenizador difieren.

## Limitaciones y advertencias

- Modelo entrenado desde cero sobre un corpus único y especializado (Reuters); su conocimiento del mundo y su vocabulario fuera de ese dominio son muy limitados.
- Ventana de contexto de solo 256 tokens, insuficiente para tareas que requieran contexto largo, documentos extensos o conversaciones multi-turno.
- Alta probabilidad de alucinación y de generar texto incoherente o repetitivo, especialmente fuera del dominio de noticias.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución; es necesario contactar con el autor antes de usarlo en producción.
- Sesgos potenciales heredados del corpus Reuters (sesgos editoriales, geográficos y temáticos del medio), no documentados ni mitigados.
- Modelo académico con fines didácticos; no ha pasado por procesos de alineación (RLHF/DPO) ni de evaluación de seguridad.
- No recomendado para aplicaciones en producción que requieran fiabilidad, precisión factual o cumplimiento normativo.
- El tokenizador es específico del corpus, lo que puede dificultar la interoperabilidad con otros modelos y herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samadhitalagala/gpt2-reuters-C-3layers
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Log de entrenamiento: `results.json` (incluido en el repositorio del modelo)
