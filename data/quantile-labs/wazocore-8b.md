# quantile-labs/WazoCore-8B

## Resumen

WazoCore-8B es un modelo de lenguaje de 8.153 millones de parámetros desarrollado por Quantile Labs, un laboratorio centrado en modelos de IA abiertos para África. Se trata de un ajuste fino (finetune) del modelo base NCAIR1/N-ATLaS, que a su vez es una variante de Llama 3, especializado en yoruba, hausa e igbo, además de inglés. Su propuesta central es la expansión del vocabulario: añade 15.000 tokens nuevos para las tres lenguas africanas sobre los 128.256 originales, manteniendo intactos los identificadores y embeddings del vocabulario base.

El problema que resuelve es de eficiencia computacional. El tokenizador heredado de Llama 3, entrenado mayoritariamente en inglés, requiere aproximadamente 2,9 tokens por palabra en yoruba frente a 1,3 en inglés, lo que encarece el servicio, aumenta la latencia y consume contexto de forma desproporcionada. Con la expansión de vocabulario, WazoCore reduce esa ratio a 1,91 en yoruba, 1,34 en hausa y 1,56 en igbo, lo que se traduce en una generación entre 1,6 y 1,7 veces más rápida en hardware de consumo.

La versión actual, v13, sustituye a la v6 y recupera buena parte del razonamiento que se perdía durante la adaptación del vocabulario, además de eliminar la repetición degenerada en las traducciones de prueba. El modelo está pensado para ejecutarse en local u on-premise, con un GGUF Q4_K_M de 5,0 GB que cabe en máquinas con 8 GB de memoria o más, y es compatible con Transformers, llama.cpp, LM Studio y stacks compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3 (transformer decoder-only) |
| Parametros totales | 8.153.141.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (máximo declarado en el archivo GGUF) |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF); otras cuantizaciones no documentadas |
| Idiomas soportados | yoruba (yo), hausa (ha), igbo (ig), inglés (en) |
| Licencia | n-atlas-open-source-research-and-innovation-license |
| Formato de pesos | safetensors (BF16, 16,3 GB) y GGUF (Q4_K_M, 5,0 GB) |

## Arquitectura y entrenamiento

WazoCore-8B es un transformer decoder-only con arquitectura Llama 3 de 8B parámetros, obtenido por ajuste fino del modelo NCAIR1/N-ATLaS. La innovación principal no reside en la arquitectura sino en el tokenizador: se amplía el vocabulario de 128.256 a 143.256 tokens, añadiendo 15.000 tokens para yoruba, hausa e igbo. Los tokens originales conservan sus identificadores y embeddings sin cambios, de modo que el modelo funciona como reemplazo directo del base en Transformers, llama.cpp, LM Studio y stacks compatibles con OpenAI.

