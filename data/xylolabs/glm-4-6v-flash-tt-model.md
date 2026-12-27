# Xylolabs/GLM-4.6V-Flash-tt-model

## Resumen
Xylolabs/GLM-4.6V-Flash-tt-model es un paquete de despliegue para servir el modelo vision-lenguaje zai-org/GLM-4.6V-Flash sobre aceleradores Tenstorrent Blackhole, concretamente en una configuracion de un chip P150. Lo mantiene Xylolabs (proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.) y combina scripts, manifiesto y kernels para lanzar un servidor HTTP compatible con OpenAI sobre ttnn 0.83.0. Resuelve el problema de ejecutar un LLM de gran tamano en hardware no-GPU (NPU/acelerador) con un flujo reproducible de gestion de modelo.

El bundle no contiene pesos propios: apunta a Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix (revision 542b153a1733), en formato bfp4-mix-packed de 9,45 GB, gestionado con tt-model-manager y ejecutado con tensix-runner y tensix-kernels. Aunque el modelo base es multimodal (GLM-4.6V-Flash), el endpoint HTTP de este paquete sirve unicamente texto.

Su relevancia es practica: demuestra un camino reproducible para inferencia de un modelo de la familia GLM-4.6V sobre Blackhole P150 con metricas publicadas (TTFT 130,2 ms, 3.933,7 tok/s de prefill, 11,57 tok/s de generacion, 50,0 W y 3,931 J/token) y soporte de tool calling, lo que resulta util para evaluar despliegues en aceleradores especializados fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a partir de la ficha del bundle; se ejecuta el modelo base GLM-4.6V-Flash (transformer) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4224 tokens en el servidor incluido (max_model_len = 4224) |
| Tipos de cuantizacion | bfp4-mix-packed (cuantizacion GPTQ en formato BFP4 mixado para Tensix) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos, segun LICENSE-MODEL); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp4-mix-packed (9,45 GB); no se distribuyen safetensors ni GGUF en este bundle |

## Arquitectura y entrenamiento

El paquete decodifica el modelo base zai-org/GLM-4.6V-Flash sobre hardware Tenstorrent Blackhole P150 mediante tensix-runner y tensix-kernels (commits fijados en install.sh) sobre ttnn 0.83.0. Los pesos se cargan desde Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix en la ruta bfp4-mix-packed/, que corresponde a una cuantizacion GPTQ a BFP4 mixado (generada por el repositorio tensix-bfp-gptq de Xylolabs). El servidor expone una API HTTP compatible con OpenAI con max_num_seqs = 1 y max_model_len = 4224.

La ficha no detalla la arquitectura interna de GLM-4.6V-Flash ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Un detalle operativo relevante es que el paquete mantiene etiquetas think en las respuestas: el modo de razonamiento esta desactivado por defecto y se activa enviando "chat_template_kwargs": {"enable_thinking": true} en la peticion. Ademas, la primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio .tt-cache.

## Capacidades
- Generacion de texto autoregresiva en un endpoint HTTP compatible con OpenAI.
- Tool calling y function calling: la card documenta tt-model check --tools y un changelog con resultados de herramientas en el formato propio del modelo y conservacion de etiquetas de herramientas en las respuestas.
- Modo de razonamiento opcional mediante enable_thinking en chat_template_kwargs (desactivado por defecto).
- Agentes multi-paso: al exponerse como servidor compatible con OpenAI y soportar herramientas, puede integrarse en flujos de agente.
- Capacidades multimodales del modelo base (GLM-4.6V-Flash es un modelo vision-lenguaje) NO expuestas: el bundle solo enruta texto; las entradas de imagen y audio no pasan por el endpoint HTTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia local en Blackhole P150: ejecutar GLM-4.6V-Flash sin GPU NVIDIA mediante tt-model serve, util para laboratorios que ya disponen de equipos Tenstorrent QuietBox 2.
- Servidor de chat interno compatible con OpenAI: cualquier cliente que hable la API OpenAI (Python openai SDK, LangChain, aplicaciones empresariales) puede conectarse al puerto 20000 para generar texto.
- Automatizacion de agentes con tool calling: con tt-model check --tools y soporte de call/result de herramientas en el formato del modelo, sirve para prototipos de agentes que invocan funciones.
- Validacion tecnica y benchmarks de plataforma: las metricas publicadas (TTFT 130,2 ms, prefill 3.933,7 tok/s, decode 11,57 tok/s, 50 W, 3,931 J/token a ISL 512 / OSL 128) permiten comparar el rendimiento por vatio frente a GPU.
- Razonamiento con etiquetas think bajo demanda: aplicaciones que necesitan trazas de razonamiento (matematicas, analisis de codigo) pueden activar enable_thinking por peticion mientras el uso por defecto se mantiene en modo rapido.
- Entorno de desarrollo CI/CD en hardware no-GPU: el flujo tt-model pull --with-weights / serve / check permite pruebas de humo automatizadas de un LLM en acelerador Tenstorrent dentro de un pipeline.

