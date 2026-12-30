# OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF

## Resumen

NemoChonk-Nano-95B-Q3K-GPTQ-GGUF es una cuantización GGUF del modelo Mistral 5 Nano (denominado `NemoChonk-Nano-95B-A7B-Preview`), un modelo MoE de aproximadamente 95.000 millones de parámetros totales y unos 6.700 millones activos, publicado por OrtariaCore como parte del ecosistema de motores DwarfStar (`ds4`). El objetivo es ejecutar un modelo de esta escala en una única GPU de 24 GB de VRAM complementada con 32 GB de RAM del sistema, mediante cuantización jerárquica: tensores densos en `Q8_0` y expertos enrutados de MoE en `Q3_K`.

La versión publicada ocupa 45.681.399.808 bytes (42,54 GiB) y ha sido calibrada contra activaciones reales mediante GPTQ de Hessian completa, dos pasadas de descenso por coordenadas y compensación asimétrica tipo GPTAQ en la proyección DOWN. El autor reporta una divergencia KL exacta media de 0,03619 frente a la referencia en BF16 denso con expertos en MXFP4, una mejora sustancial respecto baselines anteriores de imatrix.

Su relevancia ahora es práctica: permite servir un MoE de la clase de 95B con contextos de hasta 256K tokens en hardware de consumo, a cambio de depender de un fork específico del motor y de una licencia propia del ecosistema Mistral 5 que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Nano); 28 capas MoE x 512 expertos enrutados = 14.336 expertos |
| Parametros totales | ~95B (datos del autor; recuento sin verificar por Hugging Face) |
| Parametros activos | ~6,7B (A7B, según el autor) |
| Longitud de contexto | Hasta 256K tokens (el autor reporta 89 tok/s a 256K; protocolo de calidad limitado a ≤8K) |
| Tipos de cuantizacion | Denso en Q8_0; expertos enrutados en Q3_K (nada por debajo de 3 bits); variantes `opt` (publicada) e `imx` (baseline de imatrix) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `other` en Hugging Face) |
| Formato de pesos | GGUF v3 (1.139 tensores, 41 entradas KV); fichero principal `nano-q8d-q3k-opt.gguf`; codificador visual opcional `mistral5-nano-vision-q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mixture-of-Experts de Mistral 5 Nano: 28 capas con enrutamiento a 512 expertos cada una, con proyecciones UP de `4096x768` y DOWN de `768x4096`, lo que suma 28.672 matrices de experto. La cuantización mantiene los tensores densos en `Q8_0` y comprime únicamente los expertos enrutados a `Q3_K`, preservando el esquema de nombres, formas, tipos de cuantización y desplazamientos de bytes respecto a la versión baseline.

El proceso de cuantización se calibró con 350.000 tokens procedentes de 923 prompts (corpus de 1.298 prompts auditado frente a las 32 prompts de evaluación de la release), cubriendo 14.312 de los 14.336 expertos (99,83%) con al menos una muestra. Sobre la proyección UP se calculó el Hessian completo `H_up = (1/N) X_lat^T W_route^2 X_lat` (768x768) con contracción fuera de diagonal de 0,10, amortiguación de 0,01, inversa exacta de Cholesky y GPTQ sobre superbloques de 256 columnas con pesos de Schur, seguido de reoptimización dinámica de subescalas Q3_K y dos pasadas exactas de descenso por coordenadas. En la proyección DOWN se usó `H_dn = (1/N) H_q^T H_q` sobre activaciones post-ReLU² cuantizadas, con contracción de 0,50 y amortiguación de 0,01. Para expertos con al menos 2048 muestras se aplicó GPTAQ con `alpha=0,65`; los expertos raros (menos de 8 tokens) recibieron una búsqueda conjunta de escala Q3_K en GPU. El barrido en hold-out (split 80/20, 3 capas x 24 expertos) dio un `E2E_relMSE` de 0,004506 para la configuración elegida (`gptq_cd2_nop_a065_sh50`), frente a 0,061221 con solo ajuste de escalas. La conversión completa de los 14.336 expertos tardó 3.408 s con un pico de RAM de 14 GB.

## Capacidades

- Generación de texto autorregresiva con decodificación multi-token prediction (MTP) integrada en el modelo base (`NemoChonk-Nano-95B-A7B-Preview`).
- Razonamiento de contexto largo: el autor reporta funcionamiento estable hasta 256K tokens, incluida una comprobación de contraseña a esa longitud.
- Capacidad de procesamiento de entradas multimodales si se añade el codificador visual opcional `mistral5-nano-vision-q8_0.gguf` (1,66 GiB).
- Tokenizador Tekken con vocabulario de 262.144 entradas; requiere una build del motor que incluya la corrección del tokenizador numérico (commit `e909557`), de lo contrario falla con números de varios dígitos.
- Soporte de decodificación especulativa/MTP sujeta al motor empleado (rama `jarvis/m5-mtp`).
- Soporte de tool calling y agentes: no documentado de forma explícita en la información disponible.
- Idiomas: no disponible.

## Casos de uso

- Servicio de un modelo de la clase 95B en una única RTX 3090: el fichero de 45,68 GB se reparte entre 24 GB de VRAM y 32 GB de RAM, lo que permite atender cargas de generación en hardware de gama consumer donde un MoE de 95B en BF16 sería inviable.
- Procesamiento de documentos extensos y análisis sobre ventanas de hasta 256K tokens: el modelo mantiene un rendimiento de 89 tok/s a esa longitud según el autor, útil para resumen y recuperación sobre libros completos, expedientes o codebases enteros.
- Inferencia acelerada con decodificación multi-token prediction: el autor reporta más de 100 tok/s hasta 128K tokens y unos 2.800 tok/s de prefill, lo que reduce la latencia percibida en asistentes interactivos.
- Evaluación y experimentación de cuantizaciones Q3_K: el repositorio incluye ficheros con cuantización calibrada por activaciones y un baseline de imatrix, útil para investigar el impacto de la cuantización sobre modelos MoE de gran tamaño.
- Despliegue local con el motor DwarfStar (`ds4`): el fichero está diseñado para esa rama concreta (`jarvis/m5-mtp` o posterior con el commit `e909557`), adecuada para entornos donde no se puede usar vLLM o llama.cpp por requisitos de huella de memoria.
- Tareas de generación de textos sobre contextos de 8K o menos con calidad cercana a la referencia: la divergencia KL media de 0,03619 y una coincidencia de top-1 del 93,95% hacen viable el uso para aplicaciones que requieran respuestas deterministas y consistentes frente al modelo en BF16.
- Evaluación multimodal opcional: con el codificador visual de 1,66 GiB, podrían procesarse entradas con imágenes siempre que el motor lo soporte.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización (divergencia KL exacta contra la referencia en BF16 denso + MXFP4) sobre 31 prompts de hasta 8K tokens y 4.960 posiciones forzadas por el profesor, con vocabulario de 262.144 entradas y precisión doble IEEE-754:

| Modelo | KLD medio exacto | Mediana | p90 | p99 | Máximo | Top-1 | Top-1 en top-5 | Solapamiento top-5 | Paridad de prefijo greedy (media / mediana en tokens) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline imatrix (`nano-q8d-q3k-imx.gguf`) | 0,05101 | 0,00424 | 0,14111 | 0,58495 | 4,01299 | 92,78% | 99,86% | 87,81% | 18,81% (30,1 / 24) |
| **Esta release (`nano-q8d-q3k-opt.gguf`)** | **0,03619** | **0,00290** | **0,10291** | **0,41976** | **2,12772** | **93,95%** | **99,86%** | **89,51%** | **25,85% (41,4 / 37)** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. Sí se reporta la comparación de cuantización: el ajuste de escalas solo por diagonal resultó peor que el baseline (KLD 0,05442 frente a 0,05101); la mejora procede de GPTQ con Hessian completa, doble pasada de coordenadas y GPTAQ. La dequantización en CPU y GPU muestra una diferencia máxima absoluta de 0,000e+00 en UP y DOWN, y dos conversiones dan ficheros idénticos byte a byte.

## Requisitos de hardware

- VRAM: aproximadamente 24 GB en la GPU, con reparto del resto en 32 GB de RAM del sistema; el autor indica "fits 24 GB VRAM + 32 GB RAM". El tamaño del fichero es de 42,54 GiB (45,68 GB).
- GPU recomendada: RTX 3090 de 24 GB, según la etiqueta y la documentación del autor. Otras tarjetas con 24 GB de VRAM como la RTX 4090 deberían poder ejecutar el modelo siempre que el motor DwarfStar lo soporte.
- No cabe completamente en GPU consumer de 12 GB ni 16 GB; en tarjetas con 24 GB funciona como configuración objetivo; en GPU de clase A100/H100 el cuello de botella será el espacio de memoria del motor, no la capacidad.
- Despliegue: requiere el fork `jarvis/m5-mtp` del motor DwarfStar (`ds4`), que en el momento de la publicación tiene el HEAD `3f375ae`, o cualquier build posterior que incluya el commit `e909557` del tokenizador Tekken. **No es compatible con llama.cpp ni Ollama.**
- Rendimiento declarado: más de 100 tok/s hasta 128K de contexto, 89 tok/s a 256K, aproximadamente 2.800 tok/s de prefill.
- Codificador visual opcional: 1,66 GiB adicionales en el mismo motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Q3K-GPTQ-GGUF (esta ficha) | ~95B totales, ~6,7B activos (datos del autor) | Hasta 256K (según autor) | KLD exacta 0,03619 frente a referencia BF16+MXFP4; 93,95% top-1 | `mistral-5-ecosystem-open-weight-license` (other) | GGUF para DwarfStar (`ds4`); no compatible con llama.cpp/Ollama |
| Mistral 5 Nano referencia (`NemoChonk-Nano-95B-A7B-Preview`, BF16 denso + MXFP4) | ~95B totales, ~6,7B activos | No disponible | Referencia de calidad; el GGUF queda a KLD 0,036 respecto a ella | Licencia del ecosistema Mistral 5 | Pesos del modelo base; huella de memoria mucho mayor |
| Baseline imatrix (`nano-q8d-q3k-imx.gguf`) | Mismos ~95B/6,7B activos | Igual que la release | KLD exacta 0,05101; top-1 92,78% | Igual que la release | GGUF para mismo motor |
| Alternativas generales de MoE de ~90-100B (Mixtral 8x7B, DeepSeek V3-Lite y similares) | ~46B-100B totales según el modelo | 32K-128K según el modelo | No disponible en esta búsqueda | Diversas (Apache 2.0, MIT, custom) | GGUF, safetensors, vLLM, llama.cpp según el modelo |

No se han proporcionado datos de modelos equivalentes comparables en la información disponible; la única comparación directa disponible es con el baseline imatrix del propio repositorio.

## Limitaciones y advertencias

- La cuantización es con pérdida: la KLD media de 0,03619 todavía supone un 6,05% de desacuerdo de top-1 frente a la referencia. Para aplicaciones sensibles a errores numéricos o de precisión deben validarse los resultados sobre el modelo en BF16.
- El fichero GGUF solo funciona con el motor DwarfStar (`ds4`) y, en concreto, con la rama `jarvis/m5-mtp` o una build posterior al commit `e909557`. No funciona en llama.cpp, Ollama ni otros runners GGUF estándar, lo que limita las opciones de despliegue y la portabilidad.
- La etiqueta de licencia de Hugging Face es `other` con licencia `mistral-5-ecosystem-open-weight-license`. Hay que revisar los términos del enlace de licencia del repositorio antes de cualquier uso comercial.
- Los parámetros de 95B totales y 6,7B activos son datos del autor; Hugging Face indica explícitamente que el recuento no está verificado, por lo que no deben inferirse tamaños de pesos ni VRAM a partir de ellos.
- El rendimiento declarado (más de 100 tok/s hasta 128K; 89 tok/s a 256K; 2.800 tok/s de prefill) es del autor y depende en gran medida del hardware y de que se cumplan las versiones mínimas del motor.
- El modelo está evaluado con 31 prompts y 4.960 posiciones forzadas de hasta 8K tokens; el caso de 8.722 tokens (`long3`) queda fuera del protocolo de referencia y carece de medición de calidad en la información disponible.
- Idiomas soportados: no disponibles; no hay evidencia publicada de cobertura multilingüe más allá del tokenizador Tekken.
- Sesgos y riesgo de alucinación: no hay documentación específica en la información proporcionada; al ser un derivado cuantizado de un modelo base de Mistral, hereda las limitaciones y sesgos del modelo precursor.
- La variante `imx` y la variante `opt` tienen el mismo tamaño byte a byte y el mismo esquema; el uso de una u otra es intercambiable sin cambiar la build del motor. La detección de la versión debe hacerse por hash SHA-256.

## Enlaces

- [Hugging Face: OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF](https://huggingface.co/OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF)
- [GitHub: OrtariaCore (motor, build, benchmarks y evaluaciones)](https://github.com/OrtariaCore/OrtariaCore)
- [AGENT_SETUP.md (guía de instalación desasistida por agente)](https://github.com/OrtariaCore/OrtariaCore/blob/main/AGENT_SETUP.md)
- [Licencia Mistral 5](https://github.com/OrtariaCore/OrtariaCore/blob/main/LICENSE-MISTRAL5.md)
- Modelo base: `mistralai/NemoChonk-Nano-95B-A7B-Preview`
- Fichero principal: `nano-q8d-q3k-opt.gguf`, SHA-256 `a19333278ed950b67f8023e82dcc0b0396c4d48ac82307c96f18dafe1f16df88`
- Baseline imatrix: `nano-q8d-q3k-imx.gguf`, SHA-256 `b3019558d4902a0e57ede416a0f705b4555b76fc728b69d957b19f7efbf75db3`
- Codificador visual opcional: `mistral5-nano-vision-q8_0.gguf`, SHA-256 `b2c76237b1d019f81bcec7546b986a8e672a0c099db6ec53f7d9a66821941640`
