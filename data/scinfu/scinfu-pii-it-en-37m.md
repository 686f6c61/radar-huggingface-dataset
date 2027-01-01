# scinfu/scinfu-pii-it-en-37m

## Resumen

scinfu-pii-it-en-37m es un modelo de clasificación de tokens (token classification) de 36,87 millones de parámetros, afinado por el autor scinfu a partir de `microsoft/Multilingual-MiniLM-L12-H384`. Su tarea es detectar y etiquetar datos personales (PII) en textos en italiano e inglés, con 29 categorías que cubren nombres, direcciones, documentos de identidad, datos bancarios, credenciales de acceso y contexto laboral o temporal.

El modelo resuelve un problema operativo muy concreto: la anonimización y redacción de información personal antes de almacenar, procesar o compartir textos, un requisito habitual en flujos afectados por el RGPD. Su principal baza es el tamaño reducido —el repositorio ocupa 0,4 GB y la versión ONNX int8 pesa 38 MB—, lo que permite ejecutarlo en CPU común sin GPU, algo relevante para pipelines de anonimización masiva o entornos con restricciones de cómputo.

El autor declara haber entrenado el modelo únicamente con textos inventados y reporta, sobre 750 páginas web reales no vistas previamente, una tasa de ocultación del 94,5 % de los datos personales y una precisión del 81,5 % en las marcas (con reglas opcionales). La ventana de contexto efectiva es de 256 tokens, ampliable mediante ventanas deslizantes con solapamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT multilingüe (familia MiniLM, base microsoft/Multilingual-MiniLM-L12-H384) |
| Parametros totales | 36.874.427 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ampliable con ventanas solapadas, stride=64) |
| Tipos de cuantizacion | ONNX int8 (38 MB), ONNX fp16 (74 MB), ONNX fp32 (148 MB); pesos PyTorch en safetensors |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Se trata de un transformer encoder BERT multilingüe de la familia MiniLM, afinado para token classification con 59 etiquetas: 29 categorías con prefijos `B-` e `I-` más la etiqueta `O` (fuera de entidad). Las categorías cubren personas (`PERSON`, `AGE`, `GENDER`), contacto y ubicación (`EMAIL`, `PHONE`, `ADDRESS`, `ZIP`, `CITY`, `PROVINCE`), códigos italianos y sanitarios (`CF`, `VAT`, `CADASTRE`, `HEALTH_CARD`), datos financieros (`IBAN`, `ACCOUNT`, `CARD`, `CARD_EXPIRY`, `CVV`, `AMOUNT`), documentos y vehículos (`IDDOC`, `REFERENCE`, `PLATE`), acceso (`USERNAME`, `PASSWORD`, `PIN`, `IP`) y contexto (`COMPANY`, `DATE`, `TIME`).

Según la model card, los pesos se entrenaron exclusivamente con textos inventados (sintéticos). No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon fases de RLHF o DPO. La única referencia a evaluación disponible menciona un conjunto de prueba sintético de 4.000 textos italianos (truncado en la información proporcionada) y una evaluación sobre 750 páginas web reales de dominios distintos y no vistos durante el entrenamiento. El modelo no verifica dígitos de control de `CF`, `VAT`, `IBAN` ni `CARD`; para ello el autor oferta reglas opcionales externas.

## Capacidades

