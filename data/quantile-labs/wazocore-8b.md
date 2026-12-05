# quantile-labs/WazoCore-8B

## Resumen

WazoCore-8B es un modelo de lenguaje de 8.153 millones de parámetros desarrollado por Quantile Labs, un laboratorio centrado en modelos de IA abiertos para África. Se trata de un ajuste fino (finetune) del modelo NCAIR1/N-ATLaS, que a su vez emplea la arquitectura Llama-3, orientado a la generación y traducción de texto en yoruba, hausa e igbo, además de inglés. Su propuesta central es resolver un problema de eficiencia: el tokenizador heredado de Llama-3 está entrenado predominantemente en inglés y consume aproximadamente 2,9 tokens por palabra en yoruba frente a 1,3 en inglés, lo que encarece y ralentiza cada petición en lenguas nigerianas.

Para ello, WazoCore amplía el vocabulario del modelo base de 128.256 a 143.256 tokens, añadiendo 15.000 tokens nuevos para las tres lenguas, manteniendo intactos en identificador y embedding los tokens originales. El resultado es una reducción de aproximadamente un tercio en el número de tokens necesarios, lo que se traduce en una generación entre 1,6 y 1,7 veces más rápida en hardware de consumo según las mediciones del autor. La versión publicada, etiquetada como v13, sustituye a la v6 y recupera buena parte del razonamiento matemático que se había degradado durante la adaptación del vocabulario.

