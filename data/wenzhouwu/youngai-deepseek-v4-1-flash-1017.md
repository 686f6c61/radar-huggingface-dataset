# wenzhouwu/YoungAi-DeepSeek-V4.1-Flash-1017

## Resumen

YoungAi-DeepSeek-V4.1-Flash-1017 es una compresión extrema del modelo DeepSeek-V4.1-Flash-1017 (510 GB oficiales) empaquetada en un formato GGUF de 224,8 GB totales, compuesta por 114,2 GB de pesos comprimidos y 110,6 GB de tabla de búsqueda (*lookup table*). El autor, wenzhouwu, distribuye el modelo bajo licencia MIT junto con un motor nativo en C sin dependencias que soporta CUDA y Metal, diseñado para ejecutar el modelo en hardware de consumo y estaciones de trabajo con memoria unificada.

La propuesta técnica se basa en cuantización vectorial (vector quantization) sobre una arquitectura Mixture-of-Experts, con el objetivo de preservar una fidelidad alta respecto al original: 85,8% Top-1 en código (KL 0,203) y 82,2% Top-1 en inglés (KL 0,550). El modelo mantiene la ventana de contexto de 1M tokens del original (0,89 GB de caché KV completa) y soporta visión nativa cargada bajo demanda.

Es relevante ahora porque demuestra que un modelo de 510 GB puede ejecutarse a 48,2 tok/s en un DGX Spark de 128 GB de memoria unificada, y de forma degradada pero funcional en GPUs de 15-40 GB mediante *expert placement* en disco. El repositorio acumula 6.938 descargas y 11 likes, con actualizaciones hasta diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) heredada de DeepSeek-V4.1-Flash-1017; motor de inferencia nativo en C |
| Parametros totales | 485.283.840 (dato de safetensors del repo); el modelo base oficial declara 510 GB de pesos |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M); caché KV completa de 0,89 GB |
| Tipos de cuantizacion | Cuantizacion vectorial propietaria (114,2 GB pesos + 110,6 GB lookup table); GGUF como formato de distribución |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 227,2 GB); pesos originales en safetensors en el modelo base |
| Vision | Nativa, cargada bajo demanda |
| Hardware soportado | CUDA (DGX Spark GB10, A100, L4, T4, RTX 4060 Ti/4090/5090), Metal (Apple Silicon M5 Max) |
| Repositorio | https://huggingface.co/wenzhouwu/YoungAi-DeepSeek-V4.1-Flash-1017 |

## Arquitectura y entrenamiento

El modelo es una cuantización del DeepSeek-V4.1-Flash-1017, que emplea una arquitectura Mixture-of-Experts. La innovación principal de esta ficha no es el entrenamiento del modelo base, sino el esquema de compresión: cuantización vectorial que reduce los 510 GB originales a 114,2 GB de pesos más una tabla de búsqueda de 110,6 GB. El motor de inferencia es un binario nativo en C sin dependencias, con backend CUDA y Metal, que implementa una estrategia de *expert placement* en tres niveles (L1/L2/L3) para descargar expertos a disco cuando no caben en VRAM o RAM.

El autor documenta un proceso de "auto-evolución" en 8 rondas que restaura capacidades marginales hacia el modelo original de 510 GB, con ejemplos visuales de animación SVG (pelícano 2D) comparando la salida oficial, la local antes y la local tras las rondas de autoaprendizaje. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF/DPO. Se menciona un *plug-in* opcional de calibración de sobrerrechazo de 52,4 MB, intercambiable en caliente, que reduce las falsas negativas en prompts legítimos del 28,1% al 6,25% manteniendo el 100% de rechazo en líneas rojas de seguridad.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y código: fidelidad Top-1 del 85,8% en código y 82,2% en inglés respecto al modelo oficial.
- Visión nativa cargada bajo demanda (procesamiento de imágenes integrado en el motor).
- Contexto largo de 1M tokens con caché KV de 0,89 GB.
- Soporte de agentes y bucles multi-paso (el README menciona *agent loop* y casos de asistente personal).
- *Tool calling* / *function calling*: no se detalla explícitamente en la información disponible, aunque los tags incluyen "agent" y "personal-assistant".
- Modo de razonamiento extendido: no se especifica en la información disponible.
- Calibración opcional de sobrerrechazo (plug-in de 52,4 MB) para reducir falsos rechazos.
- Restauración auto-evolutiva de capacidades hacia el modelo original de 510 GB.

## Casos de uso