- Detección y etiquetado de PII en 29 categorías, con etiquetado BIO (59 etiquetas en total) para delimitar inicio y fin de cada entidad.
- Extracción de entidades nombradas (NER) en italiano e inglés.
- Soporte específico de identificadores italianos: codice fiscale, partita IVA, datos catastrales y tessera sanitaria.
- Detección de credenciales sensibles: usuario, contraseña, PIN y dirección IP.
- Anonimización reversible: la model card incluye una receta que sustituye cada valor por un marcador (`[PERSON_1]`, `[EMAIL_1]`, etc.) y permite restaurar el texto original con una tabla de correspondencias.
- Exclusiones selectivas de categorías: es posible dejar visibles categorías como `CITY` o `DATE` manteniendo el resto anonimizado.
- Procesamiento de textos largos mediante ventanas deslizantes con solapamiento (`stride=64` en el pipeline de Transformers).
- Ejecución en CPU con ONNX Runtime, sin dependencia de PyTorch.
- No se mencionan capacidades de razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Anonimización previa al almacenamiento: antes de guardar tickets de soporte, correos o formularios en una base de datos, el modelo marca nombres, correos, teléfonos e IBAN para sustituirlos por marcadores, cumpliendo con minimización de datos del RGPD.
- Redacción de documentos para compartición con terceros: contratos, facturas o expedientes pueden pasar por el modelo para ocultar datos de identidad y bancarios antes de enviarlos a un proveedor externo.
- Enmascarado reversible en pipelines de análisis: el texto anonimizado se envía a un LLM o a un servicio de analítica y, una vez devuelto el resultado, se restauran los valores originales con la tabla de correspondencias local.
- Detección de fugas de datos en registros: escaneo de logs de aplicaciones para localizar contraseñas, PINs o direcciones IP que no deberían aparecer en claro.
- Procesamiento de documentación italiana administrativa: extracción de codice fiscale, partita IVA y datos catastrales en flujos de contabilidad o gestión documental, categorías que los NER genéricos no suelen cubrir.
- Filtrado previo a datasets de entrenamiento: limpieza de corpus web en italiano e inglés para eliminar PII antes de publicar o entrenar modelos, ejecutable en CPU a bajo coste por su tamaño de 38 MB en ONNX int8.
- Cumplimiento en entornos sin GPU: servicios de anonimización en servidores modestos o edge donde no hay acelerador disponible, gracias a la versión ONNX int8 y al pipeline de inferencia en CPU.

## Benchmarks y rendimiento

La model card reporta dos evaluaciones, sin comparación con modelos similares:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| 750 paginas web reales no vistas (distintos dominios) | Porcentaje de datos personales ocultados | 94,5 % |
| 750 paginas web reales no vistas (distintos dominios) | Precision de las marcas (con reglas opcionales) | 81,5 % |
| Conjunto de prueba sintetico (4.000 textos italianos) | no disponible (informacion truncada) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados anteriores corresponden a la tarea propia de detección de PII y no son comparables con benchmarks generales de LLM.

## Requisitos de hardware

- VRAM estimada: el modelo no requiere GPU. En PyTorch fp32 ocupa aproximadamente 148 MB de pesos; en ONNX int8, 38 MB.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier tarjeta con más de 1 GB de memoria sirve, pero no aporta ventajas significativas frente a CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en Raspberry Pi o entornos edge con la versión ONNX int8.
- Opciones de despliegue: pipeline de Transformers (`token-classification`), ONNX Runtime (recomendado en CPU con `model_int8.onnx`), integración con `tokenizers` y `huggingface_hub`. No se mencionan soporte específico de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma numérica. La model card no publica mediciones concretas; el autor recomienda `model_int8.onnx` para CPU.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. La model card no incluye comparativas con alternativas como Presidio, otros modelos de PII de Hugging Face o NER multilingües. A modo de contexto estructural, el modelo comparte base (`microsoft/Multilingual-MiniLM-L12-H384`) con otros afinamientos de la misma familia, pero no hay datos públicos en esta ficha para establecer comparaciones cuantitativas de rendimiento, contexto o licencia con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse solo con textos sintéticos, el rendimiento puede degradarse ante distribuciones reales muy distintas a las del conjunto sintético.
- Riesgo de alucinación: en token classification no hay generación libre, pero sí falsos positivos y falsos negativos; la precisión reportada del 81,5 % implica que aproximadamente una de cada cinco marcas es incorrecta en el conjunto de páginas reales.
- Ventana de contexto de 256 tokens: sin aplicar ventanas deslizantes con `stride`, todo lo que exceda los 256 tokens se ignora. La model card advierte explícitamente de este comportamiento.
- Estrategia de agregación: solo `aggregation_strategy="simple"` produce límites de entidad correctos; `first`, `average` y `max` dan resultados peores según el autor.
- Idiomas: solo italiano e inglés. No hay soporte para castellano ni otras lenguas.
- Códigos con dígito de control: el modelo no valida los dígitos de control de `CF`, `VAT`, `IBAN` ni `CARD`; se requiere aplicar reglas adicionales para reducir falsos positivos.
- Países y regiones no se etiquetan como `CITY`, lo que puede generar cobertura incompleta en direcciones.
- Licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft significativas; aun así, conviene revisar las obligaciones de la licencia en despliegues productivos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción comunitaria ni de validación independiente.
- Entrenamiento solo con datos sintéticos: la generalización a dominios reales está respaldada únicamente por la evaluación del autor sobre 750 páginas web; conviene validar en el dominio propio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/scinfu/scinfu-pii-it-en-37m
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