El entrenamiento parte de los datasets google/smol y openai/gsm8k, según los metadatos de la model card. La model card menciona que la adaptación del vocabulario provocaba una pérdida de razonamiento en versiones anteriores, que la v13 recupera en buena medida: la precisión en AfriMGSM pasa de −11,6 puntos respecto al base en la v6 a +0,9 en la v13. El tokenizador aplica normalización Unicode NFC de forma automática, lo que corrige la pérdida de eficiencia con entradas Unicode descompuestas que sufría la v6. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del corpus ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto conversacional en yoruba, hausa, igbo e inglés, con plantilla de chat compatible con el formato de Llama 3.
- Traducción bidireccional entre inglés y las tres lenguas africanas, con mejoras medidas en chrF++ respecto al modelo base.
- Razonamiento matemático en las lenguas soportadas, evaluado con AfriMGSM.
- Inferencia en lenguaje natural, evaluada con AfriXNLI.
- Tokenización eficiente de las tres lenguas africanas, con reducción de entre el 33 % y el 37 % en tokens por palabra.
- Despliegue offline en hardware de consumo gracias al GGUF Q4_K_M de 5,0 GB.
- Compatibilidad con la API de chat completions de OpenAI a través de llama-server.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Traducción automática inglés-yoruba, inglés-hausa e inglés-igbo en producción: el modelo mejora el chrF++ respecto al base en la mayoría de pares y direcciones, con +3,4 en inglés→yoruba en Q4_K_M, lo que lo hace adecuado para pipelines de localización de contenido.
- Asistentes conversacionales en lenguas africanas: la reducción de tokens por palabra (de 2,87 a 1,91 en yoruba) abaraja cada turno de conversación y permite mantener más historial dentro de la misma ventana de contexto.
- Despliegue en local para organizaciones con requisitos de soberanía de datos: el GGUF Q4_K_M de 5,0 GB se ejecuta en máquinas con 8 GB de memoria o más, sin conexión a internet, lo que encaja en entornos sanitarios, educativos o administrativos con conectividad limitada.
- Servicio de inferencia de bajo coste en CPU: la generación es entre 1,61 y 1,72 veces más rápida que el base en CPU de portátil (Apple M4), lo que permite ofrecer API de chat en hardware commodity sin GPU dedicada.
- Procesamiento de documentos largos en yoruba, hausa o igbo: con 131.072 tokens de contexto máximo y una tokenización más compacta, cabe aproximadamente un 33 % más de texto real en la misma ventana que el modelo base.
- Sustitución directa en stacks existentes: al conservar los identificadores y embeddings del vocabulario original, se puede reemplazar el modelo base en Transformers, llama.cpp, LM Studio o cualquier stack compatible con la API de OpenAI sin reescribir la integración.
- Evaluación académica de razonamiento multilingüe: sirve como referencia para estudiar el impacto de la expansión de vocabulario en tareas de razonamiento (AfriMGSM, AfriXNLI) en lenguas de bajos recursos.

## Benchmarks y rendimiento

Todas las comparaciones son frente al modelo base. Los intervalos son intervalos de confianza bootstrap pareados al 95 %.

| Métrica (WazoCore vs base) | Yoruba | Hausa | Igbo |
|---|---|---|---|
| Tokens por palabra | 2,87 → 1,91 | 2,12 → 1,34 | 2,53 → 1,56 |
| Aceleración de generación (palabras/s), CPU de portátil | 1,63× | 1,61× | 1,72× |
| ΔchrF++, inglés → X, Q4_K_M | +3,4 (+2,2, +4,6) | −0,6 (−1,4, +0,3) | +0,1 (−1,3, +1,3) |
| ΔchrF++, inglés → X, held-out | +2,2 (+1,6, +2,8) | −0,4 (−0,9, 0,0) | +0,1 (−0,5, +0,7) |
| ΔchrF++, X → inglés, held-out | +0,2 (−0,4, +0,7) | −0,1 (−0,5, +0,4) | +0,9 (+0,5, +1,4) |
| Precisión AfriMGSM (WazoCore / base) | 37,2 / 33,6 | 40,4 / 38,8 | 25,6 / 28,0 |
| Precisión AfriXNLI (WazoCore / base) | 52,3 / 57,7 | 54,2 / 57,5 | 53,0 / 58,8 |

Comparación v6 frente a v13 (cambios respecto al modelo base):

| Métrica | v6 | v13 |
|---|---|---|
| Razonamiento matemático (AfriMGSM), vs base | −11,6 | +0,9 (−2,3, +4,3) |
| Inferencia en lenguaje natural (AfriXNLI), vs base | −7,5 | −4,8 |
| Repetición degenerada, 750 traducciones de prueba | 5 | 0 |
| Salidas truncadas, 750 traducciones de prueba | 11 | 5 |
| Entrada Unicode descompuesta | eficiencia perdida | normalizada (NFC) |

