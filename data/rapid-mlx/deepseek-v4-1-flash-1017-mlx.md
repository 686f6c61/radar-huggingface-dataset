# rapid-mlx/DeepSeek-V4.1-Flash-1017-MLX

## Resumen

DeepSeek-V4.1-Flash-1017-MLX es una cuantización mixta en formato MLX del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario rapid-mlx. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión reducida diseñada específicamente para ejecutarse en un único Mac con Apple Silicon y 256 GB de memoria unificada, mediante el runtime Rapid-MLX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 269.890.216.304 parámetros totales (unos 270 mil millones), organizado en 40 capas con 40 x 384 expertos enrutados.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de ~270B en hardware de consumo de gama alta (Mac Studio o MacBook Pro con 256 GB), algo impensable hace unos años. El autor emplea GPTQ (cuantización con compensación de error guiada por datos de calibración) en lugar del redondeo al más cercano, lo que reduce la divergencia KL media entre un 35% y un 44% y mejora la coincidencia top-1 entre 3,5 y 5,9 puntos respecto a la versión anterior (v1). La licencia es MIT, lo que facilita su uso comercial, aunque las limitaciones del runtime actual (solo decodificación greedy, sin tool calling, contexto de entrada limitado a 8.192 tokens) condicionan su aplicabilidad en producción.

