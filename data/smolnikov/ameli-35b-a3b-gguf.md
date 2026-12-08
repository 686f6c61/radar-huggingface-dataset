# smolnikov/Ameli-35B-A3B-GGUF

## Resumen

Ameli-35B-A3B es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por el centro de investigación de Smolnikov (Kirill Smolnikov / CapyAgent). Con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, está diseñado para ofrecer la velocidad de un modelo compacto con la calidad de un modelo de mayor tamaño. Su enfoque principal es el ruso, aunque también soporta inglés, y está orientado a tareas agénticas con uso de herramientas, razonamiento multi-paso y capacidades de visión.

La versión publicada en este repositorio es la v0.9 en formato GGUF, con una cuantización Q4_K_M de 21,91 GB que incluye un proyector de visión separado (`mmproj`). El modelo incorpora Native MTP (multi-token prediction) con 20 tensores y `nextn_predict_layers=1`, lo que permite decodificación especulativa nativa y un aumento significativo del throughput. La arquitectura emplea 256 expertos con enrutamiento disperso.

La relevancia de este lanzamiento radica en su rendimiento declarado en tareas de código, instrucciones y function calling, con cifras como 87,8% en HumanEval, 93,1% en GSM8K y 83,80% de Macro AST en BFCL v3 Non-Live. Todo ello bajo licencia Apache-2.0, lo que facilita su uso comercial y su despliegue en hardware de consumo gracias al formato GGUF y a su reducido número de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos, vision encoder y Native MTP |
| Parametros totales | 35B (aproximado, segun model card); el campo safetensors del repo indica 446.571.248 |
| Parametros activos | 3B por token |
| Longitud de contexto | 40.960 tokens (configuracion de evaluacion con `ctx=40960`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyectores de vision en Q8_0 y BF16 |
| Idiomas soportados | Ruso (prioritario), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` separado para vision |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo MoE con 256 expertos y 3.000 millones de parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 35B. Incorpora un proyector de vision (`mmproj`) para entrada de imagenes y Native MTP con 20 tensores (`nextn_predict_layers=1`), que habilita decodificacion especulativa nativa y eleva el throughput declarado hasta 371,1 tok/s con MTP frente a 274,1 tok/s en `llama-server` basico.

El entrenamiento se realizo en varias fases: SFT con BF16 rsLoRA, seguido de GSPO orientado a precision, y finalmente GSPO con conciencia de seguridad y longitud, empleando `DAPO clip-higher` y muestreo de importancia a nivel de secuencia. La cuantizacion Q4_K_M se genero con `imatrix v7`. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles, con prioridad declarada para el ruso.
- Generacion de codigo: 87,8% en HumanEval y 89,4% en MBPP (pass@1 base).
- Razonamiento matematico: 93,1% en GSM8K, 72,8% en MATH-500 y 81,6% en MGSM en ruso.
- Vision: entrada de imagenes mediante proyector `mmproj` (Q8_0 o BF16), con verificacion 5/5 en las pruebas del autor.
- Tool calling y function calling: 83,80% Macro AST y 85,32% Micro AST en BFCL v3 Non-Live, con 93,75% en categorias simple y 94,50% en multiple.
- Comportamiento agente multi-paso: gate Agent80 con 76/80 (95,0%), incluyendo 100% en recuperacion de errores (15/15) y ejecucion en sandbox (20/20).
- Seguimiento de instrucciones: 75,05% Prompt Strict y 80,70% Inst Strict en IFEval.
- Modo de razonamiento con formato deepseek (`--reasoning-format deepseek`) y etiquetas think.
- Control de identidad y seguridad: Identity 20/20 con 0 fugas y 0 salidas CJK en las pruebas declaradas.

## Casos de uso

- Atencion al cliente automatizada en ruso: el modelo puede mantener conversaciones multi-turno con hasta 40.960 tokens de contexto y prioriza el ruso, lo que lo hace adecuado para mercados rusoparlantes con necesidad de contexto largo.
- Agentes de automatizacion con herramientas: su gate Agent80 (95,0%) y su rendimiento en BFCL v3 (83,80% Macro AST) permiten integrarlo en flujos que seleccionan herramientas, recuperan errores y ejecutan acciones en sandbox.
- Generacion de codigo en produccion: con 87,8% en HumanEval y 89,4% en MBPP, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, especialmente en entornos con recursos limitados por sus 3B activos.
- Asistencia matematica y educativa: 93,1% en GSM8K y 81,6% en MGSM-ru lo habilitan para tutoria de problemas aritmeticos y razonamiento paso a paso en ruso.
- Procesamiento de documentos con imagenes: la entrada multimodal via `mmproj` permite extraer informacion de capturas, formularios o diagramas y combinarla con texto en un mismo flujo.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M de 21,91 GB cabe en GPU de 24 GB o en Mac de 32 GB, lo que permite prototipado local de agentes sin infraestructura dedicada.
- Traduccion y generacion bilingue ru-en: con soporte declarado para ambos idiomas, puede emplearse en tareas de localizacion y generacion de contenido bilingue.

## Benchmarks y rendimiento

Resultados declarados por el autor para `Ameli-35B-A3B-Q4_K_M` con `temperature=0.0` y `llama-server` sobre NVIDIA RTX PRO 6000 Blackwell (`ctx=40960`, `--spec-type draft-mtp`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K (1.319 tareas) | Accuracy | 93,10% |
| MBPP / MBPP+ (378 tareas) | pass@1 Base / Plus | 89,4% / 74,6% |
| HumanEval / HumanEval+ (164 tareas) | pass@1 Base / Plus | 87,8% / 84,1% |
| BFCL v3 Non-Live (1.240 casos) | Macro / Micro AST | 83,80% / 85,32% |
| MGSM-ru (250 tareas) | Accuracy | 81,60% |
| IFEval (541 prompts) | Prompt / Inst Strict | 75,05% / 80,70% |
| MATH-500 | Accuracy | 72,80% |
| IFBench | Prompt / Inst Strict | 42,67% / 43,31% |

Rendimiento declarado: 274,1 tok/s en `llama-server` basico y 371,1 tok/s con Native MTP, con 730 ms de latencia media en NVIDIA Blackwell G4.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GB para el GGUF Q4_K_M (21,91 GB) mas el proyector de vision (614 MB en Q8_0 o 903 MB en BF16).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada en la evaluacion oficial), A100, H100; tambien cabe en GPU de 24 GB como RTX 4090.
- Consumer GPU: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con la cuantizacion Q4_K_M; en Mac de 32 GB o mediante offload a CPU+RAM.
- Opciones de despliegue: `llama-server` / llama.cpp (formato nativo), con soporte de `--spec-type draft-mtp` y `--reasoning-format deepseek`. No se indica soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 274,1 tok/s sin MTP y 371,1 tok/s con Native MTP; 730 ms de latencia media en la configuracion de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ameli-35B-A3B v0.9 | 35B | 3B | 40.960 | Apache-2.0 | MoE multimodal, prioridad ruso, MTP nativo |
| Ameli-9B | 9B | 9B (denso) | no disponible | Apache-2.0 | Referencia interna del autor; Ameli-35B-A3B supera en IFBench +20,3 p.p. y MBPP +15,3 p.p. |
| Modelos densos 27B-32B | 27B-32B | 27B-32B | no disponible | no disponible | El autor declara que Ameli-35B-A3B es casi 5 veces mas rapido |

No se dispone de datos de benchmarks de terceros para una comparacion homogenea con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El campo de parametros totales en safetensors del repo (446.571.248) no coincide con los 35B declarados en la model card; conviene verificar el checkpoint antes de usarlo en produccion.
- Modelo con prioridad clara por el ruso; el rendimiento en otros idiomas distintos del ingles no esta documentado.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Riesgo de alucinacion inherente a modelos generativos, especialmente en MATH-500 (72,8%) e IFBench (42,67% Prompt Strict), donde el margen de mejora es amplio.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta sesgos especificos ni evaluaciones de seguridad externas.
- El soporte de despliegue documentado se limita a llama.cpp; no se confirma compatibilidad con vLLM, TGI u otros servidores.
- El contexto maximo verificado en evaluacion es de 40.960 tokens; no se especifica si el modelo soporta ventanas mayores.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF
- Coleccion Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub Ameli: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
- Demo: https://ameliai.ru
- Benchmarks JSON: https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF/blob/main/benchmarks_public.json
