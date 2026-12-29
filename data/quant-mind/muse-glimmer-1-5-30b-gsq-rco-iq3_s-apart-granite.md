# quant-mind/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-apart-granite

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-apart-granite es una cuantización en formato `.granite` del modelo multimodal de 30.000 millones de parámetros `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `quant-mind` el 28 de diciembre de 2026. El archivo consolida en un único paquete los pesos cuantizados en IQ3_S, el tokenizador, la configuración del modelo base y el borrador DFlash 2 de Meta para decodificación especulativa.

Su relevancia es logística más que algorítmica: el objetivo es ejecutar un modelo de 30B con entrada de imagen y texto en un par de RTX 3090 en paralelo de tensores, algo inviable con los pesos en BF16. Según la model card, los bloques IQ3_S se copian bit a bit desde `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF` sin cuantizar de nuevo, y se reparten en dos particiones para las dos tarjetas, con 64 columnas por entrada preservadas en FP16 ("apart") seleccionadas mediante la matriz de importancia de `unsloth/Muse-Glimmer-1.5-30B-GGUF`.

No es un checkpoint estándar: no es GGUF ni safetensors y solo lo lee el motor Granite (versión `87bc6a75` o posterior), por lo que su utilidad queda restringida a ese entorno de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo transformer, detalle no indicado en la información) |
| Parámetros totales | 30B (según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (según el ejemplo de lanzamiento con `--max-context 1048576`) |
| Tipos de cuantización | IQ3_S (pesos), FP16 en 64 columnas por entrada ("apart"), borrador auxiliar en INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.granite` (archivo único propietario del motor Granite; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `Muse-Glimmer-1.5-30B`. Lo que sí se describe es el proceso de cuantización y empaquetado: los bloques IQ3_S del checkpoint `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF` (revisión `910b6e20`) se reordenan al layout que esperan los kernels de Granite y se dividen en dos particiones para ejecución en tensor paralelo sobre dos GPU. El método se denomina GSQ-RCO en el nombre del repositorio y conserva en FP16 las 64 columnas por entrada con mayor importancia, seleccionadas con la matriz de importancia de `unsloth/Muse-Glimmer-1.5-30B-GGUF`.

El paquete incorpora el borrador DFlash 2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`, revisión `1966a87a`) para decodificación especulativa, con `--spec 16` en el ejemplo de uso, y toma la configuración y el tokenizador de `meta-models/Muse-Glimmer-1.5-30B-INT4` (`a40eef96`). Para procesar imágenes requiere un proyector multimodelo externo, `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`, del repositorio GGUF del autor del modelo base. No se aportan datos sobre tokens de entrenamiento, composición del dataset ni proceso de alineación.

## Capacidades

- Generación de texto con entrada de imagen y texto (`pipeline_tag: image-text-to-text`).
- Contexto anunciado de hasta 1.048.576 tokens en el motor Granite.
- Decodificación especulativa mediante el borrador DFlash 2 incluido en el paquete (`--spec 16`).
- Modo de visión configurable (`--vision dynamic`) con el proyector INT4.
- Capacidades de código implícitas en la evaluación de calidad, que cubre Go y Python.
- Soporte de agentes y tool calling: no disponible explícitamente en la información.
- Idiomas adicionales al inglés y portugués evaluados: no disponibles.

## Casos de uso

- Inferencia multimodal local en dos RTX 3090: el formato `.granite` está pensado para repartir los pesos entre dos tarjetas con tensor paralelo, permitiendo ejecutar un modelo de 30B con visión en hardware de consumo de gama alta.
- Procesamiento de documentos largos con imágenes: el contexto de más de un millón de tokens permite analizar manuales, informes o repositorios completos con capturas intercaladas en una sola pasada.
- Generación asistida de código en Go y Python: la evaluación reportada sobre código (KL de 0,063 en Go y 0,170 en Python respecto a BF16) cubre flujos de autocompletado y revisión en entornos con memoria limitada.
- Flujos agénticos: la evaluación sobre textos de tipo "Agent" (KL de 0,046 y 92,5 % de coincidencia en el token superior) respalda experimentación con cadenas de razonamiento y llamadas a herramientas, aunque la model card no documenta soporte formal de function calling.
- Evaluación comparativa de cuantización: el paquete sirve de referencia reproducible con SHA-256 fijado (`83c76d...f0cc`) para medir la degradación de cuantizaciones de 3 bits frente al release BF16.
- Prototipado de decodificación especulativa: la inclusión del borrador DFlash 2 y del parámetro `--spec` permite medir ganancias de rendimiento con borradores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La única tabla aportada mide divergencia KL frente al modelo BF16 sobre 59.911 filas de cinco dominios, en nats, con intervalos de confianza del 95 %:

| Dominio | KL | Mismo token superior |
|---|---:|---:|
| Inglés | 0,098 [0,075; 0,124] | 89,9 % |
| Portugués | 0,086 [0,075; 0,097] | 88,9 % |
| Go | 0,063 [0,045; 0,084] | 94,1 % |
| Python | 0,170 [0,148; 0,193] | 89,3 % |
| Agent | 0,046 [0,038; 0,055] | 92,5 % |
| Media | 0,093 [0,085; 0,101] | 90,9 % |

## Requisitos de hardware

- Dos GPU en tensor paralelo (`--gpu 0,1`), objetivo declarado: dos RTX 3090 (24 GB cada una). El repositorio ocupa 15,3 GB, por lo que los pesos IQ3_S más el borrador INT4 caben con holgura en 48 GB combinados, dejando espacio para la caché KV del contexto largo.
- No cabe en una GPU de consumo de 24 GB si se mantiene el reparto previsto por el empaquetado; la model card no contempla ejecución en tarjeta única.
- Requiere el proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` para entrada de imagen.
- Motor de despliegue: exclusivamente Granite (`87bc6a75` o posterior). No es utilizable con vLLM, llama.cpp, Ollama ni TGI.
- VRAM exacta, latencia y throughput: no disponibles en la información. La decodificación especulativa con `--spec 16` y el borrador DFlash 2 están orientados a reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| quant-mind/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-apart-granite | 30B | 1.048.576 | `.granite` | Apache 2.0 | Solo Granite |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B | no disponible | GGUF (IQ3_S) | no disponible | Motores GGUF |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | safetensors (INT4) | no disponible | Frameworks estándar |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | GGUF | no disponible | Motores GGUF |

Las tres alternativas son artefactos del mismo modelo base, no modelos distintos: la diferencia está en el formato de empaquetado, el motor compatible y el reparto entre GPU.

## Limitaciones y advertencias

- Formato propietario: sin Granite, el archivo no puede cargarse en ningún framework habitual; no hay exportación documentada a GGUF ni safetensors.
- La cuantización IQ3_S introduce degradación medible frente a BF16, especialmente en Python (KL 0,170 y 89,3 % de coincidencia en el token superior, el peor resultado de la tabla).
- Requiere el proyector multimodal de otro repositorio para procesar imágenes; sin él, el pipeline image-text-to-text no función correctamente.
- El ejemplo de la model card usa un contexto de 1.048.576 tokens, pero no se documenta el consumo real de memoria KV requerido para sostenerlo en dos RTX 3090.
- No se documentan sesgos, restricciones de idioma ni proceso de alineación del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de pruebas independientes.
- Licencia Apache 2.0 declarada en el repositorio; debe verificarse que el modelo base y los artefactos de origen compartan términos compatibles para uso comercial, ya que la información disponible no los detalla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quant-mind/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-apart-granite
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base con proyector multimodal: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Borrador de decodificación especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Checkpoint INT4 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Bloques IQ3_S de origen: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Matriz de importancia: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Motor Granite: https://github.com/quantforge-br/granite
