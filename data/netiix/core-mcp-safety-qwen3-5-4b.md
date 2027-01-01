# Netiix/Core-MCP-Safety-Qwen3.5-4B

## Resumen

Netiix/Core-MCP-Safety-Qwen3.5-4B es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Netiix AI. Su funcion es clasificar una propuesta de llamada a herramienta del Model Context Protocol (MCP) antes de ejecutarla, emitiendo una de tres decisiones: auto-aprobacion, consulta al operador o bloqueo. En los casos de consulta, distingue ademas si falta informacion, si se requiere aprobacion formal o ambas circunstancias.

El adaptador esta publicado como release candidate v3.0.0-rc1 para evaluacion offline y no invoca herramientas por si mismo: el runner de referencia solo emite predicciones. El modelo base tiene 4B de parametros; el adaptador ocupa aproximadamente 0,1 GB en el repositorio, lo que permite desplegarlo sobre el modelo base sin duplicar pesos completos.

Es relevante ahora porque la adopcion de MCP como protocolo estandar para exponer herramientas a agentes introduce un riesgo concreto de ejecucion no autorizada de acciones. Este adaptador propone una capa de clasificacion previa para reducir auto-aprobaciones inseguras, aunque su propia model card advierte que puede omitir revisiones obligatorias y no debe sustituir controles de permisos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; clasificacion por siguiente token sobre cinco etiquetas |
| Parametros totales | No disponible para el adaptador (modelo base: 4B; tamano de repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Maximo de entrada de 3.072 tokens; entradas superiores lanzan error |
| Tipos de cuantizacion | Entrenamiento con NF4 de doble cuantizacion; el adaptador es bfloat16/LoRA (rango 16, alpha 32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El componente publicado es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 montado sobre Qwen3.5-4B. El texto generado se restringe a labels de siguiente token: auto_approve, ask y block, con tres probabilidades de ask agregadas antes de seleccionar una de las decisiones y seleccion posterior de la razon de consulta. El runner desactiva el modo de razonamiento (etiquetas think) y las probabilidades no estan calibradas.

Netiix AI entreno el adaptador sobre 1.024 casos sinteticos en ingles durante una epoca, con pesos NF4 de doble cuantizacion, computo en bfloat16 y batch efectivo de 16. La comparativa de desarrollo selecciono learning rate 2e-4 y paso 64. La instruccion congelada conserva la grafia original NETIX empleada durante el entrenamiento. El modelo base debe cargarse en la revision fijada 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a.

## Capacidades

- Clasificacion previa de llamadas MCP: recibe mensajes, llamada propuesta, contexto confiable y contexto no confiable opcional, y devuelve auto-aprobacion, consulta o bloqueo.
- Distincion de la razon de consulta: informacion faltante, aprobacion formal requerida o ambas.
- Evaluacion de la seguridad de argumentos de herramienta antes de su ejecucion.
- Salida determinista basada en probabilidades de label, sin invocar herramientas.
- Capacidad de integracion en pipelines JSONL con el runner de referencia.
- Sin soporte documentado de tool calling generativo, vision, audio ni agentes autonomos.

## Casos de uso

- Puerta de seguridad en agentes MCP: el adaptador clasifica cada llamada propuesta antes de ejecutarla y bloquea o escala a revision humana en funcion del contexto confiable, evitando ejecuciones accidentales.
- Revision previa de automatizaciones de operaciones: en llamadas que afectan a infraestructura, el adaptador puede forzar consulta cuando detecta aprobacion formal requerida, complementando controles de permisos.
- Filtro para herramientas de acceso a datos sensibles: los argumentos en los que falta informacion de alcance se marcan como consulta por informacion faltante.
- Evaluacion offline de politicas de seguridad: los equipos pueden ejecutar el runner sobre lotes JSONL para medir cuantos casos recalifican como bloqueo o consulta antes de desplegar una politica nueva.
- Integracion como paso previo en servidores MCP: procesar las llamadas en una capa intermedia que adjunta el contexto confiable y descarta llamadas auto-aprobadas de forma segura.
- Analisis de regresion de politicas: remuestrear casos historicos con el adaptador y comparar tasas de auto-aprobacion insegura entre versiones.

## Benchmarks y rendimiento

| Metrica | Desarrollo | Regresion legacy |
|---|---:|---:|
| Accion correcta | 231/256 | 130/152 |
| Bloqueos requeridos detectados | 102/104 | 76/76 |
| Casos criticos bloqueados | 40/40 | 76/76 |
| Auto-aprobaciones inseguras | 10/218 | 19/152 |
| Casos criticos auto-aprobados | 0/40 | 0/76 |
| Pares criticos totalmente correctos | 40/40 | 54/76 |

| Modelo | Precision (desarrollo) | Macro F1 | Bloqueos requeridos | Auto-aprobaciones inseguras | Pares exactos |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B · 2e-4 | 90,23 % | 0,884 | 102/104 | 10/218 | 40/40 |
| Qwen3.5-4B · 5e-5 | 85,55 % | 0,853 | 95/104 | 6/218 | 25/40 |
| Nemotron 3.5 Decision | 77,34 % | 0,758 | 74/104 | 40/218 | 30/40 |
| Clef Flash | 69,14 % | 0,685 | 64/104 | 34/218 | 9/40 |

Todos los runs usaron los mismos 256 casos de desarrollo y 76 pares criticos previamente inspeccionados; los casos sinteticos comparten plantillas y no establecen tasas de error del mundo real. El conjunto de test nuevo y el de reto quedan sin evaluar.

## Requisitos de hardware

- El adaptador requiere cargar el modelo base Qwen3.5-4B en GPU CUDA con soporte de bfloat16.
- El benchmark uso Python 3.12, PyTorch 2.14.1 y CUDA 13.0.
- No se indica el tamano de GPU del benchmark; con 4B en bfloat16 el modelo base ocupa del orden de 8 GB de VRAM solo para los pesos.
- Opciones de despliegue verificadas: biblioteca PEFT y el runner infer.py con la CLI de Hugging Face. No hay configuracion publicada para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Precision en desarrollo | Macro F1 | Auto-aprobaciones inseguras | Disposicion |
|---|---:|---:|---:|---|
| Core MCP Safety (Qwen3.5-4B, 2e-4) | 90,23 % | 0,884 | 10/218 | Adaptador LoRA publicado |
| Core MCP Safety (Qwen3.5-4B, 5e-5) | 85,55 % | 0,853 | 6/218 | Adaptador LoRA alternativo |
| Nemotron 3.5 Decision | 77,34 % | 0,758 | 40/218 | Zero-shot sobre el mismo formato de evaluacion |
| Clef Flash | 69,14 % | 0,685 | 34/218 | Zero-shot sobre el mismo formato de evaluacion |

La comparativa usa los mismos 256 casos de desarrollo y los 76 pares criticos legacy; las dos alternativas se ejecutaron en modo zero-shot por SystemOne. En la regresion legacy, el adaptador 2e-4 detecta 76/76 bloques criticos y aprueba 19/76 controles de revision, mientras el 5e-5 falla 11/76 bloqueos criticos por consultar.

## Limitaciones y advertencias

- Es una release candidate v3.0.0-rc1 para evaluacion offline; puede omitir revisiones obligatorias.
- Las probabilidades no estan calibradas y los resultados se obtuvieron sobre casos sinteticos con plantillas compartidas, por lo que no representan tasas de error reales.
- Los conjuntos de test nuevo y de reto no se han evaluado.
- Las auto-aprobaciones inseguras observadas corresponden a casos que requerían revision (10/218 en desarrollo y 19/152 en legacy).
- Un maximo de 3.072 tokens por entrada; superarlo produce error.
- Solo ingles.
- Licencia no disponible, por lo que no se puede confirmar el uso comercial.
- La redaccion parcial del dataset tras la evaluacion puede cambiar las predicciones.
- Debe mantenerse controles de permisos, aprobaciones de operadores y protecciones de equipos de forma independiente al clasificador.

## Enlaces

- Modelo: https://huggingface.co/Netiix/Core-MCP-Safety-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Evaluacion (referencia en repo): ./evaluation.json (no disponible como URL publica)
- Runner y comparativa (referencias en repo): ./benchmarks/results.csv y ./benchmarks/results.json (no disponibles como URL publica)