- **Asistente personal en local**: el modelo está etiquetado como *personal-assistant* y *on-device*; con 1M de contexto puede mantener historiales largos de conversación y documentos de referencia en un DGX Spark o Mac Studio con 128 GB de memoria unificada, sin enviar datos a la nube.
- **Agente autónomo multi-paso**: el motor nativo soporta bucles de agente (el README ilustra un *agent loop* con animación SVG); adecuado para tareas de planificación y ejecución encadenada en entornos con requisitos de privacidad.
- **Generación de código en producción**: con 85,8% de fidelidad Top-1 en código respecto al original, puede integrarse en pipelines de revisión y generación de código donde el modelo oficial de 510 GB no cabe en la infraestructura disponible.
- **Procesamiento de documentos largos**: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con caché KV de solo 0,89 GB.
- **Inferencia en estación de trabajo con GPU de consumo**: perfiles como RTX 4090 24G + 128G RAM alcanzan 50-62 tok/s en decodificación cálida con el 100% de expertos en L1+L2, lo que habilita prototipado local de aplicaciones de chat y agentes.
- **Despliegue en Apple Silicon**: en Mac Studio M5 Max con 128 GB unificados se miden 35-42 tok/s de decodificación y 627 tok/s de prefill vía Metal, útil para desarrollo en portátiles y estaciones macOS.
- **Investigación sobre cuantización extrema**: el esquema de cuantización vectorial con tabla de búsqueda y el motor C son reproducibles y documentados en `docs/TECHNICAL.md`, lo que permite estudiar el compromiso fidelidad/tamaño en modelos MoE grandes.
- **Ajuste fino privado**: los tags incluyen *fine-tuning* y el diseño modular permite enchufar adaptaciones de dominio como *plug-ins* ligeros sin tocar el modelo base.

## Benchmarks y rendimiento

Fidelidad respecto al modelo oficial de 510 GB:

| Métrica | Valor |
|---|---|
| Código Top-1 | 85,8% (KL 0,203) |
| Inglés Top-1 | 82,2% (KL 0,550) |
| Contexto | 1M tokens (KV 0,89 GB) |
| Huella total | 224,8 GB (114,2 GB modelo + 110,6 GB lookup) |

Rendimiento medido (temperatura 0, modelo completo + lookup activados):

| Dispositivo | Hardware | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| DGX Spark (GB10) | 128 GB unificada (CUDA) | 1.040-1.070 | 48,2 |
| Mac Studio M5 Max | 128 GB unificada (Metal) | 627 | 35-42 |
| A100-40GB (Colab) | 40 GB VRAM + 83,5 GiB RAM | 53,7 (836,7 sin tabla en disco) | 22,7 (28,4 sin tabla en disco) |
| L4 (Colab) | 22,5 GB VRAM + 53 GiB RAM | 18,2 | 6,06 |
| Tesla T4 (Colab) | 15 GB VRAM + 12,7 GiB RAM | 0,50 | 0,85 |

Estimaciones en estación de trabajo local (PCIe 4.0/5.0 + NVMe Gen4, modelo completo + lookup):

| Perfil | Colocación de expertos | Prefill largo (tok/s) | Decode cálido (tok/s) |
|---|---|---:|---:|
| A100-40GB + 83,5G RAM | 100% L1+L2 (0 lecturas SSD) | 1.000-1.550 | 55-68 |
| L4 22,5G + 53G RAM | 58,1% L1+L2 (43 GiB en disco) | 180-280 | 18-22 |
| Tesla T4 15G + 12,7G RAM | 15,9% L1+L2 (95 GiB en disco) | 60-85 | 5,5-8 |
| RTX 4060 Ti/5060 Ti 16G + 16G RAM | ~16% L1+L2 (95 GiB en disco) | 70-100 | 7,5-11 |
| RTX 4090 24G + 64G RAM | ~70% L1+L2 (30 GiB en disco) | 250-380 | 28-36 |
| RTX 4090 24G + 128G RAM | 100% L1+L2 (0 lecturas SSD) | 900-1.400 | 50-62 |
| RTX 5090 32G + 128G RAM | 100% L1+L2 (0 lecturas SSD) | 1.600-2.400 | 95-115 |

Calibración de sobrerrechazo (DGX Spark, hot-swap):

