# xymoxy/Moxy-Bilge-9B-Base-TR-GGUF

## Resumen

Moxy-Bilge-9B-Base-TR-GGUF es una cuantización comunitaria en formato GGUF del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). El modelo original es un transformer decoder-only de 9.031.693.312 parámetros (9B) entrenado fundamentalmente para turco, con soporte secundario de inglés. Este repositorio, publicado por el usuario xymoxy, ofrece los pesos convertidos para su ejecución local con llama.cpp, Ollama y LM Studio.

La relevancia de esta ficha reside en dos factores. Primero, Bilge-9B-Base es uno de los pocos modelos base abiertos de tamaño medio entrenados específicamente para turco por una institución pública, lo que lo convierte en una referencia para la investigación en lenguas de recursos medios. Segundo, la cuantización incluye dos variantes de tamaño (6G y Q4) con dos tokenizadores distintos: uno que respeta la regla original de Bilge —integrada en llama.cpp en diciembre de 2026— y otro compatible con implementaciones más antiguas mediante el tokenizador `zonos3`.

Es importante subrayar que se trata de un modelo base, no de un modelo de chat: no sigue instrucciones y debe usarse mediante continuación de texto con plantillas del tipo `Soru: … Cevap:`. Esta ficha documenta exclusivamente la versión GGUF cuantizada, no el modelo original en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parámetros totales | 9.031.693.312 (9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Dos variantes GGUF: 6G (~6 GB) y Q4 (5,51 GB); matriz de importancia `imatrix-tr.gguf` incluida |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia comunitaria de Bilge) |
| Formato de pesos | GGUF (llama.cpp), con Modelfile para Ollama |

## Arquitectura y entrenamiento

La información disponible confirma que Bilge-9B-Base es un modelo transformer de 9B parámetros, pero no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO. El modelo se distribuye como modelo base, lo que implica que fue entrenado para modelado de lenguaje (predicción del siguiente token) y no para seguir instrucciones ni mantener conversaciones. El tokenizador es una pieza técnica destacable: utiliza una regla propia que segmenta los sufijos turcos con apóstrofo (`Türkiye'de`) tal como aparecen en el corpus de entrenamiento, en lugar de la regla `llama-bpe` habitual, pensada para contracciones inglesas.

La cuantización de xymoxy incorpora una matriz de importancia (`imatrix-tr.gguf`) generada sobre texto turco, lo que mejora la preservación de pesos relevantes para ese idioma. Se ofrecen dos tamaños: 6G, más cercano al modelo original, y Q4, más pequeño. Además, cada tamaño tiene una variante `-uyumlu` (compatible) que sustituye la regla de tokenización original por `zonos3`, ya presente en Ollama y LM Studio; según las mediciones del autor sobre un texto de Wikipedia turca de 29.734 tokens, la diferencia entre ambas reglas afecta solo al 0,04 % de los tokens, limitada a espacios al final de línea.

## Capacidades

- Continuación de texto en turco e inglés: es la función principal de un modelo base; requiere plantillas de prompt con ejemplos para obtener respuestas útiles.
- Razonamiento aritmético básico mediante few-shot prompting (el autor reporta resolución de problemas de GSM8K-TR con cinco ejemplos resueltos en el prompt).
- Modelado de lenguaje para fine-tuning posterior: sirve como punto de partida para ajuste supervisado, DPO o instrucción en turco.
- Generación de texto libre, resúmenes y reescritura cuando se guía con un prefijo adecuado.
- No dispone de soporte nativo de tool calling ni de function calling.
- No implementa agentes ni razonamiento multi-paso de forma nativa.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado a turco e inglés; no se documentan otras lenguas.

## Casos de uso

- Fine-tuning para atención al cliente en turco: al ser un modelo base de 9B con licencia comunitaria, puede ajustarse con pares pregunta-respuesta para desplegar un asistente sectorial (banca, telecomunicaciones, administración pública) ejecutable en local.
- Generación aumentada por recuperación (RAG) sobre corpus turcos: el modelo puede completar respuestas a partir de fragmentos recuperados usando plantillas `Soru: … Cevap:`, con la ventaja de que los pesos caben en equipos de 16 GB de RAM.
- Evaluación de tokenizadores y técnicas de cuantización: el repositorio incluye dos variantes de tokenizador y una matriz de importancia, lo que lo convierte en un banco de pruebas útil para estudiar el impacto de la tokenización en lenguas aglutinantes.
- Investigación lingüística sobre turco: permite analizar cómo un modelo entrenado con una segmentación morfológica específica maneja sufijos, apóstrofos y aglutinación, comparándolo con modelos entrenados con tokenizadores BPE genéricos.
- Generación de texto asistida en entornos sin conectividad: al ejecutarse con llama.cpp u Ollama en un portátil con 16 GB de memoria (probado en un MacBook Pro M5), es apto para entornos aislados o con requisitos de soberanía de datos.
- Prototipado de pipelines de NLP en turco: clasificación, etiquetado y generación de datos sintéticos mediante continuación de texto, antes de invertir en modelos mayores o en APIs comerciales.
- Educación e investigación académica: al proceder de una institución pública turca y contar con licencia comunitaria, facilita la reproducibilidad en estudios sobre modelos de lengua de recursos medios.

