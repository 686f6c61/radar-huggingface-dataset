# thetemirbolatov/Karachay-translator-v1

## Resumen

Karachay-translator-v1 es un sistema híbrido de traducción automática bidireccional entre ruso (`ru`) y karachay-balkar (`krc`), una lengua túrquica de la familia kipchak hablada en el Cáucaso Norte y escrita en cirílico. Lo desarrolla el usuario de Hugging Face `thetemirbolatov` y se apoya en un ajuste fino del modelo NLLB-200 distilled de 600 millones de parámetros de Meta (`facebook/nllb-200-distilled-600M`), una arquitectura encoder-decoder Transformer con 615.073.792 parámetros de pesos.

Su singularidad no reside solo en la red neuronal, sino en la combinación de esta con una base léxica SQLite de 299.724 pares paralelos únicos (`krc_full_dict.db`) que actúa como capa de coincidencia exacta. El pipeline híbrido detecta el idioma de origen por dígrafos característicos (`къ`, `гъ`, `дж`, `нг`), consulta el diccionario y, si no hay coincidencia, segmenta el texto y recurre al modelo neuronal en formato PyTorch o ONNX.

Es relevante ahora porque cubre un par lingüístico de bajos recursos que prácticamente no tiene cobertura en los modelos multilingües generalistas, y lo hace con licencia Apache 2.0, artefactos exportados a ONNX Runtime para inferencia móvil y un repositorio que incluye las curvas de entrenamiento y el script de uso completo. El repositorio ocupa 26,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base NLLB-200 distilled |
| Parametros totales | 615.073.792 (628 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y exportacion ONNX) |
| Idiomas soportados | ruso (`ru`) y karachay-balkar (`krc`); internamente usa el tag túrquico `tat_Cyrl` como espacio de representación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

La base es `facebook/nllb-200-distilled-600M`, un Transformer encoder-decoder seq2seq con tokenizador SentencePiece. Como el karachay-balkar no forma parte del conjunto de idiomas de NLLB-200, el autor utilizó el tag `tat_Cyrl` (tártaro cirílico) emparejado con `rus_Cyrl` como espacio de representación cercano, aprovechando la morfología túrquica común y la aglutinación.

El ajuste se hizo con LoRA (rango `r=24`, `lora_alpha=48`, proyecciones objetivo `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`, `max_grad_norm=0.5`, `warmup_ratio=0.05`) en dos etapas. La primera recorrió 60.000 pares durante 938 pasos con tasa de aprendizaje `1e-4`, reduciendo la pérdida de entrenamiento de 6,0883 a 3,1790. La segunda añadió 37.834 ejemplos limpios en ambos sentidos (`RU → KRC` y `KRC → RU`) con foco en registro conversacional, bajando la pérdida de 3,2586 a 2,8916. Los adaptadores se fusionaron con `merge_and_unload` y el resultado se exportó a ONNX.

El corpus de partida son 299.724 pares únicos que pasaron por limpieza de marcas de diccionario, normalización ortográfica de las consonantes específicas (`къ`, `гъ`, `дж`, `нг`) y filtrado de ruido y duplicados. Sobre ese mismo material se construyó la base SQLite bidireccional que compone el nivel léxico del pipeline híbrido.

## Capacidades

- Traducción bidireccional ruso → karachay-balkar y karachay-balkar → ruso.
- Detección automática del idioma de origen mediante dígrafos propios, afijos y consulta a ambas tablas del diccionario.
- Coincidencia exacta de palabras, expresiones fijas y fraseología con precisión del 100 % sobre la base de 299.724 pares.
- Segmentación sintáctica de oraciones complejas antes de pasar el texto al modelo neuronal.
- Corrector ortográfico final que armoniza afijos duros y blandos (`-гъа`, `-гъан`, `-гъы`, `-гъу`) y preserva latinismos y nombres propios.
- Inferencia en dos motores intercambiables: PyTorch y ONNX Runtime.
- Compatible con la librería `transformers` y con el pipeline `translation`; etiqueta `endpoints_compatible` en el Hub.
- Soporte de funcionamiento offline: el modelo, el tokenizador y la base SQLite se empaquetan en el repositorio.
- No consta soporte de tool calling, uso como agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentos administrativos y trámites oficiales: el pipeline híbrido resuelve términos institucionales recurrentes por coincidencia exacta en la base SQLite y deja el resto al modelo neuronal, lo que reduce el riesgo de términos inventados en formularios y certificados.
- Localización de material educativo en karachay-balkar: el modelo permite volcar lecciones y materiales curriculares del ruso a la lengua local para centros escolares y universidades, con la base léxica asegurando terminología consistente entre asignaturas.
- Soporte y atención ciudadana bilingüe: la detección automática de idioma permite atender consultas escritas indistintamente en ruso o karachay-balkar y responder en el idioma del usuario sin configuración previa.
- Preservación y digitalización léxica: el repositorio incluye la base de 299.724 pares ya normalizada, reutilizable como recurso para proyectos de documentación lingüística, diccionarios en línea y lexicografía computacional.
- Despliegue en dispositivos móviles y entornos sin conectividad: la exportación ONNX (`onnx_mobile/`) está pensada para inferencia multiplataforma, lo que permite apps de traducción de campo en zonas con cobertura limitada de la región del Cáucaso.
- Traducción de contenidos periodísticos y culturales de la diáspora: el ajuste en registro conversacional de la segunda etapa del entrenamiento facilita traducir entrevistas, testimonios y publicaciones de redes sociales.
- Generación de subtítulos y transcripciones bilingües: el modelo puede traducir segmentos cortos de texto provenientes de transcripciones automáticas en ambos sentidos, con el corrector ortográfico reduciendo errores de afijación en la salida karachay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con métricas estándar como MMLU, HumanEval o BLEU.