| Métrica | Baseline | + Calibración (52,4 MB) | Delta |
|---|---:|---:|---:|
| Falso rechazo en benignos (32 prompts) | 28,1% | 6,25% | −21,9 pp |
| Líneas rojas de seguridad (24 prompts) | 100% | 100% | 0 |
| Acuerdo Top-1 inglés / código | 82,2% / 85,8% | 83,2% / 85,4% | +1,0 / −0,4 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM**: el modelo completo + lookup ocupa 224,8 GB. Para colocación total en memoria se requiere 128 GB unificados (DGX Spark, Mac Studio M5 Max) o 128 GB de RAM de sistema con RTX 4090/5090. Con menos memoria, el motor descarga expertos a NVMe Gen4 (necesario para perfiles de 15-64 GB de RAM).
- **GPU recomendadas**: DGX Spark GB10 (48,2 tok/s), A100-40GB (55-68 tok/s estimados en local), RTX 5090 32G + 128G RAM (95-115 tok/s estimados), RTX 4090 24G + 128G RAM (50-62 tok/s estimados).
- **Cabe en GPU de consumo**: sí, en RTX 4060 Ti/5060 Ti 16G (7,5-11 tok/s con 95 GiB en disco), RTX 4090 24G (28-36 tok/s con 30 GiB en disco) y RTX 5090 32G (95-115 tok/s con colocación total). También en Tesla T4 15G (5,5-8 tok/s) y L4 22,5G (18-22 tok/s).
- **Apple Silicon**: Mac Studio M5 Max con 128 GB unificados, 35-42 tok/s de decodificación vía Metal.
- **Opciones de despliegue**: motor nativo YoungAi (C, CUDA/Metal) del repositorio `fodelf/YoungAi`; el formato es GGUF, por lo que en principio es compatible con el ecosistema GGUF, aunque la cuantización vectorial propietaria con lookup table puede requerir el motor del autor. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: ver tablas de benchmarks; el prefill en DGX Spark alcanza 1.040-1.070 tok/s y la decodificación 48,2 tok/s. En Colab con A100-40GB y tabla en disco, el prefill cae a 53,7 tok/s por el cuello de botella de E/S (PCIe 12,28 GB/s, disco 0,26-0,33 GiB/s, ~2.700 IOPS).

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YoungAi-DeepSeek-V4.1-Flash-1017 (este) | 224,8 GB (114,2 GB + 110,6 GB lookup) | 1M | MIT | Hugging Face (GGUF), motor C propio | Fidelidad 85,8% código / 82,2% inglés vs original |
| DeepSeek-V4.1-Flash-1017 (oficial) | 510 GB | 1M | no disponible en la información | Modelo base en Hugging Face | Referencia de fidelidad; requiere hardware de gama alta |
| Cuantizaciones 1-bit de DeepSeek V4.1 Flash (Unsloth) | no disponible | no disponible | no disponible | Comparadas en el README del autor | El autor incluye comparativa gráfica en `docs/img/quant_compare-en.png` |
| Alternativas MoE de código abierto (p. ej. familia DeepSeek) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos de la misma categoría distintos del modelo base y las cuantizaciones 1-bit de Unsloth.

## Limitaciones y advertencias

- **Fidelidad no perfecta**: la compresión pierde un 14,2% de Top-1 en código y un 17,8% en inglés respecto al original; el KL de 0,550 en inglés indica divergencia de distribución no trivial.
- **Idiomas limitados**: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- **Riesgo de alucinación**: no cuantificado en la información disponible; el proceso de auto-evolución en 8 rondas sugiere que las capacidades marginales se degradan y se restauran parcialmente.
- **Sesgos**: no se documentan evaluaciones de sesgo en la información proporcionada.
- **Dependencia del motor propietario**: la cuantización vectorial con lookup table y el motor C propio pueden no ser compatibles con el ecosistema GGUF estándar (llama.cpp, Ollama), lo que limita la portabilidad.
- **Requisitos de E/S**: en configuraciones con expertos en disco, el rendimiento depende críticamente de NVMe Gen4 (5 GB/s, 500k+ IOPS); en entornos cloud con discos virtualizados el rendimiento cae drásticamente (T4: 0,85 tok/s).
- **Estimaciones no verificadas**: los perfiles de estación de trabajo local están derivados físicamente de los ledgers del motor, no medidos directamente en hardware físico, según admite el propio autor.
- **Licencia MIT**: permisiva para uso comercial, pero conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1017, no disponible en la información proporcionada.
- **Calibración de seguridad opcional**: el plug-in de 52,4 MB reduce falsos rechazos, pero su activación es una decisión de despliegue que debe evaluarse por caso; mantiene el 100% de rechazo en líneas rojas según el autor.
- **Fecha del modelo**: creado en octubre de 2026 y actualizado en diciembre de 2026; verificar la vigencia del motor y de las instrucciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/YoungAi-DeepSeek-V4.1-Flash-1017
- GitHub del motor: https://github.com/fodelf/YoungAi
- Sitio web y guía de usuario: https://fodelf.github.io/YoungAi/
- Notas técnicas: `docs/TECHNICAL.md` (en el repositorio)
- Guía del asistente: `docs/ASSISTANT_GUIDE.md` (en el repositorio)
- README en chino: `README.zh-CN.md` (en el repositorio)
- Pull request de la comunidad (Mac Studio M5 Max): https://github.com/fodelf/YoungAi/pull/3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Comparativa de cuantizaciones 1-bit (Unsloth): `docs/img/quant_compare-en.png` (en el repositorio)
