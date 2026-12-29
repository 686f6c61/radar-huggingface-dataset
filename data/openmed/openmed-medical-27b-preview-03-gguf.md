# OpenMed/OpenMed-Medical-27B-Preview-03-GGUF

## Resumen
OpenMed/OpenMed-Medical-27B-Preview-03-GGUF es la version cuantizada en formato GGUF del modelo OpenMed-Medical-27B-Preview-03, un ajuste fino experimental de Qwen3.8-27B orientado a texto medico y clinico, con pesos de 27.320.697.856 parametros (27B) y licencia Apache-2.0. Lo publica OpenMed, colectivo con mas de 2.300 modelos abiertos en Hugging Face centrados en texto clinico y biomedico, y esta pensado para ejecutarse en hardware propio mediante llama.cpp y las aplicaciones construidas sobre el.

El modelo aborda razonamiento clinico en ingles: preguntas sobre interacciones farmacologicas, monitorizacion, manejo de pacientes y generacion de respuestas estructuradas. Su relevancia actual reside en la combinacion de tamano de 27B, licencia permisiva y artefactos GGUF de tres tallas (Q3_K_M, Q4_K_M y Q8_0), que permiten desplegar inferencia local en una unica maquina sin depender de API externas, algo relevante para entornos sanitarios con requisitos de privacidad.

Se trata de una vista previa experimental compartida para recabar retroalimentacion, no de una version estable, y el repositorio contiene unicamente el modelo de lenguaje: los componentes de vision del modelo base no estan incluidos. La longitud de contexto con la que se documenta el ejemplo de uso es de 16.384 tokens.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only derivada de Qwen3.8-27B (no disponible el detalle de capas y atencion) |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion documentada de llama-server |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base en OpenMed/OpenMed-Medical-27B-Preview-03) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen3.8-27B, desarrollado por el equipo Qwen y publicado bajo Apache-2.0. OpenMed realizo un fine-tuning orientado al dominio medico y clinico; el autor indica que Preview 03 es el ajuste mas intensivo de los tres previews publicados (Preview 01, Preview 02 y Preview 03). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineamiento.

La variante GGUF elimina los componentes de vision del modelo base, de modo que la inferencia es exclusivamente textual. El repositorio pesa 59,8 GB y contiene tres archivos: Q3_K_M (13,7 GB), Q4_K_M (17,0 GB) y Q8_0 (29,0 GB). Los ajustes de muestreo recomendados en la model card son temperatura 1.0, top-p 0.95 y top-k 20, ademas de `--jinja` para utilizar la plantilla de chat propia del modelo.

## Capacidades
- Generacion de texto en ingles con foco en razonamiento clinico y medico.
- Respuestas a preguntas de farmacologia, interacciones medicamentosas, monitorizacion analitica y manejo de pacientes.
- Salidas estructuradas con encabezados, listas y enfasis (`**...**`) cuando el caso lo requiere.
- Modo de razonamiento interno tipo bloque think: la model card indica que Preview 03 a menudo lo omite y responde de forma directa.
- Conversacion multi-turno mediante chat template nativo (`--jinja` en llama.cpp).
- Compatibilidad con API OpenAI en llama-server (`/v1/chat/completions`) y con clientes que consuman ese endpoint.
- Capacidades multimodales: no incluidas en esta cuantizacion (se descartan los componentes de vision).
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multilingues: solo ingles documentado.

## Casos de uso
- Apoyo a la revision de interacciones farmacologicas: consultas como el ejemplo de la model card (warfarina y ciprofloxacino, monitorizacion de INR y PT) se resuelven con respuestas estructuradas y matices de temporalidad (inicio a los 3-5 dias, persistencia tras discontinuar), lo que encaja en herramientas de soporte a farmacovigilancia.
- Asistente de formacion clinica en local: al ejecutarse con llama-server y 16.384 tokens de contexto, permite sesiones de estudio con contexto largo sobre guias y articulos, sin salida de datos fuera de la maquina.
- Extraccion y resumen de historiales clinicos en ingles: dado su tamano de 27B y la ventana de 16k, puede procesar informes largos y devolver resumenes por secciones, util en pipelines internos batch.
- Prototipado de triaje semantico: clasificacion y reescritura de descripciones de sintomas o notas de consulta en entornos de I+D donde se valida la calidad antes de integrar un modelo homologado.
- Soporte a equipos de informatica sanitaria: despliegue con Ollama o llama.cpp en workstation con GPU unica para pruebas de concepto que requieren cumplir requisitos de confidencialidad sin API externa.
- Generacion asistida de contenido didactico: elaboracion de resumenes de casos, cuestionarios y fichas de medicamentos a partir de texto aportado, siempre con revision humana obligatoria.
- Integracion en clientes LLM: al ser compatible con endpoints OpenAI, puede conectarse a interfaces existentes (por ejemplo, clientes que apunten a `http://127.0.0.1:8080/v1`) cambiando unicamente la URL base y el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones clinicas cuantitativas, y solo ofrece un ejemplo cualitativo de respuesta a una pregunta sobre warfarina y ciprofloxacino.

