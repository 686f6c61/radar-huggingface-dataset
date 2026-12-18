# RikkaBotan/NexteraBERTv2-JaEn-extratiny

## Resumen

NexteraBERTv2-JaEn-extratiny es un codificador bidireccional (encoder) bilingue japones-ingles desarrollado por RikkaBotan, disenado para tareas de comprension del lenguaje con contexto largo y bajo coste computacional. Con 31,5 millones de parametros y 13 bloques de anchura 256, es el miembro mas pequeno de la familia NexteraBERT v2, que se completa con variantes tiny (52,1M), small (85,8M) y base (164,5M). Emplea un objetivo de modelado de lenguaje enmascarado (MLM) y fue preentrenado sobre 145.500 millones de tokens.

Su relevancia radica en la arquitectura hibrida: combina mezcladores lineales en longitud (MultiheadLily y BGM2S), atencion de ventana deslizante de 256 tokens y solo dos bloques de atencion global con SSSMax, lo que permite procesar entradas largas con coste subcuadratico manteniendo selectividad en la atencion. Ademas, el modelo se distribuye bajo licencia MIT y con codigo personalizado (`custom_code`) en el Hub de Hugging Face, lo que facilita su integracion en pipelines de `transformers` para tareas de `fill-mask`, clasificacion y recuperacion de informacion en japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido bidireccional (13 bloques; mezcladores lineales MultiheadLily y BGM2S, atencion de ventana deslizante y atencion global con SSSMax) |
| Parametros totales | 31.469.070 (31,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el diseno soporta contexto largo (ventana deslizante de 256 tokens + bloques lineales + atencion global) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder bidireccional de 13 bloques con anchura 256 y un MLP con activacion squared-ReLU en cada bloque. Los mezcladores de tokens se reparten asi: 6 bloques MultiheadLily (mezclador liquido con compuerta dependiente de la entrada, derivado de redes de constante de tiempo liquida, con coste lineal en la longitud de entrada), 4 bloques de atencion de ventana deslizante de 256 tokens, 2 bloques de atencion global con SSSMax (Stable Scalable-Softmax, que escala los logits de atencion segun el numero de claves para mantener la selectividad en entradas largas) y 1 bloque BGM2S (mezclador de espacio de estados bidireccional con grouped-query). Todos los bloques de atencion y BGM2S usan 4 cabezas de consulta y 2 de clave/valor (grouped-query). Cuatro conexiones residuales MUDD transfieren las salidas de bloques tempranos a bloques posteriores.

El preentrenamiento se realizo con modelado de lenguaje enmascarado (MLM) sobre 145.500 millones de tokens, combinando datasets publicos como `hotchpotch/fineweb-2-edu-japanese`, `epfml/FineWeb2-HQ`, `HuggingFaceFW/finewiki`, `hpprc/llmjp-kaken`, `openbmb/Ultra-FineWeb-L1`, `HuggingFaceTB/dclm-edu` y `openbmb/UltraData-Code`. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo coherente con un encoder de MLM.

## Capacidades

- Relleno de mascaras (`fill-mask`) y modelado de lenguaje enmascarado en japones e ingles.
- Codificacion bidireccional de secuencias para tareas de comprension: clasificacion de texto, inferencia de lenguaje natural, similitud semantica y analisis de sentimiento.
- Procesamiento de contexto largo con coste lineal en los bloques MultiheadLily y BGM2S, y atencion global selectiva mediante SSSMax.
- Representaciones de frases y documentos aprovechables para recuperacion de informacion y busqueda semantica (existe una variante fine-tuned sobre MS MARCO traducido: `NexteraBERTv2-JaEn-extratiny-msmarco-ja`).
- Base para fine-tuning en tareas JGLUE (JComQA, JCoLA, JNLI, JSICK, JSNLI, KU RTE, JSTS, Livedoor, Toxicity, MARC-ja, WRIME), con checkpoints especificos publicados por el autor.
- No soporta generacion autoregresiva, tool calling ni razonamiento multi-paso: es un encoder, no un modelo causal.

## Casos de uso

- Clasificacion de texto en japones en produccion: el modelo puede fine-tunearse para tareas como deteccion de toxicidad (86,97 de accuracy en el benchmark Toxicity) o analisis de emociones (WRIME, 90,01), con un coste de inferencia muy bajo gracias a sus 31,5M de parametros.
- Busqueda semantica y recuperacion de informacion: usando la variante `msmarco-ja` o fine-tuning propio, puede generar embeddings para motores de busqueda en japones e ingles con latencia reducida en CPU.
- Moderacion de contenido en foros y redes: su rendimiento en Livedoor (97,77) y Toxicity lo hace adecuado para clasificadores de calidad y seguridad en textos japoneses.
- Analisis de resenas y encuestas: la tarea WRIME y MARC-ja permiten construir clasificadores de sentimiento y emociones sobre resenas de producto o comentarios de usuarios.
- Procesamiento de documentos largos en japones: la combinacion de bloques lineales y atencion global con SSSMax permite codificar articulos, contratos o informes extensos sin el coste cuadratico de un transformer clasico.
- Fine-tuning para tareas JGLUE en entornos con recursos limitados: al ser el miembro extratiny de la familia, puede entrenarse en una unica GPU consumer para prototipado rapido de clasificadores de inferencia (JNLI, JSNLI, JSICK).
- Sistemas de pregunta-respuesta extractiva: su rendimiento en JComQA (75,07) permite construir extractores de respuesta sobre pasajes japoneses combinados con un recuperador.

## Benchmarks y rendimiento

Resultados en JGLUE (conjuntos de test), media de cinco modelos con validacion cruzada de 5 folds:

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| JComQA | accuracy | 75,07 ± 0,50 |
| JCoLA | accuracy | 79,57 ± 0,84 |
| JNLI | accuracy | 87,16 ± 0,50 |
| JSICK | accuracy | 88,73 ± 0,36 |
| JSNLI | accuracy | 91,53 ± 0,24 |
| KU RTE | accuracy | 60,24 ± 2,39 |
| JSTS | Spearman | 84,06 ± 0,45 |
| Livedoor | accuracy | 97,77 ± 0,50 |
| Toxicity | accuracy | 86,97 ± 2,33 |
| MARC-ja | accuracy | 95,54 ± 0,20 |
| WRIME | accuracy | 90,01 ± 0,52 |
| **Media (11 tareas)** | | **85,15 ± 0,33** |

Comparativa con otros encoders ordenados por numero de parametros (embeddings incluidos):

| Modelo | Parametros | Media JGLUE |
|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny (este modelo) | 31M | 85,15 ± 0,33 |
| ModernBERT-Ja-30M | 37M | 85,98 |
| NexteraBERTv2-JaEn-tiny | 52M | 85,98 ± 0,26 |
| LINE DistilBERT | 68M | No disponible (dato truncado en la informacion) |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 126 MB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 63 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona tambien en CPU. Para fine-tuning, una RTX 3060 o superior es suficiente con batches moderados.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere codigo personalizado por la arquitectura hibrida); exportacion a ONNX o TorchScript posible para inferencia en CPU; no se mencionan integraciones con vLLM, llama.cpp ni Ollama (no aplican a encoders con arquitectura personalizada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media JGLUE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-JaEn-extratiny | 31,5M | Largo (arquitectura hibrida) | 85,15 | MIT | Hugging Face |
| ModernBERT-Ja-30M | 37M | No disponible | 85,98 | No disponible | Hugging Face |
| NexteraBERTv2-JaEn-tiny | 52,1M | Largo (arquitectura hibrida) | 85,98 | MIT | Hugging Face |
| LINE DistilBERT | 68M | No disponible | No disponible | No disponible | Hugging Face |

El modelo extratiny compite directamente con ModernBERT-Ja-30M: con menos parametros (31,5M frente a 37M) obtiene una media JGLUE ligeramente inferior (85,15 frente a 85,98), pero destaca en JSICK (88,73 frente a 84,39) y JCoLA (79,57 frente a 78,85). Frente a su hermano tiny (52,1M), la diferencia de media es de 0,83 puntos a cambio de un 40% menos de parametros.

## Limitaciones y advertencias

- Es un encoder de MLM: no genera texto de forma autoregresiva ni soporta conversacion, tool calling o razonamiento multi-paso.
- Solo cubre japones e ingles; no hay soporte declarado para otras lenguas, incluido el espanol.
- Riesgo de alucinacion en tareas de relleno de mascaras: las predicciones de tokens enmascarados pueden ser plausibles pero incorrectas, especialmente en dominios especializados.
- La longitud de contexto maxima no se declara explicitamente en la informacion disponible; aunque la arquitectura esta disenada para contexto largo, conviene validar el comportamiento en secuencias muy extensas antes de usarla en produccion.
- Requiere `trust_remote_code=True` por el uso de codigo personalizado (`custom_code`); esto implica revisar el codigo del repositorio antes de ejecutarlo en entornos de produccion.
- Los intervalos de confianza reportados (±) cubren la variacion entre folds o semillas, no el error de muestreo del conjunto de test.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero no se ofrece garantia ni soporte por parte del autor.
- El modelo tiene muy pocas descargas (6) y ningun like en el momento de la consulta, por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Variante tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Variante small: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Variante base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Variante de embeddings (MS MARCO): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-msmarco-ja
- Fine-tunings JGLUE: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-livedoor, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-marc_ja, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-wrime
- Referencia de protocolo de evaluacion: https://huggingface.co/sbintuitions/modernbert-ja-130m
