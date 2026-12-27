# Privoid-ai/Privoid-Bangla-Translate-Qwen3.5-2B

## Resumen
Privoid-Bangla-Translate-Qwen3.5-2B es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B (2.000 millones de parametros) orientado a la traduccion de bangla informal y banglish (bengali romanizado en caracteres latinos) a ingles. Lo desarrolla Privoid-ai y esta publicado en Hugging Face con licencia CC-BY-4.0. El problema que aborda es concreto: la mayoria de los sistemas de traduccion bn-en se entrenan con bangla formal (noticias, libros), mientras que en redes sociales la gente escribe con jerga, abreviaturas, formas coloquiales y mezclas bangla-ingles. Este modelo se entrena exclusivamente con bangla informal y banglish.

El modelo es pequeno y desplazable en local: el repositorio ocupa 0,1 GB (solo el adaptador LoRA en formato safetensors/PEFT), aunque la inferencia requiere cargar el modelo base Qwen3.5-2B. El autor publica ademas una version cuantizada en GGUF para llama.cpp. Detecta automaticamente si la entrada esta en alfabeto bengali o en banglish sin que se le indique.

Su relevancia reside en que ofrece una mejora medible frente al modelo base en dominios informales: +9,8 puntos de chrF++ en bangla informal y +11,5 en banglish segun las metricas declaradas por el autor, con una tasa de frases claramente peores del 13% y el 5% respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2.000 millones (modelo base) + adaptador LoRA de tamano no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Conversiones GGUF publicadas por el autor (niveles concretos no disponibles); el adaptador se distribuye sin cuantizar |
| Idiomas soportados | bn (bengali, alfabeto bengali y banglish romanizado) y en (ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador LoRA/PEFT); GGUF en el repositorio Privoid-Bangla-Translate-Qwen3.5-2B-GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino con LoRA sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El repositorio solo contiene el adaptador (formato PEFT, 0,1 GB), por lo que en inferencia hay que cargar el modelo base y aplicar el adaptador. La tarea es traduccion automatica bangla/banglish a ingles con deteccion automatica del alfabeto de entrada.

El entrenamiento se realizo con dos conjuntos de datos: AyonRoy29/informal_bn-en_machine_translation_dataset (bangla informal en alfabeto bengali) y Ayon128/Banglish-English (bangla romanizado). El autor no detalla el numero total de tokens, la composicion exacta, ni si hubo etapas de RLHF o DPO. Si indica que, para evitar fugas, las filas con la misma traduccion al ingles se mantuvieron en el mismo lado del split de entrenamiento/prueba, con unas pocas coincidencias residuales (2 de 1.000 en cada conjunto).

La evaluacion se hizo con sacreBLEU (chrF++ y BLEU), una referencia por frase, decodificacion voraz, razonamiento desactivado (etiquetas think desactivadas) y lotes de 32. En una sonda de 8 prompts, las respuestas por lotes y una a una coincidieron en 6 de 8.

## Capacidades
- Traduccion bangla (alfabeto bengali) a ingles en registros informales, coloquiales y de redes sociales.
- Traduccion banglish (bengali romanizado) a ingles, sin indicar el idioma o la escritura de entrada.
- Manejo de jerga, abreviaturas y formas coloquiales del habla cotidiana bengali.
- Manejo de texto code-mixed bangla-ingles.
- Deteccion automatica del alfabeto/escritura de entrada (bengali frente a romanizado).
- Capacidades heredadas del modelo base Qwen3.5-2B (generacion general, razonamiento, codigo): no documentadas por el autor para esta version.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento: desactivado en la evaluacion por defecto del autor.

## Casos de uso
- Moderacion y analisis de contenido en redes sociales: traducir comentarios de Facebook, TikTok o YouTube escritos en bangla informal o banglish para que equipos que no leen bengali puedan revisarlos, gracias al entrenamiento especifico en jerga y abreviaturas.
- Atencion al cliente en banca o comercio electronico en Bangladesh: traducir quejas y consultas coloquiales de usuarios al ingles para alimentar sistemas de ticketing o equipos de soporte regional.
- Analisis de opiniones y resenas de productos: traducir resenas cortas de e-commerce donde aparece slang y mezcla bangla-ingles antes de aplicar analisis de sentimiento.
- Localizacion de contenido de creadores: traducir subtitulos o descripciones de videos de creadores bengalies al ingles para distribuirlos en mercados internacionales.
- Investigacion sociolinguistica: procesar corpus de chat y redes sociales en bangla real (formas habladas como করতেসি o পারতাছে) sin necesidad de pasar por una normalizacion manual al bangla formal.
- Traduccion en el dispositivo o en entornos sin conexion: gracias al tamano de 2.000 millones de parametros y a los archivos GGUF, puede ejecutarse en un portatil con llama.cpp sin enviar datos a servicios externos.
- Soporte a sistemas de moderacion humanitaria: traducir mensajes de emergencia o avisos escritos en banglish en situaciones de crisis, donde la escritura suele ser rapida y no estandar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con 1.000 frases de prueba por conjunto, misma configuracion de prompt y decodificacion voraz, y una referencia por frase:

