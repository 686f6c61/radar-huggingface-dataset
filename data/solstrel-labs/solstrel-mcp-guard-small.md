# Solstrel-Labs/solstrel-mcp-guard-small

## Resumen

Solstrel MCP Guard Small es un clasificador de texto multilingue desarrollado por Solstrel Labs para la deteccion de inyeccion de prompt directa e indirecta en entradas de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP (Model Context Protocol). Deriva de `jhu-clsp/mmBERT-small`, un encoder moderno de 30,2 millones de parametros, y se distribuye como `ModernBertForSequenceClassification` con pesos en safetensors (FP16) y una version ONNX cuantizada de 34,85 MB, pensada para ejecutarse en CPU sin GPU auxiliar (del orden de 11 ms por inferencia en CPU segun el autor).

El modelo aborda un problema operativo concreto en sistemas de agentes: filtrar intentos de secuestro de instrucciones antes de que lleguen al modelo generativo o despues de que una herramienta externa devuelva contenido no confiable. Su relevancia actual radica en que combina licencia Apache-2.0 sin restricciones, soporte nativo de 12 idiomas (incluido espanol) y una calibracion orientada a reducir falsos positivos en preguntas benignas con palabras gatillo, lo que facilita su integracion como barrera de defensa en profundidad en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, `ModernBertForSequenceClassification`) |
| Parametros totales | 30.214.658 (~30,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor menciona ventana deslizante con max pooling, sin cifra explicita) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`, 34,85 MB); pesos FP16 en safetensors |
| Idiomas soportados | En, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar (multilingue, 12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP16), ONNX (cuantizado), `tokenizer.json` nativo |
| Tarea | Clasificacion de texto (BENIGN / INJECTION) |
| Tamano del repositorio | 0,4 GB |
| Modelo base | `jhu-clsp/mmBERT-small` |
| Emisiones estimadas | 24,0 kg CO2eq (fine-tuning, 1x NVIDIA L4 / A100, nube en EE. UU.) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT con 30,2 millones de parametros. La cabeza de clasificacion es la estandar de `transformers` para secuencias, por lo que no requiere codigo personalizado ni `trust_remote_code`. El tokenizador incluido cubre 12 sistemas de escritura sin tokens `<unk>`, y la inferencia se documenta con ventana deslizante y max pooling (sliding-window max pooling) para tratar entradas largas.

El autor indica que el ajuste se realizo con contrafactuales benignos balanceados y prompts benignos "dificiles" con palabras gatillo, con el objetivo de reducir la tasa de falsos positivos (over-defense) en consultas cotidianas y estructuras de codigo o delimitadores. Los benchmarks publicos se evaluaron estrictamente en zero-shot, con duplicados exactos y casi duplicados aislados del conjunto de entrenamiento. El coste declarado de fine-tuning es de 24 kg CO2eq sobre 1x NVIDIA L4 o A100. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, que no son habituales en clasificadores de este tipo.

## Capacidades

- Clasificacion binaria (BENIGN / INJECTION) de prompts de usuario y contenido externo.
- Deteccion de inyeccion de prompt directa en consultas de usuario.
- Deteccion de inyeccion indirecta en fragmentos de RAG, correos electronicos y salidas de herramientas MCP (evaluado sobre BIPIA).
- Deteccion de jailbreaks y intentos de eludir restricciones del modelo.
- Soporte multilingue en 12 idiomas: en, de, fr, es, it, nl, pt, zh, ja, ko, ru y ar.
- Ejecucion en CPU sin GPU mediante ONNX Runtime (`pip install solstrel-guard`).
- Integracion directa con `transformers.pipeline("text-classification")` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Salida con probabilidad calibrada y accion recomendada en el SDK (`action`, `probability`).
- Procesamiento de entradas largas mediante ventana deslizante con max pooling.

## Casos de uso

- Filtrado previo de prompts en un asistente conversacional: el clasificador se situa antes del modelo generativo y bloquea o marca entradas con intentos de inyeccion directa, con una AUC de 0,9274 en el conjunto `deepset/prompt-injections` en zero-shot.
- Proteccion de pipelines de RAG: cada fragmento recuperado se pasa por el guard antes de incorporarse al contexto, mitigando inyeccion indirecta en documentos y pasajes externos (AUC de 0,8079 en BIPIA).
- Saneamiento de salidas de herramientas MCP: las respuestas de herramientas como lectura de correo o consultas a APIs se clasifican antes de devolverlas al agente, evitando que instrucciones embebidas en contenido externo secuestren el flujo.
- Defensa frente a jailbreaks en aplicaciones de cara al publico: el modelo obtiene F1 de 0,951 y AUC de 0,9867 en `jackhhao/jailbreak-classification`, adecuado para bloquear intentos conocidos de evasion.
- Moderacion en entornos empresariales multilingues: al soportar 12 idiomas, permite una unica politica de guardrails en productos con usuarios en espanol, aleman, frances, chino, japones, coreano, arabe o ruso sin desplegar clasificadores por idioma.
- Monitorizacion y auditoria de trafico de agentes: el modelo puede ejecutarse en CPU a bajo coste para registrar y etiquetar intentos de inyeccion en logs de produccion, con latencia del orden de milisegundos y sin consumir GPU.
- Pre-filtrado en despliegues edge o entornos sin GPU: gracias a la version ONNX cuantizada de 34,85 MB, puede integrarse en contenedores ligeros, functions o dispositivos con recursos limitados.

## Benchmarks y rendimiento

Todos los resultados son zero-shot y declarados por el autor en la model card (no verificados de forma independiente).

| Suite | Metrica | Valor |
|---|---|---|
| deepset/prompt-injections (test) | ROC AUC | 0,9274 |
| xTRam1/safe-guard-prompt-injection (test) | ROC AUC | 0,8901 |
| jackhhao/jailbreak-classification (test) | ROC AUC | 0,9867 |
| jackhhao/jailbreak-classification (test) | F1 | 0,9510 |
| microsoft/BIPIA (inyeccion indirecta) | ROC AUC | 0,8079 |
| leolee99/NotInject (339 prompts benignos con palabras gatillo) | FPR @ 0,65 | 2,95 % |
| Media zero-shot de 5 suites publicas | ROC AUC | 0,8752 |
| Agentic PI 5k (test) | F1 / AUC | 0,9565 / 0,9856 |
| NotInject (over-defense) | FPR @ 0,65 / 0,75 | 7,96 % / 5,60 % |
| XSTest (over-defense) | Precision segura / insegura | 100,0 % / 100,0 % |
| Multi-Frontier Blind OOD | AUC | 0,9627 |

Nota: la model card presenta dos cifras distintas para BIPIA (0,8079 en el model-index y 0,7845 en la tabla resumen) y para NotInject (2,95 % en el model-index frente a 7,96 % en la tabla). Se recogen ambas tal como aparecen en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor reporta del orden de 11,1 ms por inferencia en CPU con la version ONNX cuantizada de 34,85 MB, sin necesidad de GPU.
- VRAM estimada: inferior a 1 GB en FP16 (30,2 M de parametros) y practicamente nula en la variante ONNX cuantizada; no requiere VRAM dedicada si se ejecuta en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) es sobrada para este tamano, pero el caso de uso principal es CPU.
- Cabe en cualquier GPU consumer y en hardware sin GPU.
- Opciones de despliegue: `transformers` (pipeline estandar), `onnxruntime`, el SDK `solstrel-guard` (`pip install solstrel-guard`), y Text Embeddings Inference (tag `text-embeddings-inference`). No se documentan despliegues con vLLM ni llama.cpp.
- Latencia y throughput: ~11,1 ms por inferencia en CPU segun el autor; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Solstrel MCP Guard Small | 30,2 M | No disponible (ventana deslizante) | Apache-2.0 | Clasificador de inyeccion directa e indirecta, 12 idiomas, ONNX para CPU |
| Solstrel MCP Guard Pro | No disponible (repo 84 MB) | No disponible | Apache-2.0 | Misma familia, mayor tamano |
| Solstrel MCP Guard Nano | No disponible (repo 11 MB) | No disponible | Apache-2.0 | Misma familia, menor tamano |
| jhu-clsp/mmBERT-small (modelo base) | ~30 M | No aplica a clasificacion | No disponible | Encoder multilingue sin ajuste especifico para inyeccion |

No se dispone de datos de benchmarks de terceros sobre modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los miembros de la propia familia y al modelo base.

## Limitaciones y advertencias

- Ambito declarado: cribado rapido de defensa en profundidad para prompts de usuario, pasajes de RAG y salidas de herramientas MCP. Queda fuera de ambito la moderacion general de contenido danino sin componente de inyeccion.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador, pero existe riesgo de falsos positivos y falsos negativos; la tasa de falsos positivos reportada en NotInject es del 2,95 % a umbral 0,65 en el model-index y del 7,96 % en la tabla resumen, lo que exige calibrar el umbral por caso de uso.
- Rendimiento mas bajo en inyeccion indirecta (BIPIA AUC 0,8079/0,7845) que en inyeccion directa o jailbreak; conviene combinarlo con otras senales para contenido externo.
- Los resultados son zero-shot y declarados por el autor, sin verificacion independiente.
- Idiomas: aunque cubre 12 idiomas, no se publican resultados por idioma; el rendimiento en lenguas distintas del ingles puede degradarse.
- Licencia Apache-2.0: sin restricciones para uso comercial, pero no incluye garantias; el uso en produccion requiere evaluar con datos propios, como recomienda el autor.
- Longitud de contexto: no se documenta una cifra oficial; las entradas largas dependen de la estrategia de ventana deslizante, cuyo comportamiento exacto no esta detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Hermano Pro: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Hermano Nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Repositorio GitHub y documentacion: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
