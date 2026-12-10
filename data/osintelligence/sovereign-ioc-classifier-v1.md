# OSINTelligence/sovereign-ioc-classifier-v1

## Resumen

Sovereign IOC Classifier v1 es un adaptador LoRA de rango 16 desarrollado por OSINTelligence que clasifica cadenas de indicadores de compromiso (IOC) en un enum de seis valores (`ip`, `domain`, `cve`, `email`, `hash`, `unknown`) y emite JSON con forma garantizada mediante una gramática GBNF de 665 bytes aplicada a nivel de logit. Se monta sobre el checkpoint base Qwen/Qwen3.5-0.8B-Base (859.375.680 parámetros totales) y entrena únicamente 6.389.760 parámetros, el 0,74% del total, con módulos objetivo q, k, v, o, gate, up y down.

El modelo resuelve un problema acotado y bien delimitado en pipelines de threat intelligence: la normalización y el tipado determinista de IOCs antes de su enriquecimiento o correlación. Al forzar la estructura de salida a nivel de logit, una secuencia de tokens que viole el esquema resulta inemitible, lo que elimina los fallos de parseo en producción independientemente de la calidad del contenido generado.

Es relevante ahora por su naturaleza de prueba de existencia: el autor lo publica explícitamente como una sonda de capacidad Admiralty B2, no como un resultado estadístico. La evaluación A/B se ejecutó sobre 9 filas reservadas, con un intervalo de Wilson al 95% de [0,701, 1,000] para el 9/9 obtenido. El adaptador tiene licencia Apache 2.0, pesa 0,1 GB en el repositorio y se entrenó en 229,84 segundos sobre una única RTX 5070 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0,05) sobre transformer híbrido Mamba-SSM + atención + visión (Qwen3.5-0.8B-Base) |
| Parametros totales | 6.389.760 entrenables en el adaptador; 859.375.680 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento y configuración de servicio en llama.cpp) |
| Tipos de cuantizacion | No disponible para el adaptador; el GGUF de 12.793.216 bytes se monta sobre base f16 en llama.cpp |
| Idiomas soportados | No disponible (la model card no declara idiomas; la tarea es clasificación de cadenas técnicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 25.587.104 bytes) y GGUF (ioc_classifier-v1.gguf, 12.793.216 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado sobre los módulos q, k, v, o, gate, up y down del modelo base Qwen3.5-0.8B-Base. El base es un checkpoint híbrido que combina Mamba-SSM, atención completa y visión; el adaptador se adhiere únicamente a las proyecciones de atención completa, de modo que la cobertura de la arquitectura híbrida es parcial y así se declara en la model card. El entrenamiento usó Unsloth FastModel, 15 épocas y 60 pasos, batch 4 con acumulación 4 (efectivo 16), LR 2e-4 con schedule coseno y 5 pasos de warmup, optimizador paged AdamW de 8 bits, longitud de secuencia 2048 y semilla 42.

El corpus es un conjunto curado por el operador de 56 filas de entrenamiento, 7 de validación y 9 de test reservadas. El tiempo de pared fue de 229,84 segundos en una RTX 5070 de 12 GB (Blackwell sm_120). La pérdida final registrada en el manifiesto de entrenamiento en disco es 0,37887541819363835; la model card señala explícitamente una discrepancia no resuelta con el valor de 0,06 que aparece en el resumen del capítulo asociado, y opta por citar el valor del artefacto en disco. La innovación técnica destacable es la decodificación restringida por gramática: un esquema GBNF de 665 bytes impone la forma `{type, value, confidence}` a nivel de logit, de modo que la validez estructural no depende del muestreo.

## Capacidades

- Clasificación de cadenas IOC en seis tipos: `ip`, `domain`, `cve`, `email`, `hash`, `unknown`.
- Emisión de JSON con forma garantizada por gramática GBNF, con campos `type`, `value` y `confidence`.
- Decodificación restringida a nivel de logit: las secuencias que violan el esquema son inemitibles.
- Integración como adaptador PEFT sobre transformers y como LoRA en llama.cpp mediante `--lora`.
- Servicio con gramática forzada en `llama-server` mediante `--grammar-file`.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un clasificador de una sola pasada.
- No dispone de plantilla de chat: el base es un checkpoint Base sin instrucciones, por lo que debe usarse el endpoint de completado en crudo, no chat completions.
- Capacidades multilingües: no disponibles ni declaradas.

## Casos de uso

- Normalización de IOCs en pipelines de threat intelligence: el adaptador tipa cada cadena entrante antes de pasarla a enriquecimiento o correlación, con salida JSON parseable sin fallos gracias a la gramática.
- Preprocesado de feeds OSINT: clasificar automáticamente indicadores extraídos de fuentes heterogéneas (correos de abuso, listas de bloqueo, avisos de CVE) para enrutarlos al colector adecuado.
- Validación de esquema en ingestión de datos: al ser estructuralmente inválido inemitible, la salida puede alimentar directamente un validador o una base de datos sin capa de saneamiento intermedia.
- Etiquetado asistido en triaje de alertas: dado un lote de cadenas sospechosas, el modelo propone el tipo y el valor canónico para revisión humana, reduciendo el trabajo manual de clasificación.
- Despliegue en entornos con recursos muy limitados: el adaptador GGUF de 12,8 MB montado sobre base f16 en llama.cpp permite servir la clasificación en hardware modesto con latencia p50 de 3.618 ms.
- Filtrado previo en pipelines CI/CD de seguridad: clasificar artefactos y cadenas de configuración antes de aplicar reglas de detección, usando la garantía de forma para evitar falsos negativos por parseo.
- Prueba de concepto de decodificación restringida: servir como referencia reproducible de cómo combinar un adaptador pequeño con gramática GBNF para tareas de clasificación con esquema fijo.

## Benchmarks y rendimiento

Resultados sellados el 2026-04-11 y preservados literalmente por el autor. La comparación A/B se ejecutó sobre 9 filas reservadas, con prompts idénticos y temperatura 0,01.

| Metrica | Baseline 2B con prompting | Este adaptador + GBNF | Delta |
|---|---|---|---|
| Accuracy | 0,222 (2/9) | 1,000 (9/9) | +0,778 |
| F1 macro | 0,152 | 1,000 | +0,848 |
| Gramatica valida | 1,000 (JSON libre) | 1,000 (forzada en logit) | Paridad con garantías distintas |
| Latencia p50 / p95 | 5.457 / 9.288 ms | 3.618 / 6.024 ms | −33,7% / −35,1% |

La validez de gramática del baseline es solo de forma: la salida es estructuralmente válida pero porta el tipo o el valor incorrecto el 78% de las veces. La validez de gramática se mantuvo en 21/21 emisiones candidatas (9 A/B, 5 en vivo y 7 de validación), sin fallos de parseo ni violaciones de esquema. En prueba en vivo sobre 5 cadenas fuera de muestra que cubren todos los tipos canónicos, el resultado fue 5/5 correcto. El intervalo de Wilson al 95% para el 9/9 es [0,701, 1,000]; la réplica con potencia estadística está prerregistrada y no se ha ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 6,39 M de parámetros entrenables; el grueso del consumo lo determina el base de 859 M de parámetros. Con base f16 en llama.cpp el conjunto cabe holgadamente en GPU de consumo.
- GPU de entrenamiento documentada: 1× RTX 5070 de 12 GB (Blackwell sm_120), con 229,84 segundos de tiempo de pared.
- GPU recomendadas para servicio: cualquier GPU de consumo con al menos 12 GB para comodidad; el adaptador en sí es de 12,8 MB en GGUF y 25,6 MB en safetensors.
- Cabe en GPU de consumo: sí, el adaptador es marginal y el base de 0,8 B es ligero.
- Opciones de despliegue: PEFT sobre transformers (`PeftModel.from_pretrained`), llama.cpp con `llama-server -m .gguf --lora ioc_classifier-v1.gguf --grammar-file schema.gbnf -c 2048`.
- Latencia medida: p50 de 3.618 ms y p95 de 6.024 ms con el adaptador y gramática, frente a 5.457 y 9.288 ms del baseline con prompting.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign IOC Classifier v1 | 6,39 M entrenables sobre base de 859 M | 2048 | LoRA + GBNF para clasificación IOC | Apache 2.0 | Hugging Face (84 descargas) |
| Baseline Qwen3.5-0.8B-Base con prompting | 859 M | 2048 | Prompting libre con JSON | Apache 2.0 (base) | Hugging Face |
| Clasificadores IOC basados en reglas o regex | No aplica | No aplica | Heurísticas deterministas | Variable | Amplia |

La comparación con clasificadores basados en reglas es la más relevante en la práctica: un regex ofrece determinismo y coste nulo pero no generaliza a formatos ambiguos ni produce confianza calibrada, mientras que este adaptador añade tipado semántico con la misma garantía de forma. No se dispone de datos de benchmarks frente a otros adaptadores de clasificación IOC en la información proporcionada.

## Limitaciones y advertencias

- N=9: el tamaño de la evaluación A/B es de 9 filas reservadas y condiciona todos los números de la ficha; el intervalo de Wilson [0,701, 1,000] impide afirmaciones ajustadas.
- Semilla única (42), GPU única y base único: la varianza entre cualquiera de los tres factores no está medida.
- Cobertura parcial de la arquitectura híbrida: el base combina Mamba-SSM, atención y visión, y el LoRA solo se adhiere a las proyecciones de atención completa.
- Corpus de entrenamiento de 56 filas: la generalización a distribuciones de IOCs distintas de la curada por el operador no está demostrada.
- Discrepancia no resuelta en la pérdida final: 0,37887541819363835 en el manifiesto frente al 0,06 del resumen del capítulo; el autor la señala sin reconciliar.
- No es un modelo autónomo: es un adaptador sin pesos propios más allá de la actualización de bajo rango y no funciona sin el base Qwen/Qwen3.5-0.8B-Base.
- Sin plantilla de chat: debe usarse el endpoint de completado en crudo; el uso de chat completions no está soportado.
- Metadatos GGUF con rutas del sistema de ficheros local del operador, conservadas deliberadamente por integridad byte a byte; revelan un layout de directorios y nada más.
- Riesgo de alucinación en el campo `confidence`: la gramática garantiza la forma, no la calibración de la confianza ni la corrección del contenido.
- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSINTelligence/sovereign-ioc-classifier-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Capítulo asociado en The Sovereign Stack: https://osintelligence-llc.gitbook.io/osintelligence/part-iv-the-evidence-what-worked/13-sovereign-ioc-classifier