## Benchmarks y rendimiento

El autor publica mediciones parciales sobre los conjuntos de prueba turcos de BİLGEM, ejecutadas en un MacBook Pro M5 con 16 GB de memoria usando llama.cpp y tomando como referencia la cuantización Q8_0 del modelo. La tabla de la model card aparece truncada en la información disponible, por lo que solo se puede reproducir el encabezado y un resultado adicional documentado en el texto.

| Tarea | Métrica | Q8_0 | 6G | Q4 |
|---|---|---|---|---|
| ARC-Challenge (turco) | No disponible (tabla truncada) | No disponible | No disponible | No disponible |
| GSM8K-TR (primeras 100 preguntas, 5 ejemplos resueltos) | Aciertos | No disponible | 62 con repeat_penalty 1.0; 2 con repeat_penalty 1.1 | No disponible |

El dato más relevante es la sensibilidad a la penalización por repetición: con `repeat_penalty` 1.0 el modelo 6G resuelve 62 de 100 problemas de GSM8K-TR, mientras que con 1.1 cae a 2. Esto se debe a que el tokenizador de Bilge separa el espacio anterior a los números como token independiente, y la penalización castiga ese token frecuente, haciendo que el modelo evite escribir cifras. El resto de resultados de las cuatro suites turcas de BİLGEM no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: unos 6 GB para la variante 6G y 5,5 GB para Q4, más el espacio de contexto y el overhead de llama.cpp; en la práctica, entre 7 y 8 GB de memoria total.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070) y en Apple Silicon con 16 GB unificados; el autor lo probó en un MacBook Pro M5 de 16 GB.
- GPU profesionales: A100, H100 y L40S pueden ejecutarlo con holgura y permiten contextos largos y mayor paralelismo, aunque para 9B en GGUF resultan sobredimensionadas.
- Despliegue: llama.cpp (requiere compilar desde `master` para los archivos con tokenizador original, ya que la regla de Bilge se integró en el PR #34408 del 11 de diciembre de 2026 y no hay release publicada a 13 de diciembre de 2026), Ollama (con los archivos `-uyumlu` y el Modelfile incluido), LM Studio (con `-uyumlu` y penalización de repetición ajustada a 1.0). No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Moxy-Bilge-9B-Base-TR-GGUF | 9B | No disponible | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base (original) | 9B | No disponible | tr, en | bilge-community-1.0 | safetensors |
| Orkhon-Bilge-9B-base-GGUF | 9B | No disponible | tr, en | Derivada de Bilge | GGUF |
| Otros modelos base de 9B para turco | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo original de BİLGEM y con la cuantización alternativa de OrkhonAI, que el propio autor cita como referencia para medir la divergencia entre tokenizadores (0,08 % frente al 0,04 % de su propia medición). No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo como chatbot sin fine-tuning produce continuaciones de texto, no respuestas.
- La penalización por repetición debe fijarse en 1.0; con el valor 1.1 que aplican por defecto Ollama y LM Studio, el rendimiento aritmético se desploma (de 62 a 2 aciertos en las primeras 100 preguntas de GSM8K-TR).
- Los archivos con tokenizador original solo funcionan en compilaciones de llama.cpp posteriores al PR #34408; Ollama (0.40.22 a 13 de diciembre de 2026) y LM Studio (0.4.26) aún no lo incorporan y requieren los archivos `-uyumlu`.
- El alcance lingüístico se limita a turco e inglés; no hay evidencia de calidad en castellano ni en otras lenguas.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- La licencia bilge-community-1.0 es una licencia comunitaria propia, no una licencia OSI estándar; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El repositorio no está afiliado, probado ni aprobado por TÜBİTAK ni por TÜBİTAK BİLGEM; es un trabajo comunitario independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la calidad de la cuantización más allá de las mediciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xymoxy/Moxy-Bilge-9B-Base-TR-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Sitio oficial de Bilge: https://www.bilge.gov.tr
- Licencia Bilge: https://bilge.gov.tr/license
- Scripts de medición y resultados en crudo: https://github.com/xymoxy/Moxy-Bilge-9B-Base-TR-GGUF
- Pull request del tokenizador de Bilge en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34408
- Cuantización GGUF alternativa de OrkhonAI: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-GGUF
