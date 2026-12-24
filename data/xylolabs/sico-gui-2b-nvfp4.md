# Xylolabs/Sico-GUI-2B-NVFP4

## Resumen
Xylolabs/Sico-GUI-2B-NVFP4 es una version cuantizada en NVFP4 (esquema de punto flotante de 4 bits de NVIDIA) del modelo multimodal microsoft/Sico-GUI-2B, un agente GUI para Android desarrollado por Microsoft dentro del proyecto Sico. El modelo base, de 2.000 millones de parametros y ajustado a partir de Qwen3.5-2B, observa pantallas moviles mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

La relevancia de esta variante reside en el empaquetado: los pesos en BF16 se comprimen a 2,46 GB con cuantizacion W4A16 (solo pesos) y se sirven directamente en vLLM con el backend modelopt_fp4, reduciendo el coste de memoria sin degradar gravemente la calidad respecto al original. El autor reporta una divergencia KL media de 0,060 frente a BF16 y un 88,38 % de acuerdo top-1 sobre ventanas de 512 tokens.

La ficha del modelo indica compatibilidad con endpoints, licencia MIT heredada del checkpoint original y una ventana de contexto de 262.144 tokens en el modelo base. La cuantizacion se publico el 21 de diciembre de 2026 y se actualizo el 23 de diciembre del mismo ano con pesos revisados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), base Qwen3.5-2B |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits); el autor menciona tambien variantes con activaciones de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,5 GB; archivo cuantizado de 2,46 GB) |

## Arquitectura y entrenamiento
El modelo base Sico-GUI-2B es un transformer decoder-only multimodal derivado de Qwen3.5-2B, que acepta como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El modelo fue entrenado por Microsoft entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias repartidos en siete rondas.

El entrenamiento sigue el paradigma Data-Model Co-Evolution del proyecto Sico: en cada ronda, un modelo mas fuerte explora el entorno, genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion y producen nuevas tareas para la siguiente iteracion. Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion NVFP4 sobre los pesos del checkpoint `6eb7330c22` de microsoft/Sico-GUI-2B. La actualizacion del 23 de diciembre de 2026 consolida escalas compartidas en las capas que vLLM fusiona y elimina las escalas de activacion de los ficheros.

## Capacidades
- Generacion de texto y razonamiento multimodal con entrada de imagen (capturas de pantalla) y texto.
- Agente GUI para Android: emite acciones estructuradas tap, type, scroll, navigate y answer para ejecutar tareas en moviles.
- Soporte de tool calling y function calling mediante bloque JSON etiquetado en XML.
- Razonamiento multi-paso orientado a agentes (bloque de razonamiento + resumen de paso + llamada a herramienta).
- Capacidad de respuesta directa ("answer") dentro del bucle de agente.
- Modo thinking desactivable (el autor reporta resultados separados con thinking off).
- Capacidades multilingues: no disponible.

## Casos de uso
- Automatizacion de tareas de QA sobre aplicaciones Android: el modelo recibe la captura de pantalla y decide el siguiente tap o scroll, integrandose en un harness de pruebas end-to-end como el publicado en el repositorio Sico.
- Asistentes moviles de accion directa: para completar flujos como reservar, rellenar formularios o navegar entre pantallas, el modelo emite acciones JSON que un runtime Android ejecuta.
- Investigacion en agentes GUI: permite reproducir el bucle de Data-Model Co-Evolution recogiendo trayectorias y comparando contra el checkpoint BF16, gracias a la licencia MIT y al formato safetensors estandar.
- Despliegue en hardware de memoria moderada: con 2,46 GB de pesos en NVFP4 y vLLM `modelopt_fp4`, cabe en GPU consumer de gama alta y en nodos tipo DGX Spark, escenarios donde el BF16 duplica el consumo.
- Evaluacion de tecnicas de cuantizacion: el repo publica tablas de KL frente a BF16 y ficheros CSV de precision por tamano, utiles para estudios de degradacion en modelos multimodales.
- Generacion de trazas de razonamiento etiquetadas para entrenar otros agentes: los bloques de razonamiento y las acciones JSON sirven como datos supervisados de alta calidad.

