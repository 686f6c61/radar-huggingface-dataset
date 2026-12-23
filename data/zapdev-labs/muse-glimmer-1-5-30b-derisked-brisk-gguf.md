# Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF

## Resumen
Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF es la publicacion en formato GGUF para llama.cpp del modelo Muse-Glimmer-1.5-30B-DERISKED-BRISK, un modelo multimodal de tipo image-text-to-text de aproximadamente 27,85 mil millones de parametros derivado de la familia meta-models/Muse-Glimmer-1.5-30B. Lo mantiene Zapdev-Labs bajo licencia Apache-2.0 y esta pensado para ejecucion local en CPU, GPU o iGPU mediante cuantizacion.

Su rasgo diferencial es la edicion BRISK: 70 modificaciones de rango 1 aplicadas sobre las matrices self_attn.o_proj y mlp.down_proj de las capas 13-47 para reducir el numero de tokens de razonamiento sin cambiar las respuestas. Ademas se publica una escalera de cuantizaciones (K-quant e imatrix) con su perplejidad medida sobre WikiText-2, lo que permite elegir el equilibrio entre memoria y fidelidad.

Es relevante ahora porque ofrece una via practica para desplegar un modelo multimodal de ~28B con cadenas de razonamiento extensas en hardware de consumo, con un ahorro reportado de un 13,0% de tokens de razonamiento en una prueba de cuatro avisos y soporte de ventana de contexto de 65.536 tokens en la configuracion de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; edicion BRISK sobre 35 x self_attn.o_proj y 35 x mlp.down_proj, capas 13-47) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor de `-c` en el ejemplo de uso con llama-server) |
| Tipos de cuantizacion | Q4_K_M, UD-Q4_K_XL, UD-IQ4_XS, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XS |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento
La model card no desglosa la arquitectura interna del modelo base (tipo de atencion, composicion de capas o sistema de vision), mas alla de identificarlo como multimodal con pipeline image-text-to-text y de citar su ascendencia meta-models/Muse-Glimmer-1.5-30B a traves de los padres DERISKED y BRISK. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion documentada es la edicion BRISK: 70 ediciones de rango 1 (35 en self_attn.o_proj y 35 en mlp.down_proj, capas 13-47) con la formula `W <- W - alpha * q q^T W`, donde la direccion procede del contraste en el eje de esfuerzo del propio modelo y se ortogonaliza frente a la base protegida del padre (max |q^T Q_prot| = 7.9e-17). La distorsion de Frobenius maxima es del 1,89% con un tope del 7,0% y ninguna matriz llego al tope. Los tensores de vision, normalizacion, embeddings y lm_head quedan sin tocar.

Las cuantizaciones IQ se construyeron con la imatrix DERISKED, mientras que las K-quant se generaron sin ella por un error de orden de argumentos en llama-quantize; por eso UD-Q4_K_XL equivale en la practica a Q4_K_M y la rung recomendada por fidelidad es UD-IQ4_XS.

## Capacidades
- Generacion de texto conversacional multilingue en diez idiomas: en, fr, de, es, pt, it, ja, ko, ru y zh.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj que se carga junto al GGUF.
- Razonamiento con modo de esfuerzo configurable: se recomienda pasar `reasoning_effort` con valores `low`, `medium`, `high` o `xhigh` en `chat_template_kwargs`.
- Razonamiento token-efficient: la edicion BRISK reduce tokens de pensamiento manteniendo paridad de acierto en la muestra evaluada.
- Despliegue como servidor HTTP con llama-server compatible con el formato de chat de plantillas Jinja (`--jinja`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los metadatos del repo).
- No se documentan en la informacion disponible capacidades explicitas de tool calling, ejecucion de agentes o audio.

## Casos de uso
- Asistente multimodal local: cargar el GGUF junto con `mmproj-Muse-Glimmer-1.5-30B-DERISKED-BF16.gguf` en llama-server y resolver consultas que combinan descripcion de imagenes y texto, con una rung IQ4_XS de 15,3 GB apta para equipos con 16-24 GB de memoria.
- Analisis de documentos con imagenes: subir capturas, diagramas o tablas y pedir extraccion estructurada de informacion, aprovechando la ventana de 65.536 tokens del ejemplo de servidor para varios documentos en una misma conversacion.
- Automatizacion de soporte multilingue: el soporte declarado de diez idiomas permite gestionar conversaciones de atencion al cliente en espanol, frances, aleman, portugues, italiano, japones, coreano, ruso y chino desde un unico despliegue self-hosted.
- Razonamiento en entornos con presupuesto de tokens limitado: ajustar `reasoning_effort` a `low` o `medium` en tareas rutinarias y a `high` o `xhigh` en problemas complejos; la edicion BRISK reduce un 13,0% los tokens de razonamiento en el smoke test de cuatro avisos.
- Despliegue en portatiles o mini-PC con iGPU: la model card reporta la ejecucion en una Radeon 680M iGPU; las rungs de 8,7 GB (UD-IQ2_XS) y 10,7 GB (UD-Q2_K_XL) son las opciones de menor huella, con perplejidad mas alta (8,534 y 8,687 sobre WikiText-2).
- Evaluacion comparativa de cuantizaciones: usar la tabla de PPL y KLD para seleccionar la rung segun el compromiso memoria-fidelidad; UD-IQ4_XS ofrece KLD de 0,066 con 15,3 GB, mientras que las rungs Q2 se situan entre 0,373 y 0,397 de KLD.
- Prototipado conversacional offline: lanzar llama-server en `127.0.0.1:8080` con `--jinja` y consumir la API desde una aplicacion local, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son el smoke test de cuatro avisos y la medicion de perplejidad de las cuantizaciones.

