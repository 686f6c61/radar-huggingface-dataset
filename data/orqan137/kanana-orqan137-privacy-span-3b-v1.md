# orqan137/Kanana-ORQAN137-Privacy-Span-3B-v1

## Resumen

Kanana-ORQAN137-Privacy-Span-3B-v1 (también publicado como OR137 / Guard / G03 Name Mask) es un modelo de etiquetado de secuencias (token classification) en coreano especializado en la detección de datos personales, concretamente nombres de personas, direcciones de correo, teléfonos y cadenas que imitan números de registro de residentes. Lo desarrolla el autor independiente orqan137, y se construye como una adaptación LoRA de rango 16 más una cabeza BIO de 13 etiquetas sobre el backbone de texto de kakaocorp/kanana-2-3b-instruct (3B parámetros).

El modelo resuelve un problema concreto: localizar y enmascarar información personal en texto coreano devolviendo offsets de caracteres, lo que permite redactar documentos antes de indexarlos o compartirlos. Su relevancia práctica radica en que combina reglas deterministas para correos, teléfonos y números con estructura de RRN (validando fechas) con detección neuronal para nombres, y separa ambas señales para que las métricas de nombres no se inflen con las reglas.

El entrenamiento usó 19.001 frases durante 2 épocas (1.188 pasos de optimizador, 27.034.125 parámetros actualizados) y la selección de checkpoint se hizo sobre 2.000 frases de desarrollo. La evaluación reportada se realizó sobre 4.999 frases de KLUE NER previamente observadas con coincidencia estricta de spans en caracteres originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Kanana 2 3B) con LoRA rango 16, cabeza BIO de 13 etiquetas y atención bidireccional explícita |
| Parametros totales | 3.207.670.797 (incluye adaptador y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia abierta de Kanana; se hereda la licencia del modelo base) |
| Formato de pesos | safetensors |
| Tarea | token-classification (detección de spans PII) |
| Modelo base | kakaocorp/kanana-2-3b-instruct (revisión fijada 6a5d7889...) |
| Dataset | klue/klue (KLUE NER); en el adaptador opcional `office`, townboy/korean-pii-dataset |
| Metrica de evaluacion | precision, recall, F1 |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Kanana 2 3B Instruct y le añade un adaptador LoRA de rango 16 y una cabeza de clasificación token-a-token con esquema BIO de 13 etiquetas. Una particularidad técnica es el uso de atención bidireccional explícita, pensada para que cada carácter pueda atender tanto al contexto izquierdo como al derecho al delimitar spans; el autor indica que esta arquitectura es una adaptación local del backbone instruct y no el modelo nativo "Kanana Decide" ni un sistema aprendido de decisiones de política de privacidad.

El entrenamiento principal empleó 19.001 frases durante 2 épocas, con 1.188 pasos de optimizador y 27.034.125 parámetros actualizados, seleccionando el checkpoint de la época 2 sobre 2.000 frases de desarrollo. La detección de nombres se complementa con reglas separadas (independientes del modelo neuronal) para correos, teléfonos coreanos y cadenas parecidas a números de registro de residentes con fechas válidas. Además se publica un adaptador opcional llamado `office`, entrenado con KLUE NER (1.800) más townboy/korean-pii-dataset (3.000), LoRA con módulos 22-31, rango 16, lr 3e-5, umbral 0,64 y semilla 613, orientado a nombres en documentos con formato administrativo. No se indica explícitamente uso de RLHF o DPO.

## Capacidades