## Benchmarks y rendimiento
El autor reporta metricas comparando NVFP4 W4A16 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas que aplica vLLM:

| Metrica | NVFP4 W4A16 | BF16 |
|---|---:|---:|
| Tamano | 2,46 GB | no disponible |
| WikiText-2 KL | 0,04704 | 0 (referencia) |
| Chat KL | 0,07098 | 0 (referencia) |
| Held-out KL | 0,06226 | 0 (referencia) |
| Mean KL | 0,06009 | 0 (referencia) |
| Top-1 agreement | 88,38 % | 100 % |
| Respuestas correctas | 6/7 | 6/7 |
| WikiText-2 perplexity (DGX Spark) | 22,7 | 22,0 |
| Held-out perplexity (DGX Spark) | 28,9 | 28,0 |
| 60 preguntas cortas de hechos y aritmetica | 52 correctas | 55 correctas |

El autor indica tambien que una variante con activaciones en 4 bits obtuvo perplexidades de 23,9 y 31,8 en el DGX Spark, peores que las 22,7 y 28,9 de la version W4A16. No se publican benchmarks especificos de tareas GUI en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo cuantizado ocupa 2,46 GB; en inferencia real habria que sumar cache KV y overhead de vLLM, sin datos concretos en la informacion disponible.
- GPU recomendadas: el autor valido con una NVIDIA DGX Spark (arquitectura Blackwell, compatible con FP4); cualquier GPU con soporte NVFP4 (Blackwell) es adecuada.
- En GPU consumer: en principio caben en RTX 4090/5090 por VRAM, pero NVFP4 requiere soporte de hardware Blackwell para rendimiento optimo; en Ampere/Ada el backend puede caer a rutas emuladas, sin datos del autor.
- Despliegue: vLLM 0.35.0rc1.dev1031 o superior con `--quantization modelopt_fp4 --max-model-len 32768`; el repo no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Recomendacion del autor: arrancar con `--max-model-len 32768` en lugar de los 262.144 del modelo base si el hardware limita memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-NVFP4 | 2B | 32.768 servidos (262.144 base) | NVFP4 W4A16 | MIT | Variante cuantizada, DGX Spark |
| microsoft/Sico-GUI-2B | 2B | 262.144 | BF16 | MIT | Checkpoint original de referencia |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | no disponible | MIT | Tarea GUI, menor tamano |
| microsoft/Sico-GUI-4B | 4B | no disponible | no disponible | MIT | Tarea GUI, mayor capacidad |

Los hermanos de la familia Sico-GUI comparten tarea y licencia; no hay datos de benchmarks comparativos entre ellos en la informacion disponible.

## Limitaciones y advertencias
- El modelo esta especializado en acciones GUI para Android; fuera de ese dominio su rendimiento puede degradarse frente al checkpoint base de Qwen3.5-2B.
- La cuantizacion introduce una perdida medible: KL medio 0,060 e 88,38 % de acuerdo top-1 frente a BF16, y 52/60 frente a 55/60 en preguntas factuales y aritmeticas.
- Requiere hardware Blackwell para NVFP4; en otros entornos el soporte puede ser limitado o inexistente.
- El autor sirve con `--max-model-len 32768` por seguridad; aunque el base soporta 262.144, la cuantizacion solo se valida explicitamente a 32.768.
- La card del autor no detalla sesgos conocidos ni idiomas soportados.
- Al ser un agente que propone acciones (tap, type, scroll) sobre un dispositivo, cualquier despliegue en produccion deberia incluir validacion y limites de accion en el entorno de ejecucion.
- La licencia MIT asi se declara, pero el propio autor indica que hereda del checkpoint de Microsoft; verificar los terminos del modelo base si se usa comercialmente.
- El repo pesa 2,5 GB y se actualizo el 23 de diciembre de 2026 con pesos nuevos; fijar la revision del commit al desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio Sico: https://github.com/microsoft/Sico
- Repositorio de codigo Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Harness de agente: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Paper de posicionamiento: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
