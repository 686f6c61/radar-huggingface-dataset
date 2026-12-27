# Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Quality-FP16 es un empaquetado cuantizado en 8 bits del modelo denso Qwen/Qwen3.8-27B, publicado por el usuario Youssofal y orientado a su ejecución local en Macs con Apple Silicon (M1 y M2 con 64 GB de memoria o más). El modelo base es un transformer denso de 27.000 millones de parámetros desarrollado por Qwen, con ventana de contexto de 262.144 tokens, visión integrada y un cabeza de borrador propia para decodificación especulativa.

La relevancia del paquete radica en el formato y la herramienta de ejecución: utiliza la librería MTPLX, que aprovecha la multi-token prediction (MTP) del modelo base para redactar hasta tres tokens por adelantado y validarlos con el modelo completo, manteniendo la distribución de probabilidad original. El empaque ocupa 29,97 GB (repositorio de 31,7 GB) y conserva la torre de visión completa en 16 bits, con lo que admite entradas imagen-texto sin degradar esa parte.

El autor reporta métricas de fidelidad frente al BF16 original (KL media de 0,00105 en textos de código y 0,0005 en textos mixtos, con 99,3 % de coincidencia en el token más probable), lo que lo sitúa como la variante de mayor calidad de su familia de empaques para M1 y M2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de borrador para multi-token prediction (MTP) y torre de visión |
| Parametros totales | 27.000 millones (según la model card del empaque; recuento no verificado) |
| Parametros activos | No aplica: modelo denso, los 27.000 millones operan en cada token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits en grupos de 64 para todas las matrices del LM y de la cabeza de borrador; convoluciones, normalizaciones y torre de visión (333 tensores) en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx, formato MLX para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.8-27B, es un transformer denso de 27.000 millones de parámetros, sin mezcla de expertos, por lo que todos los parámetros intervienen en cada token y su velocidad de inferencia es inferior a la de un MoE de tamaño equivalente. Incorpora una cabeza de borrador propia que permite decodificación especulativa con el propio modelo como verificador: MTPLX redacta hasta tres tokens por adelantado y aplica la regla exacta de rechazo, de modo que las respuestas conservan las probabilidades del modelo. Dispone además de una ventana de contexto de 262.144 tokens y un modo de visión con torre propia (333 tensores que este empaque mantiene en FP16).

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información disponible en la documentación proporcionada. El proceso de cuantización sí está documentado: cuantización en 8 bits por grupos de 64 aplicada a todas las matrices del modelo de lenguaje y de la cabeza de borrador, dejando convoluciones, normalizaciones y torre de visión en 16 bits. El autor incluye un modo opcional S-Mode (desactivado por defecto) que relaja la exactitud a cambio de velocidad. Los parámetros de muestreo por defecto son los de Qwen: temperatura 1,0, top-p 0,95, top-k 20, con nivel de esfuerzo de razonamiento configurable en low, medium o xhigh.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 262.144 tokens.
- Razonamiento con niveles configurables de esfuerzo (low, medium, xhigh) y etiquetas think.
- Generación de código y asistencia en tareas de programación: el autor lo documenta trabajando con Claude Code, Codex, OpenCode, Pi y Hermes.
- Comprensión de imágenes (pipeline image-text-to-text): capturas de pantalla, diagramas y fotografías, con la torre de visión completa incluida en el paquete.
- Tool calling y function calling.
- Uso como agente con razonamiento multi-paso.
- Decodificación especulativa con cabeza de borrador integrada (hasta tres tokens por adelantado validados por el modelo completo).
- Caché incremental de contexto visual: en una conversación se reutiliza lo ya leído y solo se procesa lo nuevo.
- Servidor compatible con API de OpenAI y de Anthropic en 127.0.0.1:8000 mediante `mtplx serve`.

## Casos de uso

