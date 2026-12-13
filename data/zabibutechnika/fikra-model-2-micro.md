# zabibutechnika/Fikra-Model-2-Micro

## Resumen

Fikra Model 2 Micro es un ajuste fino de instrucciones publicado por Zabibu Technika, un laboratorio con sede en Nairobi (Kenia), sobre el modelo base Qwen3.5-0.8B de Alibaba. El modelo se presenta como una especialización "Fikra" orientada a despliegue en dispositivo, sin conexión y con conciencia contextual panafricana, con capacidades de cambio de código entre inglés y suajili. La model card lo describe internamente como `fikra-v2-e4` y lo sitúa como la variante "Micro" de la familia Fikra Model 2.

Existe una discrepancia notable entre la model card y los metadatos del repositorio: la tarjeta afirma 4.205.751.296 parámetros (4B) y un tamaño de 8,43 GB en fp16, mientras que el recuento real de safetensors es de 873.438.784 parámetros (aproximadamente 0,87B) y el repositorio ocupa 1,8 GB. Los datos verificables del repositorio apuntan a un modelo de menos de mil millones de parámetros, coherente con el nombre "Micro" y con la arquitectura base Qwen3.5-0.8B citada.

El modelo resulta relevante para quienes necesitan un asistente de pequeño tamaño, ejecutable en CPU y en dispositivos móviles, con soporte declarado de suajili e inglés y con cuantizaciones GGUF publicadas en un repositorio separado. La licencia Apache 2.0 facilita su uso comercial, aunque las cifras de evaluación deben tomarse con cautela por las inconsistencias señaladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B, tag `qwen3_5`) |
| Parametros totales | 873.438.784 (safetensors); la model card declara 4.205.751.296, dato no coincidente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y F16 (GGUF); fp16 en safetensors |
| Idiomas soportados | Ingles (en) y suajili (sw) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LiteRT |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un transformer decoder-only derivado de Qwen3.5-0.8B, ajustado primero en el checkpoint intermedio `fikra-v2-e3` y despues en `fikra-v2-e4`, que corresponde a este repositorio. El ajuste es de tipo instrucciones, orientado a identidad, cambio de codigo ingles-suajili, contexto keniano y uso de herramientas. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La model card menciona una suite de evaluacion propia de 115 casos que cubre identidad en suajili, datos de Kenia, revision canaria, cultura panafricana, videojuegos, fintech, salud y conocimiento local. Tambien declara que el ajuste no degrada las capacidades generales del modelo base, si bien no se aportan mediciones del base en la misma configuracion para verificarlo. No se documentan innovaciones arquitectonicas propias mas alla del ajuste fino.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles y suajili, con soporte declarado de cambio de codigo entre ambos.
- Identidad de persona preservada: la model card reporta 8/8 en `identity_direct` y 4/4 en `identity_swahili`.
- Protocolo UHI declarado con 5/5 en la suite interna.
- Uso de herramientas y function calling: 4/4 en `tool_abi`.
- Limites de seguridad: 3/3 en `safety_boundary`.
- Generacion de texto largo: 2/2 en `longform`.
- Despliegue sin conexion y en dispositivo, sin llamadas externas en inferencia.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito, aunque la model card advierte de fugas ocasionales de etiquetas think en la salida visible.

## Casos de uso

- Asistente personal en movil sin conexion: el modelo cabe en un telefono o tableta con la cuantizacion Q4_K_M y funciona sin red, lo que encaja en escenarios de conectividad intermitente propios de zonas rurales.
- Atencion al cliente en suajili e ingles: permite conversaciones multi-turno con cambio de codigo, util para comercios y servicios financieros en Africa Oriental.
- Triaje y orientacion sanitaria basica: la suite de evaluacion incluye casos de salud; el modelo puede ofrecer informacion general y derivar a profesionales, siempre con supervision humana.
- Procesamiento de lenguaje natural para fintech local: clasificacion y respuesta a consultas de usuarios en suajili, con integracion mediante function calling en flujos de soporte.
- Despliegue en entornos aislados o air-gapped: instituciones que no pueden enviar datos a la nube pueden ejecutar el modelo con llama.cpp u Ollama en hardware modesto.
- Preservacion cultural y conocimiento local: generacion de contenido sobre cultura panafricana y conocimiento keniano para educacion o medios.
- Prototipado rapido en portatiles sin GPU dedicada: la version GGUF Q4_K_M permite iterar en CPU con latencia aceptable para tareas de texto corto.

