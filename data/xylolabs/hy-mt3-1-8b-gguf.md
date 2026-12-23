# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo de traduccion automatica Hy-MT3-1.8B, desarrollado originalmente por Tencent y empaquetado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo resuelve el problema de la traduccion multilingue de alta cobertura: cubre mas de 100 idiomas (entre ellos espanol, ingles, chino, arabe, hindi, japones, coreano, tailandes, vietnamita y lenguas de bajos recursos como cebuano, waray o yiddish) con un modelo de solo 1.791 millones de parametros, lo que permite ejecutarlo en hardware modesto.

Su relevancia actual reside en la combinacion de tres factores: un tamano reducido que cabe en GPUs de consumo, una cobertura idiomatica muy superior a la habitual en modelos de esta escala y un conjunto de 18 cuantizaciones con metricas de fidelidad publicadas (KL frente a BF16 y chrF++ en WMT24++). El repositorio ocupa 16,9 GB e incluye todas las variantes, desde Q8_0 (1,91 GB) hasta IQ1_S (0,50 GB), con un sidecar imatrix de 4,81 MB para las cuantizaciones de tipo IQ.

El pipeline declarado en el Hub es `translation` y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traduccion de Tencent; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | mas de 100 (zh, en, es, fr, de, it, pt, ru, ar, hi, ja, ko, th, vi, tr, nl, pl, uk, etc., y de bajos recursos como ceb, war, yi, bo, ug, sd, ckb) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base `tencent/Hy-MT3-1.8B`: no se especifica si es un transformer denso, si emplea atencion lineal, ni el numero de capas o cabezas. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion realizado por Xylolabs. Las variantes Q4_K_S, Q4_K_M, Q6_K e IQ4_XS fueron reconstruidas con tecnicas OBS/GPTQ (segun el changelog del 6 y 7 de diciembre de 2026), lo que explica su menor divergencia KL respecto al modelo BF16 original. El repositorio incluye un fichero imatrix (`Hy-MT3-1.8B.imatrix`, 4,81 MB) empleado para calibrar las cuantizaciones de tipo IQ. El token EOS es el 120020 (fin de turno) y el modelo se ejecuta con `--jinja` para aplicar la plantilla de chat.

## Capacidades

