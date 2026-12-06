# nishtahir/tome-d1

## Resumen

`tome-d1` es un modelo de difusión discreta sobre conjuntos (discrete set diffusion) desarrollado por el usuario nishtahir y publicado en Hugging Face bajo licencia MIT. Su tarea no es la generación de texto convencional, sino la construcción de barajas del formato Commander de Magic: The Gathering: dado un comandante y, opcionalmente, una descripción en lenguaje natural, el modelo genera conjuntos de cartas que forman una baraja coherente. Se apoya en el modelo base `nishtahir/tome-bert-1`, cuyos vectores de similitud y sinergia quedan congelados dentro del checkpoint.

Técnicamente no es un transformer autoregresivo al uso, sino un Set Transformer bidireccional con condicionamiento AdaLN-Zero que opera sobre tokens de conjuntos (Set-BPE) derivados de una tokenización NPMI de bundles de cartas. Con 302.722.781 parámetros totales y un repositorio de 0,8 GB, el modelo no expone una longitud de contexto en tokens de texto en el sentido habitual: la "ventana" es el conjunto de cartas de la baraja y la dimensión del prompt textual viene acotada por `text_max_length` de su configuración.

Es relevante ahora porque ejemplifica una línea poco común de modelos de difusión aplicados a dominios estructurados y combinatorios (barajas de 99 cartas con restricciones de singleton, identidad de color y presupuesto), además de incorporar un cabezal crítico por token que permite edición por corte y relleno durante la difusión inversa. Es contenido no oficial de fans, no afiliado a Wizards of the Coast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set Transformer bidireccional con condicionamiento AdaLN-Zero (difusión discreta sobre conjuntos) |
| Parametros totales | 302.722.781 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de texto; el prompt natural se trunca a `text_max_length` (valor no publicado en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con `tokenizer.json` (Set-BPE) y `text_tokenizer/` (ModernBERT) |

## Arquitectura y entrenamiento

El modelo implementa difusión discreta sobre conjuntos: parte de una baraja vacía o parcial y aplica pasos de difusión inversa para ir rellenando tokens de cartas y bundles. La columna vertebral es un Set Transformer bidireccional (permutación-invariante) con modulación AdaLN-Zero, condicionado por el paso de difusión `t`, el comandante (`cmd_ids`/`cmd_mask`), las cartas ya activas (`active_ids`/`active_mask`), características de presupuesto (`budget_feat`, 4 dimensiones) y, si existe codificador de texto, el embedding del prompt. Los comandantes se representan solo con características de contenido, lo que permite generalizar a comandantes no vistos durante el entrenamiento.

La tokenización opera sobre el vocabulario Set-BPE (`tokenizer.json`), que agrupa cartas y bundles según asociaciones NPMI (normalized pointwise mutual information), es decir, coocurrencia estadística en barajas. El checkpoint incorpora congelados los vectores de similitud de `tome-bert-1`, vectores de sinergia y características estructuradas de cartas. Un cabezal crítico por token (`critic scores`) permite la edición por corte y relleno durante la difusión inversa. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de barajas de Commander como conjuntos de cartas, condicionadas por comandante.
- Condicionamiento por prompt en lenguaje natural cuando el checkpoint incluye codificador de texto (`has_text_encoder`), por ejemplo "Casual green-black graveyard deck under $100".
- Generalización a comandantes no vistos gracias al uso exclusivo de características de contenido.
- Edición por corte y relleno mediante el cabezal crítico por token durante la difusión inversa.
- Salida de logits por token (`add_logits`) y puntuaciones críticas, no texto.
- Extracción de características (pipeline `feature-extraction`).
- No soporta tool calling, function calling, agentes multi-paso ni multimodalidad según la información disponible.

## Casos de uso

- Asistente de construcción de barajas: dado un comandante, generar propuestas iniciales de 99 cartas que el usuario refina; el modelo generaliza a comandantes nuevos al usar solo rasgos de contenido.
- Filtrado por presupuesto: usar `budget_feat` para condicionar barajas económicas (por ejemplo, menos de 100 dólares) y comparar alternativas.
- Edición interactiva de barajas: emplear el cabezal crítico para identificar cartas de baja puntuación y aplicar corte y relleno sin regenerar la baraja completa.
- Exploración temática por lenguaje natural: condicionar con prompts como "graveyard deck" o "tokens deck" para obtener arquetipos coherentes con la descripción.
- Investigación en difusión discreta: servir como banco de pruebas para modelos de difusión sobre conjuntos estructurados con restricciones combinatorias.
- Herramientas de comunidad y contenido: integrar en webs o bots de fans que sugieran barajas, siempre con la debida atribución y respetando la licencia MIT.
- Análisis de sinergia: extraer los vectores de similitud y sinergia congelados para estudiar relaciones entre cartas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 (302,7 M de parámetros) y unos 0,7 GB en fp16/bf16; el repositorio ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo autoregresivo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tome-d1 | 302,7 M | no disponible (prompt truncado a `text_max_length`) | Difusión discreta de barajas Commander | MIT | Hugging Face |
| tome-bert-1 (base) | no disponible | no disponible | Representaciones de cartas (BERT) | no disponible | Hugging Face |
| Alternativas de generación de barajas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información disponible modelos directamente comparables de difusión discreta para barajas de Magic.

## Limitaciones y advertencias

- El modelo emite logits y puntuaciones críticas; la decodificación de barajas completas requiere aplicar restricciones de identidad de color, singleton y número de cartas por parte del usuario.
- Solo soporta inglés (`en`) en los prompts de texto.
- Riesgo de alucinación en el sentido de generar combinaciones de cartas poco sinérgicas o ilegales si no se aplican las restricciones del formato.
- No se documentan sesgos específicos; al entrenarse sobre barajas de la comunidad, puede reproducir sesgos de popularidad y de arquetipos dominantes.
- Es contenido no oficial de fans, no afiliado a Wizards of the Coast; el uso comercial de nombres y marcas de Magic puede estar restringido por derechos de terceros aunque la licencia del modelo sea MIT.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- No dispone de descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishtahir/tome-d1
- Modelo base: https://huggingface.co/nishtahir/tome-bert-1
