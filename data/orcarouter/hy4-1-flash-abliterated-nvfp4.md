# orcarouter/Hy4.1-flash-abliterated-NVFP4

## Resumen

Hy4.1-flash-abliterated-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA, generada con ModelOpt) del modelo Hy4.1-flash de Tencent, publicada por el usuario orcarouter en Hugging Face. Se trata de una variante "abliterated" (uncensored), es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteration, lo que reduce las negativas del modelo ante peticiones sensibles. El modelo base es un transformer MoE de la familia Hunyuan Hy4.1-flash, orientado a generacion de texto, razonamiento y conversacion en ingles y chino.

La ficha es relevante ahora porque combina tres tendencias actuales: cuantizacion de precision ultrabaja (FP4) para reducir requisitos de memoria en GPUs Blackwell, adaptacion "abliterated" para casos de uso sin filtros de seguridad, y despliegue con vLLM. La arquitectura MoE del base implica que solo una fraccion de los parametros se activa por token, aunque los pesos completos deben residir en memoria. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones de Hugging Face y la licencia tencent-hy-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Hunyuan Hy4.1-flash |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se deben inferir de los 227,0 GB) |
| Parametros activos | No disponible (MoE, numero exacto no publicado en la info) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4, cuantizada con NVIDIA ModelOpt); tag 8-bit |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hy-license (licencia propia de Tencent, etiquetada como "other") |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4.1-flash, es un transformer de arquitectura Mixture-of-Experts perteneciente a la familia Hunyuan; el tag "hy_v4_flash" y "moe" confirman la topologia dispersa. Sobre este base, orcarouter aplico una cuantizacion NVFP4 con NVIDIA ModelOpt, orientada a inferencia en GPUs con soporte FP4 nativo (Blackwell) o mediante kernels compatibles en vLLM. La cuantizacion FP4 reduce el ancho de banda de memoria y el footprint en comparacion con BF16/FP8, a costa de cierta perdida de precision numerica.

La adaptacion "abliterated" implica intervenciones de edicion de pesos (abliteration) que neutralizan las direcciones asociadas al comportamiento de rechazo del modelo alineado, produciendo un modelo "uncensored". No se dispone de datos de entrenamiento (tokens, composicion del dataset), si hubo RLHF/DPO, ni de innovaciones tecnicas especificas del base en la informacion proporcionada. El proceso de abliteration tampoco describe hiperparametros ni dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y cadenas de pensamiento (el base esta etiquetado como "reasoning"; el card puede usar etiquetas think).
- Despliegue con transformers y vLLM; compatible con endpoints OpenAI-like (tag endpoints_compatible).
- Comportamiento "uncensored" (abliterated): reduce el rechazo ante peticiones que el modelo alineado original rechazaria.
- Formato MoE disperso: los tokens se enrutan a subconjuntos de expertos, lo que mejora el coste computacional por token frente a un modelo denso del mismo tamano.
- Cuantizacion NVFP4/FP4 orientada a acelerar inferencia en hardware moderno.

No se documentan en la informacion proporcionada capacidades de tool calling, function calling, agentes, vision, audio ni otros modos especiales del modelo base.

## Casos de uso

- Despliegue de chat en produccion en GPUs Blackwell: gracias a la cuantizacion NVFP4 y la integracion con vLLM, se reduce el consumo de VRAM frente a BF16, permitiendo servir el MoE en un menor numero de GPUs por instancia.
- Investigacion en seguridad y alineacion: el modelo abliterated sirve como objeto de estudio para evaluar como la eliminacion de direcciones de rechazo afecta a la utilidad, la toxicidad y los sesgos, comparandolo contra el base alineado.
- Evaluacion de degradacion por cuantizacion FP4: permite medir la perdida de calidad (razonamiento, codigo, matem) frente a BF16/FP8 en un MoE de gran escala con precision ultrabaja.
- Generacion de texto en ingles y chino sin filtros conversacionales: util en flujos creativos, redaccion de contenido editorial sensible o simulaciones de personajes que requieren comportamiento menos restrictivo.
- Experimentos de razonamiento con etiquetas think: el base tiene etiqueta "reasoning", por lo que la variante cuantizada puede emplearse en pipelines que extraen el trace de razonamiento en tareas de mates o logica.
- Prototipado rapido con transformers y endpoints OpenAI-compatible: el tag endpoints_compatible facilita integrarlo en clientes existentes sin reescribir la capa de comunicacion.
- Evaluacion comparativa de abliteration en modelos MoE bilingues: casos de estudio que comparan el base tencent/Hy4.1-flash con esta variante abliterated-NVFP4 para cuantificar el efecto combinado de abliteration y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir del tamano del repo (227,0 GB), que incluye multiples ficheros y metadatos.
- La cuantizacion NVFP4 reduce el footprint de pesos frente a BF16, pero al ser un MoE todos los parametros totales deben residir en memoria (no solo los activos).
- GPU objetivo: NVIDIA Blackwell (B200/GB200) con soporte FP4 nativo; tambien puede ejecutarse en Hopper/Ada mediante kernels de vLLM compatibles, con conversiones o fallback segun el soporte de la pila.
- Compatible con GPUs de datacenter (H100, A100) para despliegue con vLLM; el formato FP4 nativo requiere Blackwell para maximo rendimiento.
- No cabe en GPUs consumer tipo RTX 4090 en un unico dispositivo dado el tamano del modelo base (MoE), salvo configuraciones multi-GPU o cuantizaciones adicionales (GGUF) no presentes en este repo.
- Opciones de despliegue: vLLM (recomendado por tag "vllm"), transformers; no se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orcarouter/Hy4.1-flash-abliterated-NVFP4 | No disponible (MoE) | No disponible | Sin benchmarks publicados | tencent-hy-license | Gated en Hugging Face |
| tencent/Hy4.1-flash (base) | No disponible (MoE) | No disponible | No disponible en la info | tencent-hy-license | Hugging Face (referenciado como base) |

No se dispone de informacion sobre otros modelos comparables en la busqueda proporcionada; la unica referencia es el modelo base tencent/Hy4.1-flash, del que esta ficha es una cuantizacion abliterated.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo incrementa el riesgo de generar contenido nocivo, ofensivo o legalmente problematico; no apto para productos orientados al usuario sin filtros propios.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; no es de descarga automatica en pipelines sin credenciales.
- Licencia tencent-hy-license (etiquetada como "other"): hay que revisar los terminos de Tencent antes de uso comercial; la abliteration y la cuantizacion pueden estar sujetas a restricciones adicionales.
- Cuantizacion NVFP4: perdida de precision numerica frente a BF16/FP8, con impacto potencial en tareas de razonamiento y matematicas; sin benchmarks publicados que lo cuantifiquen.
- Idiomas: solo ingles y chino; no hay soporte confirmado de castellano.
- Longitud de contexto no disponible; no asumir ventanas largas sin verificacion.
- Sin datos de sesgos, alucinacion o evaluaciones de seguridad en la informacion proporcionada.
- El recuento de parametros no esta verificado; no usar el tamano del repo para inferir requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Hy4.1-flash-abliterated-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