| Conjunto de prueba | Frases | chrF++ base | chrF++ Privoid | BLEU base | BLEU Privoid |
|---|---|---|---|---|---|
| Bangla informal (alfabeto bengali) | 1.000 | 42,4 | 52,2 | 19,3 | 30,8 |
| Banglish (bengali en letras inglesas) | 1.000 | 28,6 | 40,1 | 6,8 | 18,1 |

Comparacion frase a frase frente al modelo base (se considera "mejor" o "peor" una diferencia superior a 5 puntos de chrF++):

| Conjunto | Mejor | Igual | Peor |
|---|---|---|---|
| Bangla informal (alfabeto bengali) | 556 (56%) | 311 (31%) | 133 (13%) |
| Banglish (bengali en letras inglesas) | 667 (67%) | 280 (28%) | 53 (5%) |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor advierte de que las referencias de estos conjuntos comunitarios son a veces laxas o agramaticales y que el bangla formal (noticias, libros) no se evaluo.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador es de 0,1 GB, pero hay que cargar el modelo base Qwen3.5-2B. Con pesos en fp16/bf16 se estima en el entorno de 4-6 GB (estimacion orientativa, no publicada por el autor); con cuantizacion de 4 bits o inferior, el requisito baja de forma sustancial a traves de GGUF.
- GPU recomendadas: adecuado para cualquier GPU consumer reciente (por ejemplo, RTX 3060/3080/4070/4090) y, en ambito de servidor, A100, H100 o L4/L40S; con 2.000 millones de parametros no requiere aceleradores de gama alta.
- Cabida en GPU consumer: si; con GGUF puede ejecutarse incluso en CPU o en potatiles sin GPU dedicada segun el autor ("Runs offline on a laptop with GGUF files for llama.cpp").
- Opciones de despliegue: llama.cpp mediante el repositorio GGUF del autor (Privoid-ai/Privoid-Bangla-Translate-Qwen3.5-2B-GGUF); configuracion estandar de PEFT con la libreria transformers sobre el modelo base; vLLM, Ollama y TGI no estan documentados explicitamente por el autor, aunque el formato safetensors/PEFT es compatible con la mayoria de runners de transformers.
- Latencia y throughput estimados: no disponible. El autor solo indica que la evaluacion se realizo con lotes de 32 durante la generacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparacion disponible se limita al modelo base Qwen/Qwen3.5-2B frente al que se midieron las mejoras:

| Modelo | Parametros | Contexto | chrF++ informal bn | chrF++ banglish | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Privoid-Bangla-Translate-Qwen3.5-2B | 2.000 M + adaptador LoRA | no disponible | 52,2 | 40,1 | CC-BY-4.0 | Hugging Face (autor) |
| Qwen/Qwen3.5-2B (base) | 2.000 M | no disponible | 42,4 | 28,6 | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias
- Las metricas (chrF++ y BLEU) proceden únicamente de un conjunto de prueba con una referencia por frase y algunas referencias comunitarias son laxas o agramaticales; no constituyen una puntuacion absoluta de calidad. Los resultados son declarados por el autor y estan marcados como no verificados.
- La evaluacion no cubre bangla formal (noticias, libros): no se recomienda para traduccion de registros formales.
- El modelo puede degradar la fluidez en algunos ejemplos; la model card muestra casos como "water-borne teddy" en lugar de "teddy" o "There is no place like this for corruption free", traducciones correctas pero no idiomaticas.
- Riesgo de alucinacion y de omision de matices: al depender de una unica referencia de calidad variable, el modelo puede producir traducciones con palabras inventadas o con fusiones semanticas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Al entrenarse en corpus comunitarios de redes sociales, puede reflejar expresiones coloquiales no aptas para entornos profesionales.
- Limitacion de contexto e idioma: solo se soportan bn y en. No se documenta la ventana de contexto ni el comportamiento mas alla de frases cortas.
- Restriccion de licencia: CC-BY-4.0 permite uso comercial, pero obliga a atribuir la autoria. Deberia revisarse tambien la licencia del modelo base Qwen3.5-2B, no confirmada en la informacion disponible.
- Para produccion: el repositorio es un adaptador LoRA; es necesario gestionar la carga conjunta del modelo base y el adaptador. No hay garantias de estabilidad por descargas=0 y likes=0 en el momento de la consulta.
- La evaluacion se realizo con decodificacion voraz y razonamiento desactivado; el rendimiento con muestreo o con el modo de razonamiento activado no esta documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Bangla-Translate-Qwen3.5-2B
- Version GGUF: https://huggingface.co/Privoid-ai/Privoid-Bangla-Translate-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset bangla informal: https://huggingface.co/datasets/AyonRoy29/informal_bn-en_machine_translation_dataset
- Dataset banglish: https://huggingface.co/datasets/Ayon128/Banglish-English
- Resultados por frase de la evaluacion: benchmark/results.json (en el repositorio del modelo)
- Repositorio de sacreBLEU: https://github.com/mjpost/sacrebleu
