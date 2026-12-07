# nexiloopofficial/nexi-juice-v2-GGUF

## Resumen

Nexi-Juice v2 es un modelo de lenguaje especializado en diseno web end-to-end, desarrollado por el usuario nexiloopofficial y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre una base Qwen3.5-2B mediante un ajuste fino con LoRA, y su proposito es resolver una tarea concreta: dado un brief de diseno, generar primero una especificacion de direccion de diseno (paleta, tipografia, espaciado, ganchos de copy y anti-patrones) y a continuacion construir una pagina HTML completa en un unico fichero que implemente esa especificacion. Este enfoque de "planificar y luego construir" al estilo Gestalt se encapsula en un modelo local pequeno de aproximadamente 1.880 millones de parametros.

El modelo se distribuye en formato GGUF con cuantizacion Q4_K_M de aproximadamente 1,2 GB, lo que lo hace ejecutable en hardware de consumo. La relevancia actual reside en que demuestra que un modelo de 2B parametros puede superar a su base en tareas de diseno estructurado cuando se le entrena con un formato de salida que fuerza una fase de planificacion explicita antes de la generacion de codigo, eliminando el modo de fallo de "colapso del ejecutor" que sufria la version anterior.

La informacion publicada es limitada: el autor reporta una evaluacion controlada sobre cinco briefs retenidos con una mejora media de +24,9 puntos frente a la base, pero no se han publicado detalles sobre la composicion del dataset de entrenamiento mas alla de 19 pares validados, ni sobre la arquitectura interna mas alla de la base declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B + LoRA) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5-2B, un transformer decoder-only de aproximadamente 1.880 millones de parametros, sobre la que se aplica un ajuste fino con LoRA. La innovacion principal no es arquitectonica sino de formato de salida: el modelo se entrena para emitir en una sola completion una especificacion de diseno (paleta, tipografia, espaciado, ganchos de copy y anti-patrones) seguida de la pagina HTML completa que la implementa. Este patron de "planificar y luego construir" fuerza una fase de razonamiento explicito antes de la generacion de codigo.

El conjunto de entrenamiento es muy reducido: 19 pares validados generados por un profesor denominado Inkling-2-Mini. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La version v1 del modelo sufria un modo de fallo de "colapso del ejecutor" (executor-collapse) que la v2 corrige mediante el rediseno end-to-end del formato de salida.

## Capacidades

- Generacion de texto conversacional orientada a briefs de diseno.
- Generacion de especificaciones de diseno estructuradas: paleta de colores, jerarquia tipografica, rejilla de espaciado, ganchos de copy y anti-patrones.
- Generacion de codigo HTML en un unico fichero autocontenido que implementa la especificacion previa.
- Razonamiento multi-paso en el sentido de plan-then-build: primero el plan, luego la implementacion.
- Capacidad de diseno web y UI: el modelo esta etiquetado explicitamente para design y web-design.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de landing pages a partir de un brief textual: el modelo recibe una descripcion del negocio o producto y produce una especificacion de diseno mas una pagina HTML completa en un solo fichero, lista para previsualizar en local.
- Prototipado rapido de interfaces para validacion con clientes: dado que el modelo es pequeno y local, permite iterar sobre briefs en segundos sin coste de API, generando variantes de paleta y tipografia para comparar.
- Generacion de especificaciones de diseno reutilizables: el modelo puede usarse unicamente para la fase de plan (paleta, tipografia, espaciado, anti-patrones) y alimentar esa especificacion a otro sistema de generacion de codigo.
- Educacion y formacion en diseno web: el par especificacion-mas-implementacion sirve como ejemplo didactico de como traducir decisiones de diseno a HTML y CSS.
- Automatizacion de paginas de aterrizaje para campanas de marketing de bajo coste: al caber en hardware de consumo, se puede desplegar en local para generar borradores de paginas de producto o servicio.
- Pruebas de concepto de sistemas de diseno generativo en entornos con restricciones de privacidad: al ejecutarse localmente en formato GGUF, los briefs no salen del equipo, lo que encaja en entornos con datos sensibles.

## Benchmarks y rendimiento

El autor publica una evaluacion controlada sobre cinco briefs retenidos, con el mismo harness y rubrica para ambos lados. La base es nexi-4-v4 con brief desnudo.

| Brief | Base | Juice v2 |
|---|---|---|
| Aplicacion de lectura a vista al piano | 62,3 | 85,0 |
| Cerrajeria | 68,4 | 75,0 |
| Supermercado cooperativo | 70,6 | 75,0 |
| Fotografo de bodas de cine | 55,8 | 82,0 |
| Reserva de sauna flotante | 10,6 | 75,0 |
| **Media** | **53,5** | **78,4** |

La mejora media es de +24,9 puntos frente a la base, con victoria en 5 de 5 briefs y sin fallos. La version v1 obtuvo -23,4 en el mismo harness. La rubrica evalua jerarquia tipografica, rejilla de espaciado, contraste WCAG, cohesion de paleta y comprobaciones anti-slop. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en Q4_K_M, mas overhead del runtime; en torno a 2-3 GB en total segun implementacion.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090 y superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. El autor declara explicitamente que no establece comparaciones directas con modelos de diseno frontier como Gestalt, que son de mayor tamano.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nexi-Juice v2 | ~1,88 B | no disponible | Apache 2.0 | GGUF |
| Qwen3.5-2B (base) | ~2 B | no disponible | no disponible | no disponible |
| Modelos de diseno frontier (Gestalt) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de 2B parametros: las paginas generadas son de formato corto y el contenido a menudo termina a mitad del viewport.
- No es comparable a modelos de diseno frontier de mayor tamano; el autor no establece comparaciones directas.
- El conjunto de entrenamiento es de solo 19 pares, por lo que la diversidad de estilos y tipos de brief esta limitada.
- La evaluacion usa una sola muestra por celda; la rubrica mide cumplimiento de artesania (craft-compliance), no gusto estetico.
- Riesgo de alucinacion en contenido de copy y en la implementacion de requisitos no presentes en el brief.
- No se dispone de informacion sobre sesgos conocidos, limitaciones de contexto o idioma.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad del codigo generado en produccion.
- El modelo esta especializado en diseno web; su uso fuera de esa tarea no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-juice-v2-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
