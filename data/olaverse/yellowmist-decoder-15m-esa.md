# olaverse/YellowMIST-Decoder-15M-ESA

## Resumen

YellowMIST-Decoder-15M-ESA es un modelo de lenguaje base de tipo causal (left-to-right) desarrollado por Olaverse, con 15,1 millones de parámetros y orientado a tareas de generación de texto en dispositivos locales (on-device). Forma parte de la familia YellowMIST Decoder, donde cada variante cubre un grupo de escritura o región geográfica; esta versión concreta cubre África Central, Oriental y Austral en escritura latina, con 44 idiomas etiquetados individualmente.

El modelo emplea una arquitectura híbrida denominada Dew (preset `dew-1-hybrid`), que combina 4 capas causales de Gated DeltaNet (memoria de tamaño fijo que lee el texto de izquierda a derecha) con 2 capas de atención tradicional, todas ellas con bloque feed-forward denso SwiGLU. El contexto de entrenamiento es de 512 tokens y utiliza un tokenizador BPE de 16.384 tokens con una etiqueta de idioma por cada lengua soportada.

Es relevante porque aborda un nicho poco cubierto: modelos extremadamente pequeños (61 MB en fp32) para lenguas africanas de bajos recursos, pensados para fine-tuning en tareas concretas como traducción, autocompletado, sugerencia de siguiente palabra o reescritura de textos cortos. No es un modelo de chat ni de instrucciones, sino una base para adaptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew (`dew-1-hybrid`): híbrida con 4 capas causales Gated DeltaNet + 2 capas de atención, feed-forward SwiGLU denso en cada capa |
| Parametros totales | 15.147.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo indica 61 MB en fp32) |
| Idiomas soportados | 44 lenguas de África Central, Oriental y Austral en escritura latina (afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; paquete `dew` incluido en el repo) |

## Arquitectura y entrenamiento

La arquitectura Dew en su preset `dew-1-hybrid` sigue el esquema `GGAGGA`: cuatro capas causales Gated DeltaNet intercaladas con dos capas de atención, cada una con un bloque feed-forward SwiGLU denso. El tamaño oculto es de 320 y el contexto de entrenamiento de 512 tokens. La capa Gated DeltaNet proviene del trabajo de Yang, Kautz y Hatamizadeh (2024) sobre redes delta con compuertas, que mejora Mamba2 mediante la regla delta; el entrenamiento utiliza los kernels de flash-linear-attention en GPU. El primer token de cada texto es la etiqueta de idioma con formato `<|lang:xxx_Xxxx|>`.

El objetivo de entrenamiento es next-token prediction sobre 3.900 millones de tokens del corpus YellowMIST (texto web y de chat, con filtrado de licencias), en 60.134 pasos de 128 × 512 tokens. Las lenguas pequeñas se repiten como máximo 4 veces y el inglés se limita a un cuarto del texto de entrenamiento. No se menciona RLHF ni DPO: es un modelo base puro. El tokenizador BPE de 16.384 tokens se entrenó específicamente sobre el texto de este grupo de idiomas.

## Capacidades

- Generación de texto autoregresiva (next-token prediction) en 44 lenguas africanas y en inglés.
- Etiquetado explícito de idioma mediante token especial al inicio del texto, lo que permite condicionar la generación por lengua.
- Sugerencia de siguiente palabra (next-word prediction) y autocompletado, con métrica de "keystrokes saved" reportada por el autor.
- Base para fine-tuning en tareas como traducción, finalización de frases y reescritura de textos cortos.
- Capacidades multilingües dentro del grupo ESA (África Central, Oriental y Austral), con calidad variable según la cantidad de datos disponibles por lengua.
- No dispone de tool calling, function calling, modo de razonamiento, visión ni audio.
- No es un modelo de chat ni de instrucciones; no soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Sugerencia de siguiente palabra en teclados móviles: el modelo predice el siguiente token a partir del texto previo y puede sugerir la siguiente palabra cuando supera un umbral de confianza, con ahorros de pulsaciones reportados entre el 0,2 % y el 11,3 % según la lengua.
- Autocompletado de frases cortas en aplicaciones de mensajería: dado un contexto de hasta 512 tokens, completa oraciones en lenguas como suajili, zulú o xhosa para interfaces de chat ligeras.
- Traducción de textos breves tras fine-tuning: se entrena con pares entrada-salida (oración fuente, separador, traducción) calculando la pérdida solo sobre la salida, lo que permite adaptarlo a traducción entre inglés y lenguas locales.
- Reescritura de textos cortos en dispositivos de bajos recursos: con 61 MB en fp32, cabe en móviles y dispositivos embebidos para normalizar o reformular mensajes sin conexión.
- Investigación en lenguas de bajos recursos: sirve como base para experimentos de fine-tuning monolingüe o bilingüe, donde el autor indica que el ajuste en una o dos lenguas mejora especialmente a las lenguas pequeñas.
- Prototipado rápido de modelos de lenguaje: su tamaño reducido permite entrenar y evaluar variantes en una sola GPU consumer, útil para docencia o validación de pipelines de datos multilingües.
- Generación de texto asistida en entornos sin conectividad: al no requerir servicios en la nube, puede desplegarse en aplicaciones de campo para comunidades con conectividad limitada.