Notas metodológicas de la model card: la velocidad se midió con llama.cpp build 9430, Q4_K_M, CPU Apple M4, 20 prompts por idioma, pareados e intercalados, con la release v6, que comparte tokenizador y eficiencia de tokens con la v13; el throughput por token es equivalente en ambos modelos y la aceleración deriva íntegramente de secuencias de tokens más cortas. La traducción en Q4_K_M se evaluó con ambos modelos cuantizados en llama.cpp sobre 250 frases NTREX-128 por idioma. La traducción held-out usó 1.497 frases NTREX-128 por idioma reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda GPU con 24 GB o más para contexto largo.
- VRAM estimada en Q4_K_M: aproximadamente 5,0 GB de pesos; cabe en GPU de consumo con 8 GB o más, con margen limitado para contexto.
- GPU recomendadas: A100 40/80 GB, H100 para BF16 y contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) para Q4_K_M o BF16 con contexto reducido.
- GPU de consumo: sí, en Q4_K_M cabe en tarjetas de 8 GB o más; en BF16 requiere 24 GB o más.
- CPU: el modelo está validado en CPU de portátil (Apple M4) con llama.cpp, con ejecución offline en máquinas con 8 GB de memoria o más.
- Opciones de despliegue: Transformers (con accelerate), llama.cpp (llama-server), LM Studio, y stacks compatibles con la API de OpenAI; la model card menciona text-generation-inference entre las etiquetas.
- Latencia y throughput: la model card reporta una aceleración de 1,61-1,72× en palabras por segundo frente al base en CPU Apple M4 con Q4_K_M; no se publican valores absolutos de tokens por segundo ni latencias en GPU.
- Aviso de configuración: en llama-server debe fijarse el tamaño de contexto con `-c`; de lo contrario se reserva memoria para el máximo de 131.072 tokens declarado en el archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WazoCore-8B (v13) | 8,15 B | 131.072 | yo, ha, ig, en | n-atlas-open-source-research-and-innovation-license | Hugging Face (safetensors + GGUF) |
| NCAIR1/N-ATLaS (base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| WazoCore-8B v6 | 8,15 B | no disponible | yo, ha, ig, en | misma licencia | Hugging Face (versión anterior) |

La información disponible no incluye datos de benchmarks de NCAIR1/N-ATLaS ni de otros modelos comparables de 8B especializados en lenguas africanas, por lo que la comparativa cuantitativa con alternativas externas no está disponible. La comparación directa más fiable es frente al modelo base y frente a la versión v6 del propio WazoCore, recogida en las tablas de benchmarks.

## Limitaciones y advertencias

- La licencia es "n-atlas-open-source-research-and-innovation-license", una licencia de tipo "other" no estándar; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones de investigación o atribución específicas.
- El modelo sigue perdiendo precisión en inferencia en lenguaje natural respecto al base: −4,8 puntos en AfriXNLI de media, con caídas en las tres lenguas (yoruba −5,4, hausa −3,3, igbo −5,8).
- En razonamiento matemático, la mejora es desigual: gana en yoruba (+3,6) y hausa (+1,6) pero pierde en igbo (−2,4) frente al base.
- La traducción inglés→hausa empeora ligeramente (−0,6 chrF++ en Q4_K_M), aunque el intervalo de confianza incluye el cero.
- La model card reporta 5 salidas truncadas de 750 traducciones de prueba en la v13; aunque son menos que en la v6, persiste un riesgo residual de truncamiento.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible evaluaciones de sesgo ni tasas de alucinación; al derivar de Llama 3 y de un corpus limitado, es previsible que herede sesgos del modelo base y del dataset google/smol.
- Cobertura lingüística restringida a yoruba, hausa, igbo e inglés; no se garantiza un comportamiento correcto en otras lenguas africanas ni en variantes dialectales.
- El contexto máximo declarado es de 131.072 tokens, pero la calidad en ventanas muy largas no está evaluada en la información disponible; además, en llama-server hay que configurar `-c` explícitamente para evitar reservas de memoria desproporcionadas.
- El rendimiento medido se limita a CPU (Apple M4) y a cuantización Q4_K_M; no hay datos publicados de throughput en GPU ni en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantile-labs/WazoCore-8B
- Página del modelo: https://quantilelabs.com/wazocore/
- Código y evaluación: https://github.com/Quantile-Labs/wazocore
- Quantile Labs: https://quantilelabs.com/
- Modelo base NCAIR1/N-ATLaS: https://huggingface.co/NCAIR1/N-ATLaS
- Versión anterior WazoCore v6: https://huggingface.co/quantile-labs/WazoCore-8B-v6-long
- Dataset google/smol: https://huggingface.co/datasets/google/smol
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