## Benchmarks y rendimiento

| Profile | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 130,2 | 3.933,7 | 11,57 | 50,0 | 3,931 | bfp4-mix-packed en 1 chip (d4096: 11,58, eager) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) sobre una configuracion de un chip. No se informan en esta ficha resultados de calidad (MMLU, HumanEval, GSM8K); la model card remite a Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix para divergencia KL y precision de comprobacion de respuestas.

## Requisitos de hardware
- Hardware obligatorio: un chip Tenstorrent Blackhole P150; Linux x86_64; bloqueo de kernel TT-KMD >= 2.11; SFPI 7.96.0 (instalado por install.sh si falta).
- No funciona en GPU CUDA ni en CPU con este bundle; para CUDA o CPU habria que usar el modelo base zai-org/GLM-4.6V-Flash con su propio runtime.
- Huella de pesos: 9,45 GB en bfp4-mix-packed, lo que reduce considerablemente los requisitos de memoria frente a pesos de precision completa.
- Entorno de despliegue: tt-model-manager (pull/serve/check/stop), tensix-runner y tensix-kernels sobre ttnn 0.83.0, con servidor HTTP compatible con OpenAI en el puerto configurable (20000 en el ejemplo).
- Rendimiento estimado en configuracion de 1 chip: 130,2 ms de TTFT, 3.933,7 tok/s de prefill y 11,57 tok/s de generacion para ISL 512 / OSL 128 con un solo usuario.
- Primera ejecucion lenta por compilacion de kernels TT-NN por longitud de prompt en .tt-cache; atendido en la fase de puesta en marcha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto servido | Hardware | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-tt-model (este) | No disponible | 4224 tokens | Blackhole P150 (1 chip) | 11,57 tok/s decode, 3.931 tok/s prefill, 3,931 J/token | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face + tt-model-manager |
| zai-org/GLM-4.6V-Flash (modelo base) | No disponible | No disponible en esta ficha | GPU/CPU segun runtime | No disponible en esta ficha | MIT | Hugging Face |
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix (pesos) | No disponible | No aplica (solo pesos) | Blackhole | Incluye divergencia KL y accuracy (no detallado aqui) | MIT | Hugging Face |

## Limitaciones y advertencias
- Servidor con un solo request concurrente (max_num_seqs = 1) y contexto limitado a 4224 tokens: no es adecuado para cargas multiusuario ni conversaciones largas.
- Solo texto: las entradas de imagen y audio del modelo base GLM-4.6V-Flash no se enrutan por el endpoint HTTP; el pipeline figura como text-generation.
- Latencia inicial elevada: compilacion de kernels TT-NN por longitud de prompt en .tt-cache en el primer arranque.
- Requisito de hardware muy especifico (Blackhole P150, TT-KMD >= 2.11, SFPI 7.96.0), sin soporte CUDA ni CPU en este bundle.
- Licencias distintas segun componente: pesos MIT (LICENSE-MODEL) y scripts/manifest Apache-2.0; revisar ambas para uso comercial y atribucion.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se informa nada al respecto en la model card; aplican las limitaciones del modelo base GLM-4.6V-Flash, no documentadas aqui.
- Idiomas soportados no disponibles: no hay garantia documentada de calidad en castellano.

## Enlaces
- Hugging Face (este bundle): https://huggingface.co/Xylolabs/GLM-4.6V-Flash-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Pesos cuantizados: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
