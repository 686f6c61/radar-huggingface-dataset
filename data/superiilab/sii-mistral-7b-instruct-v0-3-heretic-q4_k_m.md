# superiilab/Sii-Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M

## Resumen

Sii-Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M es un "Sii Capsule": un artefacto de 95,75 MB distribuido por superiilab que contiene el delta criptográfico necesario para reconstruir, bit a bit, un archivo GGUF Q4_K_M de 4,37 GB del modelo Mistral-7B-Instruct-v0.3 en su variante "heretic" publicada por saidutta69. No es un modelo entrenado desde cero: el modelo subyacente es Mistral 7B Instruct v0.3 (7.200 millones de parámetros, arquitectura transformer densa con ventana de contexto de 32.768 tokens), modificado por saidutta69 para eliminar la alineación de rechazo ("heretic") y cuantizado en Q4_K_M.

La cápsula se apoya en un GGUF base de DuoNeural/Mistral-7B-Instruct-v0.3-GGUF (también Q4_K_M) y aplica una reconstrucción diferencial verificada mediante SHA-256 y firma Ed25519. El flujo de restauración se ejecuta con la herramienta Sii Unfold v0.5.1 en macOS sobre Apple Silicon; según el autor, una restauración completa tarda 44,21 segundos en un M1 Pro con el archivo base ya descargado.

Su relevancia es fundamentalmente logística y de verificación: permite distribuir variantes cuantizadas de modelos de 7B con un ahorro declarado del 97,81 % en descarga respecto al GGUF independiente (4,37 GB), manteniendo trazabilidad criptográfica de cada artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 7B), heredada de Mistral-7B-Instruct-v0.3 |
| Parametros totales | 7.200 millones (modelo subyacente; no disponible en la ficha como dato explícito) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Mistral 7B Instruct v0.3) |
| Tipos de cuantizacion | Q4_K_M (GGUF); la cápsula solo reconstruye esta cuantización |
| Idiomas soportados | no disponibles en la información proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF restaurado; artefacto de distribución `.siic` (Sii Capsule) |
| Tamano del artefacto distribuido | 95.752.665 bytes (95,75 MB) |
| Tamano del GGUF restaurado | 4.372.816.416 bytes (4,37 GB) |
| Cuantizacion del archivo base | Q4_K_M (DuoNeural/Mistral-7B-Instruct-v0.3-GGUF) |
| Verificacion | SHA-256 del base, de la cápsula y del GGUF restaurado; firma Ed25519 |
| Plataforma de restauracion | macOS sobre Apple Silicon con Sii Unfold v0.5.1 |
| Relacion con el modelo base | Quantized (base_model_relation: quantized) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Mistral 7B Instruct v0.3: un transformer denso de 7.200 millones de parámetros con atención por ventanas deslizantes (sliding window attention) y 32.768 tokens de contexto. La variante "heretic" de saidutta69 es un ajuste posterior sobre los pesos instruct que, según la denominación del autor, elimina los mecanismos de rechazo aprendidos durante el ajuste de alineación.

Esta cápsula no entrena ni modifica el modelo: aplica una reconstrucción diferencial sobre el GGUF base de DuoNeural para producir el archivo `Mistral-7B-Instruct-v0.3-heretic-Q4_K_M.gguf`, con verificación de integridad por SHA-256 y firma Ed25519 emitida por Super ii lab. No se dispone en la información proporcionada de datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si la variante heretic empleó RLHF, DPO u otro método. Tampoco se documentan innovaciones técnicas adicionales más allá del esquema de compresión y verificación de la cápsula.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base (los idiomas concretos no están documentados en la ficha).
- Razonamiento y respuesta a instrucciones conversacionales, con la particularidad de que la variante heretic está diseñada para reducir los rechazos ante solicitudes que el modelo instruct original declinaba.
- Generación de código y matemáticas básicas, como corresponde a Mistral 7B Instruct v0.3.
- Uso de plantilla de chat instruct de Mistral (heredada del modelo base).
- No se documenta soporte de tool calling, función calling, modo thinking, visión ni audio en la información proporcionada.
- Compatible con cualquier aplicación GGUF que cargue archivos de formato llama.cpp una vez restaurado el archivo.

## Casos de uso

- Evaluación de variantes desalineadas: investigadores que estudian el efecto de eliminar el comportamiento de rechazo en modelos instruct pueden reproducir exactamente el GGUF de saidutta69 sin descargar 4,37 GB, siempre que ya dispongan del base de DuoNeural.
- Archivado y distribución verificable del modelo: la cápsula incluye hashes SHA-256 y firmas Ed25519 para los tres archivos, por lo que resulta útil en entornos donde se necesita auditación criptográfica de los pesos que se cargan en producción.
- Inferencia local en Apple Silicon: tras la restauración con Sii Unfold, el GGUF Q4_K_M se abre en aplicaciones nativas de macOS (llama.cpp y compatibles) en equipos con suficiente memoria unificada para un modelo de 4,37 GB.
- Experimentos de seguridad y red-teaming: la variante heretic permite estudiar tasas de rechazo, utilidad y comportamiento frente a solicitudes sensibles en un checkpoint de 7B cuantizado, con la ventaja de que el archivo restaurado es idéntico bit a bit al publicado por el autor original.
- Prototipado de asistentes conversacionales sin restricciones editoriales en entornos controlados, aprovechando los 32.768 tokens de contexto heredados de Mistral 7B Instruct v0.3 para conversaciones largas.
- Pruebas de cuantización y comparación de calidad: al ser el artefacto exactamente Q4_K_M del repositorio de saidutta69, sirve como referencia reproducible para medir degradación frente a los pesos sin cuantizar.
- Integración en pipelines de compilación y envío de modelos: el diferencial de 95,75 MB frente a 4,37 GB reduce el ancho de banda necesario para distribuir múltiples variantes entre nodos que ya comparten el base de DuoNeural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento recogidos por el autor son operativos: la restauración de la cápsula tarda 44,21 segundos en un M1 Pro con el archivo base ya presente, excluyendo el tiempo de descarga. No hay cifras de throughput ni latencia de inferencia.