## Requisitos de hardware
- Q3_K_M (13,7 GB): punto de entrada para maquinas con 16-24 GB de memoria; candidato para GPU consumer de 24 GB (RTX 3090, RTX 4090) o incluso Apple Silicon de 24 GB unificados, siempre que se deje espacio para el contexto.
- Q4_K_M (17,0 GB): requiere aproximadamente 20-24 GB de VRAM si se mantiene un contexto de 16.384 tokens con cache KV; encaja en RTX 4090 (24 GB) con margen ajustado y en A10G, L40S, A100 40/80 GB y H100.
- Q8_0 (29,0 GB): no cabe en GPU consumer de 24 GB; necesita H100, A100 40/80 GB, L40S o varias GPU en offload de capas.
- En CPU: los tres ficheros pueden ejecutarse con llama.cpp descargando capas a RAM; para Q4_K_M con contexto de 16k conviene contar con 24-32 GB de RAM de sistema.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) de forma nativa; Ollama y aplicaciones derivadas de llama.cpp; vLLM y TGI no se documentan para este repositorio GGUF.
- Latencia y throughput: no disponibles; la model card no aporta mediciones de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-03-GGUF | 27B | 16.384 tokens documentados | Clinico/medico, ingles, experimental | Apache-2.0 | GGUF en Hugging Face |
| OpenMed-Medical-27B-Preview-02 | no disponible | no disponible | Clinico/medico, ajuste menos intensivo segun el autor | Apache-2.0 (heredada del modelo base) | Safetensors y GGUF |
| OpenMed-Medical-27B-Preview-01 | no disponible | no disponible | Clinico/medico | Apache-2.0 (heredada del modelo base) | Safetensors |
| Qwen3.8-27B (modelo base) | 27B | no disponible | Generalista con vision | Apache-2.0 | Safetensors y repositorios derivados |

## Limitaciones y advertencias
- Es una vista previa experimental: el autor la comparte explicitamente para recibir retroalimentacion, sin garantias de estabilidad ni de calidad clinica.
- Riesgo elevado de alucinacion en contenido medico: cualquier salida debe pasar por revision de un profesional sanitario antes de usarse en decision clinica.
- Solo ingles: el entrenamiento y la documentacion reflejan un unico idioma; no hay soporte declarado para castellano.
- Sin capacidades de vision: esta cuantizacion no incluye los componentes visuales del modelo base.
- Composicion del dataset de ajuste no documentada, por lo que no puede evaluarse el sesgo ni la cobertura de poblaciones (por ejemplo, pediatrica).
- Contexto documentado de 16.384 tokens; no se especifica si la arquitectura admite ventanas mayores en esta variante.
- La licencia Apache-2.0 es permisiva para uso comercial, pero no exime de responsabilidad sobre el uso indebido del contenido clinico generado.
- El modelo puede omitir su bloque de razonamiento interno (etiquetas think), devolviendo respuestas directas sin traza explicita; esto dificulta la auditoria del proceso.
- El uso de `--jinja` es necesario para aplicar la plantilla de chat correcta; sin el, la calidad de las respuestas puede degradarse.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03-GGUF
- Modelo base (safetensors): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Preview 01: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-01
- Preview 02: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Preview 02 (GGUF): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02-GGUF
- Modelo origen Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- OpenMed Python SDK (GitHub): https://github.com/maziyarpanahi/openmed
- Cuenta de OpenMed en X: https://x.com/OpenMed_AI
