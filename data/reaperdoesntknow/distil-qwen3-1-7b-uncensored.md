# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen
DiStil-Qwen3-1.7B-uncensored es un modelo de lenguaje basado en Qwen3-1.7B, desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division), obtenido mediante distilacion y ajuste supervisado (SFT) con datos de instrucciones sin filtros de alineacion. Su objetivo es eliminar los comportamientos de rechazo impuestos por la alineacion mientras preserva las capacidades de razonamiento y generacion del modelo base, de modo que responda a la peticion tal como se formula.

El modelo mantiene la arquitectura original Qwen3ForCausalLM, con aproximadamente 2,03 mil millones de parametros totales (1,7B efectivos), 28 capas, atencion con GQA (16 cabezas Q y 8 KV), tamano oculto de 2048 y una ventana de contexto de 40.960 tokens. Se posiciona como el eslabon base de una cadena de destilacion que continua con Disctil-Qwen3-1.7B.

Es relevante ahora para desarrolladores e investigadores que necesitan un modelo pequeno, desplegable en hardware modesto, para tareas tecnicas y analiticas donde los rechazos heuristicos de modelos alineados resultan contraproducentes. No obstante, su licencia no esta declarada y apenas cuenta con 652 descargas y 2 likes en el Hub, lo que limita su madurez como opcion de produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | ~2.031.739.904 (~2,03B; 1,7B efectivos segun el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No disponible en este repo (existe variante GGUF separada del autor: DistilQwen3-1.7B-uncensored-GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de la familia Qwen3, sin modificaciones arquitectonicas: 28 capas, tamano oculto 2048, 16 cabezas de consulta y 8 de clave-valor (GQA), capa intermedia de 6144 y vocabulario de 151.936 tokens. Conserva el tokenizador original de Qwen3 y la ventana completa de 40.960 tokens. El modelo base declarado es reaperdoesntknow/TopologicalQwen.

El entrenamiento consistio en ajuste supervisado (SFT) con TRL sobre datos de instrucciones sin censura, con el objetivo de desplazar la distribucion de respuestas fuera de los patrones de rechazo. Segun el autor, no hubo RLHF ni DPO. El trabajo se enmarca en una metodologia propia denominada Discrepancy Calculus (DISC), descrita en el documento "Structure Over Scale" (DOI: 10.57967/hf/8165), que descompone la distribucion del profesor en componentes continuas, de salto y de Cantor; sin embargo, no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros concretos.

## Capacidades
- Generacion de texto y razonamiento en instrucciones tecnicas y analiticas.
- Soporte de plantilla de chat (apply_chat_template) con roles usuario/asistente.
- Respuesta a peticiones formuladas de forma directa, sin filtros de rechazo propios de modelos alineados.
- Capacidad de seguir instrucciones multietapa segun el formato de chat de Qwen3.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Idiomas soportados no disponibles; hereda presumiblemente la cobertura multilingue de Qwen3, pero no esta confirmado.

## Casos de uso
- Investigacion en seguridad y evaluacion de modelos: utilizar el modelo como referencia "sin alineacion" para comparar tasas de rechazo frente a variantes alineadas.
- Generacion de contenido tecnico en entornos de investigacion: analisis de vulnerabilidades, redaccion de informes de seguridad ofensiva en laboratorio controlado, donde un modelo alineado rechazaria consultas legitimas.
- Procesamiento de textos sensibles en investigacion academica: clasificacion y analisis de corpus con contenido explicito o controversial sin cortes por politicas de seguridad.
- Despliegue en edge: con ~2B parametros y contexto de 40K tokens cabe en GPU de consumidor cuantizado a 4 bits, adecuado para inferencia local en portatiles o mini-PC.
- Prototipado de asistentes de dominio cerrado: ajuste posterior con datos propios en pipelines de SFT ligeros sobre un modelo pequeno y rapido.
- Generacion de codigo y explicaciones tecnicas basicas: aunque no se declara un foco de codigo, Qwen3 base tiene capacidades razonables; puede usarse como base para distilaciones de coder (el autor publica variantes Qwen3-1.7B-Coder-Distilled-SFT).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~4,1 GB en BF16/FP16 para pesos (2,03B x 2 bytes), mas overhead de KV cache; en cuantizacion 4 bits, aproximadamente 1,2-1,5 GB de pesos.
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 (holgado). Para cuantizado: cualquier GPU con >=6-8 GB VRAM.
- Cabe en GPU de consumidor: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares; en 4 bits puede ejecutarse en GPUs de 6-8 GB y en CPU via llama.cpp.
- Opciones de despliegue: transformers (ejemplo del autor), vLLM, llama.cpp, Ollama, TGI y variantes GGUF publicadas por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un modelo de 2B los tiempos suelen ser de decenas de tokens/s en GPU de consumidor, pero no hay mediciones publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | ~2,03B (1,7B efectivos) | 40.960 | No disponible | Hugging Face (652 descargas) |
| Qwen3-1.7B (original) | ~2,03B (1,7B efectivos) | 40.960 | Apache 2.0 (segun el modelo base Qwen3) | Hugging Face oficial |
| Disctil-Qwen3-1.7B (del mismo autor) | ~1,7B efectivos | 40.960 (heredado) | No disponible | Hugging Face (286 descargas) |
| TopologicalQwen (modelo base) | ~1,7B efectivos | No disponible | No disponible | Hugging Face (622 descargas) |

El modelo no dispone de benchmarks publicados que permitan afirmar mejoras de rendimiento frente a Qwen3-1.7B original o frente a otras destilaciones; la diferencia principal es la supresion de rechazos.

## Limitaciones y advertencias
- Riesgo de alucinacion elevado al ser un modelo pequeno (~2B) sin evaluacion publicada.
- Ausencia total de alineacion de seguridad: puede generar contenido danino, ilegal o eticamente problematico; no es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- Licencia no declarada: no puede asumirse uso comercial permitido; hay que contactar con el autor o verificar en el Hub antes de desplegar en produccion.
- Idiomas y cobertura multilingue no confirmados.
- Documentacion metodologica con terminologia propia (Discrepancy Calculus) y sin articulo revisado por pares; los resultados de la metodologia no estan verificados externamente.
- Modelo con adopcion muy baja (652 descargas, 2 likes) y sin pipeline ni evaluaciones comunitarias.
- No se documenta soporte de tool calling ni capacidades multimodales, por lo que no debe asumirse en integraciones de agentes.
- El contexto nominal de 40.960 tokens hereda el comportamiento de Qwen3; las prestaciones reales en el limite pueden degradarse y no estan medidas para este fine-tune.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Variante DISC: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Metodologia "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
