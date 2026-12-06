# straight-no-chaser/ProtLink-Multispecies-HGT

## Resumen

ProtLink-Multispecies-HGT es un modelo de predicción de interacciones proteína-proteína (PPI) desarrollado por el usuario straight-no-chaser. No es un modelo de lenguaje generativo, sino un encoder de grafos heterogéneos (Heterogeneous Graph Transformer, HGT) de 3 capas y 4 cabezas de atención, acoplado a un decodificador MLP para la tarea de link prediction sobre grafos de interactomas. El modelo combina embeddings de proteínas congelados de ESM-2 (variante T33/650M, con pooling de media sobre la última capa de residuos) con redes de interacción específicas de especie y relaciones de ortogrupos, y se evalúa sobre predicción de PPIs humano-humano usando PPIs no humanos y aristas proteína-ortogrupo como contexto de grafo.

El modelo tiene 4.997.149 parámetros entrenables (el encoder HGT y el decodificador MLP); los pesos de ESM-2 no forman parte del checkpoint liberado. Su relevancia es práctica: permite hacer ablaciones controladas sobre el grafo y evaluación con proteínas retenidas (held-out), algo poco habitual en pipelines de PPI publicados. La inferencia es condicionada al grafo: los pesos por sí solos no contienen las features ESM-2, las aristas de contexto PPI ni las pertenencias proteína-ortogrupo, que deben reconstruirse con el mismo esquema de indexación que en entrenamiento.

Se distribuye bajo licencia MIT en formato safetensors con PyTorch, con un repositorio de GitHub asociado que incluye scripts de inferencia y configuración. El número de descargas es bajo (75) y no hay likes, lo que sugiere un modelo de investigación reciente y poco adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogeneous Graph Transformer (HGT), 3 capas, 4 cabezas de atencion, con decodificador MLP para link prediction |
| Parametros totales | 4.997.149 (encoder HGT + MLP; excluye ESM-2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo sobre grafos, no sobre secuencias) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un encoder HGT de 3 capas con 4 cabezas de atención que opera sobre un grafo heterogéneo con al menos tres tipos de nodos (proteínas humanas, proteínas no humanas y ortogrupos) y aristas de interacción PPI y de pertenencia proteína-ortogrupo. Las features iniciales de los nodos proteína provienen de ESM-2 T33/650M congelado, usando la media de los embeddings de residuos de la última capa. Sobre el encoder se aplica un decodificador MLP que puntúa la probabilidad de arista entre dos nodos proteína (link prediction). El pipeline incluye además una línea base "sequence only" para comparar el efecto del contexto de grafo frente al uso exclusivo de embeddings de secuencia.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de fine-tuning con RLHF/DPO (no aplica en este dominio). Sí menciona explícitamente que el modelo se evalúa en predicción de PPIs humano-humano, con PPIs no humanos y aristas proteína-ortogrupo como contexto, y que la API permite ablaciones controladas del grafo y evaluación con proteínas retenidas. La innovación técnica destacable es el uso de un grafo heterogéneo multispecie como contexto para la predicción, junto con la separación limpia entre features de secuencia (ESM-2 congelado) y estructura de grafo (HGT entrenable).

## Capacidades

- Predicción de interacciones proteína-proteína humano-humano mediante link prediction sobre grafos heterogéneos.
- Aprovechamiento de contexto multispecie: incorpora PPIs de especies no humanas como información auxiliar.
- Uso de relaciones proteína-ortogrupo como señal estructural adicional.
- Integración de embeddings de proteínas derivados de ESM-2 T33/650M (media de residuos de la última capa).
- API para ablaciones controladas del grafo (eliminar tipos de nodos o aristas y medir el efecto).
- Evaluación con proteínas retenidas (held-out protein evaluation) para medir generalización.
- Carga verificable con `load_state_dict(..., strict=True)` sobre la arquitectura exacta liberada.
- Puntuación de aristas individuales dados índices de nodos en un grafo de inferencia compatible.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Predicción de nuevas PPIs humanas: dado un grafo de interactoma con proteínas conocidas, puntuar aristas candidatas entre pares de proteínas para priorizar validación experimental (por ejemplo, co-inmunoprecipitación o yeast two-hybrid).
- Priorización de dianas terapéuticas: usar las puntuaciones de interacción para identificar proteínas con alto grado de conexión en módulos funcionales y seleccionar candidatos para estudios de perturbación.
- Transferencia de conocimiento entre especies: aprovechar PPIs de organismos modelo (ratón, levadura, etc.) como contexto para predecir interacciones humanas poco caracterizadas.
- Análisis de ablaciones metodológicas: emplear la API para cuantificar cuánto aporta cada tipo de arista (PPI no humana, proteína-ortogrupo) al rendimiento, útil en publicaciones de bioinformática.
- Evaluación con proteínas retenidas: simular escenarios de generalización a proteínas no vistas durante el entrenamiento, relevante para validar pipelines antes de desplegarlos en producción.
- Enriquecimiento de bases de datos de interactomas: generar candidatos puntuados para complementar recursos como STRING o BioGRID, con revisión posterior por expertos.
- Reproducibilidad y benchmarking: servir como línea base reproducible (MIT, safetensors, script de carga estricto) para comparar nuevas arquitecturas de PPI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene ~5 M de parámetros (~20 MB en fp32, ~10 MB en fp16), por lo que los pesos caben holgadamente en cualquier GPU consumer. Sin embargo, el coste real depende de las features ESM-2 T33/650M (~650 M de parámetros, ~2,6 GB en fp16) y del tamaño del grafo de inferencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para ejecutar ESM-2 650M junto con el grafo; RTX 3060/4060, RTX 4090, A100 o H100 para grafos grandes y lotes de aristas.
- Cabe en GPU consumer: sí, siempre que se disponga de VRAM suficiente para ESM-2 y el grafo (orientativamente 8-16 GB).
- Opciones de despliegue: PyTorch nativo con el `inference.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles. Dependen del tamaño del grafo, del número de aristas a puntuar y del coste de extracción de embeddings ESM-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtLink-Multispecies-HGT | 4,99 M (HGT + MLP) + ESM-2 650M congelado | no aplica (grafo) | PPI link prediction | MIT | Hugging Face + GitHub |
| Línea base "sequence only" (mismo repo) | no disponible | no aplica | PPI link prediction | MIT | Incluida en el repositorio |
| Otros modelos de PPI basados en ESM-2 | no disponible | no aplica | PPI | variable | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- La inferencia es condicionada al grafo: los pesos no incluyen features ESM-2, aristas PPI ni pertenencias a ortogrupos; es obligatorio reconstruir el esquema de indexación exacto usado en entrenamiento.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- Riesgo de sesgo derivado de las bases de datos de PPI utilizadas (posible sobrerrepresentación de proteínas bien estudiadas y de interacciones humano-humano).
- Riesgo de falsos positivos en link prediction: las puntuaciones deben validarse experimentalmente antes de cualquier uso clínico o farmacológico.
- Rendimiento dependiente de la calidad y cobertura del grafo de contexto; grafos incompletos o con indexación distinta pueden degradar las predicciones.
- No se documentan sesgos específicos, limitaciones idiomáticas (no aplica) ni restricciones de uso comercial más allá de la licencia MIT.
- El modelo tiene muy poca adopción (75 descargas, 0 likes) y no se han publicado benchmarks en la información disponible; trátese como resultado de investigación, no como componente listo para producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/straight-no-chaser/ProtLink-Multispecies-HGT
- Repositorio GitHub: https://github.com/straight-no-chaser/ProtLink
- Paper, blog o demo: no disponible en la información proporcionada.