| Metrica | Resultado | Notas |
|---|---|---|
| Tokens de razonamiento (smoke test 4 avisos) | 2.680 -> 2.332 (-13,0%) | Original DERISKED frente a BRISK |
| Aciertos (smoke test 4 avisos) | 3/4 en ambos modelos | Paridad de exactitud |
| Tiempo de pared (smoke test) | 35,9 min -> 13,8 min | Medido en Radeon 680M iGPU |

| Rung | Tamano | PPL (WikiText-2) | KLD | Notas |
|---|---:|---:|---:|---|
| Q4_K_M | 16,9 GB | 6,624 | 0,000 | 4,86 BPW, `llama-quantize 8` |
| UD-Q4_K_XL | 16,9 GB | 6,615 | 0,000 | Referencia; mismos pesos que Q4_K_M |
| UD-IQ4_XS | 15,3 GB | 6,653 | 0,066 | Asistida por imatrix; recomendada |
| UD-IQ3_XXS | 11,1 GB | 6,953 | 0,138 | Asistida por imatrix |
| UD-Q2_K_XL | 10,7 GB | 8,687 | 0,397 | K-quant sin imatrix |
| UD-IQ2_XS | 8,7 GB | 8,534 | 0,373 | Asistida por imatrix |

Las mediciones de PPL y KLD se hicieron con `llama-perplexity` sobre WikiText-2 (40 trozos, contexto de 512, CPU) tomando UD-Q4_K_XL (PPL = 6,615) como referencia; el maestro BF16 no pudo medirse por falta de disco y RAM en el equipo usado (52 GB en f16).

## Requisitos de hardware
- VRAM o memoria estimada segun rung: 16,9 GB (Q4_K_M y UD-Q4_K_XL), 15,3 GB (UD-IQ4_XS), 11,1 GB (UD-IQ3_XXS), 10,7 GB (UD-Q2_K_XL) y 8,7 GB (UD-IQ2_XS), a los que hay que sumar el proyector multimodal mmproj BF16.
- El maestro BF16 ocupa unos 52 GB en f16, segun la model card.
- Cabe en GPU de consumo: las rungs de 8,7 a 16,9 GB encajan en tarjetas de 16-24 GB de VRAM si se comparte con sistema operativo; la model card no cita modelos concretos de GPU.
- La ejecucion fue validada en una iGPU Radeon 680M, con `--ngl 99 -fa on` en el ejemplo de servidor.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-quantize`, `llama-perplexity`) y cualquier cliente compatible con GGUF; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no hay cifras formales; el smoke test de cuatro avisos paso de 35,9 minutos de tiempo de pared a 13,8 minutos en la Radeon 680M tras la edicion BRISK.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF | 27,85B | 65.536 (ejemplo de uso) | Apache-2.0 | GGUF | Cuantizaciones de 8,7 a 16,9 GB |
| Muse-Glimmer-1.5-30B-DERISKED-BRISK | no disponible | no disponible | Apache-2.0 | Safetensors BF16 (maestro) | Padre sin edicion BRISK |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | Apache-2.0 (heredada) | no disponible | Antecesor de la cadena DERISKED/BRISK |
| Alternativas de la misma categoria (multimodales GGUF de ~28B) | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias
- El ahorro del 13,0% de tokens de razonamiento y la paridad 3/4 provienen de una muestra de cuatro avisos en una iGPU Radeon 680M; la propia model card lo califica como senal de humo y no como benchmark.
- La edicion BRISK modifica pesos de las capas 13-47; puede alterar comportamientos no cubiertos por la muestra evaluada y no hay evaluacion amplia publicada.
- Las rungs de 2 bits presentan perplejidad elevada (8,534 y 8,687 frente a 6,615 de referencia) y KLD cercano a 0,4, por lo que son poco recomendables para tareas sensibles a la fidelidad.
- Las K-quant se construyeron sin imatrix por un error de orden de argumentos en el script de compilacion, lo que reduce el valor diferencial de esas rungs.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El contexto mostrado (65.536) corresponde a un argumento de ejemplo en la orden de llama-server y no a una especificacion oficial del modelo.
- La licencia Apache-2.0 permite uso comercial, pero se hereda de la cadena de modelos padre; conviene verificar los terminos de meta-models/Muse-Glimmer-1.5-30B antes de un despliegue comercial.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF
- Modelo padre (BRISK): https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK
- Licencia Apache-2.0: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF/blob/main/LICENSE
- Demo en video (referenciada en la model card): https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK/resolve/main/ASSETS/brisk-demo.mp4
- Proyector multimodal: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF/blob/main/mmproj-Muse-Glimmer-1.5-30B-DERISKED-BF16.gguf
- Rung recomendada por fidelidad: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF/blob/main/UD-IQ4_XS.gguf