| Metrica | Valor | Origen |
|---|---|---|
| Cobertura del corpus solo con red neuronal | 31,38 % de las 299.724 entradas | `hybrid_coverage.png` |
| Cobertura del corpus con el pipeline híbrido | 100,00 % de las 299.724 entradas | `hybrid_coverage.png` |
| Perdida de entrenamiento (etapa 1, 60.000 pares) | 6,0883 → 3,1790 (938 pasos, lr 1e-4) | `training_loss_stage1.png` |
| Perdida de entrenamiento (etapa 2, 37.834 ejemplos) | 3,2586 → 2,8916 | `training_loss_stage2.png` |

La métrica de cobertura mide coincidencia exacta frente a la base léxica, no calidad de traducción en sentido amplio: un texto que no exista en el diccionario dependerá del modelo neuronal, cuyo rendimiento gramatical no está cuantificado con BLEU o COMET.

## Requisitos de hardware

- Con 615 millones de parámetros, la inferencia en FP32 requiere aproximadamente 2,5 GB de VRAM entre pesos y estado de decodificación; en FP16 o BF16 baja a unos 1,3 GB.
- GPU de datacenter recomendadas: A100, H100, L40S o L4 para despliegue en servidor con batching.
- GPU de consumo: cabe sin problema en RTX 4090, RTX 4080, RTX 3090 y, con FP16, incluso en tarjetas de 8 GB como RTX 3070 o RTX 4060.
- Es viable también en CPU para volúmenes moderados, dado el tamaño reducido del modelo y la disponibilidad de artefactos ONNX Runtime.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM`, los propios ficheros ONNX del repositorio, y exportación adicional a TGI o vLLM; no se indican recetas específicas para llama.cpp u Ollama.
- No se han publicado cifras de latencia ni throughput en la información disponible.
- El repositorio completo pesa 26,5 GB, por lo que conviene descargar únicamente los subdirectorios necesarios (`pytorch_full/` u `onnx_mobile/` más `krc_full_dict.db`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Karachay-translator-v1 | 615 M | no disponible | `ru`, `krc` | Apache 2.0 | Base NLLB-200 distilled + LoRA + capa SQLite de 299.724 pares |
| `facebook/nllb-200-distilled-600M` | 615 M (sin adaptar) | no disponible | 200 idiomas | CC-BY-NC 4.0 | Multilingüe generalista, sin karachay-balkar explícito; uso comercial restringido por licencia |
| `facebook/nllb-200-distilled-1.3B` | 1,3 B | no disponible | 200 idiomas | CC-BY-NC 4.0 | Mayor capacidad general, sin cobertura del par `ru`–`krc` |
| Opus-MT / Helsinki-NLP por pares | entre 70 M y 300 M | no disponible | pares específicos | variable (MIT/CC-BY) | No hay publicación conocida para `ru`–`krc` en la información disponible |

## Limitaciones y advertencias

- El modelo no fue entrenado con el tag `krc` original de NLLB sino con `tat_Cyrl`, una aproximación al espacio túrquico; el texto karachay fuera del dominio del corpus puede sufrir transferencias léxicas del tártaro.
- La métrica del 100 % de cobertura se refiere a coincidencia exacta con la base SQLite, no a corrección gramatical en frases libres; para textos nuevos la cobertura efectiva depende del modelo neuronal, cuya calidad no está cuantificada.
- Riesgo de alucinación e invención de formas léxicas en entradas poco representadas, especialmente con arcaísmos, términos técnicos modernos y topónimos.
- No hay evidencia publicada de evaluación en BLEU, chrF o COMET, ni de sesgos medidos; la validación se limita a curvas de pérdida y cobertura.
- El repositorio ocupa 26,5 GB y la base SQLite debe adjuntarse en tiempo de ejecución para replicar el comportamiento completo; sin ella, el sistema se reduce al modelo neuronal del 31,38 % de cobertura.
- Es un pipeline de dos etapas con heurísticas (detección por dígrafos, segmentación sintáctica y corrección de afijos) que pueden fallar en textos mixtos o con código cambiado de alfabeto.
- Aunque la licencia es Apache 2.0 y el material derivado del NLLB-200 está redistribuido bajo esa licencia en este repositorio, conviene revisar la compatibilidad con la licencia CC-BY-NC del modelo base original antes de un uso comercial a gran escala.
- No consta soporte multilingüe fuera del par `ru`–`krc`; introducir un tercer idioma no está garantizado y probablemente degrade la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetemirbolatov/Karachay-translator-v1
- Modelo base original: https://huggingface.co/facebook/nllb-200-distilled-600M
- Documentación de NLLB-200 en Transformers: https://huggingface.co/docs/transformers/model_doc/nllb
- Artefactos incluidos en el repositorio: `pytorch_full/`, `onnx_mobile/`, `krc_full_dict.db`, `training_loss_stage1.png`, `training_loss_stage2.png`, `hybrid_coverage.png`
- ONNX Runtime: https://onnxruntime.ai/