- Traduccion automatica multilingue en mas de 100 idiomas, incluyendo direcciones entre idiomas de bajos recursos (cebuano, waray, yiddish, tibetano, uigur, sindhi, kurdo sorani).
- Traduccion bidireccional: el ejemplo de la model card muestra traduccion de ingles a coreano, pero la cobertura de idiomas sugiere soporte en ambas direcciones.
- Generacion de texto conversacional: el tag `conversational` y el uso de plantilla Jinja indican soporte de formato de chat.
- Instrucciones de traduccion con restricciones de formato: el prompt de ejemplo pide explicitamente "solo la salida traducida sin explicaciones", lo que sugiere capacidad de seguir instrucciones de estilo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue amplia pero orientada a traduccion; no se confirman capacidades de razonamiento general, codigo o matematicas.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales, README y guias entre espanol, ingles, chino y otros idiomas ejecutandose en una GPU de consumo con Q4_K_M (1,13 GB), sin depender de APIs externas ni enviar contenido confidencial a terceros.
- Localizacion de interfaces de aplicacion: con 1,8B parametros y cuantizacion Q8_0 (1,91 GB) se puede integrar en un backend de traduccion de cadenas de UI para decenas de idiomas, manteniendo la latencia baja en CPU o GPU modesta.
- Atencion al cliente multilingue: el modelo puede traducir mensajes entrantes de usuarios en idiomas de bajos recursos (cebuano, waray, yiddish) a un idioma pivote para su procesamiento posterior, cubriendo mercados que los modelos grandes suelen ignorar.
- Traduccion de contenido generado por usuarios en plataformas sociales: con cuantizaciones IQ4_XS (1,03 GB) o Q4_K_M se puede desplegar en servidores de gama media para traducir comentarios y publicaciones en tiempo real, con chrF++ de 41,35-41,58 en WMT24++.
- Traduccion offline en dispositivos: las variantes Q3_K_M (0,95 GB) o IQ3_M (0,90 GB) permiten ejecutar el modelo en portatiles sin GPU dedicada mediante llama.cpp en CPU, util para aplicaciones de viaje o entornos sin conectividad.
- Pipeline de traduccion por lotes en CI/CD: el modelo puede procesar ficheros de recursos de localizacion (JSON, YAML, PO) en un paso de build, traduciendo cadenas nuevas automaticamente antes de la revision humana.
- Traduccion de subtitulos y transcripciones: con contexto de 8192 tokens (segun el ejemplo de ejecucion) se pueden traducir segmentos largos de video o audio transcrito manteniendo coherencia entre frases.
- Investigacion en traduccion de bajos recursos: el modelo sirve como base para fine-tuning o evaluacion en idiomas con pocos datos, gracias a su licencia Apache 2.0 y su tamano manejable.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente al modelo BF16 original: divergencia KL en WikiText-2, chat y texto reservado (40/20/20 fragmentos de 512 tokens), y chrF++ sobre 200 segmentos de WMT24++ por direccion.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,80 |
| Q6_K | 1,47 GB | 0,005641 | 0,004730 | 0,006545 | 41,73 |
| Q5_K_M | 1,30 GB | 0,015369 | 0,012669 | 0,021031 | 41,76 |
| Q4_K_M | 1,13 GB | 0,032111 | 0,031628 | 0,042670 | 41,58 |
| Q4_K_S | 1,08 GB | 0,037508 | 0,036105 | 0,047985 | 41,59 |
| IQ4_NL | 1,08 GB | 0,069767 | 0,054280 | 0,089145 | no disponible |
| IQ4_XS | 1,03 GB | 0,052421 | 0,045714 | 0,061127 | 41,35 |
| Q3_K_M | 0,95 GB | 0,171603 | 0,149093 | 0,250698 | 40,27 |
| IQ3_M | 0,90 GB | 0,191423 | 0,171274 | 0,257685 | no disponible |
| IQ3_S | 0,88 GB | 0,222353 | 0,193314 | 0,321920 | no disponible |
| Q2_K | 0,78 GB | 0,616055 | 0,629628 | 0,968391 | no disponible |
| IQ3_XXS | 0,77 GB | 0,369566 | 0,364140 | 0,579573 | no disponible |
| IQ2_M | 0,70 GB | 0,666131 | 0,636185 | 0,961079 | no disponible |
| IQ2_S | 0,66 GB | 0,973146 | 0,958109 | 1,444103 | no disponible |
| IQ2_XS | 0,63 GB | 1,230754 | 1,227353 | 1,791000 | no disponible |
| IQ2_XXS | 0,59 GB | 1,847222 | 1,676846 | 2,288720 | no disponible |
| IQ1_M | 0,54 GB | 3,300310 | 3,158844 | 3,571260 | no disponible |
| IQ1_S | 0,50 GB | 4,677690 | 4,163671 | 4,673470 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo esta orientado exclusivamente a traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,3 GB para Q4_K_M (1,13 GB de pesos mas overhead de contexto y KV cache); 1,9-2,1 GB para Q8_0; 0,7-0,9 GB para cuantizaciones IQ3/IQ2.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar Q4_K_M o Q8_0 con margen. Para cuantizaciones IQ2/IQ3 basta con 2 GB. No se requiere A100 ni H100; el modelo esta pensado para hardware de consumo.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y GPUs integradas con al menos 4 GB asignados. Tambien funciona en Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (requiere commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior), `llama-server` con `--jinja -ngl 99 -c 8192`, `llama-completion` para inferencia puntual. No se documenta soporte de vLLM, Ollama ni TGI en la informacion proporcionada, aunque al ser GGUF deberia ser compatible con Ollama si se importa el fichero.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ejemplo de ejecucion usa `-n 512` y `--temp 0` (greedy), lo que sugiere generacion determinista para traduccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-GGUF (este) | 1,8B | no disponible | mas de 100 | Apache 2.0 | GGUF |
| NLLB-200 distilled 1.3B | 1,3B | 512 tokens (tipico) | 200 | CC-BY-NC 4.0 | PyTorch / CTranslate2 |
| M2M-100 1.2B | 1,2B | 1024 tokens | 100 | MIT | PyTorch |
| Helsinki-NLP opus-mt (por par) | 70-300M | 512 tokens | 2 por modelo | CC-BY 4.0 | PyTorch / Marian |

Nota: los datos de NLLB, M2M-100 y opus-mt provienen de conocimiento general de la categoria y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. Hy-MT3-1.8B destaca por ofrecer licencia Apache 2.0 (frente a la CC-BY-NC de NLLB), formato GGUF listo para llama.cpp y cobertura de idiomas de bajos recursos. No se dispone de comparativas de rendimiento directas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada. Al ser un modelo de traduccion entrenado por Tencent, es razonable esperar sesgos derivados de la distribucion de datos de entrenamiento, pero no hay datos concretos.
- Riesgo de alucinacion: en traduccion, el riesgo se manifiesta como omisiones, adiciones o traducciones inventadas, especialmente en cuantizaciones agresivas (IQ2, IQ1) donde la KL supera 1,0 y la fidelidad cae drasticamente. Se recomienda no usar por debajo de Q3_K_M para produccion.
- Limitaciones de contexto o idioma: la longitud de contexto nativa no se documenta; el ejemplo usa 8192 tokens, pero no se confirma como maximo. Aunque se listan mas de 100 idiomas, la calidad por idioma no se detalla; los chrF++ publicados (41,35-41,80) son agregados sobre WMT24++ y no desglosan por direccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No se identifican restricciones adicionales en la informacion proporcionada.
- Caveats para produccion: las cuantizaciones IQ requieren el fichero imatrix para su correcta calibracion; el token EOS es 120020 y debe configurarse correctamente en el servidor. Las variantes Q4_K_S, Q4_K_M, Q6_K e IQ4_XS fueron reconstruidas con OBS/GPTQ, por lo que versiones anteriores del repositorio pueden tener metricas distintas. El modelo esta especializado en traduccion: no debe usarse para tareas generales de razonamiento, codigo o generacion creativa sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/blob/main/BENCHMARKS.md
