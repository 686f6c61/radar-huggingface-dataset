# StuartRiffle/Hy4.1-Flash-Flashbang

## Resumen

Hy4.1-Flash-Flashbang es un repositorio de paquetes cuantizados del modelo tencent/Hy4.1-flash-INT4, preparados por StuartRiffle para su motor de inferencia Flashbang, un servidor de modelos local y compatible con la API de OpenAI orientado a maximizar el throughput con muchos agentes concurrentes. No se trata de un modelo entrenado desde cero, sino de una redistribucion del checkpoint INT4 de Tencent en tres variantes de cuantizacion (Q2_K, Q3_K y Q4_0) empaquetadas como ZIP sin comprimir junto con el drafter DFly, el codificador de vision, el tokenizador y la plantilla de chat.

El modelo base tiene 202.373.851 parametros segun los metadatos del Hub y el repositorio ocupa 440,0 GB. La arquitectura del modelo original no se detalla en la informacion disponible, pero la model card menciona expertos enrutados y expertos compartidos, lo que indica una arquitectura de mezcla de expertos (MoE), asi como una tabla de n-gramas "Engram" para memoria asociativa.

Su relevancia radica en que ofrece una via de despliegue en GPU NVIDIA con cuantizacion agresiva hasta Q2 para modelos muy grandes, incluyendo un modo opcional de abliteracion que elimina las barreras de rechazo del modelo stock. La licencia tencent-hy-license incluye terminos comerciales adicionales para grandes empresas de Model-as-a-Service.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (expertos enrutados y compartidos) con tabla de n-gramas Engram; detalles adicionales no disponibles |
| Parametros totales | 202.373.851 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K, Q4_0 (expertos enrutados); Q8_0 (resto de matrices); bf16 (codificador de vision) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | Paquetes ZIP propietarios de Flashbang con tensores GGUF (no compatibles con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base Tencent/Hy4.1-flash-INT4, ni el numero de tokens, la composicion del dataset o el uso de RLHF/DPO. La model card de este repositorio solo describe el trabajo de cuantizacion y empaquetado: los expertos enrutados del checkpoint INT4 original se reempaquetan como Q4_0 con los mismos valores; las variantes Q3 y Q2 se obtienen con una importancia matrix calculada mediante llama-imatrix sobre 169 fragmentos de 512 tokens de calibration_datav3.txt de bartowski y conversaciones, y todas las matrices down de las ultimas 21 capas permanecen en Q4_0 en esas variantes.

Incluye un drafter DFly para decodificacion especulativa y un codificador de vision, lo que confirma capacidades multimodales en el modelo base. Tambien incorpora una abliteracion de la comunidad (mrfakename/Hy4-flash-abliterated-GGUF) aplicada en tiempo de ejecucion: una direccion de rechazo restada de la ganancia post-norm de cada capa, salida de atencion de toda capa, expertos compartidos de las capas 31 a 37 y proyeccion up de expertos enrutados de las capas 26 a 41. Esta desactivada por defecto y requiere Flashbang posterior a 0.11.0; los paquetes son compatibles con Flashbang 0.18.0 o superior.

## Capacidades

- Generacion de texto y razonamiento; la card menciona un modo "thinking" (etiquetas think) que se puede desactivar.
- Procesamiento de vision mediante codificador incluido en el paquete.
- Soporte de expertos MoE con enrutamiento y expertos compartidos.
- Decodificacion especulativa mediante drafter DFly para aumentar throughput.
- Abliteracion opcional que elimina las barreras de guardrail del modelo stock.
- Compatibilidad con la API de OpenAI a traves del servidor Flashbang.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servidor local multiagente: Flashbang esta disenado para throughput con muchos agentes concurrentes, y el drafter DFly acelera la generacion en escenarios de alta concurrencia.
- Investigacion sobre alineacion y seguridad: el modo abliterado permite estudiar el comportamiento del modelo sin guardrails en entornos controlados con moderacion propia (la card reporta 11 rechazos frente a 82 en 100 peticiones daninas con el modo activado respecto al desactivado).
- Despliegue en GPU de consumo: las variantes Q2 y Q3 reducen el requisito de VRAM de un modelo de gran tamano para ejecutarse en GPUs como RTX 4090.
- Analisis multimodal local: el codificador de vision incluido permite tareas de descripcion de imagenes o preguntas visuales sin servicios externos.
- Evaluacion comparativa de cuantizaciones: las tres variantes permiten medir el impacto en calidad de Q4_0 frente a Q3_K y Q2_K con la misma importancia matrix.
- Backend de agentes automatizados en red local: al exponer una API compatible con OpenAI, puede sustituir a proveedores remotos en pipelines de herramientas internas.
- Prototipado de aplicaciones con decodificacion especulativa: permite estudiar el impacto del drafter DFly en latencia y throughput sobre GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 440,0 GB, pero cada paquete ZIP es una cuantizacion distinta; no se especifican tamanos por variante. Segun un modelo de 202 millones de parametros, la VRAM dependera de la cuantizacion elegida (Q2 es la mas compacta, Q4 la mas exigente).
- GPUs recomendadas: no se detalla una lista concreta; se indica que Flashbang esta hecho para GPUs NVIDIA.
- Incluso el modelo mas compacto (Q2) podria caber en GPUs de consumo segun su tamano final, pero no hay datos oficiales de VRAM por variante en la informacion disponible.
- Opciones de despliegue: exclusivamente Flashbang (servidor local compatible con OpenAI); no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; se menciona el uso de decodificacion especulativa DFly para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Hy4.1-Flash-Flashbang (Q2/Q3/Q4) | 202.373.851 | no disponible | ZIP Flashbang (GGUF interno) | tencent-hy-license | Flashbang |
| tencent/Hy4.1-flash-INT4 | no disponible | no disponible | safetensors/INT4 (no confirmado) | tencent-hy-license | no disponible |
| mrfakename/Hy4-flash-abliterated-GGUF | no disponible | no disponible | GGUF | licencia del base | llama.cpp y similares |

No hay modelos comparables adicionales disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No son GGUFs estandar: llama.cpp y otros motores no pueden cargarlos; es necesario Flashbang 0.18.0 o superior.
- La abliteracion elimina los guardrails integrados cuando se activa; la card recomienda usarlo solo con moderacion propia. Es un riesgo de seguridad en produccion si se activa por error.
- La licencia tencent-hy-license incluye terminos comerciales adicionales en su seccion 10 para grandes empresas de Model-as-a-Service, aplicables a cualquiera que reciba estos paquetes.
- Los archivos fueron modificados respecto al checkpoint original de Tencent (revision 2e1120e7); no son los archivos propios de Tencent.
- La cuantizacion Q2_K puede degradar significativamente la calidad; la informacion disponible no reporta evaluaciones comparativas.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El modelo base se presenta en INT4; las variantes Q3 y Q2 requieren re-cuantizacion adicional, con perdida acumulada de precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StuartRiffle/Hy4.1-Flash-Flashbang
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Motor Flashbang (repositorio): https://github.com/StuartRiffle/Flashbang
- Flashbang releases: https://github.com/StuartRiffle/Flashbang/releases
- Abliteracion de la comunidad: https://huggingface.co/mrfakename/Hy4-flash-abliterated-GGUF
- Dataset de calibracion: bartowski/calibration_datav3.txt (referenciado en la model card)
- Dataset de comportamiento danino: https://huggingface.co/datasets/mlabonne/harmful_behaviors