- Detección de nombres de personas en texto coreano con devolución de offsets de caracteres y enmascarado del texto.
- Enmascarado mediante reglas separadas de direcciones de correo, teléfonos coreanos y cadenas con estructura de número de registro de residentes con fecha válida.
- Clasificación multietiqueta token a token con esquema BIO de 13 etiquetas.
- Modo de ajuste de umbral para personas (`--person-threshold`, valor recomendado 0,87) que reduce falsos positivos a costa de perder nombres.
- Adaptador opcional `office` para nombres en documentos de tipo administrativo o sintético.
- Inferencia local sin código remoto personalizado: carga safetensors locales y no realiza peticiones de red con el texto del documento.
- No soporta, tal como se describe, generación de texto abierta, tool calling, agentes, visión ni audio: es un modelo de etiquetado de spans.

## Casos de uso

- Redacción previa a indexación: antes de indexar solicitudes de clientes en un motor de búsqueda, el modelo identifica y enmascara nombres y correos para evitar que datos personales queden almacenados en los índices.
- Cumplimiento de privacidad en registros de soporte: procesar tickets o correos de atención al cliente en coreano, sustituyendo nombres, teléfonos y correos por marcadores antes de persistir logs o enviarlos a analítica.
- Anonimización de conjuntos de datos de entrenamiento: depurar corpus en coreano compuestos de reseñas, formularios o transcripciones enmascarando entidades personales antes de publicarlos o reutilizarlos.
- Enmascarado en documentos administrativos con el adaptador `office`: para texto con plantilla de documento (formularios, actas, memorandos), el adaptador reporta un F1 de spans de persona de 90,67 % en K-PII-Bench frente al 85,97 % del modelo por defecto.
- Punto de control previo a la compartición externa: integrado en un flujo de aprobación documental, revisa el texto y marca posibles nombres no detectados antes de la exportación, usando el umbral `--person-threshold 0,87` para limitar falsas alarmas.
- Preprocesado en pipelines de NLP en producción: como paso previo a tareas de resumen, extracción o clasificación, reducir la probabilidad de propagar PII a otros modelos o servicios ascendentes.
- Auditoría de exposiciones de datos: ejecutar sobre muestras de bases de datos o volcados de texto para localizar correos, teléfonos y posibles RRN registrados inadvertidamente.

## Benchmarks y rendimiento

Los datos reportados provienen de la evaluación descrita por el autor sobre 4.999 frases de KLUE NER previamente observadas, con coincidencia estricta de spans en caracteres originales. Las cifras de detección de nombres excluyen las reglas de correo, teléfono y RRN.

| Metrica | Valor |
|---|---|
| Precision de nombres (por defecto) | 93,55 % |
| Recall de nombres (por defecto) | 93,25 % |
| F1 de persona (por defecto) | 93,40 % |
| Falsas alarmas en frases sin nombres | 1,33 % |
| F1 de nombre en KLUE general (por defecto) | 93,27 (en 4.999 frases) |
| F1 de nombre en KLUE general (adaptador `office`) | 93,13 |

Evaluación adicional en K-PII-Bench (test_track_a, PERSON, n = 1.024) del adaptador `office` frente al modelo por defecto:

| Metrica | Default | `office` |
|---|---|---|
| Person span F1 (%) | 85,97 | 90,67 |
| Falsos positivos | 274 | 137 |
| Nombres no detectados | 162 | 142 |
| Documentos con todos los spans de nombre correctos | 749 | 850 |