El modelo se distribuye en safetensors con un tamaño de repositorio de 542,6 GB, de los cuales 338,8 GB corresponden a la descarga total y el resto a tablas Engram que residen en SSD. La arquitectura subyacente, DeepSeek-V4.1-Flash, incorpora mecanismos como atención lineal, indexador, compresor y tablas Engram (lookup tables) que el autor preserva en la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, indexador, compresor y tablas Engram; 40 capas, 40 x 384 expertos enrutados |
| Parametros totales | 269.890.216.304 (~270B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el runtime limita la entrada a 8.192 tokens de prompt y la salida a 4.096 tokens por petición |
| Tipos de cuantizacion | Mixta: 2-bit (expertos enrutados gate/up, salvo capas 15 y 35-39 en 3-bit), 3-bit (expertos down en todas las capas), 4-bit (atención y expertos compartidos, salvo capas 6, 14-18, 26 y 39 en 8-bit), 8-bit (indexador, compresor, salida de atención A), BF16 (embeddings, LM head, router), 4-bit (tablas Engram, grupo 32, en SSD), 8-bit denso y 4-bit expertos (cabeza draft DSpark) |
| Idiomas soportados | no disponible en la model card; la calibración cubrió 20 idiomas, incluidos de bajos recursos |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 40 capas y 40 x 384 expertos enrutados. La arquitectura incorpora componentes específicos de la familia DeepSeek-V4.1: atención lineal, un indexador, un compresor y tablas Engram (lookup tables) en las capas 1 y 14. Esta conversión MLX no elimina ningún experto: se mantienen los 40 x 384 expertos enrutados. La cuantización se aplica capa por capa con GPTQ, calibrada sobre 36 slices de 40.960 tokens cada uno (en total, 36 x 40.960 tokens), cubriendo chat, código, matemáticas, transcripciones de tool calls, sesiones de terminal agénticas, dominios profesionales (derecho, medicina, finanzas, ciencia) y 20 idiomas, incluidos de bajos recursos. Los Hessianos de los expertos enrutados se ponderan por el peso del router. Las tablas Engram se mantienen en 4-bit con redondeo al más cercano (igual que v1) y residen en SSD.

La innovación técnica principal de esta build es el uso de GPTQ en lugar de redondeo al más cercano, con compensación de error capa a capa: cada capa se cuantiza sobre las salidas de las capas ya cuantizadas, de modo que las capas posteriores corrigen el error de las anteriores. Además, se escanearon las sensibilidades de las 40 capas para asignar anchos de bit: las ocho capas más sensibles conservan atención y expertos compartidos en 8-bit, y las capas tardías reciben proyecciones gate/up en 3-bit dentro de un presupuesto de 216 GB residentes. El runtime Rapid-MLX incorpora decodificación especulativa con un draft DSpark (4-bit en expertos, 8-bit denso). No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en modo decodificación greedy (temperatura 0); el runtime rechaza el parámetro `seed`.
- Razonamiento y matemáticas: la calibración incluyó dominios de matemáticas y ciencia, y la evaluación por dominio muestra KL de 0,063 en matemáticas para v2.
- Generación de código: KL de 0,055 en el dominio de código para v2, con calibración específica en code.
- Soporte multilingüe: la calibración cubrió 20 idiomas, incluidos de bajos recursos; no se especifica la lista exacta de idiomas soportados.
- Tool calling / function calling: no soportado por esta línea de serving (el runtime lo indica como no disponible aún).
- Razonamiento multi-paso y agentes: la calibración incluyó sesiones de terminal agénticas, pero el runtime actual no expone tool calling.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible; la entrada es solo texto.
- Contexto largo: el runtime limita la entrada a 8.192 tokens de prompt y la salida a 4.096 tokens por petición; el modelo base podría soportar más, pero no se especifica.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac de 256 GB: el modelo puede generar y explicar código en un entorno completamente offline, aprovechando la calibración específica en código (KL de 0,055) y la licencia MIT para uso comercial. Adecuado para equipos que no pueden enviar código a la nube.
- Análisis de documentos largos en un solo Mac: con hasta 8.192 tokens de prompt, se pueden procesar informes, contratos o artículos científicos y generar resúmenes o extracciones. La ventana es limitada, pero suficiente para documentos de extensión media.
- Generación de texto creativo y redacción técnica: decodificación greedy con salida de hasta 4.096 tokens, útil para borradores de documentación, artículos o guiones donde se prioriza la coherencia sobre la diversidad.
- Investigación en cuantización y eficiencia: este build sirve como caso de estudio para evaluar GPTQ mixto en modelos MoE de gran tamaño, con métricas de KL y coincidencia top-1 publicadas por dominio.
- Evaluación de modelos en hardware Apple Silicon: permite a investigadores comparar el comportamiento de un modelo de ~270B cuantizado contra la referencia de precisión completa sin necesidad de clústeres de GPU.
- Procesamiento por lotes offline de textos multilingües: la calibración cubrió 20 idiomas, por lo que puede emplearse para tareas de clasificación, extracción o traducción aproximada en entornos sin conexión, siempre que se respete el límite de 8.192 tokens de entrada.
- Docencia y demostraciones: al ejecutarse en un único Mac, facilita demostraciones en vivo de un modelo de gran escala sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan esta build (v2) con la versión anterior (v1) frente al modelo de referencia de precisión completa, usando divergencia KL de siguiente token y coincidencia top-1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Ruler | Tokens | Build | KL media (nats) | KL p99 | Coincidencia top-1 |
|---|---|---|---|---|---|
| 38 slices held-out x 512 | 19.456 | v1 (redondeo al más cercano) | 0,439 | 4,17 | 79,2% |
| | | v2 (esta build) | 0,260 | 3,30 | 85,1% |
| WikiText-2 test, 24 x 1.100 | 26.400 | v1 | 0,444 | 4,44 | 78,6% |
| | | v2 | 0,288 | 3,26 | 83,2% |
| Contexto largo, 2 x 17.000 | 34.000 | v1 | 0,269 | 4,49 | 90,5% |
| | | v2 | 0,150 | 3,29 | 94,0% |

KL por dominio en los slices held-out (v1 -> v2): código 0,128 -> 0,055; matemáticas 0,179 -> 0,063; terminal agéntica 0,156 -> (dato truncado en la información disponible). La build v2 mejora en los 38 slices held-out. Para los rulers de WikiText y contexto largo, la KL se calcula sobre los top-128 tokens de la referencia más un bucket de cola, lo que subestima ligeramente la KL de vocabulario completo; la coincidencia top-1 es exacta.

## Requisitos de hardware

- Memoria unificada: 256 GB en un Mac con Apple Silicon (el servidor se niega a arrancar por debajo de ese umbral).
- Disco libre: ~340 GB (las tablas Engram se leen del SSD bajo demanda).
- Residente en RAM: ~215,8 GB de pesos, más 122,9 GB de tablas Engram en 4-bit que permanecen en SSD. La descarga total es de 338,8 GB.
- GPU recomendadas: Apple Silicon de gama alta con 256 GB de memoria unificada (Mac Studio M3 Ultra o similar); no se especifican modelos de GPU NVIDIA porque el formato es MLX.
- ¿Cabe en GPU de consumo? Solo en configuraciones de Apple Silicon con 256 GB; no cabe en RTX 4090 (24 GB) ni en A100 (80 GB) en esta cuantización.
- Opciones de despliegue: Rapid-MLX 0.16.6 o superior (se recomienda 0.16.7, hasta ~1,9x más rápido en decodificación), que expone un servidor compatible con OpenAI en `http://127.0.0.1:8000/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa de velocidad de decodificación de 0.16.7 frente a 0.16.6 (hasta ~1,9x).

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos de la misma categoría en la información proporcionada. La model card solo compara esta build con su versión anterior (v1) y con el modelo de referencia de precisión completa. Se indica "no disponible" para una comparativa con alternativas como otros modelos MoE de ~270B o cuantizaciones comunitarias de 2-bit en MLX, aunque se menciona una "community 2-bit MLX quant" sin ofrecer sus cifras en el texto disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-MLX (esta build) | ~270B | no disponible (runtime: 8.192 entrada / 4.096 salida) | MIT | safetensors MLX | Hugging Face (rapid-mlx) |
| DeepSeek-V4.1-Flash-1017 (base) | ~270B | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| Otras cuantizaciones MLX 2-bit | no disponible | no disponible | no disponible | MLX | comunidad |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser una cuantización, puede amplificar sesgos presentes en el modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización agresiva (2-bit en expertos enrutados) puede incrementar la divergencia respecto a la referencia, con una KL media de 0,260 nats en los slices held-out.
- Limitaciones de contexto e idioma: el runtime limita la entrada a 8.192 tokens y la salida a 4.096 tokens por petición; no se especifica la lista exacta de idiomas soportados, aunque la calibración cubrió 20.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base puede tener sus propias condiciones; se recomienda verificar la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1017.
- Caveats para producción: solo decodificación greedy (temperatura 0), sin soporte de `seed`, sin tool calling, sin visión ni audio, y requiere 256 GB de memoria unificada y ~340 GB de disco. El servidor rechaza arrancar por debajo del umbral de memoria.
- La calidad se midió contra la referencia de precisión completa, no contra benchmarks estándar; no hay datos de MMLU, HumanEval o GSM8K para esta build.
- Las tablas Engram en SSD introducen dependencia de la velocidad del disco; el rendimiento puede degradarse si el SSD es lento.

## Enlaces

- Hugging Face: https://huggingface.co/rapid-mlx/DeepSeek-V4.1-Flash-1017-MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio Rapid-MLX: https://github.com/raullenchai/Rapid-MLX
- Instalador Rapid-MLX: https://rapidmlx.com/install.sh
- Paper, blog o demo: no disponible en la información proporcionada.
