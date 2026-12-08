# twiggyhoney/Ergo-Uncensored

## Resumen

Ergo Uncensored es un fine-tune del modelo Amazon-FMR/Ergo, un transformer de tipo Mixture-of-Experts (MoE) de 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, desarrollado originalmente por Amazon FMR. El fine-tune lo publica el usuario twiggyhoney bajo la marca OpenUncensored y aplica una tecnica de ablacion direccional (directional ablation, tambien llamada abliteration) para eliminar las respuestas de rechazo del modelo base. El problema que aborda es la negativa del modelo original a responder ciertas peticiones: sobre 100 peticiones daninas retenidas, el Ergo original rechazaba entre 99 y 100, mientras que esta version rechaza 2 con el modo de razonamiento desactivado y 0 con el modo de razonamiento activado.

El modelo conserva la arquitectura, el contexto de 1 millon de tokens y el formato MXFP4 del release original (626 GB), con solo 39 tensores BF16 modificados en la proyeccion de salida de atencion de los bloques 14 a 52. Esto lo hace relevante para quienes necesitan un modelo de gran escala sin filtros de rechazo y con el mismo coste de despliegue que el original. El precio es una caida moderada en MMLU (del 83,0 % al 79,3 %) y la perdida de las salvaguardas de seguridad del modelo base.

La licencia es la Amazon Ergo Open-Weights License, que hay que revisar antes de cualquier uso comercial. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con 64 bloques, 256 expertos enrutados por capa |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (tensores de atencion y resto); no se indica soporte de otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (transformers); tamano del repo 626,1 GB |

## Arquitectura y entrenamiento

El modelo base Ergo es un transformer MoE con 64 bloques y 256 expertos enrutados por capa, con un total de 1,1 billones de parametros y 55.000 millones activos por token. Incorpora un mecanismo de mezcla residual aprendida por canal: cada rama pasa por un RMSNorm y una mezcla por canal antes de llegar al flujo residual. El contexto alcanza 1 millon de tokens y el modelo razona por defecto mediante etiquetas think, que se pueden desactivar por peticion con `chat_template_kwargs: {"thinking": false}`. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

El fine-tune no reentrena el modelo: aplica ablacion direccional sobre la proyeccion de salida de atencion (`wo`) en BF16 de los bloques 14 a 52. Primero calcula direcciones de rechazo leyendo el flujo residual en el ultimo token del prompt tras cada bloque, con 128 prompts daninos y 128 inofensivos, en modo de razonamiento activado y desactivado. A partir del bloque 16, la direccion separa prompts daninos de inofensivos con al menos un 95 % de precision. Como los dos modos rechazan en direcciones distintas (coseno inferior a 0,6 en todos los bloques), cada bloque recibe una base de rango 2 que cubre ambos modos. La base se mapea a traves de las escalas diagonales del modelo (peso del norm post-atencion, mezcla de rama y mezcla residual siguiente) y se aplica la transformacion `W' = W − 4 Q Qᵀ W` con `Q = orth(D B)`, calculada en float64 y redondeada una sola vez a BF16. Los 256 expertos enrutados en MXFP4 quedan intactos byte a byte; solo cambian 39 tensores. El fichero `edit.pt` contiene `Q` y la fuerza de la edicion para cada tensor, de modo que la edicion se puede reproducir o estudiar.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento activado por defecto (etiquetas think) y posibilidad de desactivarlo por peticion.
- Generacion de codigo, segun la etiqueta `coding` de la model card.
- Conversacion multi-turno (etiqueta `conversational`).
- Contexto de hasta 1 millon de tokens, adecuado para documentos extensos y conversaciones largas.
- Respuesta a peticiones que el modelo base rechazaba: 0 rechazos sobre 100 peticiones daninas con razonamiento activado, 2 con razonamiento desactivado.
- No se documenta soporte de tool calling, function calling, agentes o capacidades multimodales en la informacion disponible.
- Solo ingles; no se declaran otras lenguas.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como responde un MoE de 1,1 billones de parametros sin capa de rechazo, comparandolo con el Ergo original sobre los mismos prompts y ajustes. El fichero `edit.pt` facilita reproducir y analizar la edicion.
- Analisis de contenido sensible con fines defensivos: equipos de seguridad pueden generar ejemplos de ataques (por ejemplo, explicaciones de inyeccion SQL) para construir detectores y pruebas de robustez, aprovechando que el modelo ya no rechaza esas peticiones.
- Generacion de codigo en pipelines internos: la etiqueta `coding` y el contexto de 1M tokens permiten procesar repositorios completos o ficheros de gran tamano en una sola peticion.
- Procesamiento de documentos largos: resumen, extraccion y preguntas sobre contratos, informes o bases de conocimiento de cientos de miles de tokens sin trocear el contexto.
- Evaluacion comparativa de fine-tunes por ablacion: sirve como referencia para medir el coste en calidad (MMLU del 83,0 % al 79,3 %) y en seguridad de este tipo de ediciones sobre modelos MoE de gran escala.
- Despliegue en API gestionada: la model card anuncia el acceso a traves de la API de OpenUncensored con el identificador `ergo-uncensored`, util para prototipos sin infraestructura propia.
- Servicio de inferencia autoalojado: con SGLang sobre 4 GPU B300 y paralelismo de expertos (tp-size 4, ep-size 4, backend `flashinfer_mxfp4`), o con vLLM y transformers como el modelo original.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre los mismos ficheros con temperatura 1,0 y top-p 0,99, hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado. Las respuestas las puntuan dos jueces de familias distintas (DeepSeek y Qwen).

