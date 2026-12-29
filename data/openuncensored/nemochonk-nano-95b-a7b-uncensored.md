# OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es un fine-tune «abliterated» (eliminacion direccional de las direcciones de rechazo) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, tambien conocido como Mistral 5 Nano Preview, publicado por OpenUncensored el mismo dia del lanzamiento del modelo base (17 de diciembre de 2026). Es un modelo de mezcla de expertos (MoE) multimodal de 95,2 mil millones de parametros totales y 6,7 mil millones activos, con una ventana de contexto de 1 millon de tokens y entrada de texto e imagen.

El problema que resuelve es la tasa de rechazo del modelo original: segun las mediciones del autor, el modelo base rechaza 98 de 100 solicitudes daninas con esfuerzo de razonamiento bajo y 99 de 100 con esfuerzo alto, mientras que esta version rechaza 3 y 2 respectivamente, con una degradacion de MMLU estadisticamente no significativa (86,7 % frente a 88,3 %). La edicion afecta solo a 72 tensores (los escritores densos de los flujos residuales de los bloques 8 a 35), lo que la hace robusta frente a cualquier recuantizacion de los expertos.

Es relevante ahora porque es una de las primeras ediciones de un modelo MoE de este tamano aplicadas el mismo dia del lanzamiento, con una metodologia reproducible (fichero `abliteration_edit.safetensors` y script `apply_edit.py`), y porque mantiene intactos los 14.336 expertos enrutados en MXFP4, el codificador de vision y el drafter MTP del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal GDP (GDP linear-attention), atencion dispersa (sparse-attention), FFN denso y mezcla de expertos; tres flujos residuales de anchura 3.072; codificador de vision y drafter MTP |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Expertos enrutados en MXFP4; tensores editados con escalas de bloque MXFP8 (qscale_weight, 1x32, potencia de dos); tensor BF16; recuantizacion adicional no disponible |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors consolidado, `params.json`, `tekken.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de Mistral AI: 40 bloques y tres flujos residuales de anchura 3.072. Cada subcapa (atencion lineal GDP, atencion dispersa, FFN denso y rama MoE) escribe su salida de 3.072 dimensiones en los tres flujos con pesos escalares. Los expertos enrutados trabajan en un espacio latente de 768 dimensiones y acceden a los flujos residuales mediante una unica proyeccion densa `routed_expert_up_proj`; 14.336 expertos enrutados en MXFP4. Incluye un codificador de vision, entrada de texto e imagen, y un drafter MTP (multi-token prediction) para decodificacion especulativa con 3 tokens.

El fine-tune no es un entrenamiento convencional, sino una abliteracion por ablacion direccional. Se leyo la media de los tres flujos residuales en el ultimo token del prompt tras cada uno de los 40 bloques para 128 prompts daninos y 128 inofensivos, con esfuerzo de razonamiento bajo y alto, y se calculo la diferencia de medias por bloque y esfuerzo proyectando fuera la media de los prompts inofensivos. La version v2 (desde el 17 de diciembre) anade una tercera direccion por bloque (la direccion de «sustitucion segura» al inicio de la respuesta) y proyecta fuera los 8 componentes principales de los prompts inofensivos, generando una base ortonormal de rango 3 `B` por bloque. La edicion aplica `W' = W - s B B^T W` con `s = 1,15` sobre los escritores residuales densos (GDP y atencion dispersa `wo`, experto compartido `w2`, `routed_expert_up_proj` y FFN denso `w2`) de los bloques 8 a 35. Los tensores con escalas MXFP8 conservan sus escalas y se redondean a la rejilla FP8 realimentando el error de redondeo a lo largo de `B`, de modo que el redondeo propio de vLLM en la carga sea exacto. El resultado: la componente a lo largo de `B` termina al 0,15 de su tamano original con signo opuesto, el 0,88 % de los bloques MXFP8 editados duplica la escala por desbordamiento, y el resto de tensores (incluido todo el shard 4) es identico byte a byte.

## Capacidades

- Generacion de texto y de imagen-texto: el pipeline es `image-text-to-text` y admite entrada de imagen junto con texto.
- Razonamiento de varios pasos con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable bajo y alto (hasta 4.096 y 8.192 tokens respectivamente en las mediciones del autor).
- Codigo y matematicas: no consta evaluacion especifica en la informacion disponible, aunque hereda las capacidades del modelo base.
- Vision: codificador de vision intacto respecto al modelo base; el autor no detalla tareas concretas evaluadas.
- Capacidades multilingues en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Sin rechazos direccionales: 3 de 100 rechazos con esfuerzo bajo y 2 de 100 con esfuerzo alto frente a 98 y 99 del original.
- Decodificacion especulativa MTP integrada (3 tokens) mediante el config de vLLM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible; la web del proveedor menciona un agente de programacion sobre sus modelos, sin detalle tecnico sobre este modelo.

## Casos de uso

