# VyruxGroup/MATRIX

## Resumen
MATRIX (ModernBERT Architecture for Threat Representation and Intelligence eXtraction) es un modelo de lenguaje encoder-only de tipo transformer bidireccional, desarrollado por VyruxGroup (con autoría académica atribuida a Bonaventure Chidube Molokwu, CSU Sacramento), entrenado desde cero sobre texto de ciberseguridad. Cuenta con aproximadamente 210 millones de parámetros (209,9 M incluyendo la cabeza de masked language modeling) y sigue la arquitectura ModernBERT, con 24 capas, tamaño oculto de 896 y 14 cabezas de atención. Su propósito es servir como modelo base para tareas de Cyber Threat Intelligence (CTI): extracción de entidades e indicadores, mapeo de técnicas MITRE ATT&CK, triaje de vulnerabilidades y clasificación de informes de seguridad.

El problema que aborda es la tokenización deficiente y la limitación de contexto de los modelos encoder genéricos aplicados a texto de seguridad, que está plagado de jerga (C2, TTP, IOC, RCE, XSS, LOLBins), identificadores de máquina (CVE, hashes, IPs, dominios) y documentos extensos. MATRIX incorpora un tokenizador BPE a nivel de byte entrenado desde cero con un vocabulario de 50.496 tokens, en el que términos de seguridad frecuentes reciben un único ID, y un contexto máximo de 2.048 tokens (cuatro veces el estándar BERT de 512). Es relevante porque ofrece un punto de partida específico de dominio, con licencia Apache 2.0, para construir pipelines de inteligencia de amenazas sin partir de modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only bidireccional ModernBERT (`ModernBertForMaskedLM`), atención alterna local/global, RoPE, GeGLU |
| Parametros totales | 209.916.992 (209,9 M; 45,2 M corresponden a embeddings del tokenizador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (2.050 posiciones máximas) |
| Tipos de cuantizacion | No disponible (los pesos publicados están en float32) |
| Idiomas soportados | Inglés (etiqueta de la model card: `en`); metadatos del Hub indican "no disponibles" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32, aproximadamente 840 MB); repositorio de 1,7 GB |

## Arquitectura y entrenamiento
MATRIX replica el diseño de ModernBERT con un tamaño intermedio entre ModernBERT-base y ModernBERT-large: 24 capas, tamaño oculto 896, 14 cabezas de atención (dimensión de cabeza 64), feed-forward GeGLU de 1.344 y vocabulario de 50.496 tokens (frente a 22 capas / 768 / 12 cabezas / 149 M de ModernBERT-base, y 28 capas / 1.024 / 16 cabezas / 395 M de ModernBERT-large). La atención alterna local y global: 8 de los 24 bloques aplican atención global (cada token atiende a toda la secuencia) y los 16 restantes aplican atención local con una ventana deslizante de 128 tokens. Las posiciones se codifican mediante RoPE con base theta = 160.000 en las capas de atención global y theta = 10.000 en las locales. Se emplean normalización previa, ausencia de sesgos y embeddings atados entre la entrada y la capa de salida MLM.

Los pesos se inicializan de forma aleatoria y el modelo se entrena completamente desde cero (no es un fine-tune de los checkpoints `answerdotai/ModernBERT-*`). El entrenamiento se realiza con masked language modeling sobre corpus públicos de seguridad, con un tokenizador BPE a nivel de byte, sensible a mayúsculas, entrenado específicamente para el dominio: términos como `vulnerab`, `exploit`, `attacker`, `malicious`, `privileg`, `XSS` y `CSRF` aparecen como tokens únicos dentro de las primeras ~1.800 entradas del vocabulario. No se ha publicado en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO (poco habitual en un modelo MLM con cabeza, cuyo único objetivo es enmascarado). El checkpoint publicado incluye la cabeza MLM y no ha sido ajustado para ninguna tarea específica. En inferencia, si está instalado FlashAttention 2, la implementación de Transformers elimina internamente los tokens de padding ("unpadding"), lo que reduce el coste de proceso con lotes de longitudes variables.