El modelo se distribuye en formato BF16 safetensors y en cuantización GGUF Q4_K_M, y es compatible como reemplazo directo en Transformers, llama.cpp, LM Studio y pilas compatibles con la API de OpenAI. Está pensado para despliegue local u on-premise en máquinas con 8 GB de memoria o más, y su licencia es la N-ATLaS Open-Source Research and Innovation License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Llama-3 (LlamaForCausalLM) |
| Parametros totales | 8.153.141.248 (8,15 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (máximo declarado en el fichero GGUF) |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Yoruba (yo), hausa (ha), igbo (ig) e inglés (en) |
| Licencia | N-ATLaS Open-Source Research and Innovation License |
| Formato de pesos | safetensors (BF16, 16,3 GB) y GGUF (Q4_K_M, 5,0 GB) |
| Vocabulario | 143.256 tokens (128.256 del base + 15.000 nuevos) |
| Modelo base | NCAIR1/N-ATLaS |
| Tamano del repositorio | 21,3 GB |
| Libreria | transformers, llama.cpp |

## Arquitectura y entrenamiento

WazoCore-8B conserva la arquitectura del modelo base N-ATLaS, un transformer decoder-only de tipo Llama-3 con 8.000 millones de parámetros. La intervención principal es una expansión de vocabulario: se añaden 15.000 tokens para yoruba, hausa e igbo, manteniendo sin cambios en identificador y embedding los 128.256 tokens originales del tokenizador de Llama-3. Esto permite que el modelo siga siendo un checkpoint estándar de LlamaForCausalLM y que el tokenizador aplique normalización Unicode NFC de forma automática, lo que corrige el problema de entradas Unicode descompuestas que afectaba a la versión v6.

El ajuste se realizó sobre el modelo base con datos que incluyen los conjuntos google/smol y openai/gsm8k, según los metadatos del repositorio. La model card no detalla el volumen total de tokens de entrenamiento ni la composición exacta del dataset, ni confirma el uso de RLHF o DPO. La innovación técnica destacable no es arquitectónica sino de tokenización: al reducir el número de tokens por palabra (de 2,87 a 1,91 en yoruba, de 2,12 a 1,34 en hausa y de 2,53 a 1,56 en igbo), se acorta la secuencia generada y, con ello, la latencia y el consumo de contexto, sin alterar el throughput por token, que el autor indica equivalente entre ambos modelos.

## Capacidades

- Generación de texto conversacional en yoruba, hausa, igbo e inglés, con plantilla de chat aplicable mediante `apply_chat_template`.
- Traducción bidireccional entre inglés y las tres lenguas nigerianas, con calidad medida mediante chrF++.
- Razonamiento matemático básico, evaluado en AfriMGSM, con precisión cercana a la del modelo base tras la recuperación lograda en la v13.
- Inferencia en lenguaje natural, evaluada en AfriXNLI, aunque con una ligera pérdida respecto al base.
- Tokenización eficiente de las tres lenguas, con normalización NFC automática de entradas Unicode descompuestas.
- Compatibilidad con tool calling y function calling a través de pilas compatibles con la API de OpenAI (llama-server), aunque la model card no documenta un formato específico de herramientas.
- Despliegue offline en hardware de consumo, incluido en máquinas con 8 GB de memoria o más.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Traducción de documentación sanitaria y administrativa: el modelo traduce frases del inglés a hausa, yoruba o igbo con una reducción de tokens de aproximadamente un tercio, lo que abarata el procesamiento por lotes de grandes volúmenes de texto en entornos con recursos limitados.
- Atención al cliente en lenguas nigerianas: puede gestionar conversaciones multi-turno en yoruba, hausa e igbo con una ventana de contexto de hasta 131.072 tokens, adecuada para historiales largos de soporte, y desplegarse on-premise para cumplir requisitos de residencia de datos.
- Asistentes locales sin conexión: al ejecutarse en llama.cpp o LM Studio sobre equipos con 8 GB de memoria, sirve para aplicaciones de campo en zonas con conectividad limitada, como orientación agrícola o educativa en lengua local.
- Generación de contenido editorial y educativo: redacción y adaptación de materiales en las tres lenguas con una velocidad de generación entre 1,6 y 1,7 veces superior a la del modelo base en CPU de portátil, lo que mejora la experiencia en herramientas interactivas.
- Sustitución directa en pilas existentes: al ser un checkpoint LlamaForCausalLM y ofrecer endpoint compatible con OpenAI, puede reemplazar al modelo base en servicios ya desplegados con vLLM, TGI o llama-server sin reescribir la integración.
- Procesamiento de corpus multilingües: la tokenización más compacta reduce el coste de indexar y analizar grandes colecciones de texto en yoruba, hausa e igbo, por ejemplo para búsqueda o clasificación documental.
- Evaluación lingüística y anotación asistida: útil para tareas de inferencia en lenguaje natural y razonamiento aritmético sencillo en las tres lenguas, con rendimiento medido en AfriXNLI y AfriMGSM.

## Benchmarks y rendimiento

Los datos publicados comparan WazoCore con el modelo base N-ATLaS. Los intervalos son intervalos de confianza bootstrap pareados al 95 %.

| Metrica (WazoCore vs base) | Yoruba | Hausa | Igbo |
|---|---|---|---|
| Tokens por palabra | 2,87 → 1,91 | 2,12 → 1,34 | 2,53 → 1,56 |
| Aceleración de generación (palabras/s), CPU de portátil | 1,63× | 1,61× | 1,72× |
| ΔchrF++, inglés → X, Q4_K_M | +3,4 (+2,2, +4,6) | −0,6 (−1,4, +0,3) | +0,1 (−1,3, +1,3) |
| ΔchrF++, inglés → X, held-out | +2,2 (+1,6, +2,8) | −0,4 (−0,9, 0,0) | +0,1 (−0,5, +0,7) |
| ΔchrF++, X → inglés, held-out | +0,2 (−0,4, +0,7) | −0,1 (−0,5, +0,4) | +0,9 (+0,5, +1,4) |
| Precisión AfriMGSM (WazoCore / base) | 37,2 / 33,6 | 40,4 / 38,8 | 25,6 / 28,0 |
| Precisión AfriXNLI (WazoCore / base) | 52,3 / 57,7 | 54,2 / 57,5 | 53,0 / 58,8 |

Las mediciones de velocidad se realizaron con llama.cpp build 9430, cuantización Q4_K_M sobre CPU Apple M4, con 20 prompts por lengua, pareados e intercalados, usando la versión v6, que comparte tokenizador y eficiencia de tokens con la v13. La traducción se evaluó con 250 frases de NTREX-128 por lengua. No se han publicado resultados de benchmarks estándar como MMLU o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,3 GB en BF16 para los pesos; alrededor de 5,0 GB en Q4_K_M, más memoria para el contexto KV.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16-24 GB (RTX 4090, A100 40 GB, L40S) permite BF16 con contexto moderado; una GPU de 8-12 GB puede ejecutar Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M con tarjetas de 8 GB o más; el autor indica ejecución offline en máquinas con 8 GB de memoria o más.
- Opciones de despliegue: Transformers (con accelerate), llama.cpp, llama-server, LM Studio y pilas compatibles con la API de OpenAI; el autor menciona compatibilidad con text-generation-inference en los metadatos.
- Latencia y throughput: el autor reporta una aceleración de 1,63× a 1,72× en palabras por segundo en CPU Apple M4 con Q4_K_M, atribuible íntegramente a secuencias de tokens más cortas, ya que el throughput por token es equivalente al del modelo base.
- Nota de configuración: en llama-server debe fijarse el contexto con `-c`, pues de lo contrario se reserva memoria para los 131.072 tokens máximos declarados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WazoCore-8B | 8,15 B | 131.072 | yo, ha, ig, en | N-ATLaS Open-Source Research and Innovation License | HF, GGUF, llama.cpp |
| NCAIR1/N-ATLaS (base) | 8 B (Llama-3) | no disponible en la informacion | yo, ha, ig, en | no disponible | HF |
| Llama-3 8B | 8 B | 8.192 (versión original) | principalmente inglés | Llama 3 Community License | HF, múltiples runtimes |

La comparación directa con el modelo base es la más relevante: WazoCore mantiene el tamaño y añade eficiencia de tokenización y mejoras de traducción en yoruba, a costa de una ligera pérdida en AfriXNLI en las tres lenguas. Frente a Llama-3 8B, el modelo de Quantile Labs ofrece cobertura específica de lenguas nigerianas que el original no tiene. No se dispone de datos de benchmarks comparables con otros modelos africanos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de rendimiento en inferencia en lenguaje natural: AfriXNLI cae entre 3,5 y 5,4 puntos respecto al modelo base según la lengua.
- Razonamiento matemático desigual: en igbo, AfriMGSM baja de 28,0 a 25,6, pese a la recuperación general de la v13.
- Traducción al hausa sin mejora significativa: el delta de chrF++ inglés → hausa es ligeramente negativo (−0,6 en Q4_K_M), con intervalo que cruza cero.
- Riesgo de alucinación y de repetición degenerada: aunque la v13 elimina las repeticiones degeneradas observadas en v6 (de 5 a 0 en 750 traducciones de prueba), persisten 5 salidas truncadas en esa misma muestra.
- Cobertura lingüística limitada a yoruba, hausa, igbo e inglés; no se documenta soporte de otras lenguas africanas ni del español.
- Licencia restrictiva: la N-ATLaS Open-Source Research and Innovation License condiciona el uso comercial; debe revisarse antes de desplegar en producción.
- Contexto máximo declarado de 131.072 tokens que, si no se configura explícitamente en llama-server, provoca una reserva de memoria desproporcionada.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El modelo base es un finetune de N-ATLaS, por lo que hereda sus limitaciones y las de la familia Llama-3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantile-labs/WazoCore-8B
- Página del modelo: https://quantilelabs.com/wazocore/
- Código y evaluación: https://github.com/Quantile-Labs/wazocore
- Quantile Labs: https://quantilelabs.com/
- Modelo base N-ATLaS: https://huggingface.co/NCAIR1/N-ATLaS
- Versión anterior WazoCore v6: https://huggingface.co/quantile-labs/WazoCore-8B-v6-long
- Dataset google/smol: https://huggingface.co/datasets/google/smol
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
