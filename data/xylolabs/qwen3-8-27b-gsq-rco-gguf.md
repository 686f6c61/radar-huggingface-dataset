# Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF

## Resumen
Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF es una cuantización GGUF de precisión mixta no uniforme (esquema GSQ-RCO, con asignación de precisión por tensor guiada por imatrix) del modelo Qwen3.8-27B, publicado por Xylolabs el 18 de diciembre de 2026. El modelo base es un transformer denso de 27B parámetros de Qwen, con unos 26.896 millones de pesos completos según los metadatos del Hub, y se distribuye en formatos orientados a llama.cpp con un proyector de visión cuantizado a Q8_0.

El objetivo de esta variante es reducir el tamaño de disco y VRAM por debajo de los 4,5 bits por peso (bpw) manteniendo la fidelidad al BF16 original. El repo ocupa 41,5 GB e incluye pesos en niveles IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S, con tamaños que van de 8,423 GB a 11,771 GB. Es relevante porque permite ejecutar un modelo de 27B multimodal con ventana de contexto larga en hardware con poca memoria, a costa de una divergencia KL medible frente a BF16 (0,058 con IQ3_S y 0,191 con IQ2_XS), además de un borrador MTP incluido que acelera la decodificación entre 1,38x y 1,45x.

El pipeline declarado es image-text-to-text, e incluye capacidades de control del modo de razonamiento (modo thinking activable y desactivable por petición). El uso recomendado por el autor es llama.cpp (incluido `llama-mtmd-cli` para imagen) y servidores compatibles con GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal denso con codificador de visión (transformer; basado en la arquitectura de Qwen3.5) |
| Parámetros totales | 26.895.998.464 (27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la versión alojada de Qwen Cloud menciona 1M por defecto, pero no se indica para esta cuantización) |
| Tipos de cuantización | GGUF GSQ-RCO de precisión mixta: IQ3_S (3,50 bpw, 11,771 GB), IQ3_XXS (3,00 bpw, 10,094 GB), IQ2_S (2,75 bpw, 9,259 GB), IQ2_XS (2,50 bpw, 8,423 GB); proyector de visión en Q8_0 (0,63 GB); borrador MTP en Q4_K_M (1,361 GB) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF (gguf, librería llama.cpp) |

## Arquitectura y entrenamiento
El modelo subyacente, Qwen/Qwen3.8-27B, es un modelo de lenguaje causal denso de 27B parámetros con codificador de visión integrado, construido sobre las bases arquitectónicas de Qwen3.5. El modelo base ha pasado por fases de preentrenamiento y postentrenamiento, y sus pesos originales están en formato Hugging Face Transformers, compatibles con Transformers, vLLM, SGLang o TokenSpeed. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO.

La aportación de esta versión es la cuantización GSQ-RCO de precisión mixta no uniforme: en lugar de aplicar un tipo de cuantización uniforme, se asignan niveles de precisión biblioteca por tensor según una matriz de imatrix, y la asignación queda registrada en el directorio `tensor-allocation/`. El proyector multimodal se cuantiza aparte a Q8_0 (`mmproj-Qwen3.8-27B-Q8_0.gguf`, 0,63 GB) para no degradar la entrada visual. Adicionalmente se incluye un borrador MTP (`mtp-Qwen3.8-27B-Q4_K_M.gguf`, 1,361 GB) que es la cabeza MTP propia del modelo, cuantizada de forma estándar, y que se emplea en llama.cpp con decodificación especulativa (`--spec-type draft-mtp`).

