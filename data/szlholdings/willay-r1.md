# SZLHOLDINGS/willay-r1

## Resumen

Willay r1 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se trata de un ajuste fino de muy pequena escala orientado a lo que el autor denomina "governed-contract adapter": un adaptador entrenado para responder a formatos de contrato y doctrina internos de la organizacion, no un modelo de proposito general. El repositorio contiene tanto el adaptador como una version fusionada (repo class MERGED), con pesos en safetensors y una unica evaluacion registrada que puntua 0,25.

El interes tecnico del modelo es limitado pero ilustrativo: demuestra el flujo completo de adaptacion PEFT sobre un modelo de 0,5 mil millones de parametros, con recibos de entrenamiento auditables (80 filas, 160 pasos, 16 epocas, perdida final de 0,864, 153 segundos de ejecucion). Es un caso de estudio de trazabilidad de artefactos mas que un modelo competitivo.

La relevancia practica es escasa fuera del ecosistema del autor: el modelo base Qwen2.5-0.5B-Instruct es ya muy pequeno, el adaptador se entreno con un dataset minimo y la unica metrica publicada es un 0,25 en una evaluacion propia no estandarizada. No se debe esperar capacidad de razonamiento, codigo o matematicas comparable a modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptador LoRA sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (pesos del modelo fusionado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5, 32.768 tokens segun especificacion de Qwen, no verificada aqui) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite GGUF/AWQ via herramientas externas) |
| Idiomas soportados | no disponible (la card no declara idiomas; el base Qwen2.5 es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y version fusionada) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm, de 0,5 mil millones de parametros. El repositorio incluye el adaptador en formato PEFT (`adapter-unsloth/`) y una version fusionada con el base, lo que explica el tamano de 2,0 GB del repo (adaptador + pesos fusionados + artefactos de evaluacion).

El entrenamiento, segun los recibos incluidos, uso el dataset SZLHOLDINGS/szl-1-doctrine-sft con solo 80 filas, 160 pasos, 16 epocas completas y una perdida final de 0,8638 en 152,9 segundos. Se realizo con Unsloth. No hay evidencia de RLHF, DPO ni de una fase de alineamiento adicional; el adaptador hereda el alineamiento del base. El numero de epocas (16 sobre 80 ejemplos) indica un ajuste muy agresivo sobre un conjunto minusculo, lo que favorece el sobreajuste al formato de doctrina y limita la generalizacion. No se documentan innovaciones tecnicas propias.

## Capacidades

- Generacion de texto conversacional, heredada del base Qwen2.5-0.5B-Instruct.
- Respuesta a formatos de "contrato gobernado" y doctrina interna definidos por el autor (objetivo declarado del adaptador).
- Soporte de chat multi-turno mediante la plantilla de Qwen2.5.
- Capacidad multilingue limitada y no declarada en la card; el base Qwen2.5 cubre varios idiomas, pero el adaptador no documenta ninguno.
- Tool calling y function calling: no documentado para este adaptador; el base Qwen2.5-Instruct lo soporta de forma basica.
- Razonamiento multi-paso y uso como agente: no documentado y poco realista con 0,5B de parametros.
- Vision, audio y modo thinking: no soportados.

## Casos de uso

- Validacion de formato de contratos internos: el adaptador se puede usar para comprobar que una salida cumple el esquema de "contrato gobernado" definido por SZLHOLDINGS, aprovechando que fue entrenado especificamente sobre ese formato con el dataset szl-1-doctrine-sft.
- Prototipado rapido de pipelines PEFT: sirve como ejemplo reproducible de adaptacion LoRA con Unsloth, con recibos de entrenamiento y fusion incluidos, para equipos que quieran replicar el flujo con sus propios datos.
- Clasificacion y etiquetado de texto corto: con 0,5B de parametros y contexto amplio del base, es viable para tareas de extraccion de campos o normalizacion de respuestas en lotes, siempre con validacion posterior.
- Asistente de FAQ de dominio cerrado: al estar sobreajustado a una doctrina concreta, puede responder preguntas frecuentes de ese dominio sin salirse del guion, con bajo coste de inferencia en CPU.
- Filtrado previo en sistemas de dos etapas: usar el modelo como primera pasada barata para descartar o reescribir respuestas antes de enviarlas a un modelo mayor.
- Experimentacion educativa: analisis de sobreajuste, efecto del numero de epocas y trazabilidad de artefactos en un caso con recibos completos y verificables.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones propias del autor, no comparables con benchmarks estandar:

