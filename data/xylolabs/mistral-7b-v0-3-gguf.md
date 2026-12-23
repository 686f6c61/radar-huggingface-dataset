# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Mistral-7B-v0.3-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs. El modelo original es un transformer denso de 7.248 millones de parametros con una ventana de contexto de 32.768 tokens, disenado para generacion de texto en ingles y con capacidad multilingue limitada. Esta version GGUF esta pensada para ejecutarse con llama.cpp y motores compatibles, incluyendo despliegue en GPU de consumo y Apple Silicon.

La relevancia de esta publicacion radica en su amplia matriz de cuantizaciones (desde Q8_0 hasta IQ1_S), acompanada de metricas de divergencia KL y precision top-1 frente a BF16 sobre WikiText-2 y un conjunto held-out. Esto permite a desarrolladores elegir el compromiso entre tamano en disco, calidad y requisitos de memoria con datos medidos, algo poco habitual en repositorios GGUF de terceros. El repositorio ocupa 63,3 GB e incluye cuantizaciones con imatrix y reconstruccion con block OBS/GPTQ en el Q4_K_M.

No es un modelo instruido ni ajustado por RLHF: es un modelo base que continua texto, por lo que requiere prompting de continuacion o un ajuste posterior para tareas de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), modelo base Mistral-7B-v0.3 |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K tokens segun la model card (32.768 en el modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en) y coreano (ko) segun metadatos; el modelo base es predominantemente ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral-7B-v0.3, es un transformer decoder-only denso de 7.248 millones de parametros entrenado por Mistral AI. La version v0.3 amplia la ventana de contexto respecto a versiones anteriores hasta 32.768 tokens y anade un tokenizador v3 con vocabulario ampliado. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo base, no se espera un ajuste por preferencias.

Xylolabs realiza la conversion a GGUF y la cuantizacion, incluyendo cuantizaciones con imatrix (importancia matricial) y una reconstruccion del Q4_K_M con block OBS/GPTQ el 2026-12-06. La model card reporta metricas de fidelidad frente a BF16: por ejemplo, Q8_0 alcanza 99,167% de top-1 en WikiText-2 con KL 0,000308, mientras que Q4_K_M obtiene 95,789% de top-1 con KL 0,008046, y las cuantizaciones de 2 bits caen por debajo del 86% de top-1.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompt (modelo base, no instruido).
- Razonamiento y conocimiento general derivados del entrenamiento del modelo base.
- Generacion de codigo y matematicas basicas en el modelo base (sin garantias de formato).
- Capacidad multilingue limitada: ingles como idioma principal y coreano declarado en metadatos.
- No dispone de soporte nativo de tool calling ni function calling (modelo base sin ajuste de instrucciones).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No soporta vision, audio ni modalidades adicionales.
- Compatible con endpoints y librerias que consumen GGUF via llama.cpp.

## Casos de uso