## Capacidades
- Modelado de lenguaje enmascarado (fill-mask) sobre texto en inglés, con encodings contextuales bidireccionales de hasta 2.048 tokens.
- Representación específica de dominio para ciberseguridad: jerga técnica, abreviaturas (C2, TTP, IOC, RCE, XSS, CSRF, LOLBins) e identificadores (CVE, técnicas ATT&CK, hashes, IPs, dominios, rutas de registro).
- Base para ajuste fino en extracción de entidades e indicadores (NER/IOC), mapeo de técnicas MITRE ATT&CK, triaje de vulnerabilidades y clasificación de informes de seguridad.
- Capacidad de atención global en 8 capas, lo que permite propagar información a lo largo de documentos largos de hasta 2.048 tokens.
- Pipeline de la librería Transformers: `fill-mask`, compatible con endpoints del Hub.
- No es un chatbot ni un generador de texto: es un encoder-only, por lo que no soporta de forma nativa generación autoregresiva, tool calling, function calling, comportamiento de agente ni razonamiento multi-paso sin componentes adicionales.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think u otras).

## Casos de uso
- Extracción automática de indicadores de compromiso (IOC): ajuste fino como NER sobre el encoder para detectar hashes, IPs, dominios y CVE en informes extensos; el contexto de 2.048 tokens y el tokenizador de dominio reducen la fragmentación de identificadores.
- Mapeo de técnicas MITRE ATT&CK: clasificación multietiqueta de fragmentos de informes o advisories para asignar técnicas T-codes, aprovechando que el vocabulario representa compacta y unitariamente términos como `privileg` o `exploit`.
- Triaje de vulnerabilidades: clasificación y priorización de descripciones de CVE y avisos de seguridad en categorías de gravedad o tipo (RCE, XSS, SQL injection) para alimentar colas de gestión de parches.
- Clasificación de correos y documentos de phishing: uso de la cabeza MLM o de un ajuste fino de clasificación para detectar menciones a adjuntos maliciosos, troyanos de acceso remoto o técnicas de ingeniería social en texto analista.
- Enriquecimiento semántico para búsqueda y clustering de reportes de amenazas: uso de los embeddings del encoder para agrupar campañas e informes similares mediante similitud coseno sobre representaciones de documentos completos de hasta 2.048 tokens.
- Clasificación de advisories de fabricantes y boletines gubernamentales: filtrado y etiquetado de documentos largos por sector, producto afectado o familia de malware antes de un análisis manual más profundo.
- Preentrenamiento especializado y transferencia: uso como checkpoint base para experimentos de investigación en NLP de ciberseguridad, con licencia Apache 2.0 que permite uso comercial y redistribución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GLUE, ciberseguridad (por ejemplo CVEfixes, NVD, CTI benchmarks) ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: en float32, los pesos ocupan aproximadamente 840 MB, por lo que se necesitan alrededor de 1,5-2 GB de VRAM para una inferencia con lote pequeño y contexto completo de 2.048 tokens (la memoria adicional depende de la activación contra la longitud de secuencia).
- GPU recomendadas: para ajuste fino completo o lotes grandes, GPUs de centro de datos como A100, H100 o L40S; para ajuste con gradiente y relojes moderados, RTX 4090 (24 GB) es suficiente para el modelo completo en fp32 o bf16/fp16 mixto.
- Cabe en GPU de consumo: sí. Un modelo de ~210 M en precisión reducida (bf16/fp16, ~420 MB de pesos) o int8 (~210 MB de pesos) cabe con holgura en tarjetas de 8 GB, 12 GB y superiores (RTX 3060, 4070, 4090). No se dispone de cuantizaciones publicadas específicas.
- Opciones de despliegue: `transformers` (>= 4.48, recomendado 4.57.3), pipeline `fill-mask`, integración con endpoints del Hub, exportación a ONNX vía Optimum si se necesita despliegue en CPU; llama.cpp, vLLM, Ollama y TGI no son compatibles de forma directa con un encoder-only MLM en los formatos habituales (no se han publicado versiones GGUF).
- Latencia y throughput estimados: no disponible (no se han publicado mediciones; la arquitectura ModernBERT con atención alterna y unpadding reduce el coste, pero no hay cifras oficiales).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MATRIX | ModernBERT encoder, atención local/global | ~210 M | 2.048 | Ciberseguridad / CTI | Apache 2.0 | Hugging Face (`VyruxGroup/MATRIX`) |
| ModernBERT-base | ModernBERT encoder | 149 M | 8.192 | General | Apache 2.0 | Hugging Face (`answerdotai/ModernBERT-*`) |
| ModernBERT-large | ModernBERT encoder | 395 M | 8.192 | General | Apache 2.0 | Hugging Face (`answerdotai/ModernBERT-*`) |
| BERT-base (Google) | BERT encoder | ~110 M | 512 | General | Apache 2.0 | Hugging Face, `transformers` |
| SecBERT | BERT encoder ajustado con texto de seguridad | ~110 M | 512 | Ciberseguridad | Apache 2.0 | Hugging Face (`jackaduma/SecBERT`) |

