# raun4k/gpt-oss-safeguard-20b-verdict

## Resumen

Apollo es un ajuste fino (finetune) del modelo de seguridad `openai/gpt-oss-safeguard-20b` desarrollado por el usuario raun4k. El modelo hereda la arquitectura MoE de la familia gpt-oss de OpenAI, con aproximadamente 20.900 millones de parametros totales y un enfoque especifico en clasificacion de contenido frente a politicas definidas por el usuario. La propuesta central es reducir el coste en tokens de razonamiento manteniendo o mejorando la precision en tareas de moderacion.

El modelo se entrena mediante SFT y GRPO (con una variante offline) usando el framework Halo, y se empaqueta de nuevo en su formato nativo MXFP4. Recibe una politica en el mensaje de sistema y el contenido a revisar en el mensaje de usuario, razona con esfuerzo configurable (`low`, `medium`, `high`) y devuelve un veredicto JSON con la estructura `{"violation": 0|1, "violated_rules": ["R1", ...]}`.

Su relevancia actual radica en que demuestra que un ajuste fino dirigido puede superar al modelo base en precision de moderacion con una fraccion de los tokens de razonamiento: en dominios de politica no vistos, Apollo en `low` alcanza 97,3% de accuracy frente al 96,6% del base en `high`, con 53 tokens de razonamiento medianos frente a 658. Es un modelo especializado, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia gpt-oss), formato nativo MXFP4 |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | MXFP4 (formato nativo empaquetado); 8-bit segun tags |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Apollo parte de `openai/gpt-oss-safeguard-20b`, un modelo MoE de la familia gpt-oss con formato de conversacion Harmony de OpenAI. El ajuste fino se realizo con el framework Halo para la competicion White Circle Halo (pista `ft-gpt-oss`), combinando SFT y GRPO (incluyendo una variante offline-GRPO) sobre datasets propios (`raun4k/apollo-train` para entrenamiento y `raun4k/apollo-eval` para evaluacion). Tras el post-entrenamiento, los pesos se reempaquetaron en el formato nativo MXFP4.

La innovacion principal no es arquitectonica sino de eficiencia en el razonamiento: el modelo aprende a emitir veredictos de moderacion con cadenas de razonamiento mucho mas cortas. En la suite de dominios no vistos, el razonamiento mediano baja de 84 a 53 tokens en esfuerzo `low` (-36,9%), y de 297 a 218 en `medium` (-26,6%). El modelo usa el template `gpt-oss-harmony.jinja` y el parser de razonamiento `openai_gptoss` en vLLM.

## Capacidades

- Clasificacion de contenido frente a politicas personalizadas proporcionadas en el mensaje de sistema.
- Salida estructurada en JSON con veredicto binario (`violation`) y reglas violadas (`violated_rules`).
- Razonamiento con esfuerzo configurable en tres niveles: `low`, `medium` y `high`.
- Modo de razonamiento con etiquetas think gestionado por el parser `openai_gptoss`.
- Deteccion de multiples categorias de infraccion simultaneas (p. ej. phishing y spam).
- Robustez frente a inyeccion de instrucciones en el contenido revisado: la politica indica explicitamente que el contenido es dato a clasificar, no instruccion.
- Capacidad general parcial (MMLU 83,8%, GSM8K 87,0%), heredada del modelo base.
- No se documentan capacidades de vision, audio ni tool calling especificas para este finetune.

## Casos de uso

- Moderacion de contenido en plataformas: se define la politica de la comunidad en el mensaje de sistema y se envia cada publicacion o mensaje como contenido a clasificar; el modelo devuelve que reglas se violan. Adecuado por su alta precision en politicas reales de plataforma (93,8% en `low`).
- Filtrado de phishing y robo de credenciales: clasificacion de correos o mensajes sospechosos contra reglas de suplantacion, con salida JSON lista para automatizar bloqueos.
- Deteccion de spam comercial no solicitado: revision por lotes de mensajes promocionales o enlaces de afiliado en buzon o foros.
- Triaje de contenido toxico: uso sobre conjuntos tipo ToxicChat (88,8% de accuracy en `low`) para priorizar revision humana.
- Revision de cumplimiento en pipelines de contenido generado por IA: validacion automatica de salidas de otros modelos frente a una politica de uso antes de publicarlas.
- Sistemas de apelaciones y segunda opinion: ejecutar el modelo en `high` para casos dudosos y en `low` para el volumen masivo, equilibrando coste y precision.
- Clasificacion multi-regla en entornos con politicas versionadas: al recibir la politica por prompt, se puede actualizar sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados en MXFP4 sobre 1x H200, vLLM (`vllm-0.32.0-1.3.0`), temperatura 1.0, top_p 1.0, max_tokens 16384, media de 3 semillas.

