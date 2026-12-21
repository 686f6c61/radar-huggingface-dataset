# TaterTotterson/Tater-Dual-v1

## Resumen

Tater Dual v1 es un modelo ligero de clasificación de intenciones y enrutamiento de decisiones, desarrollado por TaterTotterson para Tater, un asistente de IA local-first. No es un modelo generativo: combina dos codificadores de texto (BGE Base y MiniLM) para comparar la petición del usuario con las herramientas disponibles y decidir si basta con una respuesta directa, una única llamada a herramienta o si es necesario activar el planificador completo (Hydra) del asistente.

Su relevancia radica en que permite saltar el paso de planificación en peticiones cotidianas, reduciendo latencia y coste computacional sin sacrificar fiabilidad: solo recomienda el atajo cuando ambos codificadores coinciden y superan comprobaciones de confianza y contexto. Se distribuye en formato ONNX (repo de 0,3 GB) y está pensado para ejecutarse en CPU o GPU modestas, con soporte exclusivo para inglés en la versión 1.

Al estar construido sobre dos modelos base conocidos (sentence-transformers/all-MiniLM-L6-v2 y BAAI/bge-base-en-v1.5) y entrenado con ejemplos sintéticos más un subconjunto relabelado del dataset Amazon MASSIVE, es un ejemplo de arquitectura "dual-encoder + clasificadores" orientada a enrutamiento de agentes más que a generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder (BGE Base + MiniLM) con clasificadores ligeros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible (se referencian licencias de BGE y MiniLM en el repo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Tater Dual v1 emplea dos codificadores de texto en paralelo: BAAI/bge-base-en-v1.5 y sentence-transformers/all-MiniLM-L6-v2. Cada uno compara la petición del usuario con las descripciones de las herramientas disponibles en Tater. Adicionalmente, clasificadores pequeños comprueban si una petición de seguimiento encaja con la última acción exitosa de la misma conversación. La decisión de omitir el planificador completo (Hydra) solo se toma cuando ambos modelos coinciden y pasan los umbrales de confianza y contexto.

Los clasificadores se entrenaron con ejemplos sintéticos, descripciones de herramientas y ejemplos en inglés filtrados y relabelados del dataset Amazon MASSIVE (FitzGerald et al., 2022, CC BY 4.0). No se especifican el número de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El modelo está exportado a ONNX para inferencia local en CPU o GPU.

## Capacidades

- Clasificación de intenciones para enrutamiento de peticiones en un asistente de voz/chat.
- Decisión entre tres caminos: respuesta directa al modelo de chat, uso de una única herramienta o activación del planificador completo.
- Detección de seguimientos conversacionales que encajan con la última acción exitosa.
- Comparación semántica entre la petición y las descripciones de herramientas disponibles.
- Inferencia local en CPU o GPU compatible, sin dependencia de servicios externos.
- Soporte multilingüe: solo inglés en la versión 1.
- No es un modelo generativo: no produce texto, no soporta tool calling directo, ni razonamiento multi-paso por sí mismo (delega en Hydra y en el modelo de chat).

## Casos de uso

- Enrutamiento rápido en asistentes locales: Tater Dual decide si una petición como "How are you?" va directa al modelo de chat, evitando construir un plan completo y reduciendo latencia percibida.
- Ejecución de una única herramienta: para peticiones como "Turn on the office lights", el modelo indica que basta con invocar la herramienta de iluminación sin pasar por el planificador, lo que acelera la respuesta en dispositivos domésticos.
- Seguimiento contextual de acciones: si el usuario dice "Make them blue" tras encender las luces, el clasificador de seguimiento detecta que la petición encaja con la última acción exitosa y reutiliza la misma herramienta.
- Filtrado previo a planificación compleja: peticiones compuestas como "Turn on the lights, then play some jazz" se derivan al planificador completo, evitando atajos erróneos en tareas multi-paso.
- Despliegue en dispositivos con recursos limitados: al distribuirse en ONNX y ejecutarse en CPU, es adecuado para asistentes locales en portátiles o mini-PC sin GPU dedicada.
- Integración en pipelines de agentes como capa de decisión: permite a un orquestador (Hydra) consultar de forma barata si merece la pena invocar el planificador, reduciendo coste computacional en producción.
- Evaluación de intenciones en inglés para voz: puede usarse como clasificador auxiliar en sistemas de voice-assistant que necesiten distinguir entre consulta directa, comando simple y comando compuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,3 GB en ONNX, por lo que la inferencia cabe holgadamente en memoria de CPU o en GPUs de gama baja.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna, aunque el autor indica que está pensado para ejecutarse en CPU o GPU compatible.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tater Dual v1 | Dual-encoder + clasificadores (ONNX) | no disponible | no disponible | no disponible | Hugging Face (TaterTotterson/Tater-Dual-v1) |
| BAAI/bge-base-en-v1.5 | Encoder de embeddings | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | Encoder de embeddings | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros detallados de los modelos base para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: bajo en sentido estricto (no genera texto), pero puede clasificar erróneamente una intención y provocar un atajo indebido; el diseño mitiga esto exigiendo acuerdo entre ambos codificadores y comprobaciones de confianza.
- Limitaciones de contexto o idioma: solo inglés en la versión 1; no se especifica la longitud de contexto de los codificadores.
- Restricciones de licencia: la licencia del modelo no está declarada; el repo referencia licencias de BGE y MiniLM, y el dataset Amazon MASSIVE está bajo CC BY 4.0. Es necesario revisar NOTICE.txt y las licencias de los modelos base antes de uso comercial.
- Caveats para producción: el modelo solo recomienda cómo proceder; Tater es quien valida permisos, prepara y ejecuta las llamadas a herramientas y redacta la respuesta. Si los modelos discrepan o Tater Dual no está disponible, se recurre al planificador completo.
- Repositorio con pocas descargas (66) y un único like, lo que sugiere un proyecto incipiente y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/TaterTotterson/Tater-Dual-v1
- Web del asistente: https://taterassistant.com
- Repositorio GitHub de Tater: https://github.com/TaterTotterson/Tater
- Código de Hydra: https://github.com/TaterTotterson/Tater/tree/main/hydra
- Dataset Amazon MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Avisos y fuentes del modelo: https://huggingface.co/TaterTotterson/Tater-Dual-v1/blob/main/NOTICE.txt
- Licencia BGE: https://huggingface.co/TaterTotterson/Tater-Dual-v1/blob/main/LICENSE-BGE.txt
- Licencia MiniLM: https://huggingface.co/TaterTotterson/Tater-Dual-v1/blob/main/LICENSE-MiniLM.txt
