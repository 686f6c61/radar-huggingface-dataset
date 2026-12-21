# QubridAI/Nemotron-Labs-Cascade-3-30B-A3B-W4A16

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-W4A16 es una version cuantizada a 4 bits del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por Qubrid AI. Se trata de un transformer de tipo mixture-of-experts (MoE) con arquitectura hibrida Nemotron-H (combina capas Mamba SSM y atencion), disenado para razonamiento, generacion de codigo agentico y tool calling. La cuantizacion reduce el tamano de los pesos de 59 GB a 18 GB manteniendo el computo en 16 bits (esquema W4A16).

El modelo conserva intactos el tokenizer, la plantilla de chat, el interruptor de modo pensamiento (etiquetas think) y el soporte de tool calling del original de NVIDIA; no se ha reentrenado ni ajustado nada. Su relevancia radica en que permite desplegar un MoE de 30B parametros totales (3B activos) en una unica GPU A100 de 80 GB con un rendimiento hasta 2 veces superior al original en cargas concurrentes, manteniendo una calidad muy cercana (90,8% frente a 91,4% en las preguntas que ambos modelos completaron).

La arquitectura soporta hasta 1.048.576 tokens de contexto en el modelo original, aunque esta copia cuantizada se ha probado con 131.072 tokens en vLLM 0.35.0 sobre A100 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida: Mamba SSM + atencion), mixture-of-experts |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens en el original; 131.072 probados en esta copia |
| Tipos de cuantizacion | W4A16 (pesos int4 simetricos en grupos de 64, activaciones en 16 bits), formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (misma que el modelo original de NVIDIA) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) realizada con llm-compressor 0.16.0 mediante `model_free_ptq` a partir de la revision `69f8b672dd15` del modelo base de NVIDIA. Las capas lineales, incluidos todos los expertos del MoE, almacenan sus pesos como enteros de 4 bits simetricos en grupos de 64 (se eligio 64 porque algunas capas tienen anchura 1.856, no divisible por 128). Permanecen en 16 bits la capa de salida, los embeddings, las normalizaciones, las convoluciones y proyecciones de entrada/salida de las capas Mamba y el router de expertos, por ser componentes pequenos o sensibles a la cuantizacion.

No hubo entrenamiento ni fine-tuning adicional: la cuantizacion es puramente de pesos. La arquitectura subyacente es la Nemotron-H de NVIDIA, que combina capas de espacio de estados (Mamba SSM) con capas de atencion dentro de un diseno MoE. El modelo original emplea un modo de razonamiento explicito (etiquetas think) activado por defecto y soporta tool calling mediante parser `qwen3_coder`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento explicito con modo pensamiento (etiquetas think), activado por defecto y desactivable por peticion mediante `chat_template_kwargs`.
- Generacion de codigo, incluido codigo agentico (tag `agentic-coding`).
- Tool calling / function calling con parser compatible (`qwen3_coder`) y eleccion automatica de herramientas en vLLM.
- Razonamiento matematico de nivel escolar (GSM8K) y conocimiento de examenes tipo MMLU-Pro.
- Soporte de agentes y razonamiento multi-paso, con recomendacion de hasta 16.000 tokens para preguntas dificiles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de contexto de hasta 131.072 tokens probados, lo que permite mantener historial extenso y documentos de referencia en la misma sesion.
- Generacion de codigo en produccion: al soportar tool calling y el parser `qwen3_coder`, puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas (ejecucion de tests, linters, busqueda en repositorios).
- Agentes autonomos de multiple paso: el modo pensamiento y el soporte de agentic-coding lo hacen adecuado para tareas que requieren planificacion iterativa, como resolucion de incidencias tecnicas o analisis de codigo.
- Analisis de documentos largos: con contexto de hasta 131.072 tokens verificados, es util para resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Razonamiento matematico asistido: con un 90,0% en GSM8K en la version cuantizada, sirve para tutoria o resolucion de problemas de nivel escolar en entornos educativos.
- Despliegue economico en una sola GPU: al ocupar 18 GB de pesos, permite servir el modelo en una A100 80 GB con hasta 128 peticiones concurrentes y un throughput de 5.126 tokens/s agregados, adecuado para equipos con presupuesto de hardware limitado.
- Evaluacion comparativa de cuantizaciones: util como referencia para investigar el impacto de W4A16 en modelos MoE hibridos, dado que Qubrid publica resultados detallados frente al original.

## Benchmarks y rendimiento

Resultados comparativos publicados por Qubrid AI (misma GPU, vLLM 0.35.0, temperatura 0, limite de 8.000 tokens para pensamiento y respuesta):

| Preguntas | Numero | Original (16-bit) | Esta copia (4-bit) |
|---|---|---|---|
| MMLU-Pro (muestra aleatoria del test) | 600 | 67,3% | 64,8% |
| GSM8K (muestra aleatoria del test) | 200 | 91,5% | 90,0% |
| Tool calls (herramientas propias de Qubrid) | 60 | 100% | 100% |
| Total | 860 | 75,2% | 73,1% |
| Preguntas completadas por ambos dentro de 8.000 tokens | 661 | 91,4% | 90,8% |

