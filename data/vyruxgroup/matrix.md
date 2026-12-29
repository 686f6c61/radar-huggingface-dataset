# VyruxGroup/MATRIX

## Resumen

MATRIX es un modelo de lenguaje encoder-only de unos 210 millones de parámetros, desarrollado por Bonaventure Chidube Molokwu (CSU Sacramento) y publicado bajo el identificador VyruxGroup/MATRIX en Hugging Face. Se basa en la arquitectura ModernBERT y se ha entrenado desde cero, con pesos y tokenizador nuevos, sobre corpus de ciberseguridad, sin ser un ajuste fino de los modelos ModernBERT existentes.

Su propósito es servir como modelo base para Cyber Threat Intelligence (CTI): a partir de informes de amenazas, avisos de seguridad y descripciones de vulnerabilidades, se puede ajustar para extraer entidades e indicadores, mapear técnicas MITRE ATT&CK, clasificar informes o priorizar vulnerabilidades. No es un chatbot ni un generador: es un modelo de masked language modeling que produce representaciones y predicciones de tokens enmascarados.

Es relevante porque el texto de ciberseguridad contiene jerga muy específica (CVE, TTP, IOC, RCE, XSS, LOLBins), identificadores máquinicos dentro de prosa y documentos largos, lo que fragmenta la tokenización de modelos generalistas. MATRIX resuelve esto con un vocabulario de 50.496 tokens aprendido sobre corpus de seguridad y una ventana de 2.048 tokens, cuatro veces la de un BERT estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder-only Transformer, `ModernBertForMaskedLM`) |
| Parametros totales | 209.916.992 (≈ 210 M, incluida la cabeza MLM; 45,2 M en embeddings de tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (máximo de posiciones: 2.050) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en float32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32, ≈ 840 MB); tamaño del repo 1,7 GB |

Otros detalles técnicos: 24 capas, dimensión oculta 896, 14 cabezas de atención (dimensión por cabeza 64), feed-forward GeGLU de 1.344, tokenizador BPE a nivel de byte con vocabulario de 50.496 tokens y sensible a mayúsculas. Librería: Hugging Face Transformers ≥ 4.48 (exportado con 4.57.3). Publicación v1.0, octubre de 2026.

## Arquitectura y entrenamiento

MATRIX sigue el diseño de ModernBERT y se sitúa en tamaño entre ModernBERT-base (149 M, 22 capas, 768 de dimensión) y ModernBERT-large (395 M, 28 capas, 1.024 de dimensión). Usa atención alterna: de las 24 capas, 8 implementan atención global (cada token atiende a todos los demás) y 16 implementan atención local con ventana deslizante de 128 tokens. Emplea embeddings posicionales rotatorios (RoPE) con base θ = 160.000 en las capas de atención global y θ = 10.000 en las locales, bloques feed-forward GeGLU, pre-normalización, ausencia de términos de sesgo y embeddings compartidos (la capa de salida MLM reutiliza la matriz de embeddings de entrada). La implementación de Hugging Face elimina tokens de padding internamente (unpadding) si FlashAttention 2 está instalado, lo que acelera lotes de documentos de longitud mixta.

El entrenamiento es desde cero: inicialización aleatoria y tokenizador BPE entrenado sobre corpus públicos de seguridad. La model card no indica el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO; tampoco hay información sobre ajuste con datos etiquetados. El checkpoint publicado incluye la cabeza MLM y no está ajustado para ninguna tarea concreta.

## Capacidades

- Masked language modeling (predicción de tokens enmascarados) en texto técnico de ciberseguridad en inglés.
- Representaciones contextuales bidireccionales para extracción de entidades e indicadores (IOC), técnicas MITRE ATT&CK, CVE y otros identificadores.
- Tokenización compacta de jerga de seguridad: términos como `vulnerab`, `exploit`, `attacker`, `malicious`, `privileg`, `XSS` y `CSRF` aparecen como tokens únicos dentro de las primeras ~1.800 entradas del vocabulario.
- Procesamiento de documentos largos de hasta 2.048 tokens, adecuado para informes de proveedores y avisos gubernamentales.
- Soporte de batches de longitud mixta con unpadding interno (requiere FlashAttention 2).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales; no está ajustado para tareas específicas.

## Casos de uso

