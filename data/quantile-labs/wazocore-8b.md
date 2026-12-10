# quantile-labs/WazoCore-8B

## Resumen

WazoCore-8B es un modelo de lenguaje de 8.153 millones de parámetros desarrollado por Quantile Labs, un laboratorio centrado en modelos de IA abiertos para África. Se trata de un ajuste fino (finetune) del modelo base NCAIR1/N-ATLaS, que a su vez parte de la arquitectura Llama 3. El objetivo del modelo es resolver un problema concreto: la ineficiencia del tokenizador original de Llama 3 para lenguas africanas de bajos recursos, donde una palabra en yoruba requiere aproximadamente 2,9 tokens frente a 1,3 en inglés, lo que encarece y ralentiza cada petición.

La innovación principal es la expansión del vocabulario con 15.000 tokens adicionales específicos para yoruba, hausa e igbo, manteniendo intactos los 128.256 tokens originales del modelo base (mismos ids y embeddings). Esto reduce el número de tokens por palabra en torno a un tercio y acelera la generación entre 1,6 y 1,7 veces en hardware de consumo, sin degradar la tokenización del inglés. La versión actual, v13, sustituye a la v6 y recupera buena parte del razonamiento matemático que se había perdido durante la adaptación del vocabulario.

El modelo está pensado como reemplazo directo (drop-in replacement) en Transformers, llama.cpp, LM Studio y pilas compatibles con la API de OpenAI. Soporta yoruba, hausa, igbo e inglés, y se distribuye bajo una licencia propia de investigación e innovación (n-atlas-open-source-research-and-innovation-license) que conviene revisar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama 3 (transformer decoder-only), clase `LlamaForCausalLM` |
| Parámetros totales | 8.153.141.248 (~8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (máximo declarado en el archivo GGUF) |
| Tipos de cuantización | BF16 (safetensors) y Q4_K_M (GGUF); otras cuantizaciones estándar de llama.cpp no documentadas |
| Idiomas soportados | Yoruba (yo), hausa (ha), igbo (ig), inglés (en) |
| Licencia | n-atlas-open-source-research-and-innovation-license |
| Formato de pesos | safetensors (BF16, 16,3 GB), GGUF (Q4_K_M, 5,0 GB) |

## Arquitectura y entrenamiento

WazoCore-8B es un transformer decoder-only de la familia Llama 3, con 8.153 millones de parámetros, construido como ajuste fino del modelo NCAIR1/N-ATLaS. La modificación arquitectónica clave es la expansión del vocabulario: se conservan los 128.256 tokens del modelo base sin cambios en id ni en embedding y se añaden 15.000 tokens nuevos para yoruba, hausa e igbo, alcanzando un total de 143.256 tokens. El tokenizador aplica normalización Unicode NFC de forma automática, lo que corrige el problema de entradas con Unicode descompuesto que afectaba a la versión v6.

El entrenamiento parte del modelo base y se especializa mediante ajuste fino, con datos que incluyen los conjuntos google/smol y openai/gsm8k, y se evalúa con las métricas chrF y accuracy. La model card menciona que la adaptación del vocabulario provoca una pérdida de razonamiento que la v13 recupera en buena medida: frente a la v6, el razonamiento matemático (AfriMGSM) pasa de −11,6 a +0,9 puntos respecto al modelo base, y los casos de repetición degenerada en 750 traducciones de prueba bajan de 5 a 0. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en yoruba, hausa, igbo e inglés, con plantilla de chat integrada (`apply_chat_template`).
- Traducción bidireccional entre inglés y las tres lenguas africanas objetivo, con calidad medida mediante chrF++.
- Razonamiento matemático básico, evaluado en AfriMGSM (37,2 / 40,4 / 25,6 de precisión en yoruba / hausa / igbo).
- Inferencia en lenguaje natural, evaluada en AfriXNLI.
- Tokenización eficiente de lenguas africanas: codifica en torno a un tercio menos de tokens que el modelo base.
- Compatibilidad con pilas compatibles con la API de OpenAI, llama.cpp y LM Studio.
- Normalización automática de Unicode NFC en el tokenizador.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Traducción inglés-yoruba/hausa/igbo en producción: el modelo traduce frases como "The clinic opens at eight in the morning" y la reducción de tokens por palabra abarata cada petición frente al modelo base, lo que lo hace adecuado para servicios de traducción a escala.
- Atención al cliente en lenguas africanas: puede gestionar conversaciones multi-turno con contexto largo (hasta 131.072 tokens) y desplegarse en local u on-premise, útil para entidades que necesitan soberanía de datos.
- Generación de contenido localizado: redacción de textos en yoruba, hausa e igbo con menor consumo de contexto, lo que permite incluir más historial o documentos de referencia en cada petición.
- Despliegue en hardware de consumo: el GGUF Q4_K_M de 5,0 GB funciona en máquinas con 8 GB de memoria o más, lo que habilita prototipado y uso offline en portátiles.
- Sustitución directa del modelo base en pilas existentes: al ser un checkpoint Llama estándar, se puede reemplazar en Transformers, llama.cpp o LM Studio sin cambios de integración, reduciendo latencia y coste.
- Investigación en lenguas de bajos recursos: sirve como base para estudiar el impacto de la expansión de vocabulario en la eficiencia y la calidad de modelos multilingües.
- Procesamiento de documentos con Unicode descompuesto: la normalización NFC evita la pérdida de eficiencia ante entradas mal codificadas.

## Benchmarks y rendimiento

Todas las comparaciones son frente al modelo base. Los intervalos son intervalos de confianza bootstrap pareados al 95%.

| Métrica (WazoCore vs base) | Yoruba | Hausa | Igbo |
|---|---|---|---|
| Tokens por palabra | 2,87 → 1,91 | 2,12 → 1,34 | 2,53 → 1,56 |
| Aceleración de generación (palabras/s, CPU de portátil) | 1,63× | 1,61× | 1,72× |
| ΔchrF++, inglés → X, Q4_K_M | +3,4 (+2,2, +4,6) | −0,6 (−1,4, +0,3) | +0,1 (−1,3, +1,3) |
| ΔchrF++, inglés → X, held-out | +2,2 (+1,6, +2,8) | −0,4 (−0,9, 0,0) | +0,1 (−0,5, +0,7) |
| ΔchrF++, X → inglés, held-out | +0,2 (−0,4, +0,7) | −0,1 (−0,5, +0,4) | +0,9 (+0,5, +1,4) |
| AfriMGSM accuracy (WazoCore / base) | 37,2 / 33,6 | 40,4 / 38,8 | 25,6 / 28,0 |
| AfriXNLI accuracy (WazoCore / base) | 52,3 / 57,7 | 54,2 / 57,5 | 53,0 / 58,8 |

Notas metodológicas de la model card: la velocidad se midió con llama.cpp build 9430, Q4_K_M, CPU Apple M4, 20 prompts por idioma, pareados e intercalados, usando la versión v6 (que comparte tokenizador con la v13); el throughput por token es equivalente y la ganancia deriva íntegramente de secuencias más cortas. La traducción en Q4_K_M se evaluó con 250 frases NTREX-128 por idioma, y la de held-out con 1.497 frases NTREX-128 por idioma reservadas de todas las decisiones de entrenamiento y selección de modelo.

Comparación con la v6: el razonamiento matemático (AfriMGSM) pasa de −11,6 a +0,9 respecto al base; la inferencia en lenguaje natural (AfriXNLI) pasa de −7,5 a −4,8; las repeticiones degeneradas en 750 traducciones de prueba bajan de 5 a 0; y las salidas truncadas bajan de 11 a 5.

## Requisitos de hardware

- VRAM estimada para inferencia: el Q4_K_M ocupa 5,0 GB en disco y requiere aproximadamente 5-6 GB de memoria en ejecución; el BF16 completo ocupa 16,3 GB y necesita en torno a 17-18 GB de VRAM.
- GPU recomendadas: para BF16, A100 40 GB, H100 o RTX 4090 (24 GB); para Q4_K_M, cualquier GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, el Q4_K_M en tarjetas de 8 GB o más; el BF16 en RTX 4090 y superiores.
- Opciones de despliegue: Transformers (con accelerate), llama.cpp, llama-server, LM Studio, y pilas compatibles con la API de OpenAI (text-generation-inference, endpoints compatibles).
- Latencia y throughput: en CPU Apple M4 con Q4_K_M se reporta una aceleración de 1,61-1,72× en palabras por segundo frente al modelo base, atribuible a la menor longitud de secuencia; no se publican cifras absolutas de tokens por segundo.
- Advertencia de memoria: en llama-server hay que fijar el contexto con `-c` (por ejemplo, 4096); de lo contrario se reserva memoria para los 131.072 tokens máximos declarados en el archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WazoCore-8B | 8,15B | 131.072 | yo, ha, ig, en | n-atlas-open-source-research-and-innovation-license | HF, safetensors y GGUF |
| NCAIR1/N-ATLaS (base) | no disponible | no disponible | multilingüe (no detallado) | no disponible | HF |
| Llama 3 8B (referencia de familia) | 8B | no disponible en la información | predominantemente inglés | licencia Llama 3 | amplia |

La información disponible no incluye datos de benchmarks de los modelos alternativos que permitan una comparación cuantitativa directa; los únicos datos comparativos publicados son frente al modelo base NCAIR1/N-ATLaS, recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de un modelo base entrenado predominantemente con datos en inglés, es esperable un sesgo hacia esa lengua.
- Riesgo de alucinación: no cuantificado en la model card; el modelo es de 8B y puede generar contenido incorrecto, especialmente en tareas de razonamiento.
- Regresión en inferencia: AfriXNLI cae entre 4,8 y 5,8 puntos frente al modelo base en las tres lenguas, lo que indica pérdida de capacidad de inferencia en lenguaje natural tras la adaptación del vocabulario.
- Regresión en matemáticas para igbo: AfriMGSM baja de 28,0 a 25,6 en igbo, aunque mejora en yoruba y hausa.
- Traducción: la mejora no es uniforme; en hausa el chrF++ inglés → X es ligeramente negativo (−0,6 en Q4_K_M, −0,4 en held-out).
- Salidas truncadas: persisten 5 casos de salidas truncadas en 750 traducciones de prueba (frente a 11 en la v6, pero no eliminadas).
- Limitaciones de idioma: solo cubre yoruba, hausa, igbo e inglés; el rendimiento en otras lenguas no está garantizado.
- Restricciones de licencia: la licencia es propia (n-atlas-open-source-research-and-innovation-license), no es una licencia de código abierto estándar; es imprescindible revisar los términos antes de cualquier uso comercial.
- Contexto: aunque el archivo declara 131.072 tokens, hay que configurar el tamaño de contexto explícitamente en llama-server para evitar reservas de memoria excesivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantile-labs/WazoCore-8B
- Página del modelo: https://quantilelabs.com/wazocore/
- Código y evaluación: https://github.com/Quantile-Labs/wazocore
- Quantile Labs: https://quantilelabs.com/
- Modelo base: https://huggingface.co/NCAIR1/N-ATLaS
- Versión anterior v6: https://huggingface.co/quantile-labs/WazoCore-8B-v6-long
