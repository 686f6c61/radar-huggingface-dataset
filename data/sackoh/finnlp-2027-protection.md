# sackoh/finnlp-2027-protection

## Resumen

`sackoh/finnlp-2027-protection` es un conjunto de checkpoints de investigación publicados en Hugging Face para estudiar cómo los objetivos de entrenamiento de un detector de privacidad responden a cambios en el formato de los identificadores. No es un modelo completo: el repositorio contiene únicamente adaptadores residuales tipo bottleneck y cabeceras de salida en FP32, sin backbone preentrenado incluido. Los pesos están pensados para cargarse sobre dos bases distintas, `openai/privacy-filter` y `jhu-clsp/mmBERT-base`, y se etiquetan como tarea `token-classification` con foco en privacidad.

El autor, sackoh, lo enmarca como material de investigación para el contexto de FinnLP 2027. Los datos de entrenamiento son ejemplos sintéticos emparejados derivados del dataset `nvidia/Nemotron-PII` (CC BY 4.0), con cambios de visualización aplicados, spans mapeados a un conjunto de ocho categorías y campos de control añadidos. El repositorio ocupa 0,2 GB e incluye únicamente snapshots en safetensors más un manifiesto con el modelo, objetivo, dominio y semilla por ruta de fichero.

Su relevancia es metodológica: permite comparar variantes de objetivo (pares normales, protección con pérdida de peor visualización, ponderación por restricciones de token, controles de agregación y retención, además de variantes legacy y pilotos para estimar varianza) sobre dos backbones con licencias distintas. No debe tratarse como un control de seguridad de producción ni como un modelo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores residuales bottleneck de 16 unidades tras cada bloque y cabecera BILOU de 33 estados, sobre backbone transformer (mmBERT o Privacy Filter) |
| Parametros totales | No disponible (solo se publican adaptadores y cabeceras; el backbone no está incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | other, `upstream-licenses-by-base`: Apache 2.0 para variantes OPF, MIT para variantes mmBERT |
| Formato de pesos | safetensors (más manifiesto de integridad) |

## Arquitectura y entrenamiento

Los checkpoints se construyen como adaptadores residuales de 16 unidades insertados tras cada bloque del backbone, seguidos de una cabecera de etiquetado BILOU con 33 estados. Las variantes se nombran con prefijos `opf` y `mmb` según la base (`openai/privacy-filter` o `jhu-clsp/mmBERT-base`). Los sufijos `F` y `G` identifican paneles sintéticos de finanzas y general; `Mixed` corresponde al entrenamiento emparejado ordinario; `Protect` añade una pérdida sobre la peor ruta de visualización para cobertura y retención de campos; `Weighted` usa restricciones de token. Otros controles varían el requisito de agregación y retención. Los nombres terminados en `legacy` conservan una proyección anterior de etiquetas por espacios para comparaciones controladas, y los ajustes `Pilot` se destinan a estimación de varianza y quedan excluidos de las estimaciones principales.

El entrenamiento parte de ejemplos sintéticos emparejados derivados de `nvidia/Nemotron-PII` bajo CC BY 4.0: se seleccionan ejemplos, se aplican cambios de visualización, se mapean los spans a un conjunto de ocho categorías y se añaden campos controlados. Los pesos de adaptadores y cabeceras se modifican mediante entrenamiento supervisado. No se especifica el número de tokens, la composición detallada del dataset ni si hubo RLHF o DPO. El manifiesto registra la revisión de la base y los digests de parámetros por ruta de fichero.

## Capacidades

- Etiquetado de tokens para detección de información personal identificable en texto en inglés, con 33 estados BILOU y ocho categorías de etiqueta.
- Soporte de dos backbones distintos (OPF y mmBERT) mediante adaptadores entrenados por separado.
- Variantes experimentales para estudiar sensibilidad al formato de visualización de identificadores y retención de campos.
- Comparación controlada entre objetivos de entrenamiento (emparejado, protección, ponderación por token, controles de agregación y retención).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente.
- Multilingüismo: no disponible; solo se declara inglés.

## Casos de uso

- Investigación sobre robustez al formato de PII: usar las variantes `Protect` y los controles para medir cómo cambia la cobertura de detección cuando se altera la visualización de identificadores en los ejemplos emparejados.
- Comparación de bases y licencias: cargar las variantes `opf` y `mmb` sobre sus respectivos backbones para aislar el efecto de la base en la detección bajo el mismo objetivo de entrenamiento.
- Análisis de varianza entre semillas: emplear los ajustes `Pilot` para estimar la variabilidad de las métricas antes de lanzar estimaciones principales.
- Evaluación de retención de campos: comparar `Protect` frente a `Mixed` en escenarios donde interesa no suprimir información legítima además de cubrir spans sensibles.
- Estudios de ablación de objetivos: usar las variantes `Weighted`, `legacy` y los controles de agregación para documentar diferencias metodológicas reproducibles.
- Replicación experimental: reconstruir el pipeline sobre `NVIDIA Nemotron-PII` y verificar los digests del manifiesto para auditoría de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; el repositorio pesa 0,2 GB y solo contiene adaptadores y cabeceras en FP32, pero la inferencia requiere cargar el backbone correspondiente.
- GPU recomendadas: no disponibles; dependen del backbone seleccionado (`jhu-clsp/mmBERT-base` o `openai/privacy-filter`).
- Encaje en GPU de consumo: no disponible; condicionado por el backbone que se cargue.
- Opciones de despliegue: no se documentan; al ser safetensors con arquitectura y tokenizer externos, la carga depende del framework del backbone. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sackoh/finnlp-2027-protection | No disponible (solo adaptadores) | No disponible | other, upstream-licenses-by-base | Hugging Face, 0 descargas, 0 likes |
| openai/privacy-filter | No disponible | No disponible | Apache 2.0 | Backbone base referenciado |
| jhu-clsp/mmBERT-base | No disponible | No disponible | MIT | Backbone base referenciado |

No hay más modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints no son un modelo completo: requieren la base, el tokenizer y la arquitectura correspondientes para funcionar.
- No deben tratarse como un control de seguridad de producción; el autor lo indica explícitamente.
- Un detector puede pasar por alto contenido sensible y suprimir información legítima.
- El estudio emplea entradas sintéticas, permisos estrechamente definidos y spans objetivo designados; se requiere evaluación independiente en el idioma, la institución, los permisos y los costes de error previstos.
- Cobertura lingüística limitada al inglés.
- No se publican métricas, benchmarks ni evaluación externa.
- Restricciones de licencia: dependen de la base (Apache 2.0 para OPF, MIT para mmBERT); la licencia global se registra como `other` con `upstream-licenses-by-base`.
- El repositorio omite texto fuente, identificadores de documentos, predicciones y registros de flujo de trabajo, lo que dificulta la reproducibilidad directa de la evaluación.
- Riesgo de alucinación de etiquetas y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sackoh/finnlp-2027-protection
- Licencias del repositorio: https://huggingface.co/sackoh/finnlp-2027-protection/tree/main
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Backbone OpenAI Privacy Filter: https://huggingface.co/openai/privacy-filter
- Backbone mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
