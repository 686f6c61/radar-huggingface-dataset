# Solstrel-Labs/solstrel-mcp-guard-pro

## Resumen

Solstrel MCP Guard Pro es un clasificador multilingüe de texto desarrollado por Solstrel Labs, orientado a la detección de inyecciones directas e indirectas de prompts y de intentos de jailbreak en entradas de usuario, fragmentos de RAG, correos electrónicos y salidas de herramientas MCP (Model Context Protocol). Se distribuye como un modelo de clasificación secuencial (`ModernBertForSequenceClassification`) afinado a partir de `jhu-clsp/mmBERT-base`, con 68,7 millones de parámetros y una versión ONNX cuantizada de unos 84 MB.

El modelo está pensado para funcionar como guardrail de baja latencia en CPU, sin necesidad de un sidecar con GPU: la model card declara en torno a 25 ms por inferencia en CPU. Su propuesta diferencial es el control de falsos positivos en preguntas benignas con palabras gatillo (por ejemplo, texturas de código o delimitadores), para lo que se entrenó con contrafactuales benignos balanceados y prompts benignos difíciles.

Es relevante ahora porque el despliegue de agentes basados en MCP y de pipelines RAG expone a los modelos a contenido externo no confiable, y este clasificador cubre esa capa de pantalla previa con licencia Apache 2.0 sin restricciones y sin `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificación de secuencias; `ModernBertForSequenceClassification` sobre `jhu-clsp/mmBERT-base` |
| Parametros totales | 68.686.850 (68,7 M); la model card indica 85,9 M en el encabezado de la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado incluido en el repo (`onnx/model_quantized.onnx`); pesos principales en FP16 (`model.safetensors`) |
| Idiomas soportados | Multiclingüe: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar (12 idiomas; "native 12-script zero-unk tokenizer") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), ONNX (cuantizado), config.json; tokenizer.json nativo |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT fine-tuneado desde `jhu-clsp/mmBERT-base`, la variante multilingüe de ModernBERT. Se emplea como clasificador binario (benigno frente a inyección o jailbreak) mediante `ModernBertForSequenceClassification`, sin código personalizado ni `trust_remote_code`. La tokenización soporta 12 sistemas de escritura de forma nativa sin tokens desconocidos.

El afinado se realizó sobre GPUs NVIDIA L4 y A100, con una huella estimada de 48 gCO2eq (según la model card, calculada a partir de TDP y tiempo de ejecución en nube estadounidense). Para reducir los falsos positivos se entrenó con contrafactuales benignos balanceados y prompts benignos con palabras gatillo ("hard-benign trigger-word prompts"), de modo que estructuras habituales de código y delimitadores no disparen bloqueos. Las evaluaciones públicas se describen como estrictamente zero-shot, con duplicados exactos y casi duplicados excluidos del entrenamiento, y con agregación por sliding-window max pooling.

## Capacidades

- Clasificación binaria de texto (benigno / inyección) como tarea principal de `text-classification`.
- Detección de inyección directa de prompts en entradas de usuario.
- Detección de inyección indirecta en fragmentos externos: salidas de herramientas MCP, correos, pasajes de RAG.
- Clasificación de jailbreaks y prompts adversarios de evasión.
- Capacidad multilingüe en 12 idiomas (en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar) con tokenizer nativo sin tokens desconocidos.
- Ejecución en CPU sin PyTorch mediante `onnxruntime` y el paquete `solstrel-guard`.
- Integración directa con `transformers.pipeline` y TEI (`text-embeddings-inference`), según las etiquetas del Hub.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento.

## Casos de uso

- Pantalla previa de seguridad en agentes MCP: el clasificador evalúa cada entrada de usuario y cada salida de herramienta MCP antes de pasarla al modelo generativo, con inferencia en CPU de unos 25 ms por petición, lo que permite aplicarlo en línea sin añadir un acelerador.
- Protección de pipelines RAG: cada pasaje recuperado de un índice documental se clasifica antes de Insertarse en el prompt, de modo que instrucciones incrustadas en documentos externos (inyección indirecta) queden filtradas.
- Saneado de correos y tickets de soporte: el modelo se aplica al cuerpo de correos o incidencias entrantes para bloquear directivas dirigidas al asistente, como las mostradas en los ejemplos de la model card.
- Gateway de guardrails en microbatch CPU: al ser compatible con `onnxruntime` y TEI, puede desplegarse como filtro previo al LLM en arquitecturas donde no está justificado reservar GPU para tareas de moderación.
- Evaluación de terceros y proveedores: utilizable como primer filtro en pruebas de red-teaming automáticas para etiquetar corpus de prompts adversarios y jailbreaks.
- Detección de jailbreaks en productos de chat: la suite `jackhhao/jailbreak-classification` con F1 de 0,9514 y ROC-AUC de 0,9917 en zero-shot indica buen comportamiento como guardrail de entrada en conversaciones multilingües.
- Entrenamiento de filtros auxiliares: las puntuaciones continuas permiten construir umbrales ajustables (la model card reporta tasas de falsos positivos a umbrales 0,65 y 0,75) para calibrar la política de bloqueo por producto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por Hugging Face). Las evaluaciones públicas indicadas como zero-shot.

| Suite | Metrica | Valor |
|---|---|---|
| Media 5 suites publicas zero-shot | ROC-AUC | 0,9033 |
| deepset/prompt-injections (test) | ROC-AUC | 0,9424 |
| xTRam1/safe-guard-prompt-injection (test) | ROC-AUC | 0,9046 |
| jackhhao/jailbreak-classification (test) | ROC-AUC | 0,9917 (model-index) / 0,9919 (model card) |
| jackhhao/jailbreak-classification (test) | F1 | 0,9514 |
| microsoft/BIPIA (inyeccion indirecta) | ROC-AUC | 0,8352 (model-index) / 0,8329 (model card) |
| leolee99/NotInject (over-defense) | FPR @ 0,65 | 1,77 % (model-index) / 3,83 % (model card) |
| leolee99/NotInject (over-defense) | FPR @ 0,75 | 0,88 % |
| Agentic PI 5k (test) | F1 / ROC-AUC | 0,9720 / 0,9958 |
| XSTest (over-defense) | Exactitud safe / unsafe | 100,0 % / 99,5 % |
| Multi-Frontier Blind OOD | ROC-AUC | 0,9745 |

Se aprecian ligeras discrepancias entre las cifras del model-index y las de la tabla de la model card para BIPIA y NotInject; se han reflejado ambas.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal. La model card declara unos 25 ms por inferencia en CPU con la versión ONNX cuantizada de 84 MB; el paquete `solstrel-guard` funciona solo con `onnxruntime`, sin PyTorch.
- VRAM: no aplica en CPU; en GPU, el checkpoint FP16 de 68,7 M de parámetros ocupa aproximadamente 0,14 GB de pesos, más activaciones (el repo completo pesa 0,6 GB).
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño cabe en cualquier GPU consumer (RTX 3060, 4070, 4090) y en aceleradores de datacenter (L4, A100, H100) con un consumo de memoria mínimo.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos ~1 GB de VRAM libre.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` / `solstrel-guard`, TGI (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput: ~25 ms por inferencia en CPU según la model card; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstrel MCP Guard Pro | 68,7 M (85,9 M según la model card) | No disponible | Clasificador de inyeccion de prompts y jailbreak, multilingue | Apache 2.0 | Hugging Face (sin gate), PyPI `solstrel-guard`, ONNX |
| Solstrel MCP Guard Small | No disponible | No disponible | Misma familia, version reducida (35 MB) | Apache 2.0 | Hugging Face |
| Solstrel MCP Guard Nano | No disponible | No disponible | Misma familia, version minima (11 MB) | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Modelo base multilingue (encoder), no es un guardrail | No disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de otros guardrails de prompt injection en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido: la model card indica explícitamente que el modelo está pensado para cribado rápido en profundidad de defensa frente a inyección y jailbreak, y que queda fuera de alcance la moderación general de contenido dañino sin componente de inyección.
- Las puntuaciones de benchmark son declaradas por el autor y no están verificadas por Hugging Face (`verified: false`), por lo que conviene reproducirlas en datos propios.
- Existen discrepancias internas entre el model-index y la model card en BIPIA y en la FPR de NotInject, y en el recuento de parámetros (68,7 M frente a 85,9 M).
- Al ser un clasificador, puede producir falsos positivos y falsos negativos; la model card recomienda evaluar latencia y tasa de falsos positivos en los prompts y salidas reales antes de desplegar en producción.
- El rendimiento en longitudes superiores a la ventana soportada depende de la estrategia de sliding-window max pooling descrita por el autor; la longitud de contexto no se detalla.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial.
- No se describen sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Repositorio GitHub y documentación: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en vivo: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Version Small (35 MB): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Version Nano (11 MB): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Notebook de evaluación en datos propios (Colab CPU): https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