## Benchmarks y rendimiento

El autor reporta bits per character (BPC) sobre documentos reservados de hosts web no vistos en entrenamiento, métrica independiente del tokenizador. La mediana es de 1,537 BPC sobre 28 lenguas. Se muestran los valores destacados:

| Lengua | bits per char | keystrokes saved % | tokens de entrenamiento |
|---|---|---|---|
| `eng_Latn` | 1.302 | 11.2 | 603M |
| `som_Latn` | 1.107 | 7.1 | 277M |
| `kin_Latn` | 1.139 | 6.9 | 239M |
| `swh_Latn` | 1.247 | 3.9 | 288M |
| `nya_Latn` | 1.518 | 11.3 | 239M |
| `afr_Latn` | 1.542 | 3.2 | 329M |
| `zul_Latn` | 1.517 | 3.1 | 260M |
| `xho_Latn` | 1.478 | 2.8 | 251M |
| `sna_Latn` | 1.290 | 5.9 | 254M |
| `sot_Latn` | 1.378 | 3.0 | 263M |
| `gaz_Latn` | 1.364 | 3.4 | 236M |
| `lug_Latn` | 1.562 | 6.2 | 79M |
| `run_Latn` | 1.213 | 5.2 | 181M |
| `crs_Latn` | 1.827 | 1.2 | 7M |
| `lin_Latn` | 1.586 | 2.6 | 46M |
| `tso_Latn` | 1.524 | 1.3 | 17M |
| `nde_Latn` | 1.531 | 3.6 | 4M |
| `mfe_Latn` | 2.122 | 0.6 | 19M |
| `tsn_Latn` | 1.645 | 2.0 | 19M |
| `rcf_Latn` | 3.044 | 0.2 | 3M |
| `ven_Latn` | 1.860 | 2.2 | 4M |
| `nso_Latn` | 1.782 | 0.9 | 13M |
| `dov_Latn` | 2.679 | 0.7 | 0M |
| `ssw_Latn` | 1.831 | 0.9 | 5M |
| `nbl_Latn` | 1.893 | 1.6 | 2M |
| `luo_Latn` | 2.628 | 0.3 | 3M |
| `dik_Latn` | 2.400 | 0.8 | 2M |

Varias lenguas (`ndo_Latn`, `lub_Latn`, `kik_Latn`, `mas_Latn`, `her_Latn`, `kwn_Latn`, `kua_Latn`, `sid_Latn`, `nyn_Latn`, `sgc_Latn`, `lua_Latn`, `teo_Latn`, `naq_Latn`, `kam_Latn`, `ndc_Latn`, `seh_Latn`) no tienen texto reservado o no se ejecutó la prueba, indicado con `–`. El autor advierte que los BPC solo son comparables dentro de una misma lengua, no entre lenguas, por las diferencias de escritura y ortografía.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (61 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, RTX 3060, e incluso en CPU sin GPU dedicada.
- Cabe en GPU consumer y en dispositivos móviles o embebidos, dado su tamaño de 15,1 M de parámetros.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo o instalable con `pip install dew-lm`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, por lo que su disponibilidad en esos entornos es no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. A continuación se comparan características estructurales con alternativas de tamaño similar del ecosistema open source, sin datos de rendimiento:

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| YellowMIST-Decoder-15M-ESA | 15,1 M | 512 | Apache-2.0 | Base multilingüe para 44 lenguas africanas, on-device |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | Apache-2.0 | Base/instrucciones en inglés, mayor tamaño |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Base multilingüe de mayor tamaño y contexto |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | Base en inglés, mucho mayor |

La comparación de rendimiento con estos modelos no está disponible en la información proporcionada; los BPC reportados por el autor no son directamente comparables con benchmarks de otros modelos sin una evaluación común.

## Limitaciones y advertencias

- Es un modelo base, no un producto final: requiere fine-tuning para cualquier tarea concreta; no responde a instrucciones ni mantiene conversaciones.
- Con 15 M de parámetros compartidos entre 44 lenguas, el conocimiento es muy desigual: las lenguas con más texto en línea funcionan mucho mejor que las de bajos recursos, y varias lenguas tienen menos de 5 M de tokens de entrenamiento.
- El contexto es de solo 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación y de generar texto incoherente, especialmente en lenguas con pocos datos y en generaciones largas.
- Los BPC reportados no son comparables entre lenguas ni con perplexity de otros modelos con tokenizadores distintos.
- No se reportan sesgos específicos, pero al entrenarse con texto web y de chat puede reflejar sesgos presentes en esos datos.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad del modelo en producción.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento; no es adecuado para pipelines de agentes.
- El repo incluye el paquete `dew`, necesario para cargar la arquitectura con transformers; sin él, la carga estándar puede fallar.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-ESA
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
