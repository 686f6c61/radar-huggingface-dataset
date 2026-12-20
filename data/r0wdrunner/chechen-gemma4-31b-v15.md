# r0wdrunner/chechen-gemma4-31b-v15

## Resumen

Chechen-Gemma4-31B v15.0 es un modelo de traduccion automatica fino-ajustado a partir de `google/gemma-4-31B-it` por el usuario r0wdrunner, especializado en checheno (codigo `ce`) con soporte para ingles, aleman y ruso. El modelo parte del backbone denso de 60 capas de Gemma 4 y aplica una reduccion quirurgica del vocabulario de 262.144 a 48.000 tokens, incluyendo 2.048 tokens dedicados a literatura chechena y al caracter palochka `ӏ` (U+04CF), alineados con NoxchAI-Flash-E4B v2.0. Tambien se eliminan las torres de vision del modelo base.

El modelo tiene 29.546 millones de parametros en formato BF16 (59,09 GB en shards) y se distribuye bajo licencia Apache 2.0. Su pipeline de entrenamiento incluye cuatro etapas: cirugia de vocabulario (T0), preentrenamiento continuado con 8 millones de palabras en ortografia chechena de 2020 (T1), SFT con 100.000 ejemplos literarios (T2), CPO para estilo nativo y anti-drop (T3) y una cache de logits de profesor Top-K=64 de 200.000 entradas (T5).