La mayor parte de la brecha de 2,1 puntos se atribuye a agotar el limite de tokens: la version cuantizada razona aproximadamente un 5% mas y agoto los 8.000 tokens en 158 preguntas frente a 134 del original. De las 64 preguntas que el original respondio y esta copia fallo, 43 fueron por falta de espacio y 21 por respuestas incorrectas.

Rendimiento en tokens de salida por segundo (todos los usuarios agregados) en una NVIDIA A100 80 GB:

| Usuarios concurrentes | 1 | 16 | 64 | 128 |
|---|---|---|---|---|
| Original (16-bit) | 173 | 866 | 2.005 | 3.041 |
| Esta copia (4-bit) | 221 | 1.703 | 3.821 | 5.126 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18 GB (frente a 59 GB del original); con cache KV y contexto de 131.072 tokens se necesita holgura adicional, por lo que 80 GB es el unico escenario probado por el autor.
- GPU recomendadas: NVIDIA A100 80 GB (unica configuracion probada). No se han publicado pruebas en H100, RTX 4090 ni otras GPU.
- Cabe en consumer GPU: no disponible como dato verificado; con 18 GB de pesos mas cache de contexto largo, una RTX 4090 de 24 GB resulta ajustada y no ha sido probada por el autor.
- Opciones de despliegue: vLLM 0.35.0 (soporte nativo de compressed-tensors, sin necesidad de `--trust-remote-code`). No se mencionan llama.cpp, Ollama ni TGI.
- Parametros de lanzamiento recomendados: `--max-model-len 131072 --max-num-seqs 128 --mamba-ssm-cache-dtype float32 --reasoning-parser nemotron_v3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: 221 tokens/s con 1 usuario y 5.126 tokens/s con 128 usuarios concurrentes en A100 80 GB (ver tabla de benchmarks).
- Tambien disponible como API gestionada en Qubrid AI a 0,04 USD por millon de tokens de entrada y 0,16 USD por millon de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Calidad (MMLU-Pro / GSM8K) | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (original 16-bit) | 30B totales, ~3B activos | 1.048.576 tokens | OpenMDW 1.1 | 67,3% / 91,5% | Hugging Face, 59 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-W4A16 (esta copia) | 30B totales, ~3B activos (cuantizado W4A16) | 131.072 probados (1.048.576 en el original) | OpenMDW 1.1 | 64,8% / 90,0% | Hugging Face, 18 GB |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion proporcionada es frente al modelo base de NVIDIA. No se dispone de datos de otros modelos MoE comparables en la fuente.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion proporcionada; se remite a los documentos de sesgo, explicabilidad, privacidad y seguridad de NVIDIA incluidos sin cambios en el repositorio.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el modo pensamiento consume tokens adicionales (aproximadamente un 5% mas que el original) y puede agotar el limite de generacion en preguntas dificiles.
- Limitaciones de contexto: el original admite hasta 1.048.576 tokens, pero esta copia solo se ha probado con 131.072; no se garantiza el comportamiento en contextos mayores.
- Restricciones de licencia: OpenMDW 1.1, la misma del original; es necesario revisar el archivo LICENSE y el NOTICE del repositorio antes de uso comercial.
- Caveats para produccion: solo se ha probado en una A100 80 GB con vLLM 0.35.0; no hay validacion en otras GPU ni en otros motores de inferencia. La cuantizacion introduce una perdida medible de calidad (2,1 puntos en el total de 860 preguntas), en parte atribuible al mayor consumo de tokens de razonamiento. Las muestras de benchmark son pequenas (600 y 200 preguntas), con margen de error de 2 a 4 puntos. Esta copia no esta fabricada, respaldada ni soportada por NVIDIA. El recuento de parametros del nombre no esta verificado.
- Recomendacion de configuracion: temperatura 1.0 y top_p 0.95 para tareas de codigo y agentes; reservar unos 16.000 tokens para preguntas dificiles.
- El modelo piensa por defecto; para desactivarlo por peticion debe enviarse `"chat_template_kwargs": {"enable_thinking": false}`.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/QubridAI/Nemotron-Labs-Cascade-3-30B-A3B-W4A16
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Qubrid AI (plataforma y API): https://www.qubrid.com
- Qubrid AI Playground: https://www.qubrid.com/playground
- Pagina del modelo en Qubrid: https://www.qubrid.com/models/nemotron-cascade-3-30b-a3b-4bit
- Documentacion de inicio rapido de Qubrid: https://www.qubrid.com/docs/quickstart
- Claves API de Qubrid: https://app.qubrid.com
- Repositorio de ejemplos de Qubrid: https://github.com/QubridAI-Inc/qubrid-cookbook
- llm-compressor (herramienta de cuantizacion): https://github.com/vllm-project/llm-compressor