- Extracción de indicadores de compromiso (IOC): ajustar el modelo como clasificador de etiquetas BIO sobre informes de amenazas para detectar direcciones IP, dominios, hashes y rutas de fichero mencionados en prosa, aprovechando que los identificadores raros se tokenizan de forma más estable con el vocabulario de seguridad.
- Mapeo de técnicas MITRE ATT&CK: ajustar la cabeza de clasificación para asignar técnicas a párrafos de un informe; la ventana de 2.048 tokens permite procesar secciones completas sin truncar contexto relevante.
- Triaje de vulnerabilidades: clasificar descripciones de CVE por severidad, tipo de debilidad o explotabilidad; la tokenización compacta de `vulnerab`, `exploit` y `privileg` reduce la longitud efectiva de entrada y acelera la inferencia.
- Clasificación de informes de phishing y malware: categorizar correos o avisos según familia de amenaza (ransomware, phishing, troyano de acceso remoto) usando el checkpoint como base de clasificación tras un ajuste supervisado.
- Enriquecimiento de bases de conocimiento CTI: generar embeddings de documentos para búsqueda semántica o deduplicación de avisos de seguridad, aprovechando la representación bidireccional y el contexto de 2.048 tokens.
- Detección de entidades en registros técnicos y guías de remediación: extracción de marcos de explotación, productos afectados y mitigaciones en documentación de proveedores, aplicable a pipelines de agregación de inteligencia.
- Filtrado previo en pipelines de seguridad: usar el modelo con la cabeza MLM para puntuar la coherencia de texto de amenaza y filtrar contenido irrelevante antes de enviarlo a modelos generativos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan unos 840 MB; con precisión de 16 bits, aproximadamente 420 MB, más el margen de activaciones para entradas de 2.048 tokens (no hay cifras oficiales publicadas).
- GPU recomendadas: el tamaño de 210 M permite inferencia en GPU grand消费者 como RTX 4090, RTX 3090 o RTX 4080, y también en GPU de servidor como A100 o H100 para procesamiento en lote.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; también es viable en CPU para lotes pequeños, aunque la latencia será mayor.
- Opciones de despliegue: Hugging Face Transformers (≥ 4.48) con FlashAttention 2 recomendado para unpadding y aceleración; no se indica soporte oficial de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se han publicado mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MATRIX | ≈ 210 M | 2.048 | ModernBERT | Apache 2.0 | Hugging Face (151 descargas, 0 likes) |
| ModernBERT-base | 149 M | 8.192 | ModernBERT | Apache 2.0 | Hugging Face |
| ModernBERT-large | 395 M | 8.192 | ModernBERT | Apache 2.0 | Hugging Face |

MATRIX se diferencia de los ModernBERT de referencia por su entrenamiento desde cero con tokenizador propio orientado a ciberseguridad y por su ventana de 2.048 tokens, menor que los 8.192 de ModernBERT pero mayor que los 512 de BERT clásico. No hay datos de rendimiento comparativo publicado.

## Limitaciones y advertencias

- Es un modelo de selección de tokens y representación, no un generador: no debe usarse como chatbot ni para generar texto libre.
- No está ajustado para ninguna tarea de CTI concreta; los resultados dependerán del ajuste supervisado que haga cada equipo.
- Solo inglés: el tokenizador y los corpus de entrenamiento están orientados a textos de seguridad en inglés, por lo que el rendimiento en otros idiomas no está documentado.
- El contexto máximo de 2.048 tokens obliga a trocear informes extensos; en documentos de decenas de páginas se pierde coherencia entre secciones.
- Riesgo de alucinación no aplica en la tarea MLM de la misma forma que en modelos generativos, pero las predicciones del modelo pueden ser incorrectas en identificadores numéricos (CVE, hashes, IP), por lo que conviene verificar las extracciones.
- Sesgos: no hay documentación sobre la composición del corpus de entrenamiento (fuentes, proporción de fabricantes, sesgo geográfico o temporal), lo que impide evaluar sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y conservación de avisos; no impone restricciones adicionales reseñables.
- La model card no indica el número de tokens de entrenamiento ni la fecha exacta de finalización del entrenamiento; las cifras de descargas y likes son muy bajas, lo que refleja una validación externa limitada.
- El repositorio (1,7 GB) es mayor que los pesos en float32 (≈ 840 MB) por los archivos anexos; conviene comprobar el contenido antes de descargarlo en entornos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VyruxGroup/MATRIX
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663 (etiqueta arxiv:2412.13663 en los tags del Hub)
- Perfil del autor: https://www.csus.edu/faculty/m/bonaventure.molokwu/
- No se han encontrado otros enlaces (blogs, repositorios de código o demos) en la información proporcionada.
