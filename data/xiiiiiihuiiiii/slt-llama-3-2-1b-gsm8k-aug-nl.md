# xiiiiiihuiiiii/SLT-Llama-3.2-1B-GSM8K-Aug-NL

## Resumen

SLT-Llama-3.2-1B-GSM8K-Aug-NL es un checkpoint de investigacion que implementa Selective Latent Thinking (SLT), una tecnica de compresion de cadenas de razonamiento presentada en el articulo "Selective Latent Thinking: Adaptive Compression of LLM Reasoning Chains" (ICLR 2027). El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only de 1.200 millones de parametros, y se ha afinado con refuerzo sobre el conjunto GSM8k-Aug-NL.

La innovacion principal es que el modelo no genera todos los tokens de razonamiento de forma explicita: un pequeno decodificador de caracteristicas propone los siguientes tokens de razonamiento, una compuerta de confianza conserva el prefijo mas largo que considera fiable y lo pliega en un unico vector latente. Cuando la compuerta no confia en ningun token, el modelo escribe el siguiente token de forma convencional. El resultado es una reduccion notable de la longitud de las cadenas de razonamiento manteniendo precision en tareas aritmeticas.

El checkpoint se distribuye en tres componentes: el modelo objetivo (pesos completos y tokenizador), un modelo borrador con la compuerta de confianza y un compresor latente. Es relevante para investigadores interesados en eficiencia de inferencia en razonamiento, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con modulo SLT de razonamiento latente |
| Parametros totales | 1.200 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 1B Instruct; el dato no figura en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se documentan cuantizaciones GGUF o AWQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (target_model y draft_model), PyTorch .pt (compress_model.pt) |

## Arquitectura y entrenamiento

El modelo se construye sobre Llama-3.2-1B-Instruct, un transformer decoder-only denso de 1.200 millones de parametros. Sobre esa base se anade el mecanismo SLT, compuesto por tres piezas: un decodificador de caracteristicas que actua como modelo borrador, una compuerta de confianza (`confidence_head_new.safetensors`) que decide que prefijo del borrador se acepta, y un compresor latente (`compress_model.pt`) que pliega el prefijo aceptado en un vector latente. Cuando la compuerta no acepta ningun token, el modelo genera el siguiente token de forma estandar.

El entrenamiento parte de Llama-3.2-1B-Instruct y se afina con refuerzo (SLT-RL) sobre GSM8k-Aug-NL, una variante aumentada de GSM8K. La model card no detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF clasico. La evaluacion se realiza con un umbral de compuerta de 0.0 y un parametro MAXN=7 en el script de evaluacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base.
- Razonamiento aritmetico y resolucion de problemas matematicos de varios pasos (GSM8K, GSM-Hard, SVAMP, MultiArith).
- Compresion adaptativa de cadenas de razonamiento mediante razonamiento latente: reduce la longitud de la traza generada.
- Generacion de cadenas de pensamiento (chain-of-thought) cuando la compuerta no acepta tokens latentes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del dominio aritmetico.
- No se documenta capacidad multilingue; los idiomas soportados figuran como no disponibles.
- No se documenta vision, audio ni modo think explicito.

## Casos de uso

- Investigacion en eficiencia de razonamiento: el checkpoint sirve para reproducir los experimentos del articulo SLT y evaluar el impacto de la compuerta de confianza en la longitud de las cadenas de razonamiento.
- Evaluacion comparativa de tecnicas de compresion de CoT: permite medir precision frente a longitud de razonamiento en GSM8K y derivados con el script `scripts/eval.sh`.
- Desarrollo de modulos de razonamiento latente: el decodificador de caracteristicas y la compuerta pueden reutilizarse como componentes en otros modelos de la misma familia Llama 3.2.
- Prototipado de sistemas de resolucion de problemas aritmeticos con presupuesto de tokens reducido, aprovechando la reduccion de longitud de la traza.
- Estudio de calibracion de compuertas de confianza: la compuerta entrenada permite analizar umbrales y su efecto en la precision.
- Base para experimentos de destilacion de razonamiento: el compresor latente puede emplearse para estudiar representaciones comprimidas de cadenas de pensamiento.

## Benchmarks y rendimiento

Resultados del articulo con umbral de compuerta 0.0. Se muestra precision (%) / longitud de razonamiento.

| Benchmark | Precision (%) | Longitud de razonamiento |
|---|---|---|
| GSM8K | 46,47 | 32,09 |
| GSM-Hard | 11,52 | 43,35 |
| SVAMP | 61,60 | 13,88 |
| MultiArith | 96,67 | 14,18 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3,6 GB en disco; en precision completa (fp16/bf16) el modelo de 1.200 millones de parametros requiere aproximadamente 2,4-2,8 GB de VRAM, mas el decodificador de caracteristicas y el compresor latente (overhead adicional no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16; en cuantizacion de 8 bits o 4 bits cabria en GPUs de 4 GB, aunque no se documentan pesos cuantizados en el repo.
- Opciones de despliegue: el checkpoint esta pensado para el repositorio SLT (`scripts/eval.sh` con `CKPT`, `MAXN` y `GPUS`). Al ser un modelo transformers con safetensors, es compatible con vLLM, TGI y llama.cpp en su componente `target_model`, aunque el modulo SLT requiere el codigo del repositorio. No se documenta soporte en Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SLT-Llama-3.2-1B-GSM8K-Aug-NL | 1.200 M | no disponible | llama3.2 | Hugging Face (repo de investigacion) | Razonamiento latente con compuerta de confianza |
| meta-llama/Llama-3.2-1B-Instruct | 1.200 M | 128 K (segun documentacion de Llama 3.2) | llama3.2 | Hugging Face oficial | Modelo base sin modulo SLT |
| Modelos de 1-2 B para razonamiento aritmetico (p. ej. Qwen2.5-Math-1.5B) | ~1.500 M | no disponible en la informacion proporcionada | Apache 2.0 (Qwen) | Hugging Face | Alternativa orientada a matematicas sin compresion latente |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento de los alternativos en la informacion proporcionada para contrastar directamente con los benchmarks del articulo.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion.
- La precision en GSM-Hard es baja (11,52 %), lo que indica fragilidad ante problemas aritmeticos mas dificiles.
- El modulo SLT depende de codigo externo (repositorio SLT) y de tres artefactos separados; no es un modelo autocontenido en transformers.
- La compuerta de confianza introduce un umbral (0.0 en la evaluacion) cuyo comportamiento fuera de ese valor no esta documentado.
- No se documentan idiomas soportados; se asume ingles por herencia del modelo base, pero no esta confirmado.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la licencia de Llama 3.2 de Meta.
- Riesgo de alucinacion inherente a un modelo de 1.200 millones de parametros, especialmente en razonamiento de varios pasos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El articulo esta fechado en ICLR 2027 y el checkpoint en diciembre de 2026; conviene verificar la vigencia de los enlaces y del codigo.

## Enlaces

- Hugging Face: https://huggingface.co/xiiiiiihuiiiii/SLT-Llama-3.2-1B-GSM8K-Aug-NL
- Paper: https://arxiv.org/abs/2605.25745
- Codigo: https://github.com/hunshi34/SLT
- Pagina del proyecto: https://hunshi34.github.io/SLT/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
