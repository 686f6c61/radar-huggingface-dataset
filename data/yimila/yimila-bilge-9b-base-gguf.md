# Yimila/yimila-Bilge-9B-Base-GGUF

## Resumen

yimila-Bilge-9B-Base-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base Bilge-9B-Base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del estado turco). Esta versión concreta es una publicación no oficial de la comunidad, elaborada por el usuario Yimila, cuyo objetivo es preservar la calidad del turco en versiones de baja precisión mediante una matriz de importancia (imatrix) calibrada mayoritariamente con texto en turco. El modelo base cuenta con 9.031.693.312 parámetros y está diseñado como un modelo de continuación de texto (base), no como un modelo de chat instruido.

La relevancia de esta ficha reside en dos aspectos. Primero, Bilge es una familia de modelos "Turkish-first", es decir, diseñada con prioridad para el turco, un idioma tradicionalmente infrarrepresentado en los grandes modelos abiertos. Segundo, la cuantización GGUF permite ejecutar un modelo de 9B en hardware de consumo, algo imposible con los pesos BF16 originales. Sin embargo, estos ficheros requieren una versión de llama.cpp que incluya el pre-tokenizer propio de Bilge (PR #34397), todavía no fusionada en la rama principal en el momento de la publicación, lo que limita su uso inmediato con herramientas estándar como LM Studio u Ollama.

El modelo está pensado para investigación, desarrollo y construcción de aplicaciones, y su licencia (Bilge Community License 1.0) incorpora la Apache 2.0 con términos adicionales de atribución y política de marca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles completos no disponibles en la información proporcionada) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servidor usa `-c 16384` (16 384 tokens) |
| Tipos de cuantizacion | Q8_0 (9,60 GB); Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M anunciadas como en proceso de subida |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (Bilge Community License, basada en Apache 2.0 con términos adicionales) |
| Formato de pesos | GGUF (origen en BF16 safetensors de BILGEM-AI/Bilge-9B-base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer decoder-only de 9B parámetros. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de BILGEM-AI/Bilge-9B-base, que no se ha proporcionado en esta búsqueda. Lo que sí se documenta es el proceso de cuantización: los pesos BF16 se convirtieron con `convert_hf_to_gguf.py` sobre una build de llama.cpp con el PR #34397, y la matriz de importancia se calculó sobre el modelo Q8_0 con contexto 512, 412 chunks (aproximadamente 211 000 tokens).

La calibración de la imatrix combina unos 750 000 caracteres de texto turco (FineWeb-2 `tur_Latn` y Wikipedia en turco) con el `calibration_datav3` de bartowski para cubrir inglés, código y multilingüismo. La evaluación se realizó sobre texto turco de web y Wikipedia reservado, sin solapamiento con el conjunto de calibración. Q8_0 se cuantizó sin imatrix; el resto de cuantizaciones la utilizan. La innovación técnica destacable es el pre-tokenizer propio de Bilge, que gestiona correctamente los sufijos con apóstrofo del turco (`Ankara'da`, `İstanbul'dan`); el autor verificó la salida de llama.cpp token a token contra el tokenizer original en 605 textos de prueba.

## Capacidades

- Generación de texto por continuación (modelo base): completa o continúa un texto dado, sin plantilla de chat ni instrucciones.
- Capacidades multilingües limitadas a turco e inglés, con especial énfasis en turco.
- Tokenización exacta del turco, incluidos sufijos con apóstrofo y caracteres propios del idioma (ı, İ, ş, ğ).
- No dispone de modo chat, tool calling, function calling ni razonamiento multi-paso, al ser un modelo base.
- No se documentan capacidades de visión, audio ni modo thinking.
- Uso previsto: investigación, desarrollo y construcción de aplicaciones sobre el modelo base.

## Casos de uso

- Fine-tuning para tareas en turco: al ser un modelo base, sirve como punto de partida para ajuste supervisado en clasificación, resumen o extracción de información en turco, aprovechando su tokenizer nativo y su entrenamiento orientado a ese idioma.
- Generación de texto asistida en turco: continuación de borradores, artículos o documentación con `llama-completion` y muestreo configurado (temp 0.6, top-p 0.9, repeat-penalty 1.1), adecuado para prototipos de escritura.
- Investigación lingüística sobre turco: análisis de morfología y sufijación gracias a la tokenización verificada de formas como `Ankara'da`, útil en estudios de procesamiento del lenguaje natural para lenguas aglutinantes.
- Evaluación de cuantizaciones: el conjunto de ficheros Q8_0 a IQ3_M permite estudiar la degradación de perplejidad en turco según el bit-depth, con datos de calibración documentados y reproducibles.
- Despliegue local en hardware de consumo: la versión Q4_K_M (cuando esté disponible) permite servir el modelo con `llama-server` en una GPU de gama alta de consumo, útil para demos y entornos sin acceso a clúster.
- Base para pipelines de generación por lotes: mediante el endpoint `/completion` de `llama-server`, se puede integrar en procesos de generación masiva de texto en turco con contexto de 16 384 tokens.
- Desarrollo de aplicaciones bilingües turco-inglés: la cobertura de ambos idiomas en la calibración permite construir herramientas que alternen contenido en las dos lenguas, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la tabla de perplejidad en turco está pendiente de cálculo ("Results are being computed and will be added shortly") y que las cuantizaciones Q6_K a IQ3_M están en proceso de subida, por lo que no hay cifras de calidad comparativas.

## Requisitos de hardware

- VRAM estimada para Q8_0: en torno a 9,6 GB de pesos más overhead de contexto; con 16 384 tokens de contexto conviene reservar 12-14 GB.
- VRAM estimada para Q4_K_M (cuando esté disponible): aproximadamente 5,5-6 GB de pesos, con margen para contexto.
- GPU recomendadas: A100, H100 o L40S para producción con contexto largo; RTX 4090 (24 GB) para Q8_0 con holgura; RTX 3090/4080 (16-24 GB) para cuantizaciones intermedias.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y potencialmente en 4070 Ti Super (16 GB) con Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (obligatorio compilar desde el PR #34397 hasta su fusión), `llama-completion` y `llama-server`. LM Studio y Ollama fallarán con `unknown pre-tokenizer type: 'bilge'` hasta que la PR se fusione y se publique.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| yimila-Bilge-9B-Base-GGUF | 9,03B | No disponible (ejemplo con 16 384) | tr, en | bilge-community-1.0 | GGUF | Cuantización no oficial con imatrix en turco; requiere PR de llama.cpp |
| BILGEM-AI/Bilge-9B-base | 9,03B | No disponible | tr, en | bilge-community-1.0 | Safetensors (BF16) | Modelo original; sin cuantizar, requiere más VRAM |
| Alternativas de 9B para turco | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre modelos alternativos de tamaño o tarea comparable en la búsqueda realizada, por lo que la comparativa cuantitativa queda limitada al modelo original frente a su cuantización.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene conversaciones; las salidas pueden ser incorrectas, incompletas o inventadas.
- La cuantización reduce la precisión; las versiones de menor bit (Q3_K_M, IQ3_M) pierden más calidad que las altas, aunque la tabla de perplejidad aún no está publicada.
- Dependencia de una PR no fusionada: los ficheros no cargan en llama.cpp estándar, LM Studio ni Ollama hasta que se integre el pre-tokenizer de Bilge.
- Publicación no oficial: no está afiliada, respaldada ni validada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Licencia con términos adicionales de atribución y política de marca (Bilge Community License 1.0); es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- No debe usarse como asesoramiento profesional, legal, financiero, médico o de seguridad sin revisión humana.
- Riesgo de sesgos y alucinaciones inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo específicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yimila/yimila-Bilge-9B-Base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- PR de llama.cpp con el pre-tokenizer de Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia y política de marca de Bilge: https://bilge.gov.tr/license
- Datos de calibración de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Fichero Q8_0: https://huggingface.co/Yimila/yimila-Bilge-9B-Base-GGUF/blob/main/yimila-Bilge-9B-Base-Q8_0.gguf