## Capacidades
- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Entendimiento de imagen y vídeo de forma nativa: diagramas STEM, documentos y vídeos de hasta una hora, mediante el codificador de visión y el proyector Q8_0 incluido.
- Razonamiento con control flexible: modo thinking activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención del contexto de razonamiento histórico con `preserve_thinking`.
- Ejecución de agentes y tareas de largo horizonte: planificación autónoma, gestión de retroalimentación del entorno y mayor fiabilidad en la finalización de tareas de extremo a extremo.
- Programación y tareas profesionales/de investigación, con mejoras declaradas frente a Qwen3.5 y Qwen3.6.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Decodificación especulativa con cabeza MTP propia desde llama.cpp b13589.
- Capacidad de ejecución offline con llama.cpp (CLI, servidor y modo multimodal).
- Detalle adicional sobre perfil de tool calling y multilingüismo: no disponible en la información proporcionada.

## Casos de uso
- **Análisis de documentos con imagen en memoria reducida**: con IQ3_XXS (10,1 GB) o IQ2_S (9,3 GB) y el proyector Q8_0, se pueden procesar capturas de documentos, tablas e informes mediante `llama-mtmd-cli` en GPUs de 12-16 GB, reservando IQ3_S (11,8 GB) para entornos con algo más de margen.
- **Agentes autónomos de largo horizonte**: el modelo está optimizado para planificación autónoma y retroalimentación del entorno, así que encaja en pipelines agénticos que encadenan decenas de pasos y necesitan ejecución local sin dependencia de API.
- **Asistente de código local en estaciones de trabajo**: llama.cpp permite servirlo con `llama-server` y `--jinja` detrás de un cliente de edición, con el borrador MTP aplicando una mejora medida de 1,44x en código sobre IQ3_S en una H200.
- **Comprensión de vídeo en archivo**: el soporte nativo de vídeo (hasta una hora según la documentación del modelo base) y el pipeline image-text-to-text permiten resumir o extraer eventos de grabaciones sin recodificar el modelo.
- **Chatbot de atención al cliente en hardware propio**: el formato GGUF y el tamaño a partir de 8,4 GB permiten desplegar en servidores modestos, manteniendo el modo thinking desactivable por petición para reducir latencia en turnos conversacionales simples.
- **Despliegue en portátiles o mini-PC con iGPU/CPU**: los niveles IQ2_XS (8,4 GB) y IQ2_S (9,3 GB) hacen viable la inferencia puramente CPU o con offload parcial (`-ngl`), aunque con divergencia KL mayor.
- **Prototipado de módulos con visión en investigación**: el proyector Q8_0 separado de 0,63 GB y la matriz de imatrix permiten experimentar con esquemas de precisión mixta sin reentrenar el modelo base.

## Benchmarks y rendimiento
Las métricas disponibles miden fidelidad al BF16 del modelo base en NVIDIA H200 con llama.cpp (commit `59b7165`, `-ngl 99`) sobre WikiText-2, chat y texto retenido:

| Cuantización | Tamaño (GB) | bpw | Wiki KL | Chat KL | Held KL | Media KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 11,771 | 3,50 | 0,040198 | 0,053141 | 0,080825 | 0,058055 | 7/7 |
| GSQ-RCO IQ3_XXS | 10,094 | 3,00 | 0,074296 | 0,094621 | 0,158487 | 0,109135 | 7/7 |
| GSQ-RCO IQ2_S | 9,259 | 2,75 | 0,097694 | 0,146850 | 0,206293 | 0,150279 | 7/7 |
| GSQ-RCO IQ2_XS | 8,423 | 2,50 | 0,139696 | 0,162800 | 0,270117 | 0,190871 | 7/7 |

