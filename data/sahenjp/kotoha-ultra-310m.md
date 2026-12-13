# sahenjp/kotoha-ultra-310m

## Resumen

Kotoha Ultra 310M es un modelo de lenguaje compacto (309,5 millones de parámetros) desarrollado por sahenjp, pensado específicamente para tareas de conversión kana-kanji y reranking contextual dentro del sistema de entrada japonés (IME) Kotoha. No es un modelo de propósito general: su función es actuar como componente neuronal local que desambigua y reordena candidatos de conversión en japonés, sustituyendo o complementando los motores estadísticos tradicionales de un IME.

El modelo se distribuye únicamente en formato GGUF con cuantización Q8_0 (317,7 MiB), lo que lo hace apto para ejecución local en CPU sin GPU dedicada, un requisito habitual en el contexto de un IME que debe responder con latencia mínima en cada pulsación de tecla. Su tamaño reducido y su licencia MIT lo convierten en una pieza integrable en herramientas de escritorio sin dependencias de servicios en la nube.

Es relevante ahora porque representa una tendencia creciente: modelos pequeños y especializados que se ejecutan en el dispositivo para tareas concretas de NLP, en lugar de recurrir a LLM generales de gran tamaño. La información pública disponible es escasa (sin pipeline declarado, sin datos de entrenamiento ni benchmarks), por lo que esta ficha se limita a lo verificable en la model card y los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 309.504.000 (309,5 M) |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única publicada) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 0,3 GB; también hay metadatos safetensors con el recuento de parámetros) |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo (no se especifica si es un transformer denso, una variante con atención lineal u otra topología). El recuento de parámetros (309,5 M) y el tamaño del archivo Q8_0 (317,7 MiB) son coherentes con un transformer pequeño, pero la model card no detalla capas, dimensiones ocultas ni mecanismo de atención.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición del dataset, proporción de texto japonés frente a inglés), ni sobre si se aplicaron técnicas de ajuste como RLHF, DPO o fine-tuning supervisado específico para la tarea de conversión kana-kanji. La única innovación documentada es su propósito: reranking contextual de candidatos de conversión dentro del pipeline del IME Kotoha, integrado mediante configuración (`enable_neural: true` y `model_path`).

## Capacidades

- Conversión kana-kanji: genera y desambigua candidatos de conversión de lectura fonética (kana) a caracteres kanji en japonés.
- Reranking contextual: reordena candidatos de conversión según el contexto de la frase, no solo según la lectura aislada.
- Ejecución local: diseñado para inferencia en el dispositivo mediante llama.cpp/GGUF, sin dependencia de API externa.
- Integración con IME: se conecta al sistema Kotoha a través de su archivo de configuración y se activa como motor neuronal.
- Soporte de japonés e inglés: los metadatos declaran ambos idiomas, aunque la función principal es el procesamiento del japonés.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Conversión kana-kanji en escritorio: integrado en el IME Kotoha, el modelo recibe la lectura en kana y devuelve los candidatos kanji ordenados por probabilidad contextual, mejorando la precisión frente a un diccionario estático.
- Reranking de candidatos en tiempo real: al escribir una frase, el modelo reordena las alternativas de conversión según las palabras vecinas, reduciendo la necesidad de correcciones manuales del usuario.
- Procesamiento de texto japonés sin conexión: al ejecutarse en local con GGUF, permite usar el IME en entornos air-gapped o con requisitos de privacidad, sin enviar pulsaciones a servidores externos.
- Integración en pipelines de NLP japoneses: puede emplearse como componente de desambiguación léxica en herramientas de normalización de texto o preprocesado para otros modelos.
- Desarrollo de IME personalizados: al ser MIT y de tamaño reducido, sirve como base o referencia para quien construya un motor de conversión neuronal propio sobre Kotoha u otro IME.
- Evaluación de modelos pequeños en dispositivos de bajos recursos: su huella de ~318 MiB en Q8_0 lo hace útil como caso de estudio de inferencia en CPU para tareas de NLP acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; al ser GGUF Q8_0 de ~318 MiB, la inferencia puede ejecutarse en CPU con unos pocos cientos de MiB de RAM.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución local en CPU dentro de un IME, donde la latencia por pulsación es crítica.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior), aunque no es el escenario de despliegue previsto.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF; la integración documentada es a través del IME Kotoha (`kotoha-settings` o `config.json`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo de nicho (reranking para IME japonés) sin benchmarks ni alternativas citadas por el autor.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Kotoha Ultra 310M | 309,5 M | no disponible | MIT | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy limitada: no hay datos de arquitectura, entrenamiento, contexto ni evaluación, lo que impide validar su calidad objetivamente.
- Especialización estrecha: está diseñado para conversión kana-kanji y reranking en un IME; no es adecuado como modelo de propósito general, chat o generación libre de texto.
- Riesgo de alucinación: como cualquier modelo neuronal, puede proponer conversiones incorrectas; en un IME esto se traduce en candidatos erróneos que el usuario debe corregir.
- Sesgos: no documentados; al no conocerse el corpus de entrenamiento, no se puede evaluar el sesgo léxico o de dominio.
- Idiomas: aunque declara inglés, su utilidad fuera del japonés es dudosa y no está documentada.
- Licencia: MIT permite uso comercial y modificación, pero conviene conservar el aviso de copyright; no hay restricciones adicionales documentadas.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/kotoha-ultra-310m
- Repositorio del IME Kotoha: https://github.com/sahenjp/kotoha