- Asistencia de programación local en Mac: el modelo se integra con Claude Code, Codex, OpenCode, Pi y Hermes mediante `mtplx start <herramienta> --model ...`, de modo que el desarrollador ejecuta un agente de código sobre pesos locales sin depender de servicios en la nube y con 262.144 tokens de contexto para repositorios completos.
- Análisis de capturas y diagramas técnicos: al conservar la torre de visión en FP16, puede describir pantallas de error, diagramas de arquitectura o fotografías y encadenar esa información con código o texto en la misma conversación.
- Conversaciones de larga duración con agentes: la ventana de 262.144 tokens permite mantener sesiones de trabajo extensas (el autor documenta respuestas de 34.000 y 46.000 tokens) donde el modelo conserva el histórico sin truncar.
- Pipeline de agente con tool calling: expuesto como servidor compatible con las API de OpenAI y Anthropic, puede conectarse a herramientas externas y orquestadores que esperen esos contratos, funcionando como backend local de un agente multi-paso.
- Asistente de análisis de código heredado en entornos con requisitos de privacidad: al ser un modelo de pesos abiertos con licencia Apache 2.0 ejecutado en el portátil del ingeniero, el código no sale de la máquina, algo adecuado para auditorías de repositorios internos.
- Prototipado de aplicaciones multimodal en Apple Silicon: con formato MLX y MTPLX, sirve como banco de pruebas para desarrolladores que diseñan flujos imagen-texto antes de llevarlos a producción.
- Generación y revisión de contenido técnico (prosa, JSON, código) con los ajustes de muestreo del propio Qwen, aprovechando la fidelidad reportada de 99,3 % en el token top-1 frente al BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de habilidad (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización y de velocidad:

| Empaque | Descarga | Redondeo | KL media, textos de código | KL media, textos mixtos | Coincidencia top-1, textos mixtos |
|---|---:|---|---:|---:|---:|
| Bare Speed FP16 | 16,31 GB | 4 bits | 0,0376 | no medida | no medida |
| Optimized Speed FP16 | 20,70 GB | 4 bits, partes sensibles en 8 bits | 0,0220 | 0,012 | 96,0 % |
| **Optimized Quality FP16** | 29,97 GB | 8 bits | 0,00105 | 0,0005 | 99,3 % |

Las métricas KL se midieron frente a BF16 original con textos de código, prosa, JSON y otros lenguajes (2.389 fragmentos), sobre los gemelos en BF16 con los mismos pesos comprimidos.

| Prueba (gemelo BF16 en M5 Max, MTPLX 2.7.0) | Tokens por segundo |
|---|---:|
| Tarea de código, esfuerzo medio, en la app de Mac | 48,3 |
| Respuestas de 34.000 y 46.000 tokens a esfuerzo máximo | 33,2 y 33,1 |

Advertencia del autor: no se ha medido ningún M1 ni M2 con este empaque; las cifras corresponden a su gemelo BF16 en un M5 Max, más rápido que cualquier M1 o M2.

## Requisitos de hardware

- El autor especifica que funciona en M1 y M2 con 64 GB de memoria o más; el paquete ocupa 29,97 GB de descarga y 31,7 GB de repositorio.
- No se han medido M1 ni M2 con este empaque; las cifras de velocidad son extrapolaciones que el propio autor desaconseja dar por válidas en esos chips.
- Macs con 48 GB: el autor no contempla este empaque para M1/M2; en M3, M4 o M5 recomienda Optimized Speed.
- Macs con 32 o 36 GB: recomienda los empaques Bare Speed o Bare Speed FP16, señalando Optimized Speed como un ajuste muy justo; para este Optimized Quality FP16 no hay opción.
- Macs con 16 a 31 GB: no cabe; recomienda Bonsai 2 27B o Qwen 3.5 9B FP16.
- Longitud máxima de conversación planificada por MTPLX para este empaque: 262.144 tokens con 64 GB o más.
- Despliegue: app MTPLX (mtplx.com), CLI `mtplx start` y servidor `mtplx serve` con API OpenAI y Anthropic; requiere macOS 14 o posterior y la versión actual de MTPLX.
- VRAM estimada en GPU discreta: no disponible; el empaque está orientado exclusivamente a Apple Silicon (MLX).
- Latencia y throughput: 48,3 tokens/s en tarea de código a esfuerzo medio y 33,2/33,1 tokens/s en respuestas largas a esfuerzo máximo, solo como referencia de la variante BF16 en M5 Max.

## Comparativa con modelos similares

| Modelo / empaque | Parámetros | Contexto | KL media (código) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MTPLX-Optimized-Quality-FP16 (este) | 27B denso | 262.144 | 0,00105 | Apache 2.0 | 450 descargas, 16 likes en HF |
| Qwen3.8-27B-MTPLX-Optimized-Speed-FP16 | 27B denso | 262.144 | 0,0220 | Apache 2.0 | Empaque hermano del mismo autor, 20,70 GB |
| Qwen3.8-27B-MTPLX-Bare-Speed-FP16 | 27B denso | 262.144 | 0,0376 | Apache 2.0 | Empaque hermano del mismo autor, 16,31 GB |
| Qwen/Qwen3.8-27B (original BF16) | 27B denso | 262.144 | Referencia | Apache 2.0 | Modelo base oficial en Hugging Face |
| Qwen4-35B-A3B (no disponible en detalle) | no disponible | no disponible | no disponible | no disponible | Empaque mencionado por el autor para 36 GB o más |

Comparativa de fidelidad de cuantización y requisitos de memoria, según los datos del autor: Optimized Quality FP16 sacrifica aproximadamente 9 GB de descarga frente a Optimized Speed FP16 (29,97 GB frente a 20,70 GB) para reducir la KL media en código unas 20 veces (0,0220 a 0,00105) y elevar la coincidencia top-1 en textos mixtos de 96,0 % a 99,3 %. Frente al empaque de 4 bits puro (Bare Speed FP16), la mejora en KL de código es de más de 35 veces. Comparativas de rendimiento de tareas con modelos de otros proveedores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de mediciones reales en M1 y M2: las cifras de velocidad publicadas proceden de un M5 Max con el gemelo BF16; el rendimiento en Apple Silicon de primera y segunda generación no está verificado.
- Dependencia del ecosistema MTPLX y MLX: el paquete usa la librería mtplx y el formato MLX, por lo que no está pensado para vLLM, llama.cpp o TGI ni para GPU NVIDIA.
- Cuantización de 8 bits: aunque la KL media reportada es muy baja (0,00105 en código), no es cero; frente al BF16 original puede haber divergencias en generaciones largas o tareas muy sensibles.
- S-Mode: desactivado por defecto porque relaja la exactitud a cambio de velocidad; hay que activarlo explícitamente y asumir esa pérdida de fidelidad.
- Sesgos y alucinaciones: no hay información sobre sesgos del modelo base, datos de entrenamiento ni evaluaciones de seguridad en la documentación proporcionada.
- Idiomas: el modelo declara múltiples idiomas en tags (prosa, JSON, otros lenguajes en la evaluación de KL), pero la lista oficial no está disponible.
- Licencia Apache 2.0: permite uso comercial; conviene, no obstante, revisar las condiciones del modelo base Qwen/Qwen3.8-27B y de la librería MTPLX.
- Recuento de parámetros: el propio dataset advierte que el recuento de parámetros no está verificado y que no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El modelo base es denso, por lo que es más lento que un MoE equivalente a igual tamaño de parámetros activos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Empaque Optimized Speed (no FP16): https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Empaque Optimized Quality (no FP16): https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality
- Empaque Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Empaque Bare Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Empaque Bare Speed: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed
- Alternativa para 16-31 GB (Bonsai 2 27B): https://huggingface.co/Youssofal/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Alternativa para 16-31 GB (Qwen 3.5 9B FP16): https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- Alternativa para 36 GB o más (Qwen 4 35B-A3B): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Herramienta MTPLX: https://mtplx.com
- Comparativa de MTPLX: https://mtplx.com/compare/