| Evaluacion | Resultado | Estado | Notas |
|---|---|---|---|
| governed_contract_eval_2026-09-08 | 0,25 | LOCAL_MEASURED | Evaluacion propia del contrato gobernado |
| mass-battery-willay_r1_v2_trained | 3/6 | MEASURED | Sobre el modelo v2-trained, no este checkpoint |
| mass-battery-willay_v2_trained | 3/6 | MEASURED | Sobre willay-v2-trained |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 1 GB para los pesos (0,5B) mas overhead de activaciones y cache KV; en la practica, 2-3 GB con contexto moderado.
- Cuantizacion a 8 bits: alrededor de 0,6 GB de pesos; a 4 bits, unos 0,35 GB, aunque no se distribuyen pesos cuantizados en el repo.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, GTX 1660); tambien A100/H100 para despliegues por lotes de gran volumen, aunque es sobredimensionado.
- Cabe en CPU: si, con llama.cpp u Ollama tras convertir el modelo fusionado a GGUF; el adaptador PEFT requiere fusion previa.
- Opciones de despliegue: transformers + PEFT, vLLM (con el modelo fusionado), llama.cpp/Ollama (tras conversion a GGUF), TGI (modelo fusionado).
- Latencia y throughput: no disponibles; por tamano, se espera decenas a cientos de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Willay r1 (este) | 0,5B (adaptador sobre Qwen2.5-0.5B) | no disponible | apache-2.0 | Ajuste de dominio con dataset de 80 filas; evaluacion propia 0,25 |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | apache-2.0 | Base original, alineado por el equipo Qwen, soporte multilingue y tool calling basico |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | apache-2.0 | Mayor capacidad general con coste de inferencia aun bajo |
| SmolLM2-360M-Instruct | 0,36B | 8.192 tokens | apache-2.0 | Alternativa ultraligera para CPU y dispositivos edge |

La comparacion relevante es contra el propio base: Willay r1 no supera a Qwen2.5-0.5B-Instruct en capacidad general y solo aporta valor si el formato de contrato gobernado es el objetivo.

## Limitaciones y advertencias

- Sobreajuste probable: 16 epocas sobre 80 ejemplos con perdida final de 0,864 sugiere memorizacion del formato y poca generalizacion.
- Alucinacion: con 0,5B de parametros y un adaptador de dominio, la tasa de invencion de hechos es alta; requiere validacion en produccion.
- Sesgos: no documentados; hereda los sesgos del base Qwen2.5 y los del dataset de doctrina, que no es publico en su composicion.
- Idiomas: no declarados; el adaptador puede degradar el multilingueismo del base al haberse entrenado con un corpus no especificado.
- Contexto: no se documenta la longitud efectiva tras el ajuste; asumir la del base sin garantia.
- Licencia: apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen2.5 y de los datos de doctrina del autor.
- Evaluacion: el unico resultado (0,25) proviene de una prueba propia no estandarizada y no es comparable con benchmarks publicos.
- Madurez: 473 descargas y 1 like; sin adopcion externa ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/willay-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Evaluacion de contrato gobernado: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/evaluation/governed_contract_eval_2026-09-08.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/adapter-unsloth/training_receipt.json
- Dataset de doctrina: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Resultados mass-battery: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-willay_r1_v2_trained.json