Frente a ModernBERT-base, MATRIX tiene más parámetros y vocabulario especializado en seguridad, pero un contexto máximo bastante menor (2.048 frente a 8.192); frente a BERT-base y SecBERT, MATRIX multiplica por cuatro la longitud de contexto y usa un tokenizador entrenado específicamente para el dominio, mientras que SecBERT reutiliza el vocabulario general de BERT con un fine-tune adicional. No se dispone de métricas comparativas de rendimiento en benchmarks en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no hay documentación sobre sesgos de género, nacionalidad o idioma; el modelo se entrenó solo con texto en inglés de seguridad, por lo que puede presentar un sesgo hacia terminología y fuentes occidentales de CTI.
- Riesgo de alucinación: relevante en un modelo MLM, que puede predecir tokens plausibles pero incorrectos al completar texto; en tareas de fill-mask se recomienda validar las predicciones de entidades e IOC contra fuentes primarias.
- Limitaciones de contexto e idioma: solo inglés (no hay evidencia de funcionamiento multilingüe) y 2.048 tokens de contexto, por lo que documentos más largos deben segmentarse; la segmentación en fragmentos puede perder contexto crítico en extremos de documento.
- Orientación funcional: no es un modelo generativo ni un asistente; no responde preguntas ni mantiene conversaciones sin un componente adicional de generación.
- Estado del checkpoint: la versión publicada es el base preentrenado con cabeza MLM y no ha sido ajustado para ninguna tarea; los resultados de producción requieren fine-tuning y validación con datos etiquetados del dominio.
- Licencia: Apache 2.0 (permite uso comercial y redistribución), sin restricciones de uso comercial conocidas; no se han documentado términos adicionales ni cláusulas de uso aceptable.
- Trazabilidad: la model card atribuye el desarrollo a Bonaventure Chidube Molokwu (CSU Sacramento) con mención comentada a Vyrux Group Inc.; la documentación no detalla la composición completa del dataset ni el número de tokens de entrenamiento, lo que dificulta auditar el origen de los datos.
- El número de descargas (171) y el repositorio recién actualizado (entorno a 2027) indican un ecosistema limitado; conviene verificar la reproducibilidad de los resultados con versiones fijas de `transformers` (>= 4.48, exportado con 4.57.3) y del tokenizador.

## Enlaces
- Hugging Face: https://huggingface.co/VyruxGroup/MATRIX
- Paper de ModernBERT (base arquitectónica): https://arxiv.org/abs/2412.13663
- Perfil académico del autor: https://www.csus.edu/faculty/m/bonaventure.molokwu/
- Vyrux Group Inc.: https://vyruxcorp.com/
- Repositorios de ModernBERT (referencia): https://huggingface.co/answerdotai
