# NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-high-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-PDI-high-SOURCE es un checkpoint de investigacion obtenido mediante ajuste fino supervisado completo (SFT) de `meta-llama/Llama-3.1-8B-Instruct`. Lo publica un autor no identificado en el Hub (organizacion "NOTKNOWN") y forma parte de un conjunto de variantes orientadas a estudiar la dimension PDI (Power Distance Index, indice de distancia al poder) del marco de valores culturales de Hofstede. La etiqueta "high" identifica la condicion de entrenamiento, no una garantia de comportamiento ni una puntuacion concreta.

El modelo conserva la arquitectura del Llama 3.1 8B Instruct original (transformer denso de 8.030.261.248 parametros) y se distribuye en formato safetensors con libreria transformers, compatible con text-generation-inference y endpoints. El entrenamiento emplea el dataset `sidicity/cultural-value-models` (8.500 ejemplos, tres epocas) y una funcion de perdida que cubre la respuesta del asistente y el token de fin de turno.

Su relevancia es acotada: se trata de un artefacto de investigacion con 40 descargas y 0 likes, pensado para analizar sesgos culturales en modelos de lenguaje, no para despliegue en produccion. El propio autor advierte que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens, pero este checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se declaran versiones GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a16976918f6564b8830bc894c89659) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` y aplica un ajuste fino supervisado completo (full supervised fine-tuning), es decir, se actualizan todos los parametros del transformer denso de 8,03 B. No se introduce ninguna modificacion arquitectonica: no hay mezcla de expertos, ni atencion lineal, ni decodificacion especulativa propia del checkpoint.

El entrenamiento utiliza 8.500 ejemplos del dataset `sidicity/cultural-value-models` durante tres epocas. La perdida se calcula sobre la respuesta del asistente y el token de fin de turno, lo que indica un formato conversacional estandar. El mensaje de sistema empleado durante el entrenamiento es "You are a helpful assistant." No se documentan fases de RLHF, DPO ni otros metodos de alineacion adicionales, ni se especifica el numero total de tokens de entrenamiento. La condicion "high_pdi" define el etiquetado experimental del checkpoint.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones generales, segun las capacidades del modelo base.
- Generacion de codigo y matematicas, en la medida en que el modelo base las soporta; el checkpoint no documenta evaluaciones propias.
- Soporte multilingue: no disponible en la informacion proporcionada (el modelo base Llama 3.1 declara soporte oficial en ocho idiomas, pero este checkpoint no lo especifica).
- Tool calling y function calling: no documentado para este checkpoint; el modelo base Llama 3.1 8B Instruct si lo soporta.
- Modo de razonamiento con etiquetas think: no disponible; no se menciona en la model card.
- Capacidades de vision o audio: no disponibles; es un modelo solo de texto.
- Uso como objeto de estudio de sesgos culturales en la dimension PDI de Hofstede.

## Casos de uso

- Investigacion sobre sesgos culturales: el checkpoint permite comparar respuestas entre condiciones "high" y "low" de PDI para medir si el ajuste fino desplaza el comportamiento del modelo en escenarios de jerarquia y autoridad.
- Analisis de robustez de alineacion: sirve para evaluar si un SFT con 8.500 ejemplos y tres epocas altera de forma medible las respuestas del modelo base en tareas de instruccion general.
- Auditoria de modelos: util para equipos que estudian como los datos de ajuste fino pueden introducir sesgos culturales sistematicos antes de desplegar modelos derivados.
- Experimentos academicos reproducibles: el commit del modelo base y la revision del dataset estan fijados, lo que facilita la replicacion del entrenamiento en entornos de investigacion.
- Generacion de texto controlada en laboratorio: puede emplearse como linea base en estudios comparativos entre variantes del mismo modelo base con distintas condiciones de entrenamiento.
- Evaluacion de riesgos de estigmatizacion: permite documentar casos en los que un modelo ajustado con etiquetas culturales produce generalizaciones inadecuadas sobre grupos, como advertencia para futuros desarrollos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16 GB solo para pesos, mas memoria para el contexto y el estado de la KV cache; en la practica se recomienda al menos 20-24 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 8-9 GB para pesos, con overhead adicional.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 4,5-5,5 GB para pesos, con overhead adicional.
- GPU recomendadas para precision completa: A100 40 GB, H100 80 GB o L40S; tambien funciona en RTX 4090 (24 GB) con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060, siempre que se genere una version cuantizada (no se publican pesos GGUF en el repositorio).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta tgi), endpoints compatibles; llama.cpp, Ollama o vLLM requeririan convertir o cuantizar los pesos, ya que el repositorio solo contiene safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-PDI-high-SOURCE | 8,03 B | No disponible (base: 128.000 tokens) | Sin benchmarks publicados | llama3.1 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Benchmarks publicados por Meta | llama3.1 | Hugging Face, ampliamente usado |
| Otras variantes Hofstede del mismo autor | No disponible | No disponible | Sin benchmarks publicados | llama3.1 (presumiblemente) | No confirmado en la informacion proporcionada |

El unico comparable directo con datos verificables es el modelo base `meta-llama/Llama-3.1-8B-Instruct`, del que este checkpoint hereda arquitectura, tamano y licencia. No hay informacion sobre modelos comparables de la misma categoria (checkpoints de investigacion sobre valores culturales) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el checkpoint esta entrenado especificamente para una condicion de alta distancia al poder (PDI high), lo que puede inducir respuestas sesgadas hacia la jerarquia y la autoridad; el autor advierte explicitamente que no debe usarse para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinacion: no se documenta ningun proceso de alineacion adicional (RLHF/DPO) mas alla del SFT, por lo que el riesgo de alucinacion es al menos el del modelo base y potencialmente mayor tras el ajuste fino.
- Limitaciones de contexto e idioma: el checkpoint no declara longitud de contexto ni idiomas soportados; no se garantiza el soporte multilingue del modelo base.
- Restricciones de licencia: la licencia llama3.1 impone terminos de uso (LICENSE, Notice y USE_POLICY.md del repositorio); el uso comercial esta sujeto a las condiciones de la licencia de Llama 3.1, que incluyen obligaciones de atribucion y politicas de uso aceptable.
- Caveat para produccion: es un checkpoint de investigacion, no un modelo listo para produccion; la etiqueta "high_pdi" identifica una condicion de entrenamiento y no garantiza un comportamiento o puntuacion concretos.
- Repositorio de autor no identificado ("NOTKNOWN") y con muy baja adopcion (40 descargas, 0 likes), lo que reduce la confianza en su mantenimiento y soporte.
- No se publican pesos cuantizados ni resultados de evaluacion, lo que complica la validacion previa a cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-high-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Politica de uso (USE_POLICY.md): referenciada en la model card, no se proporciona URL directa en la informacion disponible.
