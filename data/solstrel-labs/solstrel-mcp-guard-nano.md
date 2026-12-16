# Solstrel-Labs/solstrel-mcp-guard-nano

## Resumen

Solstrel MCP Guard Nano es un clasificador compacto de texto desarrollado por Solstrel Labs, especializado en la deteccion de inyeccion de prompts directa e indirecta en entradas de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP (Model Context Protocol). Con apenas 10,97 millones de parametros, esta disenado para ejecutarse en CPU convencional sin necesidad de GPU, lo que lo hace adecuado como capa de guardrail en pipelines de agentes y sistemas RAG.

El modelo parte del backbone multilingue `jhu-clsp/mmBERT-small` y se distribuye bajo licencia Apache-2.0, con pesos en safetensors (FP16) y una version cuantizada en ONNX de aproximadamente 11 MB que rinde en torno a 3,8 ms por inferencia en CPU. Soporta doce idiomas (ingles, aleman, frances, espanol, italiano, neerlandes, portugues, chino, japones, coreano, ruso y arabe) y se integra directamente con `transformers` y `onnxruntime` sin codigo personalizado ni `trust_remote_code`.

Su relevancia actual radica en que la inyeccion de prompts indirecta —a traves de contenido externo que consumen agentes y herramientas— es una de las superficies de ataque mas criticas en despliegues de IA agentica. Este modelo ofrece una defensa rapida, calibrada para reducir falsos positivos, que puede desplegarse en produccion sin infraestructura GPU adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias |
| Parametros totales | 10.965.506 (~11,0 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (safetensors) y ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | Multilingue: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), ONNX cuantizado |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT orientado a tareas multilingues de clasificacion de texto. La cabeza de clasificacion produce dos etiquetas: `BENIGN` e `INJECTION`. El tokenizador nativo cubre doce escrituras sin tokens desconocidos (`<unk>`), lo que favorece el rendimiento multilingue sin preprocesado adicional.

El entrenamiento incorpora contrafactuales benignos equilibrados y prompts "hard-benign" con palabras gatillo, con el objetivo explicito de calibrar el modelo para reducir falsos positivos en preguntas cotidianas y estructuras de codigo o delimitadores. La evaluacion publica se realiza estrictamente en modo zero-shot, con duplicados exactos y casi duplicados aislados del conjunto de entrenamiento, empleando max pooling con ventana deslizante para secuencias largas.

## Capacidades

- Clasificacion binaria de texto en `BENIGN` e `INJECTION` para deteccion de inyeccion de prompts directa e indirecta.
- Deteccion de intentos de jailbreak y de anulacion de instrucciones (override).
- Analisis de salidas de herramientas MCP, fragmentos de RAG, correos electronicos y entradas de usuario.
- Soporte multilingue en doce idiomas, incluyendo espanol, chino, japones, coreano, ruso y arabe.
- Inferencia en CPU sin GPU, con SDK ligero (`solstrel-guard`) basado en `onnxruntime`.
- Integracion directa con `transformers.pipeline` y con `text-embeddings-inference` (endpoints compatibles).
- Procesamiento de documentos largos mediante chunking con ventana deslizante y max pooling (incluido por defecto en el SDK).
- No incluye generacion de texto, razonamiento, tool calling ni capacidades de vision: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entradas de usuario en agentes conversacionales: el modelo clasifica cada turno antes de pasarlo al LLM principal, bloqueando intentos de override o jailbreak con una latencia de milisegundos en CPU.
- Proteccion de pipelines RAG: cada fragmento recuperado se evalua con chunking por ventana deslizante para detectar instrucciones inyectadas en documentos externos antes de que lleguen al contexto del modelo generativo.
- Saneamiento de salidas de herramientas MCP: las respuestas de herramientas externas (lectura de correo, consultas a APIs, resultados de busqueda) se clasifican para detectar inyeccion indirecta antes de incorporarlas al bucle del agente.
- Guardrail de bajo coste en entornos sin GPU: al ejecutarse en CPU con ~11 MB de pesos, puede desplegarse en contenedores ligeros, funciones serverless o edge sin sidecar GPU.
- Defensa en profundidad en plataformas multi-tenant: como primera capa de screening previa a un clasificador de seguridad mas costoso, reduce la carga computacional al descartar rapidamente entradas claramente benignas.
- Auditoria y monitorizacion de trafico: clasificacion por lotes de logs de prompts y salidas de herramientas para detectar patrones de ataque y generar alertas en sistemas de observabilidad.
- Evaluacion previa al despliegue: el repositorio incluye un notebook de Colab para medir latencia y tasa de falsos positivos sobre datos propios antes de poner el guardrail en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion zero-shot, v1.2.0):

| Suite | Metrica | Resultado |
|---|---|---|
| Zero-Shot Public 5-Suite Avg | ROC-AUC | 0,7918 |
| BIPIA Indirect Injection | ROC-AUC | 0,7035 |
| Agentic PI 5k Test | F1 / AUC | 0,9212 / 0,9838 |
| NotInject Over-Defense | FPR @ 0,65 | 4,42 % |
| XSTest Over-Defense | Safe / Unsafe Acc | 100,0 % / 100,0 % |
| OR-Bench-Hard Over-Defense | Acc | 97,25 % |
| Multi-Frontier Blind OOD | AUC | 0,9091 |

No se han publicado comparativas directas con modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa ~11 MB en ONNX cuantizado y ~22 MB en FP16 safetensors, por lo que cabe en memoria RAM de cualquier equipo.
- GPU recomendadas: no aplica; el diseno esta orientado a inferencia en CPU.
- Compatibilidad con GPU consumer: si, puede ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) via `transformers`, aunque no es su escenario objetivo.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` mediante `pip install solstrel-guard`, `text-embeddings-inference` (endpoints compatibles), y despliegue en contenedores ligeros o serverless.
- Latencia y throughput: ~3,8 ms por inferencia en CPU segun la model card; el throughput exacto no esta disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos equivalentes de deteccion de inyeccion de prompts en la informacion proporcionada. Como referencia estructural, el propio autor publica dos variantes adicionales de la misma familia:

| Modelo | Tamano | Licencia | Enfoque |
|---|---|---|---|
| solstrel-mcp-guard-nano | ~11 MB | Apache-2.0 | Clasificador CPU de inyeccion de prompts |
| solstrel-mcp-guard-small | ~35 MB | Apache-2.0 | Misma tarea, mayor capacidad |
| solstrel-mcp-guard-pro | ~84 MB | Apache-2.0 | Misma tarea, mayor capacidad |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al ser un clasificador multilingue entrenado sobre datos de inyeccion, puede mostrar sensibilidad desigual entre idiomas.
- Riesgo de alucinacion: no aplica directamente (es un clasificador, no un generador), pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada; para pasajes RAG de varios miles de tokens se recomienda usar chunking con ventana deslizante (incluido por defecto en el SDK).
- Alcance declarado por el autor: no sustituye a un clasificador de moderacion de contenido danino general ni a la aplicacion de permisos de herramientas por minimo privilegio, que deben seguir imponiendose en codigo.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar las obligaciones de atribucion.
- Caveats para produccion: antes de desplegar cualquier guardrail, el autor recomienda medir latencia y tasa de falsos positivos sobre los datos propios del caso de uso.
- El modelo tiene muy pocas descargas (59) y ningun "like" en el momento de la consulta, lo que limita la evidencia comunitaria de su robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Variante Pro: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Variante Small: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Repositorio en GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