- Continuacion de texto y generacion libre en local: usar `llama-completion` con un prefijo en `prompt.txt` para tareas de autocompletado o redaccion asistida, aprovechando que es un modelo base sin plantilla de chat.
- Prototipado de aplicaciones de IA en GPU de consumo: con Q4_K_M (4,4 GB) cabe en GPU de 8 GB o Apple Silicon y permite probar pipelines de generacion sin infraestructura cloud.
- Fine-tuning posterior como punto de partida: al ser un modelo base con licencia Apache 2.0, es adecuado para ajuste supervisado en dominios especificos antes de desplegar.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar la cuantizacion optima para un presupuesto de memoria concreto en entornos de investigacion.
- Despliegue en dispositivos con memoria muy limitada: las variantes IQ2/IQ1 (1,6-2,7 GB) permiten ejecutar el modelo en equipos con poca RAM a costa de una perdida notable de calidad (top-1 entre 52% y 85%).
- Generacion de texto en coreano como caso secundario: aunque el modelo base esta orientado al ingles, los metadatos declaran soporte de coreano para tareas basicas de continuacion.
- Servido mediante llama.cpp en pipelines internos: integracion con el binario `llama-completion` o servidores compatibles para tareas por lotes sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,703 GB | 0,000308 | 99,167% | 0,000498 | 98,902% |
| Q6_K | 5,947 GB | 0,001425 | 98,245% | 0,002304 | 97,686% |
| Q5_K_M | 5,128 GB | 0,002671 | 97,559% | 0,003371 | 96,784% |
| Q4_K_M | 4,373 GB | 0,008046 | 95,789% | 0,008078 | 95,265% |
| Q4_K_S | 4,145 GB | 0,010122 | 94,995% | 0,012059 | 94,559% |
| IQ4_NL | 4,130 GB | 0,010584 | 95,113% | 0,013506 | 94,353% |
| IQ4_XS | 3,912 GB | 0,011005 | 94,975% | 0,013776 | 94,333% |
| Q3_K_M | 3,523 GB | 0,027457 | 91,917% | 0,036589 | 90,637% |
| IQ3_M | 3,289 GB | 0,036483 | 91,441% | 0,049925 | 89,402% |
| IQ3_S | 3,186 GB | 0,037885 | 91,211% | 0,053144 | 88,980% |
| IQ3_XXS | 2,831 GB | 0,066923 | 87,907% | 0,087644 | 85,520% |
| Q2_K | 2,723 GB | 0,109719 | 85,328% | 0,166658 | 80,882% |
| IQ2_M | 2,504 GB | 0,127952 | 83,804% | 0,162545 | 81,461% |
| IQ2_S | 2,314 GB | 0,177725 | 81,074% | 0,234873 | 77,363% |
| IQ2_XS | 2,201 GB | 0,204583 | 79,691% | 0,278603 | 75,647% |
| IQ2_XXS | 1,995 GB | 0,301545 | 75,946% | 0,397451 | 70,755% |
| IQ1_M | 1,758 GB | 0,516130 | 69,343% | 0,711325 | 60,618% |
| IQ1_S | 1,615 GB | 0,781037 | 62,784% | 0,999577 | 52,480% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,6 GB (IQ1_S) y 7,7 GB (Q8_0) solo para pesos; anadir overhead de contexto KV (crece con la longitud de contexto, hasta 32K).
- Q4_K_M (4,4 GB) cabe en GPU de 8 GB o superiores y en Apple Silicon, segun la model card, con contexto de hasta 32K.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090) para Q4_K_M; A100/H100 no son necesarias para este tamano.
- Opciones de despliegue: llama.cpp (build enlazado en la model card, commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-completion`, y servidores compatibles con GGUF; tambien Ollama o TGI si aceptan GGUF (no confirmado en la informacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-GGUF | 7,248 M | 32K | Apache 2.0 | GGUF | 18 cuantizaciones con metricas KL/top-1 |
| mistralai/Mistral-7B-v0.3 | 7,248 M | 32K | Apache 2.0 | safetensors | Modelo base original en BF16 |
| Mistral-7B-Instruct-v0.3 | 7,248 M | 32K | Apache 2.0 | safetensors/GGUF | Version instruida con tool calling |
| TheBloke/Mistral-7B-v0.3-GGUF | 7,248 M | 32K | Apache 2.0 | GGUF | Cuantizaciones GGUF de terceros sin metricas KL publicadas |

La ventaja diferencial de esta ficha es la publicacion de metricas de fidelidad por cuantizacion; el modelo base y la licencia son identicos a los de Mistral AI.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones de forma fiable ni mantiene formato de chat sin ajuste previo.
- Riesgo de alucinacion inherente a un modelo de 7B sin RLHF; no apto para tareas de alta precision sin verificacion.
- Soporte multilingue limitado: ingles principal y coreano declarado; otros idiomas pueden degradarse.
- Las cuantizaciones de 2 y 1 bits (IQ2, IQ1) presentan perdidas severas de calidad (top-1 hasta 52,5% en IQ1_S), no recomendadas para produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de Mistral AI debe citarse segun la model card.
- El contexto de 32K requiere memoria KV adicional; en GPU de 8 GB el contexto efectivo sera menor que el maximo.
- No hay soporte de tool calling, agentes ni modo de razonamiento en este modelo base.
- El repositorio ocupa 63,3 GB; descargar solo la cuantizacion necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build especifico de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