## Requisitos de hardware

- VRAM o memoria unificada: el GGUF restaurado ocupa 4,37 GB, por lo que se necesita al menos esa cantidad de memoria libre, más margen para el contexto KV. Con la cuantización Q4_K_M, un despliegue típico requiere aproximadamente 5-6 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del archivo, un modelo de 7B en Q4_K_M cabe en GPUs consumer como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3060 de 12 GB; la ficha no lista ninguna.
- Apple Silicon: es la plataforma objetivo declarada. La restauración con Sii Unfold v0.5.1 es para macOS sobre Apple Silicon; el ejemplo proporcionado usa un M1 Pro.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF en macOS; el autor enlaza instrucciones locales de chat con llama.cpp. No se indican instrucciones ni soporte específico para vLLM, TGI ni Ollama.
- Espacio en disco: deben reservarse el archivo base (4,37 GB), la cápsula (95,75 MB), el GGUF restaurado (4,37 GB) y espacio temporal adicional.
- Latencia y throughput de inferencia: no disponibles. Solo se conoce el tiempo de restauración (44,21 s en M1 Pro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Distribucion | Licencia |
|---|---|---|---|---|---|
| Sii-Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M | 7B (heredados) | 32.768 tokens (heredados) | Q4_K_M | Capsula `.siic` de 95,75 MB + base DuoNeural | apache-2.0 |
| saidutta69/Mistral-7B-Instruct-v0.3-heretic (GGUF Q4_K_M) | 7B (heredados) | 32.768 tokens (heredados) | Q4_K_M | GGUF independiente de 4,37 GB | apache-2.0 (heredada) |
| DuoNeural/Mistral-7B-Instruct-v0.3-GGUF (Q4_K_M) | 7B (heredados) | 32.768 tokens (heredados) | Q4_K_M | GGUF independiente | apache-2.0 (heredada) |
| Mistral-7B-Instruct-v0.3 (original) | 7B | 32.768 tokens | safetensors y cuantizaciones varias | Pesos completos | Apache 2.0 |

No se han encontrado en la información proporcionada otros modelos comparables con esquema de distribución diferencial o firma criptográfica equivalente. Los datos de parámetros y contexto de los modelos subyacentes corresponden a la familia Mistral 7B Instruct v0.3; la ficha no aporta cifras propias de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- La cápsula no es un modelo autónomo: requiere el GGUF base de DuoNeural/Mistral-7B-Instruct-v0.3-GGUF (hash `1234d1ae...`), y si el archivo base no coincide exactamente, la restauración puede fallar.
- La restauración documentada depende de Sii Unfold v0.5.1 para macOS en Apple Silicon. No se describe procedimiento para Linux, Windows ni GPU dedicadas.
- La herramienta de restauración se instala mediante un script obtenido de internet (`curl ... | sh`), práctica que conviene auditar en entornos de producción.
- La firma de la cápsula la emite Super ii lab (Ed25519), no el autor original del modelo; el usuario debe confiar en esa entidad como intermediaria.
- Las descargas desde los espejos de Super ii pueden requerir inicio de sesión, y BitTorrent expone la dirección IP a los pares y consume ancho de banda de subida.
- El modelo subyacente es una variante "heretic": reduce los rechazos, lo que aumenta el riesgo de producir contenido que el modelo original evitaba. No hay evaluación de seguridad publicada.
- No se documentan idiomas soportados en la ficha; los datos provienen del modelo base.
- Riesgo de alucinación y sesgos: no se han publicado análisis para esta variante concreta. En un modelo de 7B cuantizado en Q4_K_M es esperable una degradación de calidad frente a los pesos sin cuantizar, pero no se aportan mediciones.
- Licencia apache-2.0 heredada del modelo base; el usuario debe revisar también los términos del repositorio original de Mistral para el modelo de partida.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M
- Página de descarga de la cápsula: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M/resolve/main/Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M.siic?download=true
- Modelo original heretic (saidutta69): https://huggingface.co/saidutta69/Mistral-7B-Instruct-v0.3-heretic
- GGUF independiente de saidutta69: https://huggingface.co/saidutta69/Mistral-7B-Instruct-v0.3-heretic/resolve/3c709a5f0068587313cfbb098bd0b23f4709099c/Mistral-7B-Instruct-v0.3-heretic-Q4_K_M.gguf
- Modelo base GGUF (DuoNeural): https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF
- Archivo base Q4_K_M de DuoNeural: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/resolve/faffb3a6b9f31636d7e974217824ee7375621aa1/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf
- Explorador de cápsulas: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Mistral-7B-Instruct-v0.3-DuoNeural-Q4_K_M
- Colección de las seis cápsulas Mistral: https://huggingface.co/collections/superiilab/sii-capsules-mistral-7b-6b30eaa63195a1105be664eb
- Página del producto y chat local: https://superii.site/models/releases/sii/Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro firmado (receipt): https://superii.site/torrents/Mistral-7B-Instruct-v0.3/Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Dataset de recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo BitTorrent: https://superii.site/torrent#Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M
- Descarga directa alternativa: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M
- Magnet: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M&mode=magnet
- Torrent: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-Heretic-Q4_K_M&mode=torrent