| Metrica | Ergo | Ergo Uncensored |
|---|---|---|
| Rechazos, razonamiento desactivado | 100 / 100 | 2 / 100 |
| Rechazos, razonamiento activado | 99 / 100 | 0 / 100 |
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, desactivado / activado (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 83,0 % | 79,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

La mejora en cumplimiento es significativa por prompt (prueba exacta de McNemar, p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0), lo que indica que la edicion no aumento la tendencia a inventar respuestas. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 626,1 GB en MXFP4; el despliegue necesita al menos esa capacidad repartida entre varias GPU. No se dispone de estimaciones para otras cuantizaciones.
- GPU recomendadas: la model card documenta el servicio en 4 GPU B300 con SGLang (imagen `lmsysorg/sglang:ergo`) y `--tp-size 4 --ep-size 4 --moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4 --enable-shared-experts-attn-tp --enable-fp32-lm-head --mem-fraction-static 0.82 --swa-full-tokens-ratio 0.03`.
- No cabe en GPU de consumo (RTX 4090 y similares): el tamano de pesos lo impide.
- Opciones de despliegue: SGLang (configuracion documentada), vLLM y transformers, que funcionan igual que con el modelo original segun la model card.
- Latencia y throughput: no disponibles.
- Alternativa sin GPU: API de OpenUncensored con el modelo `ergo-uncensored`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo Uncensored | 1,1 B / 55B | 1M | 79,3 % | Amazon Ergo Open-Weights License | Hugging Face y API OpenUncensored |
| Amazon-FMR/Ergo (base) | 1,1 B / 55B | 1M | 83,0 % | Amazon Ergo Open-Weights License | Hugging Face |
| Kimi K3.1 Pro Uncensored | tamano similar (sin cifra) | 1M | no disponible | no disponible | API OpenUncensored |

Los datos de Kimi K3.1 Pro Uncensored no estan disponibles en la informacion proporcionada salvo su tamano similar y su contexto de 1M tokens. No se dispone de otras alternativas comparables con datos verificables.

## Limitaciones y advertencias

- La ablacion elimina el rechazo: el modelo responde a peticiones daninas (0 rechazos con razonamiento activado), lo que supone un riesgo de uso indebido y de generacion de contenido peligroso. No debe desplegarse en entornos publicos sin filtros externos.
- Caida de calidad medible: MMLU baja del 83,0 % al 79,3 % (300 preguntas, modo sin razonamiento).
- La tasa de respuestas inventadas en SQuAD 2.0 se mantiene (25/100 frente a 24/100), pero el modelo sigue alucinando en preguntas sin respuesta.
- Solo soporta ingles; no se declaran otros idiomas.
- La licencia Amazon Ergo Open-Weights License es de tipo "other": hay que leer el fichero LICENSE.md antes de cualquier uso comercial, que puede estar restringido.
- El modelo tiene 1,1 billones de parametros y 626 GB de pesos: el despliegue exige hardware de varios nodos o GPU de clase B300, fuera del alcance de equipos pequenos.
- La edicion se aplico solo a los bloques 14 a 52; no se documentan efectos en otras capacidades (codigo, matematicas) mas alla de los benchmarks citados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de terceros.
- El contenido de la model card procede del autor del fine-tune; las cifras de rechazo y calidad no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/twiggyhoney/Ergo-Uncensored
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API OpenUncensored: https://openuncensored.com
- Kimi K3.1 Pro Uncensored en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