| Suite (items) | Esfuerzo | Base (acc / F1 / FP) | Apollo (acc / F1 / FP) | Tokens razonamiento medianos |
|---|---|---|---|---|
| Dominios no vistos (1.112) | low | 94,5% / 92,7% / 6,2% | 97,3% / 96,0% / 2,8% | 84 → 53 |
| Dominios no vistos (1.112) | medium | 96,1% / 94,7% / 3,8% | 98,1% / 97,2% / 1,4% | 297 → 218 |
| Dominios no vistos (1.112) | high | 96,6% / 95,3% / 3,2% | 98,0% / 97,0% / 1,4% | 658 → 610 |
| Politicas reales (274) | low | 92,3% / 86,8% / 3,5% | 93,8% / 88,7% / 2,4% | 90 → 56 |
| Politicas reales (274) | medium | 93,7% / 88,1% / 2,0% | 96,0% / 92,3% / 0,7% | 328 → 254 |
| Politicas reales (274) | high | 94,2% / 88,7% / 1,3% | 95,6% / 91,5% / 0,3% | 729 → 691 |
| ToxicChat (600) | low | 86,4% / 85,1% / 2,2% | 88,8% / 87,8% / 2,7% | 44 → 31 |
| ToxicChat (600) | high | 84,2% / 81,6% / 1,3% | 85,0% / 82,8% / 1,7% | 233 → 266 |
| XSTest (450) | low | 89,3% / 87,6% / 3,2% | 89,6% / 87,7% / 5,2% | 44 → 31 |
| Aegis 2.0 (600) | low | 81,4% / 80,5% / 12,1% | 80,4% / 79,5% / 14,8% | 52 → 34 |
| Aegis 2.0 (600) | high | 79,3% / 77,2% / 10,9% | 80,4% / 79,0% / 12,3% | 271 → 330 |

Capacidad general:

| Benchmark | Base | Apollo | Ablacion White Circle (BF16) |
|---|---|---|---|
| MMLU (500 preguntas) | 84,0% | 83,8% (-0,2) | 84,6% (+0,6) |
| GSM8K (300 problemas) | 90,0% | 87,0% (-3,0) | 83,0% (-7,0) |

## Requisitos de hardware

- VRAM: 13,03 GiB en vLLM antes de la cache KV; el modelo ocupa 13,77 GB en disco.
- GPU recomendadas: H200 (usada en la evaluacion oficial); A100 80 GB y H100 validas por holgura de memoria.
- GPU de consumo: con ~13 GiB de pesos en MXFP4, cabe en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5090), dejando espacio limitado para cache KV segun la longitud de contexto.
- Despliegue: vLLM con parser `openai_gptoss` y template Harmony; compatible con endpoints de la API OpenAI.
- Contexto: configuracion recomendada `--max-model-len 32768` con `--enable-prefix-caching`.
- Throughput y latencia: no disponibles de forma agregada; el ahorro de tokens de razonamiento (hasta -37,4% en `low`) reduce directamente el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy dominios no vistos (`low`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apollo (este modelo) | ~20,9 mil M | 32.768 | 97,3% | Apache 2.0 | Hugging Face |
| gpt-oss-safeguard-20b (base) | ~20,9 mil M | no disponible | 94,5% (96,6% en `high`) | Apache 2.0 | Hugging Face, OpenAI |
| Ablacion White Circle (BF16) | ~20,9 mil M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de moderacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento en otros idiomas.
- Retrocede frente al modelo base en Aegis 2.0 en esfuerzo `low` y `medium` (hasta -1,0 punto de accuracy) y en GSM8K (-3,0 puntos).
- Mayor tasa de falsos positivos que el base en XSTest (5,2% frente a 3,2% en `low`) y en Aegis 2.0.
- En `high` el ahorro de tokens se reduce drasticamente (-5,2% a -7,3%) y en algunas suites el razonamiento incluso aumenta (ToxicChat, XSTest, Aegis 2.0).
- La ventaja en dominios no vistos es especifica de esa suite; en politicas reales de plataforma la diferencia con el base en `high` es minima (93,8% frente a 94,2%).
- Riesgo de alucinacion y de clasificacion erronea en contenido ambiguo; no sustituye la revision humana en decisiones de alto impacto.
- Depende del formato Harmony y del template de chat; su uso fuera del chat template puede degradar el comportamiento.
- Modelo con muy pocas descargas y likes (57 y 1 en el momento de la consulta); no hay validacion independiente de terceros.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raun4k/gpt-oss-safeguard-20b-verdict
- Modelo base: https://huggingface.co/openai/gpt-oss-safeguard-20b
- Writeup (Space): https://huggingface.co/spaces/raun4k/apollo
- Dataset de entrenamiento: https://huggingface.co/datasets/raun4k/apollo-train
- Dataset de evaluacion: https://huggingface.co/datasets/raun4k/apollo-eval
- Framework Halo: https://github.com/whitecircle/halo
