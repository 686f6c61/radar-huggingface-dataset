# querypieai/QEV1.1-9B

## Resumen

QEV1.1-9B es un modelo especializado en clasificación de decisiones tipadas para prevención de fuga de datos (DLP, *data loss prevention*), desarrollado por QueryPie AI. No es un modelo generativo de propósito general: parte del backbone `Qwen/Qwen3.5-9B-Base` (revisión `68c46c4b3498877f3ef123c856ecfde50c39f404`) y se publica como un paquete de solo inferencia con una actualización LoRA ya fusionada en BF16, más una cabeza de puntero (*pointer head*) en FP32 y un cargador personalizado de Transformers. Su interfaz `decide()` devuelve probabilidades sobre opciones discretas, no texto generado.

El modelo responde a preguntas del tipo `is_dlp` y preguntas directas `is_*` (por ejemplo, si un documento contiene datos sensibles de una categoría concreta), manteniendo la interfaz QEV de `choice`, `noul` y `score`. La versión 1.1 incorpora un refuerzo centrado en japonés, sumándose al inglés y al coreano como idiomas soportados. Está pensado para clasificar documentos completos, no para extraer fragmentos ni contar hallazgos.

Es relevante porque ofrece un empaquetado autocontenido (backbone, tokenizador, cabeza, metadatos de calibración y código de carga) sin necesidad de descargar el modelo base por separado ni adaptadores externos. La licencia es restrictiva: solo permite investigación no comercial y evaluación académica sin ánimo de lucro; el uso comercial exige permiso escrito de QueryPie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B-Base) con cabeza de puntero FP32 para decisión tipada |
| Parametros totales | 9B (aproximado, según el nombre del modelo y el backbone base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (backbone fusionado), FP32 (cabeza de puntero); se menciona una guía de cuantización en el paquete, sin detalle de formatos |
| Idiomas soportados | en, ko, ja |
| Licencia | QueryPie AI Research License v1.0 (uso comercial solo con permiso escrito) |
| Formato de pesos | safetensors (repo de 17,9 GB), cargador personalizado con `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone denso Qwen3.5-9B-Base. Sobre él se aplica una actualización LoRA que queda fusionada en el backbone BF16, mientras que la cabeza de puntero se mantiene en FP32 para preservar precisión en las probabilidades de decisión. La interfaz `decide()` recibe un documento y un esquema de decisión (tipo `noul` con instrucciones y criterios) y devuelve probabilidades por opción, en lugar de generar texto libre. El paquete incluye metadatos de calibración y un cargador de Transformers propio.

El corpus de entrenamiento combina datos públicos de propósito general con datos internos corporativos de DLP y aumentación multilingüe. El autor no divulga nombres de datasets, rutas internas, recuentos de muestras ni reglas de generación, y el repositorio no incluye filas de entrenamiento, calibración, validación o test, ni estados de optimizador o adaptadores. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; la model card solo indica que es una release de solo inferencia con LoRA fusionada.

## Capacidades

- Clasificación de decisiones tipadas: evalúa `is_dlp` y preguntas directas `is_*` sobre documentos completos.
- Interfaz QEV con `choice`, `noul` y `score`, devolviendo probabilidades por opción en lugar de texto generado.
- Soporte multilingüe en inglés, coreano y japonés, con refuerzo específico para japonés en esta versión.
- Detección de datos sensibles orientada a DLP (el autor excluye `is_biometric` de las métricas por falta de positivos).
- Carga autocontenida mediante `AutoModel` y `decide()`, con `trust_remote_code=True`.
- No valida pipelines genéricos de generación de texto ni inferencia alojada (*hosted inference*).
- No extrae spans ni recuentos de hallazgos: la decisión es a nivel de documento.

## Casos de uso

- Clasificación DLP de documentos en inglés, coreano y japonés: el modelo evalúa si un documento contiene datos sensibles y devuelve probabilidades por categoría, lo que permite umbrales ajustables en un pipeline de cumplimiento.
- Moderación y triaje de contenido corporativo: integrado como servicio de clasificación previo a un sistema de archivado o compartición, filtrando documentos que requieren revisión humana.
- Enrutamiento de documentos en flujos de trabajo: usar `decide()` para etiquetar documentos y dirigirlos a colas de revisión, retención o borrado según la probabilidad de cada tipo.
- Evaluación académica de sistemas DLP: la licencia permite investigación no comercial y evaluación, por lo que sirve como referencia reproducible en estudios comparativos de clasificación de datos sensibles.
- Prototipado de políticas de decisión tipadas: el esquema `noul` con instrucciones y criterios permite definir nuevas preguntas de decisión sin reentrenar, útil para validar políticas antes de producción.
- Auditoría interna de exposición de datos: ejecutar el modelo sobre repositorios documentales para estimar la proporción de documentos con datos sensibles por idioma (en, ko, ja).
- Investigación en clasificación multilingüe: el refuerzo en japonés y las métricas por idioma lo hacen útil para estudiar transferencia entre en, ko y ja en tareas de decisión tipada.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint fuente BF16 sin fusionar, no a este paquete fusionado/8bit, y son preguntas directas de tipo `is_*` sobre 6.281 registros de evaluación. `is_biometric` tiene cero filas positivas y se excluye de los resúmenes macro.

| Metrica | Resultado |
|---|---:|
| Macro-F1 global (sin biometric) | 97,72% |
| Macro-F1 EN | 96,69% |
| Macro-F1 KO | 98,29% |
| Macro-F1 JA | 98,46% |
| Registros de evaluacion | 6.281 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 17,9 GB en BF16; se necesita al menos esa cifra más overhead de activaciones y cabeza FP32, por lo que conviene prever 20-24 GB como mínimo.
- GPU validadas: NVIDIA H200 con CUDA, según la model card.
- GPU consumer: no se confirma compatibilidad con RTX 4090 u otras consumer; el tamaño en BF16 (17,9 GB) encaja ajustadamente en 24 GB, pero no está validado.
- Despliegue: carga mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` y llamada a `decide()`; no se validan pipelines genéricos de generación ni inferencia alojada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación DLP tipada sobre backbone de 9B) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el corpus incluye datos internos corporativos no divulgados, lo que impide auditar la composición y los posibles sesgos.
- Riesgo de alucinación: la interfaz devuelve probabilidades, no texto, pero las decisiones pueden ser erróneas en dominios alejados del corpus de entrenamiento.
- Limitaciones de contexto e idioma: solo se declaran en, ko y ja; la longitud de contexto no está disponible.
- Cobertura incompleta: `is_biometric` no tiene positivos en la evaluación, por lo que su comportamiento real no está validado.
- Alcance: decisión a nivel de documento; no extrae spans ni recuentos.
- Licencia: QueryPie AI Research License v1.0 permite investigación personal no comercial y evaluación académica sin ánimo de lucro; el uso comercial, desarrollo de producto y pruebas de concepto con motivación comercial requieren permiso escrito o licencia comercial separada.
- Producción: los resultados publicados corresponden al checkpoint sin fusionar, no a este paquete; la validación del paquete se limita a recarga serializada y nueve comprobaciones de humo.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor.
- Los pesos completos publicados no impiden técnicamente un fine-tuning posterior, pero la licencia sigue rigiendo el uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/querypieai/QEV1.1-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Contacto comercial de QueryPie: https://www.querypie.com/en/contact-us