Con el borrador MTP en H200, IQ3_S alcanza 83 tokens/s en decodificación simple y con el borrador acelera 1,38x en inglés, 1,45x en coreano, 1,44x en código y 1,45x en chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada solo para pesos (sin KV cache): 8,4 GB en IQ2_XS, 9,3 GB en IQ2_S, 10,1 GB en IQ3_XXS y 11,8 GB en IQ3_S. Sumar 0,63 GB si se usa visión, 1,36 GB si se carga el borrador MTP, y el espacio de KV cache según contexto.
- Cabe en GPU de consumo como RTX 4090 (24 GB) y RTX 3090 (24 GB) con holgura en todos los niveles; es probable que quepa en GPUs de 12-16 GB en IQ2_XS/IQ2_S con contexto moderado (cálculo orientativo, no verificado en la información).
- GPUs de datacenter validadas en la información: NVIDIA H200 para los benchmarks de precisión y decodificación especulativa. A100 y H100 son compatibles por arquitectura GGUF/CUDA, aunque no se han publicado mediciones específicas.
- Despliegue con llama.cpp: `llama-cli -hf Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF:IQ3_XXS -ngl 99`, `llama-server` con `-md mtp-...gguf --spec-type draft-mtp --spec-draft-n-max 2 -ngl 99 -ngld 99 -fa on --jinja`, y `llama-mtmd-cli` con `--mmproj mmproj-Qwen3.8-27B-Q8_0.gguf` para imagen.
- Latencia/throughput conocidos: 83 tokens/s con IQ3_S en H200 sin borrador; 1,38x-1,45x con MTP según idioma/dominio. No hay datos de latencia en GPUs de consumo.
- Otros motores (vLLM, SGLang, TGI) requieren el modelo base en formato Transformers; este repo GGUF está orientado a llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B-GSQ-RCO-GGUF | 27B (26,9B pesos) | No disponible | Apache-2.0 | GGUF (IQ2/IQ3) | Cuantización mixta del Qwen3.8-27B, con proyector Q8_0 y MTP aparte |
| Qwen/Qwen3.8-27B | 27B | No disponible (versión alojada: 1M por defecto) | Apache-2.0 | Transformers (BF16) | Modelo base completo, disponible en Transformers, vLLM, SGLang, TokenSpeed |
| Qwen3.5 / Qwen3.6 (generaciones previas) | No disponible | No disponible | No disponible en la información | No disponible | Referencia de la familia; el autor declara que 3.8 es la generación más capaz hasta la fecha |

No se dispone en la información proporcionada de otros modelos comparables del mismo tamaño y familia cuantizados en GGUF; por tanto, la comparativa se limita al modelo base y a las generaciones previas citadas por el autor.

## Limitaciones y advertencias
- Las cuantizaciones tienen tasa de error medible frente a BF16: la divergencia KL media va de 0,058 (IQ3_S) a 0,191 (IQ2_XS); los niveles por debajo de 4,5 bpw se presentan explícitamente como "para entornos con memoria limitada", no como sustitución equivalente.
- La salida con decodificación especulativa MTP puede diferir de la decodificación simple en modo greedy, porque los logits del modelo objetivo cambian según el tamaño de batch.
- No se han publicado resultados de sesgos, alucinación ni multilingüismo para esta cuantización; la lista de idiomas soportados no está disponible.
- La licencia Apache-2.0 heredada permite uso comercial, pero deben revisarse los términos del modelo base Qwen/Qwen3.8-27B antes de producción.
- La versión alojada de Qwen Cloud promete características adicionales (contexto de 1M por defecto y herramientas internas) que pueden no estar disponibles en esta cuantización GGUF local; no se especifica la longitud de contexto real del GGUF.
- El borrador MTP requiere llama.cpp b13589 o posterior; versiones anteriores no lo soportan.
- La asignación de precisión es específica de este repo (`tensor-allocation/`): reutilizar los GGUF con otros conversores o herramientas puede romper la correspondencia de tensores.
- El repo ocupa 41,5 GB en total, por lo que el espacio de disco necesario al descargarlo excede el tamaño de cualquier cuantización individual.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.8-27b-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release b13589 de llama.cpp (necesaria para MTP): https://github.com/ggml-org/llama.cpp/releases/tag/b13589
- Repositorio de Xylolabs (GSQ/BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
- Gráfica de KL media: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo Top-1: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/resolve/main/accuracy-top1-dark.png
- Qwen Cloud (servicio alojado de Qwen3.8-27B): https://www.qwencloud.com/models/qwen3.8-27b
- Sitio de Qwen Cloud: https://www.qwencloud.com
