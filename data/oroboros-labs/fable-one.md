# oroboros-labs/fable-one

## Resumen

Fable One es un modelo de generación de texto publicado por Oroboros Labs en Hugging Face bajo el identificador `oroboros-labs/fable-one`. Según su model card, se construye sobre una base denominada "Ornith 1.5 9B Q8_0" (referida como `ornith-clean-base:9b`, con 33 bloques y arquitectura etiquetada como "qwen35"), y se distribuye como un único fichero `model.gguf` de 9.786.060.128 bytes. El autor describe el modelo como un "one-design body" con una clasificación interna propia ("10Quin10Duo5", 257 estratos, "tetra_v1") y un sistema de sellado en cuatro capas ChaCha20-Poly1305.

La información pública es escasa y en gran parte autorreferencial: la model card no documenta el proceso de entrenamiento, el dataset, los resultados de benchmarks ni las capacidades reales del modelo más allá de las etiquetas `tools` y `thinking`. El repositorio declara 14.770.033.664 parámetros en los metadatos del Hub, pero el fichero GGUF indicado corresponde a una base de aproximadamente 9,1 GiB, lo que apunta a una discrepancia entre el tamaño declarado y el contenido real del artefacto.

La relevancia de esta ficha es fundamentalmente evaluativa: permite a desarrolladores e investigadores identificar rápidamente que se trata de un modelo con licencia propietaria no estándar ("oroboros-sovereign-license"), únicamente en inglés, sin métricas publicadas y con un empaquetado criptográfico que condiciona su uso. No debe confundirse con un modelo de propósito general validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetada como "qwen35" en la model card, 33 bloques); sin confirmación independiente |
| Parametros totales | 14.770.033.664 según metadatos del Hub; la base GGUF declarada es de 9.786.060.128 bytes |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 32.000 tokens (según el Modelfile descrito); salida máxima de 8.192 tokens |
| Tipos de cuantizacion | Q8_0 (base declarada); no se documentan otras variantes |
| Idiomas soportados | inglés (en) |
| Licencia | oroboros-sovereign-license (licencia "other", no estándar) |
| Formato de pesos | GGUF (`model.gguf`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "one-design body" montado sobre la base `ornith-clean-base:9b` en cuantización Q8_0, con 33 bloques y una arquitectura referida como "qwen35". No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado. Tampoco se detalla si la base Ornith es un modelo propio de Oroboros Labs o un derivado de un modelo Qwen, extremo que la etiqueta "qwen35" sugiere pero no confirma.

La innovación técnica declarada no es arquitectónica sino de empaquetado: el repositorio incluye un sistema de "quad seal" con cuatro capas independientes ChaCha20-Poly1305, donde la capa final (`protection/design.one`) cubre el diseño anidado completo, junto con ficheros de hashes y linaje (`QUAD-RECEIPT.json`, `MODEL-INFO.json`). La model card indica explícitamente que las claves no están en el repositorio, lo que implica que el artefacto no es directamente utilizable sin acceso a dichas claves. No se documenta ninguna innovación en atención, decodificación especulativa ni estrategias de entrenamiento.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Soporte declarado de tool calling / function calling (etiqueta `tools`).
- Modo de razonamiento declarado (etiqueta `thinking`, con etiquetas think en la plantilla de chat).
- Plantilla de chat compatible con el formato Qwen (según el Modelfile).
- Capacidades multilingües: únicamente inglés declarado.
- Visión, audio y otras modalidades: no disponibles.
- Razonamiento multi-paso y uso como agente: no documentado más allá de las etiquetas.

## Casos de uso

- Evaluación comparativa de modelos GGUF en pipelines de investigación: el modelo puede cargarse con Ollama mediante el `Modelfile` incluido para estudiar su comportamiento frente a bases Qwen de tamaño similar, siempre que se disponga de las claves de descifrado.
- Pruebas de integración de tool calling en entornos controlados: la etiqueta `tools` permite experimentar con function calling en prototipos, verificando previamente que el modelo responde de forma coherente.
- Experimentación con plantillas de chat Qwen: útil para validar la compatibilidad de la plantilla de 32k de contexto en frameworks que ya soportan el formato Qwen.
- Docencia y análisis de empaquetado criptográfico de modelos: el esquema de cuatro capas ChaCha20-Poly1305 y los ficheros de recibo sirven como caso de estudio de protección de artefactos.
- Generación de texto en inglés para tareas internas de baja criticidad: dado el contexto de 32k, puede emplearse en resumen de documentos en inglés una vez desbloqueado.
- Reproducción de linaje y auditoría de repositorios: los hashes y metadatos permiten trazar la procedencia del artefacto en trabajos de verificación de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q8_0, el fichero de aproximadamente 9,1 GiB requiere del orden de 10-11 GiB de VRAM para caber en memoria de GPU, más overhead de contexto.
- GPU recomendadas: no disponible (no se publican recomendaciones del autor). Por tamaño, encajaría en GPUs con 16 GiB o más.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4080/4090 (16-24 GiB) y en configuraciones con 12 GiB solo con cuantizaciones menores no publicadas.
- Opciones de despliegue: Ollama (documentado en la model card mediante `ollama create` y `ollama run`); llama.cpp es compatible por el formato GGUF, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| Fable One (oroboros-labs) | 14,77B declarados / base ~9B en Q8_0 | 32k | oroboros-sovereign-license | GGUF | No |
| Qwen2.5-14B-Instruct | 14,7B | 32k | Apache 2.0 (variantes) | safetensors, GGUF | Sí |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community License | safetensors, GGUF | Sí |

La comparación se ofrece a título orientativo por tamaño y formato; no se dispone de datos de rendimiento de Fable One que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia propietaria no estándar ("oroboros-sovereign-license"): es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Las claves de descifrado no están en el repositorio, por lo que el artefacto no es utilizable directamente sin acceso a ellas.
- Discrepancia entre los parámetros declarados en el Hub (14,77B) y el tamaño de la base GGUF (~9,1 GiB): conviene verificar el contenido real del fichero.
- Ausencia total de benchmarks, datos de entrenamiento y evaluación de sesgos: no hay evidencia pública de calidad, alucinación o robustez.
- Solo inglés declarado; sin soporte multilingüe documentado.
- Nomenclatura autorreferencial ("257 estratos", "tetra_v1", "10quin10quin5") sin definición técnica verificable.
- El repositorio cambió de nombre e identidad ("claude-fable7-undecillion-sse"): la etiqueta `anthropic` en los tags no implica afiliación con Anthropic y debe tratarse con cautela.
- No recomendado para producción sin una evaluación independiente previa.

## Enlaces

- Hugging Face: https://huggingface.co/oroboros-labs/fable-one
- Fichero de licencia: LICENSE (referenciado en la model card, dentro del repositorio)
- Metadatos públicos: `protection/MODEL-INFO.json` (en el repositorio)
- Recibo de capas y linaje: `protection/QUAD-RECEIPT.json` (en el repositorio)
