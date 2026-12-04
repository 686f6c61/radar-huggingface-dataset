# rafiulbiswas/marsad-location

## Resumen

MARSAD Location es un sistema de extracción y resolución de topónimos (geoparsing) construido sobre XLM-RoBERTa base y empaquetado como pipeline de `token-classification`. Lo desarrolla el usuario de Hugging Face rafiulbiswas para el proyecto MARSAD, un observatorio de redes sociales en tiempo real orientado al mundo árabe. El modelo detecta menciones de lugares en textos en árabe, inglés o mixtos y las resuelve contra una jerarquía geográfica real: país > estado/gobernación > condado > ciudad > distrito/punto de interés.

Su rasgo diferencial no es solo la detección, sino la resolución: asigna a cada mención un rol (mencionado, ubicación del autor, origen, destino, negado), marca ambigüedades con candidatos ordenados en lugar de elegir silenciosamente la ciudad más grande, y corrige errores ortográficos frecuentes en redes sociales. Incluye además detección por banderas emoji, coordenadas, códigos de país, abreviaturas y hashtags, lo que lo hace adecuado para texto ruidoso de redes.

El modelo tiene un tamaño de repositorio de 1,2 GB, que incluye pesos, gazetteer y código de inferencia. Está pensado para alimentar visualizaciones de mapa con drill-down país → región → ciudad en un contexto de monitorización de eventos en tiempo casi real (unas 90 publicaciones por segundo en una GPU T4 tras el arranque inicial).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con pipeline de resolución sobre gazetteer |
| Parámetros totales | no disponible (modelo base XLM-RoBERTa base, ~278 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar) e inglés (en), incluidos textos mixtos |
| Licencia | other / mixed-see-readme (licencia mixta, ver README) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El componente neuronal es un fine-tuning de FacebookAI/xlm-roberta-base sobre la tarea de token classification, orientado a reconocimiento de topónimos. Sobre esa salida neuronal se superpone una capa de resolución determinista que consulta un gazetteer empaquetado en el repositorio y aplica reglas de desambiguación: contexto de otros lugares del texto, nombre de país explícito, población (solo cuando un candidato es al menos diez veces mayor y supera los 20 000 habitantes), coherencia con el país del tema monitorizado, presencia de calle en el contexto y contradicción con el contexto.

El sistema combina varias fuentes de detección además del modelo: banderas emoji, coordenadas geográficas, códigos de país (TR, KSA), abreviaturas, palabras estiradas (por ejemplo Doooha) y hashtags, con modos exacto o parcial configurables. El conjunto de datos de entrenamiento declarado es rsuwaileh/IDRISI. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco se detalla ninguna innovación de decodificación especulativa o atención lineal.

## Capacidades

- Detección de menciones de lugares en árabe, inglés y textos mixtos, con puntuación de confianza por mención.
- Resolución a jerarquía geográfica completa: país, estado/gobernación, condado, ciudad, distrito, calle, punto de interés y accidentes naturales.
- Asignación de rol a cada lugar: mencionado, ubicación del autor, origen, destino o negado.
- Gestión explícita de ambigüedad: devuelve estado `ambiguous` con candidatos ordenados por nombre, nivel, país, población y puntuación, en lugar de forzar una elección.
- Corrección de errores ortográficos en topónimos (por ejemplo Bangaldesh → Bangladesh).
- Detección de lugares a partir de coordenadas, banderas emoji, códigos de país, abreviaturas, palabras estiradas y hashtags.
- Extracción de la ubicación del autor a partir de autoafirmaciones ("أنا من…", "I live in…") o de un campo de perfil cuando se activa `profile=True`.
- Salida estructurada lista para base de datos mediante `to_rows()`, con una fila por mención.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Monitorización de eventos en redes sociales: el sistema procesa lotes de publicaciones en árabe e inglés a unas 90 publicaciones por segundo en una T4 y agrega los lugares resueltos para alimentar paneles de incidentes en tiempo casi real.
- Mapas con drill-down país → región → ciudad: la salida distingue `resolved` y `country_only`, de modo que la capa de país cuenta resoluciones parciales y la de ciudad solo las completas, excluyendo las menciones negadas.
- Análisis de origen y destino en migración o viajes: los roles `origin` y `destination` permiten reconstruir rutas declaradas en publicaciones del tipo "viajando de X a Y".
- Desambiguación de topónimos conflictivos: casos como Trípoli (Libia o Líbano) se devuelven como ambiguos con candidatos ordenados, lo que evita sesgos hacia la ciudad más poblada en informes analíticos.
- Enriquecimiento de datos para bases de datos geoespaciales: `to_rows()` aplana la salida a una fila por mención, lista para inserción directa en un almacén y posterior consulta por país o ciudad.
- Localización de la audiencia de una cuenta o tema: con `profile=True` se extrae la ubicación declarada en el campo de perfil, útil para segmentar comunidades por región.
- Limpieza de texto ruidoso de redes: la corrección ortográfica y la detección de hashtags y palabras estiradas permiten recuperar topónimos que un NER genérico perdería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara las métricas f1 y accuracy como criterios de evaluación, pero no incluye valores numéricos. El único dato de rendimiento operativo disponible es el throughput de aproximadamente 90 publicaciones por segundo en una GPU T4, con un tiempo de arranque de 40 a 55 segundos por proceso para construir el índice del gazetteer y cargar el modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un XLM-RoBERTa base (~278 M de parámetros) más un gazetteer en memoria, la inferencia en FP32 requiere del orden de 1-2 GB de VRAM, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: el autor reporta funcionamiento en NVIDIA T4; por tamaño del modelo, también debería caber en GPUs consumer con 4 GB o más, como RTX 3050, RTX 3060 o superiores, si bien no se documenta.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del encoder base, aunque no se confirma en la información disponible.
- Opciones de despliegue: el paquete se distribuye con código propio (`marsad_location.LocationExtractor`) que requiere `torch`, `transformers`, `huggingface_hub`, `pandas`, `pyarrow`, `scikit-learn` y `rapidfuzz`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de 40-55 segundos por proceso (carga del modelo e índice del gazetteer); después, unas 90 publicaciones por segundo en T4 con `batch_size=32`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros sistemas de geoparsing o NER de topónimos, ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- La licencia es mixta (`other` / `mixed-see-readme`): es imprescindible revisar el README completo antes de cualquier uso comercial, ya que las condiciones pueden variar entre componentes (pesos, gazetteer, código).
- La resolución depende de la cobertura del gazetteer empaquetado: los lugares ausentes se devuelven como `unresolved`, lo que puede infrarepresentar zonas rurales o topónimos menores.
- Solo se declaran árabe e inglés; el rendimiento en otros idiomas o en transliteraciones no está documentado.
- El modelo base es XLM-RoBERTa base, con la longitud de contexto limitada que ello implica; textos muy largos pueden requerir truncado o segmentación, aunque el límite exacto no se especifica.
- El sistema puede devolver estado `ambiguous` con frecuencia en topónimos homónimos; los consumidores deben decidir cómo tratar esos casos y no asumir una resolución única.
- No se documentan sesgos específicos ni tasas de alucinación medidas; como todo NER, puede producir falsos positivos en palabras que coinciden con topónimos.
- El arranque de 40-55 segundos por proceso desaconseja patrones de despliegue que creen el extractor por petición; debe instanciarse una vez por proceso.
- No se documenta soporte para tool calling, agentes ni razonamiento multi-paso, por lo que no debe emplearse como sustituto de un LLM generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiulbiswas/marsad-location
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset declarado: https://huggingface.co/datasets/rsuwaileh/IDRISI