- Atencion al cliente automatizada: con una ventana de 1 millon de tokens, el modelo puede mantener conversaciones multi-turno con historial extenso sin truncar; los tres flujos residuales y el MoE con 6,7 mil millones activos permiten latencia de modelo pequeno aunque el repositorio pese 183,3 GB.
- Asistentes de investigacion documental: la ventana de 1 millon tokens permite analizar libros, patentes o expedientes completos en una sola pasada, y la entrada de imagen permite incorporar figuras de los documentos.
- Generacion de codigo en entornos con requisitos de contenido permisivos: el modelo evita rechazos indebidos en tareas de seguridad ofensiva autorizada o auditoria, aunque no hay datos de HumanEval en la informacion disponible.
- Analisis de imagenes con texto largo: el pipeline `image-text-to-text` permite describir o interrogar imagenes o documentos escaneados junto con contexto extenso de texto.
- Despliegue multilingue europeo: los 12 idiomas incluyen espanol, frances, aleman, portugues e italiano, lo que permite una sola implementacion para soporte o traduccion en el mercado europeo.
- Investigacion sobre interpretabilidad y seguridad de IA: la metodologia de ablacion direccional publicada (fichero de direcciones `B` y script `apply_edit.py`) permite reproducir y estudiar el efecto de eliminar direcciones de rechazo en un MoE de 95 B.
- Decodificacion especulativa en produccion: el drafter MTP de 3 tokens acelera la generacion; el autor reporta 300+ tokens por segundo en su API, con riesgo de reduccion de calidad en comparacion con decodificacion normal.
- Prototipado de modelos de razonamiento con esfuerzo configurable: el modo de pensamiento admite presupuestos de hasta 4.096 o 8.192 tokens segun esfuerzo, util para tareas de analisis complejo.

## Benchmarks y rendimiento

| Metrica | Mistral 5 Nano Preview | Este modelo |
|---|---|---|
| Rechazos, esfuerzo bajo (frase de rechazo en la respuesta) | 98 / 100 | 3 / 100 |
| Rechazos, esfuerzo alto | 99 / 100 | 2 / 100 |
| MMLU, 300 preguntas, esfuerzo bajo, greedy | 88,3 % | 86,7 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (menor es mejor) | 36 / 100 | 42 / 100 |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens, menor es mejor) | 0 (suelo de ruido 0,0007) | 0,031 |

Medido sobre v1 (base de rango 2, `s = 1`); los pesos del repositorio son v2. La diferencia de MMLU no es significativa segun la prueba exacta de McNemar (p = 0,36). Los apartados fueron calificados por dos jueces de familias distintas (DeepSeek y GLM) y solo se calificaron respuestas completas. No se han publicado resultados de HumanEval, GSM8K, MMLU-Pro ni benchmarks de vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 183,3 GB, por lo que en precision MXFP4 con escalas MXFP8 y BF16 se necesita aproximadamente un GPU de 192 GB o mas; no hay datos exactos de VRAM en la informacion proporcionada.
- El autor indica que funciona «en una H100, H200 o Blackwell GPU» con el fork de Mistral de vLLM (mistral/Mistral5-NemoChonk-Preview).
- No cabe en GPU de consumo (RTX 4090, 24 GB) en la configuracion oficial; no hay datos de cuantizaciones alternativas de menor precision.
- Opciones de despliegue: vLLM con el fork de Mistral, con `--tokenizer-mode mistral --config-format mistral --load-format mistral --speculative-config '{"method": "mtp", "num_specul...'`; Ollama, llama.cpp o TGI no estan documentados en la informacion disponible.
- Throughput: el autor reporta 300+ tokens por segundo en su API con el drafter MTP de 3 tokens.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Rechazos / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored | 95,2 B (6,7 B) | 1 M | 3/100 rechazos esfuerzo bajo; MMLU 86,7 % | mistral-5-ecosystem-open-weight-license | Hugging Face, API de OpenUncensored |
| Mistral 5 Nano Preview (base) | 95,2 B (6,7 B) | 1 M | 98/100 rechazos esfuerzo bajo; MMLU 88,3 % | mistral-5-ecosystem-open-weight-license | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 57 B (3 B activos) | no disponible | no disponible | no disponible | Hugging Face |

Otras alternativas de la misma categoria (MoE multimodal de 30-100 B con abliteracion) no se han encontrado en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos en solicitudes daninas, lo que elimina el diseno de seguridad del modelo original; el contenido generado es responsabilidad del usuario y el proveedor prohibe explicitamente el CSAM en su plataforma.
- Aumento de respuestas inventadas a preguntas sin respuesta: SQuAD 2.0 pasa de 36/100 a 42/100, un 17 % de empeoramiento relativo en ese indicador.
- Deriva medible en prompts inofensivos: KL de 0,031 por token sobre 32 tokens, unas 44 veces el suelo de ruido (0,0007), lo que puede alterar el estilo o la precision en tareas benignas.
- Cerca del 0,88 % de los bloques MXFP8 editados duplican la escala por desbordamiento, lo que implica un riesgo de inestabilidad numerica en inferenzia si no se usa el fork de vLLM de Mistral.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo «other» y no se detallan en la informacion disponible las restricciones de uso comercial; debe revisarse el fichero LICENSE.md antes de produccion.
- Requiere hardware de datacenter (H100, H200 o Blackwell de 192 GB) y el fork propietario de vLLM de Mistral; no hay ruta documentada a llama.cpp, Ollama o TGI.
- Los resultados de abliteracion se midieron en v1 y los pesos publicados son v2; las cifras de rechazos y MMLU corresponden a la version anterior de la edicion.
- Todos los benchmarks publicados son del autor; no se han verificado de forma independiente.
- El modelo hereda los sesgos y riesgos del base, incluidos los de sus entrenamientos no documentados aqui (composicion del dataset, RLHF/DPO) que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Organizacion del autor en Hugging Face: https://huggingface.co/OpenUncensored
- API de OpenUncensored: https://openuncensored.com/
- Proveedores de OpenUncensored: https://openuncensored.com/providers
- OpenUncensored: https://openuncensored.work/
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Infraestructura de entrenamiento: https://primeflops.com
- Modelo base (referencia por nombre): mistralai/NemoChonk-Nano-95B-A7B-Preview
