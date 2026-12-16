# shakku-2007/adaption_ad_dark_pattern_eval_augment

## Resumen

`adaption_ad_dark_pattern_eval_augment` es un clasificador de texto publicado por el usuario shakku-2007 en Hugging Face, orientado a la deteccion de patrones oscuros (dark patterns) y publicidad digital enganosa. El repositorio se presenta como un "AI Digital Advertisement & Dark Pattern Compliance Auditor" y clasifica fragmentos de anuncios en categorias como publicidad encubierta, afirmaciones no verificadas, urgencia falsa, confirm shaming, "AI slop", drip pricing y anuncios conformes.

La ficha tecnica presenta una contradiccion relevante: los metadatos de Hugging Face indican que el modelo base es `Qwen/Qwen3.5-2B`, que la libreria es `peft` (adaptadores LoRA sobre un transformer) y que los pesos estan en `safetensors`, mientras que la model card describe un pipeline clasico de scikit-learn con TF-IDF y regresion logistica. El tamano del repositorio (0,2 GB) es compatible con adaptadores PEFT sobre un modelo de 2B, no con un modelo TF-IDF. Esta discrepancia debe resolverse antes de cualquier uso en produccion.

El modelo solo declara soporte para ingles, tiene 25 descargas y 0 likes, y su evaluacion reportada (100 % de exactitud sobre 300 muestras sinteticas) no constituye evidencia de generalizacion a datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con certeza: los metadatos apuntan a adaptadores PEFT (LoRA) sobre Qwen/Qwen3.5-2B; la model card describe TF-IDF + regresion logistica |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; tamano de adaptadores no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (segun metadatos); la model card menciona JSONL como formato de datos |
| Libreria | peft |
| Pipeline | text-classification |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Etiquetas | dark-pattern-detection, scikit-learn, machine-learning |

## Arquitectura y entrenamiento

Los metadatos de Hugging Face describen un modelo basado en `Qwen/Qwen3.5-2B` con adaptadores PEFT almacenados en `safetensors`, lo que sugiere un ajuste fino parametrizado eficiente (LoRA o similar) para una tarea de clasificacion de texto. Sin embargo, la model card afirma explicitamente que el sistema utiliza extraccion de caracteristicas TF-IDF y regresion logistica implementados en scikit-learn, entrenados en Google Colab sobre un dataset sintetico de anuncios digitales indios en formato JSONL.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica referencia al entrenamiento es la evaluacion sobre 300 muestras de validacion sinteticas, con metricas reportadas de exactitud, precision, recall y F1 de 1,00. El propio autor advierte que estos resultados provienen de datos sinteticos y requieren validacion independiente en el mundo real.

## Capacidades

- Clasificacion de texto en siete categorias relacionadas con publicidad enganosa: publicidad encubierta, afirmaciones no verificadas, urgencia falsa, confirm shaming, "AI slop", drip pricing y anuncios conformes.
- Deteccion de patrones oscuros en fragmentos de anuncios digitales.
- Reconocimiento de anuncios que cumplen normativa (clase "compliant advertisement").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Auditoria de creatividades publicitarias en plataformas: el clasificador puede etiquetar anuncios entrantes en categorias de patron oscuro antes de su publicacion, permitiendo revision humana priorizada sobre los casos marcados como sospechosos.
- Monitorizacion de cumplimiento normativo en marketplaces: integrado en un pipeline de ingestion de anuncios, el modelo puede filtrar textos con urgencia falsa o drip pricing y derivarlos a un equipo legal o de compliance.
- Revision de copy en campanas de marketing: un equipo creativo puede pasar borradores por el clasificador para detectar confirm shaming o afirmaciones no verificadas antes de lanzar la campana.
- Deteccion de publicidad encubierta en contenido generado por usuarios: el modelo puede analizar descripciones y comentarios para identificar promociones no declaradas, util en foros, redes sociales o plataformas de reseñas.
- Investigacion academica sobre dark patterns: como punto de partida para construir datasets etiquetados y comparar clasificadores clasicos frente a modelos transformer ajustados.
- Filtrado previo en sistemas de moderacion: usar el clasificador como primera etapa de bajo coste que descarta anuncios claramente conformes y escala el resto a revisiones mas costosas.
- Prototipado de asistentes de transparencia publicitaria: integrado en una extension de navegador o herramienta web que explique al usuario por que un anuncio ha sido marcado.

## Benchmarks y rendimiento

Los unicos resultados publicados aparecen en la model card y corresponden a una validacion sobre 300 muestras sinteticas:

| Metrica | Valor |
|---|---|
| Muestras de validacion | 300 |
| Accuracy | 1,00 (100 %) |
| Precision | 1,00 |
| Recall | 1,00 |
| F1-score | 1,00 |

El autor indica explicitamente que estos resultados proceden de datos sinteticos y requieren pruebas independientes en el mundo real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. Si se trata de adaptadores PEFT sobre Qwen3.5-2B, la inferencia en fp16 requeriria aproximadamente 4-5 GB de VRAM mas el overhead de los adaptadores; si se trata del pipeline TF-IDF + regresion logistica, la inferencia es viable en CPU con muy poca memoria.
- GPU recomendadas: no disponibles. Para el escenario transformer, una RTX 3060/4060 con 8 GB o superior seria suficiente; para el escenario scikit-learn, CPU es suficiente.
- Cabe en consumer GPU: probablemente si, en ambos escenarios, aunque no se especifica.
- Opciones de despliegue: no disponibles. Para el escenario PEFT, vLLM, TGI o transformers con PEFT; para el escenario scikit-learn, un servicio Python con joblib/pickle.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa, ya que la arquitectura real del modelo es ambigua y no hay benchmarks estandar publicados. Como referencia generica de la categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_ad_dark_pattern_eval_augment | No disponible (base Qwen3.5-2B) | No disponible | other | Hugging Face, 25 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | Hugging Face |
| Clasificadores TF-IDF + regresion logistica | N/A | N/A | Variable | Multiples repositorios |

No se identifican alternativas directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contradiccion entre metadatos y model card: los metadatos indican PEFT sobre Qwen3.5-2B con safetensors, mientras la model card describe TF-IDF + regresion logistica. Es imprescindible verificar que artefactos contiene realmente el repositorio antes de usarlo.
- Evaluacion no representativa: las metricas de 1,00 se obtuvieron sobre 300 muestras sinteticas; no hay evidencia de rendimiento en anuncios reales.
- Sesgo de dominio: el dataset de entrenamiento son anuncios digitales indios sinteticos, por lo que el comportamiento en otros mercados, idiomas o formatos es desconocido.
- Idioma: solo se declara ingles; no hay soporte multilingue documentado.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere consultar al autor.
- Riesgo de alucinacion y falsos positivos: al ser un clasificador de texto, puede marcar como enganoso contenido legitimo o dejar pasar patrones oscuros no representados en el entrenamiento.
- Estado del proyecto: el autor lo describe como "initial model training and validation completed", sin despliegue en produccion ni aplicacion web.
- Adopcion muy baja: 25 descargas y 0 likes, sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/shakku-2007/adaption_ad_dark_pattern_eval_augment
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