El autor señala que un bootstrap apareado sobre 49 plantillas dio un intervalo del 95 % de +2,66 a +7,00 puntos para el cambio de F1 del adaptador `office`. No se han publicado resultados de benchmarks en la información disponible para comparativas con otros modelos (MMLU, HumanEval, GSM8K y similares no aplican a esta tarea), ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo cargado tiene 3.207.670.797 parámetros, lo que en fp16 supone aproximadamente 6,4 GB solo de pesos, más los pesos del base descargado aparte para la carga local.
- GPU recomendadas: no se especifican. Por tamaño, cabe en GPU de consumo con 8-16 GB en cuantización fp16/8 bits; no se han publicado configuraciones probadas (A100, H100, RTX 4090, etc.).
- Despliegue: el autor proporciona un wrapper propio (`kanana_privacy.py`) con `KananaPrivacy`; indica que un pipeline genérico de token-classification no reproduce la codificación de caracteres ni la adaptación de atención, por lo que no se recomienda vLLM, llama.cpp, Ollama o TGI para este modelo. El procedimiento CPU lock está orientado a Linux x86-64 con Python 3.12; no requiere código remoto personalizado ni hace peticiones de red con el texto del documento.
- Latencia y throughput: no disponibles. La ejecución en CPU se plantea como opción para inferencia local, pero sin cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas formales en la información disponible. A modo de referencia de la categoría (detección de PII/NER en coreano basada en modelos encoder compactos o BERT coreanos como KLUE-RoBERTa), el propio autor indica que el modelo cargado, con 3.207.670.797 parámetros, es "más pesado que las líneas base de encoder compactas". La información proporcionada no incluye métricas de otros modelos para poder elaborar una tabla comparativa.

| Criterio | Kanana-ORQAN137-Privacy-Span-3B-v1 | Baselines encoder compactos |
|---|---|---|
| Tamaño | 3.207.670.797 parámetros | No disponible |
| Longitud de contexto | No disponible | No disponible |
| F1 de persona (dominio propio) | 93,40 % (KLUE, spans estrictos); 90,67 % en K-PII-Bench con `office` | No disponible |
| Licencia | kanana-open-license | No disponible |
| Disponibilidad | Hugging Face (orqan137/Kanana-ORQAN137-Privacy-Span-3B-v1) | No disponible |

## Limitaciones y advertencias

- El autor recomienda revisar manualmente la salida para detectar nombres perdidos antes de compartirla; no es un sistema perfecto ni una garantía de anonimización.
- Las métricas de nombres se calcularon sobre 4.999 frases de KLUE NER previamente observadas, por lo que pueden sobreestimar el rendimiento en texto fuera de dominio.
- El adaptador `office` está entrenado sobre documentos sintéticos que comparten plantillas con evaluaciones anteriores, lo que introduce un sesgo de evaluación optimista según el propio autor.
- El umbral recomendado de 0,87 para personas reduce falsos positivos pero aumenta los nombres no detectados.
- No es un sistema aprendido de decisiones de política de privacidad; solo detecta spans y depende de reglas separadas para correos, teléfonos y RRN.
- Solo admite coreano (ko); cualquier applicación en otros idiomas queda fuera de su alcance.
- Es un modelo pesado (3,2B parámetros) en comparación con baselines de encoder compactos, lo que condiciona los requisitos de despliegue.
- Licencia `kanana-open-license`: se heredan la licencia y los avisos del modelo base kakaocorp/kanana-2-3b-instruct, que deben conservarse junto con LICENSE y NOTICE; conviene revisar sus condiciones antes de uso comercial.
- No se recomienda usar un pipeline genérico de token-classification: la codificación de caracteres y la atención bidireccional requieren el wrapper del autor.
- El modelo base debe descargarse por separado y con la revisión fijada (6a5d7889...) para reproducir resultados.
- No hay información sobre sesgos demográficos, robustez ante inyecciones de texto ni comportamiento en contextos largos; el comportamiento de alucinación se traduce en falsos positivos o negativos en los spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-ORQAN137-Privacy-Span-3B-v1
- Perfil del autor: https://huggingface.co/orqan137
- G01 AgentGuard: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- G02 URLGate: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- Herramientas de agente: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- README en coreano: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/README_KO.md
- Documento de reproducción: REPRODUCTION.md (en el repositorio)
- Documento de seguridad: SECURITY.md (en el repositorio)
- Benchmarks: benchmarks.json (en el repositorio)
- Salidas registradas: examples/outputs.json (en el repositorio)
- Visor de ejemplos: examples/viewer.html (en el repositorio)
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Dataset korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset K-PII-Bench: https://huggingface.co/datasets/woohyun212/k-pii-bench
