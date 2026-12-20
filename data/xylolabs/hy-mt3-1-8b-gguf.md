# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción automática Hy-MT3-1.8B, desarrollado originalmente por Tencent y redistribuido en cuantizaciones por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo está especializado en traducción multilingüe y cubre más de 90 idiomas, incluyendo castellano, catalán, euskera, gallego, inglés, chino, árabe, hindi y un largo etcétera de lenguas de baja representación como cebuan, waray, yidis o tibetano.

Con 1.791.080.448 parámetros (aproximadamente 1,8 mil millones), este modelo ofrece un equilibrio entre calidad de traducción y requisitos de hardware muy reducidos: las cuantizaciones Q4_K_M ocupan 1,13 GB y las Q8_0 apenas 1,91 GB, lo que permite ejecutarlo en GPUs de consumo e incluso en CPU. La ficha incluye 18 cuantizaciones distintas con métricas detalladas de divergencia KL frente a BF16 y puntuaciones chrF++ sobre WMT24++, lo que facilita elegir el compromiso entre tamaño y precisión.

Su relevancia actual radica en que proporciona traducción de alta calidad para más de 90 idiomas en un paquete desplegable localmente sin depender de APIs externas, con licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: tencent/Hy-MT3-1.8B) |
| Parámetros totales | 1.791.080.448 (~1,8 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de ejecución con `-c 8192`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Más de 90 idiomas (zh, en, es, ca, eu, gl, fr, de, it, pt, ru, ar, hi, ja, ko, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | tencent/Hy-MT3-1.8B |
| Tamaño del repositorio | 16,9 GB (todas las cuantizaciones) |
| Librería | gguf / llama.cpp |
| Pipeline | translation |
| Sidecar | Hy-MT3-1.8B.imatrix (4,81 MB) |
| Token EOS | 120020 (end-of-turn) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base tencent/Hy-MT3-1.8B (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens o si hubo RLHF/DPO). Lo que sí se conoce es que se trata de un modelo de traducción especializado con 1,8 mil millones de parámetros y que el repositorio redistribuye cuantizaciones GGUF generadas con llama.cpp, incluyendo un fichero imatrix (Hy-MT3-1.8B.imatrix) utilizado para las cuantizaciones IQ.

El proceso de cuantización de Xylolabs se documenta con métricas cuantitativas: divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado (chunks de 512 tokens en proporción 40/20/20), y chrF++ sobre 200 segmentos de WMT24++ por dirección. Esta metodología permite evaluar objetivamente la pérdida de calidad en cada nivel de cuantización. Los datos muestran que las cuantizaciones Q8_0 y Q6_K mantienen una calidad prácticamente idéntica al modelo BF16 (chrF++ de 41,80 y 41,73 respectivamente), mientras que las cuantizaciones por debajo de Q3_K_M degradan notablemente la calidad (Q2_K alcanza un KL de 0,616 frente a 0,0015 de Q8_0).

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, incluyendo pares de baja representación (cebuan, waray, tibetano, yidis, kurdo sorani, etc.).
- Traducción bidireccional con instrucciones en lenguaje natural (por ejemplo, "Translate the following text into Korean...").
- Modo conversacional (tag `conversational`), con soporte de plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución en CUDA, Metal y CPU mediante llama.cpp.
- Generación determinista recomendada para traducción (temperatura 0 en los ejemplos de la model card).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir manuales, README y guías entre castellano, catalán, euskera, gallego e inglés ejecutándose en una GPU de consumo con la cuantización Q5_K_M (1,30 GB), sin enviar datos a servicios externos.
- Atención al cliente multilingüe: integrado en un servidor llama-server (`llama-server -m Hy-MT3-1.8B-Q4_K_M.gguf --jinja -c 8192`), puede traducir mensajes entrantes de usuarios en cualquiera de los 90 idiomas soportados a un idioma interno y devolver la respuesta traducida, con coste de infraestructura mínimo.
- Localización de contenido para mercados emergentes: el amplio soporte de idiomas de baja representación (cebuan, waray, javanés, sundanés, tamil, telugu, guyaratí, etc.) lo hace adecuado para localizar productos y contenidos en mercados donde los modelos comerciales tienen coberturas más limitadas.
- Traducción en dispositivos con recursos limitados: la cuantización IQ3_XXS (0,77 GB) o Q3_K_M (0,95 GB) permite desplegar traducción en portátiles sin GPU dedicada o en dispositivos embebidos con CPU, aceptando una pérdida de calidad medible (KL de 0,17-0,37 en Q3_K_M/IQ3_XXS).
- Procesamiento por lotes de corpus multilingües: con la cuantización Q8_0 (1,91 GB) y modo determinista (temperatura 0), se puede traducir grandes volúmenes de texto manteniendo una calidad cercana al modelo BF16 (chrF++ 41,80), útil en pipelines de investigación o análisis de datos.
- Traducción de contenido para comunidades lingüísticas minoritarias: idiomas como el kurdo sorani, el yidis, el gaélico escocés o el tibetano están soportados, lo que permite proyectos de preservación o difusión cultural con infraestructura propia.
- Integración en pipelines de CI/CD para localización continua: mediante llama-completion o llama-server, se puede automatizar la traducción de cadenas de recursos (i18n) al actualizar un repositorio, usando la cuantización Q4_K_M (1,13 GB) como compromiso razonable entre tamaño y calidad (chrF++ 41,58).

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización (divergencia KL frente a BF16 y chrF++ sobre WMT24++), pero no benchmarks estándar del modelo base como MMLU, HumanEval o GSM8K.

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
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

Lectura de los datos: hasta Q4_K_M la degradación es contenida (chrF++ 41,58 frente a 41,80 de Q8_0). El salto cualitativo negativo aparece en Q3_K_M (chrF++ 40,27) y se agrava en Q2_K y las cuantizaciones IQ2/IQ1, donde la divergencia KL supera 0,6 y la calidad de traducción se degrada significativamente.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 1,91 GB (Q8_0) para los pesos; añadir overhead de contexto KV (depende de `-c`; con `-c 8192` puede sumar varios cientos de MB).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre (GTX 1050 Ti, RTX 3050, RTX 4060, etc.). En GPUs de gama alta (A100, H100, RTX 4090) el modelo ocupa una fracción mínima de la VRAM y la latencia será muy baja.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM, usando Q4_K_M o Q5_K_M.
- Ejecución en CPU: viable con llama.cpp, especialmente con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`), con soporte CUDA, Metal y CPU. Requiere llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Parámetros de ejecución recomendados en los ejemplos: `--jinja -ngl 99 -c 8192` y `--temp 0` para traducción determinista.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de traducción en la información proporcionada. Como referencia estructural, este modelo se posiciona en la categoría de traductores neuronales de ~1,8 B parámetros con soporte de más de 90 idiomas y licencia Apache 2.0, distribuido en GGUF para ejecución local. No se han encontrado en la información disponible alternativas concretas con las que comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de traducción entrenado con datos web, es previsible que herede sesgos de género, culturales y geográficos de sus datos de entrenamiento.
- Riesgo de alucinación: en tareas de traducción, el riesgo se manifiesta como omisiones, adiciones o traducciones inventadas, especialmente en cuantizaciones agresivas (Q2_K e inferiores) donde la divergencia KL supera 0,6.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los ejemplos usan `-c 8192`. Aunque se listan más de 90 idiomas, la calidad puede variar mucho entre pares de alta y baja representación; no se proporcionan métricas por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia y NOTICE.
- Caveats para producción: las cuantizaciones por debajo de Q3_K_M degradan notablemente la calidad (chrF++ cae por debajo de 40,3 y el KL se multiplica por más de 100 respecto a Q8_0); para producción se recomienda Q4_K_M o superior. El modelo requiere una versión específica de llama.cpp (commit `5a09582d...` o posterior) y el token EOS es 120020 (end-of-turn), lo que debe configurarse correctamente en el servidor. Es un modelo especializado en traducción: no debe esperarse razonamiento general, generación de código ni otras capacidades fuera de la traducción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md (referenciado en la model card)