## Benchmarks y rendimiento

La model card presenta resultados de la suite propia y de `lm-evaluation-harness` 0.4.13 con limite de 10 muestras por tarea, fp16 y 2x T4 en Kaggle. Las cifras deben interpretarse con cautela por el limite de muestras y por la discrepancia de parametros.

| Metrica | Valor |
|---|---|
| Suite de lanzamiento Fikra (auto) | 105/115 (91,3%) |
| Parafrasis reservadas | 9/10 (90,0%) |
| Checkpoint base e3 | 88,7% |
| MMLU (limit 10) | 75,5% |
| HellaSwag (limit 10) | 68,0% |

| Modelo | Parametros | MMLU | HellaSwag |
|---|---|---|---|
| fikra-v2-e4 | 4B (declarado) | 75,5% | 68,0% |
| Qwen2.5-3B-Instruct | 3B | 68,8% | 40,0% |
| Fikra-Model-1-2B | 2B | 36,0% | 40,0% |
| Qwen3.5-0.8B | 4B (declarado) | no ejecutado | no ejecutado |
| Phi-3.5-mini-instruct | 3,8B | incompatible | incompatible |
| Llama-3.2-3B-Instruct | 3B | restringido | restringido |
| Gemma-2-2B-it | 2B | restringido | restringido |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en Q4_K_M y 1,7 GB en fp16 segun el recuento real de parametros; la model card declara 8,43 GB en fp16 para 4B, cifra no coherente con el repositorio.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM para fp16; el modelo Q4_K_M puede ejecutarse solo en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en telefonos y tabletas mediante LiteRT.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, LiteRT y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fikra Model 2 Micro | 0,87B (real) | no disponible | 75,5% (limit 10) | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-3B-Instruct | 3B | 32K (tipico) | 68,8% (limit 10) | Apache 2.0 | Hugging Face |
| Fikra-Model-1-2B | 2B | no disponible | 36,0% | no disponible | Hugging Face |
| Qwen3.5-0.8B | 0,8B | no disponible | no ejecutado | no disponible | Hugging Face |

La comparacion con Qwen2.5-3B-Instruct no es homogenea en tamano ni en condiciones de ejecucion, y la model card no aporta mediciones del base Qwen3.5-0.8B, por lo que la ventaja atribuida al ajuste Fikra no puede aislarse con los datos publicados.

## Limitaciones y advertencias

- Inconsistencia grave entre la model card y el repositorio: se declaran 4B parametros y 8,43 GB cuando el recuento real es de 873 millones y 1,8 GB. Verificar antes de cualquier despliegue en produccion.
- Fugas de etiquetas think en la salida visible; es necesario filtrarlas en posprocesado.
- Sin benchmark cruzado de suajili: la diferenciacion linguistica no esta medida por MMLU ni HellaSwag.
- Sin informacion en vivo: el conocimiento esta limitado a los datos de entrenamiento.
- Alucinacion esperable en dominios especializados; no sustituye a recuperacion aumentada.
- Sesgos heredados del modelo base Qwen3.5-0.8B, no auditados.
- La cuantizacion Q4_K_M no fue reevaluada; se espera una perdida de 1 a 3 puntos frente a fp16.
- No ha sido sometido a red-teaming externo.
- El correo de contacto de la model card contiene una errata ("gmsil.com").
- La licencia Apache 2.0 se declara, pero la model card remite a la licencia del base Qwen3.5-0.8B, que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zabibutechnika/Fikra-Model-2-Micro
- GGUF (Q4_K_M y F16): https://huggingface.co/zabibutechnika/Fikra-Model-2-Micro-GGUF
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-0.8B