Es relevante porque el checheno es un idioma de bajos recursos con escasa cobertura en modelos fundacionales, y este modelo ofrece una alternativa Apache 2.0 con evaluacion ciega contra 290.478 hashes sin solapamiento, reportando metricas especificas en WMT24++ y suites propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 60 capas (gemma4_text) |
| Parametros totales | 29.546.107.196 (~29,55B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Checheno (ce), ingles (en), aleman (de), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 59,09 GB en shards; repo total 118,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 60 capas derivado de `google/gemma-4-31B-it`. Se eliminaron las torres de vision del modelo base y se redujo el vocabulario de 262.144 a 48.000 tokens, reservando 2.048 tokens para literatura chechena y el palochka `ӏ`, alineados 1 a 1 con NoxchAI-Flash-E4B v2.0. El autor destaca que al ser denso evita "cuellos de botella de enrutamiento MoE congelado".

El pipeline de entrenamiento consta de cinco etapas: T0 (cirugia de vocabulario a 48K), T1 (preentrenamiento continuado con 8 millones de palabras en ortografia chechena de 2020), T2 (SFT con 100.000 ejemplos literarios, parrafos y anti-drop), T3 (CPO para estilo nativo y anti-drop) y T5 (cache de logits de profesor Top-K=64 en uint16 sobre vocabulario de 48K, con 200.000 entradas). La evaluacion se filtro contra 290.478 hashes ciegos con cero solapamientos declarados.

## Capacidades

- Traduccion automatica en seis direcciones entre checheno, ingles, aleman y ruso (en→ce, de→ce, ru→ce, ce→en, ce→de, ce→ru).
- Generacion de texto en checheno con ortografia de 2020 y manejo del palochka `ӏ`.
- Traduccion de documentos y parrafos (evaluado en SMOL-Doc Blind 17).
- Capacidades heredadas del modelo base Gemma 4 (razonamiento, codigo, matematicas) potencialmente degradadas tras la cirugia de vocabulario y el ajuste especifico de traduccion; no se documentan en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los cuatro idiomas declarados (ce, en, de, ru).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de contenido editorial checheno a ingles, aleman o ruso: el modelo reporta chrF++ de 45,4 en ce→en, 41,32 en ce→de y 52,9 en ce→ru, lo que lo hace adecuado para localizacion de articulos y literatura.
- Traduccion de documentacion tecnica y administrativa hacia checheno: con chrF++ de 34,48 (en→ce), 33,3 (de→ce) y 38,58 (ru→ce) en WMT24++, puede emplearse en pipelines de traduccion asistida con revision humana.
- Traduccion de parrafos y documentos largos: la evaluacion SMOL-Doc Blind 17 reporta chrF++ de 40,6 en ru→ce y 38,34 en en→ce, indicando capacidad para unidades textuales mayores que frases sueltas.
- Generacion de texto literario en checheno: el ajuste incluye 2.048 tokens dedicados a literatura chechena y una etapa de CPO para estilo nativo, orientado a produccion de prosa y parrafos.
- Investigacion en traduccion de idiomas de bajos recursos: el modelo sirve como referencia Apache 2.0 para experimentos de cirugia de vocabulario y alineacion de tokenizadores en lenguas caucasicas.
- Evaluacion de sistemas de traduccion chechena: las suites WMT24++, SMOL-Doc Blind 17, INTENT_30 y OMIT_30 proporcionan puntos de comparacion para medir otros modelos en el mismo dominio.
- Despliegue en infraestructura propia: al ser Apache 2.0 y publicarse en safetensors, puede integrarse en servidores de inferencia sin restricciones de licencia comercial.

## Benchmarks y rendimiento

| Suite | Metrica | Chechen-Gemma4-31B v15.0 |
|---|---|---|
| WMT24++ (600 frases, 6 direcciones) | chrF++ medio | 41,0 (hacia CE: 35,45) |
| WMT24++ en→ce / de→ce / ru→ce | chrF++ | 34,48 / 33,3 / 38,58 |
| WMT24++ ce→en / ce→de / ce→ru | chrF++ | 45,4 / 41,32 / 52,9 |
| Blind 10 Unseen Books (600) | Frases sin error / errores / fugas | 88,33% / 83 / 4 |
| SMOL-Doc Blind 17 | chrF++ ru→ce / en→ce | 40,6 / 38,34 |
| INTENT_30 | Aciertos legacy / morfologia real | 21 / 21 (de 30) |
| OMIT_30 | Aciertos legacy / morfologia real | 13 / 16 (de 30) |

Los resultados se obtuvieron en modo greedy sin tecnicas de test-time. No se proporcionan comparaciones con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 59 GB en BF16 para los pesos; con cuantizacion a 8 bits rondaria 30 GB y a 4 bits unos 15-16 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantizacion 8 bits; RTX 4090 24 GB solo con cuantizacion 4 bits, con margen ajustado para contexto.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, aunque la longitud de contexto efectiva se vera limitada por la VRAM disponible.
- Opciones de despliegue: al publicarse en safetensors, es compatible con vLLM, TGI y Transformers; la conversion a GGUF para llama.cpp u Ollama no esta documentada en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chechen-Gemma4-31B v15.0 | ~29,55B (denso) | No disponible | Traduccion checheno (ce/en/de/ru) | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | No disponible en la informacion | No disponible | Modelo base multimodal | Apache 2.0 (segun la model card) | Hugging Face |
| NoxchAI-Flash-E4B v2.0 | No disponible en la informacion | No disponible | Traduccion chechena (tokenizador alineado) | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado en traduccion chechena; sus capacidades generales heredadas de Gemma 4 pueden haberse degradado tras la cirugia de vocabulario y el ajuste especifico.
- La longitud de contexto no esta documentada, lo que dificulta planificar el despliegue en documentos largos.
- El vocabulario reducido a 48.000 tokens puede limitar la cobertura de otros idiomas distintos de ce, en, de y ru.
- Riesgo de alucinacion en traduccion de terminos tecnicos o nombres propios fuera del dominio de entrenamiento; se recomienda revision humana en produccion.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; las suites INTENT_30 y OMIT_30 son propias y no estandar.
- El repo ocupa 118,2 GB, lo que exige espacio de almacenamiento considerable aunque los pesos BF16 sean 59,09 GB.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que la herencia desde `google/gemma-4-31B-it` sea efectivamente compatible con los terminos del modelo base.
- No se documentan sesgos conocidos ni restricciones especificas de uso.

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/chechen-gemma4-31b-v15
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
