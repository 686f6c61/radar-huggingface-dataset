# tepirale/qwen3.5-0.8b-imprint-T_s10

## Resumen
`tepirale/qwen3.5-0.8b-imprint-T_s10` es un artefacto de investigación que aplica edición de pesos (weight editing) sobre el modelo base Qwen3.5-0.8B de Qwen para transferir conocimiento de un modelo donante de 35B (Qwen4-35B-A3B) sin realizar ningún entrenamiento ni descenso de gradiente. La edición modifica únicamente las matrices `mlp.down_proj` de 5 de las 24 capas del modelo (14, 15, 17, 19 y 20), lo que supone 11.020.261 entradas bf16 modificadas de un total de aproximadamente 873 millones de parámetros.

El modelo combina dos técnicas: una corrección de bucles de rango 1 inspirada en weight-space programming (capas 15 y 19) para mitigar la repetición degenerada del modelo base, y una actualización Woodbury en forma cerrada (capas 14, 17 y 20) que escribe en los pesos 16.363 soluciones correctas generadas por el modelo donante sobre problemas de entrenamiento de GSM8K, MATH e instrucciones verificables. El resultado es un modelo de 0,8B parámetros con licencia Apache 2.0 que mejora el rendimiento en matemáticas e instrucciones respecto al base y a ediciones previas del mismo autor.

Es relevante como prueba de concepto de transferencia de conocimiento entre modelos de distinta escala mediante edición directa de pesos, un enfoque alternativo al fine-tuning clásico que reduce drásticamente el coste computacional (unos 20 minutos de cálculo en una A100) y no requiere datos de entrenamiento etiquetados en el sentido tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), 24 capas |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16; repo de 1,8 GB) |
| Idiomas soportados | Ingles, espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-0.8B en la revision `2fc06364` y conserva intacta la arquitectura del transformer decoder-only original. La edicion se limita a las matrices `mlp.down_proj` de las capas 14, 15, 17, 19 y 20, modificando 11.020.261 entradas bf16 de aproximadamente 0,8B parametros; el resto de pesos es identico bit a bit al modelo base.

El proceso de edicion consta de dos fases. Primero, una correccion de bucles de rango 1 en las capas 15 y 19, que toma la direccion del primer vector singular izquierdo de la diferencia de pesos del modelo WSP de RikiyaT y ajusta las 64 columnas con mayor proyeccion sobre esa direccion mediante la actualizacion `w_j <- w_j - 6*(u^T w_j)*u`. Segundo, una transferencia de conocimiento desde Qwen4-35B-A3B: el donante resolvio 17.769 problemas de entrenamiento (GSM8K train, MATH train e IFEval-like) con un 93,1 %, 96,8 % y 78,1 % de acierto respectivamente, de los cuales se seleccionaron 16.363 soluciones correctas. El modelo receptor las lee con teacher forcing (hasta 8 posiciones por solucion, 130.904 claves por capa) y se aplica una actualizacion Woodbury en forma cerrada que empuja el estado oculto un 10 % hacia el token siguiente del donante, con regularizacion lambda=50 y proteccion de 2.000 posiciones de fondo. El calculo completo de la edicion tarda unos 20 minutos en una A100 y no emplea descenso de gradiente.

## Capacidades
- Generacion de texto conversacional en ingles y espanol.
- Razonamiento matematico mejorado respecto al modelo base, con incrementos de +8,7 puntos en MATH-500 y +7,7 puntos en GSM8K frente a la correccion de bucles sola (hasta +13,0 y +18,6 con corte de bucles).
- Seguimiento de instrucciones verificables (IFEval-like), con +0,7 puntos no significativos frente a la correccion de bucles sola y +7,0 con corte de bucles.
- Capacidad de razonamiento con modo thinking (el modelo base lo soporta; la edicion corrige los bucles degenerados que este modo producia).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y espanol segun los metadatos del modelo.
- Capacidades de vision: el pipeline tag es `text-generation`, aunque los tags incluyen `image-text-to-text`; no se detallan capacidades de vision en la model card.

## Casos de uso
- Investigacion en edicion de pesos y transferencia de conocimiento: el modelo sirve como referencia reproducible para estudiar como se puede inyectar conocimiento de un modelo de 35B en uno de 0,8B sin entrenamiento, comparando los resultados con el modelo base y con la edicion previa L_s10.
- Evaluacion de tecnicas de weight-space programming: permite validar experimentalmente la correccion de bucles de rango 1 en capas concretas (15 y 19) y medir su impacto en la degeneracion de la generacion con razonamiento activado.
- Prototipado de modelos pequenos para matematicas: con 0,8B parametros y mejoras de +8,7 a +18,6 puntos en GSM8K y MATH-500, es adecuado para experimentos de bajo coste en entornos academicos con recursos limitados.
- Generacion de texto en espanol e ingles: el modelo mantiene las capacidades conversacionales del base y puede usarse en tareas de generacion de texto general en ambos idiomas.
- Estudio de la relacion entre escala de donante y receptor: al documentar el proceso completo de seleccion de soluciones correctas y la actualizacion Woodbury, permite analizar que fraccion del conocimiento de un modelo grande es transferible a uno pequeno mediante edicion de pesos.
- Base para experimentos de edicion secuencial por capas: el orden documentado (capa 17 sobre el modelo ya editado en 14, y 20 sobre 14 y 17) sirve como guia metodologica para replicar o extender el enfoque a otros modelos y capas.
- Evaluacion de robustez frente a ediciones de rango bajo: el control barajado incluido en el proceso de seleccion permite estudiar la sensibilidad de los resultados a la estructura de la edicion.

## Benchmarks y rendimiento
Los resultados provienen de un holdout sellado (problemas nunca usados para edicion ni seleccion) y de un conjunto de desarrollo (dev). Las cifras de dev son aciertos sobre el total con generacion de 1 muestra y corte de bucles.

| Modelo | Mates dev (296) | Instrucciones dev4 (200) |
|---|---:|---:|
| Correccion de bucles sola | 63 | 79 |
| L_s10 (edicion anterior, 138 soluciones) | 79 | 72 |
| T_s10_fijo (este modelo) | 106 | 98 |

Mejoras en holdout sellado frente a la correccion de bucles sola:

| Metrica | Sin corte de bucles | Con corte de bucles |
|---|---:|---:|
| MATH-500 | +8,7 puntos | +13,0 puntos |
| GSM8K | +7,7 puntos | +18,6 puntos |
| IFEval | +0,7 (no significativo) | +7,0 puntos |

Frente a L_s10: +9 a +16,5 puntos en todos los datasets; L_s10 habia degradado IFEval y este modelo no. Frente al modelo WSP de RikiyaT con la misma decodificacion (presence_penalty 0,0): mejor en GSM8K (+5,9, p=2e-4), empatado en MATH-500 (+1,0, no significativo) y peor en IFEval (-5,1, p=0,002). Con la decodificacion del post de RikiyaT (presence_penalty 1,5), el modelo WSP sigue por delante. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,8 GB en bf16 (tamano del repo); en cuantizacion de 4 bits el modelo cabria en torno a 0,5-0,7 GB, aunque no se proporcionan datos especificos de cuantizacion.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) por su tamano de 0,8B parametros. Para el proceso de edicion (no inferencia) se uso una A100 80 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-3 GB de VRAM en bf16.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado para generar las soluciones del donante), llama.cpp y Ollama si se convierte a GGUF (no se menciona en la model card), TGI (no disponible).
- Latencia y throughput estimados: no disponible para inferencia del modelo editado. El proceso de generacion del donante Qwen4-35B-A3B-FP8 en vLLM sobre A100 80 GB alcanzo unos 3.500 tokens/s durante 70 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 / GSM8K / IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Base con bucles: 0,7 % en MATH-500 | Apache 2.0 | Hugging Face |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | 0,8B | No disponible | Mejor en IFEval que T_s10 (-5,1 para T_s10); T_s10 mejor en GSM8K (+5,9) | No disponible | Hugging Face |
| tepirale/qwen3.5-0.8b-imprint-L_s10 | 0,8B | No disponible | 79/296 mates dev; 72/200 instrucciones dev | Apache 2.0 | Hugging Face |
| tepirale/qwen3.5-0.8b-imprint-T_s10 (este) | 0,8B | No disponible | 106/296 mates dev; 98/200 instrucciones dev | Apache 2.0 | Hugging Face |

Frente a L_s10, este modelo mejora entre 9 y 16,5 puntos en todos los datasets y no degrada IFEval. Frente al modelo WSP de RikiyaT, el resultado depende de la decodificacion empleada: con presence_penalty 0,0 T_s10 gana en GSM8K y empata en MATH-500, pero pierde en IFEval; con presence_penalty 1,5 el modelo WSP sigue por delante.

## Limitaciones y advertencias
- Es un artefacto de investigacion, no un modelo listo para produccion; el autor lo declara explicitamente.
- La edicion se realizo sobre problemas de entrenamiento (GSM8K train, MATH train, IFEval-like) y se verifico que no hubiera solapamiento con dev ni con el holdout, pero el riesgo de sobreajuste a las distribuciones de esos datasets no se descarta.
- El modelo base presenta degeneracion por repeticion con razonamiento activado (0,7 % de aciertos en MATH-500 y 99 % de respuestas que alcanzan el limite de tokens); la correccion de bucles mitiga el problema pero no lo elimina por completo.
- El rendimiento frente al modelo WSP de RikiyaT es inferior en IFEval con la decodificacion del post de ese autor (presence_penalty 1,5), lo que sugiere sensibilidad a los parametros de decodificacion.
- La longitud de contexto no esta especificada en la informacion disponible; no se puede asumir un valor concreto.
- Los idiomas soportados se limitan a ingles y espanol segun los metadatos; no hay evidencia de rendimiento en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero al ser un experimento de investigacion sin garantias de calidad en produccion, se recomienda validacion exhaustiva antes de cualquier despliegue.
- El modelo donante (Qwen4-35B-A3B) solo se uso para calcular la edicion; el modelo final funciona de forma autonoma, pero hereda sesgos y limitaciones del modelo base Qwen3.5-0.8B.
- No se proporcionan datos de cuantizacion ni de despliegue en formatos GGUF/Ollama; la unica libreria declarada es transformers.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tepirale/qwen3.5-0.8b-imprint-T_s10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Edicion previa L_s10: https://huggingface.co/tepirale/qwen3.5-0.8b-imprint-L_s10
- Modelo WSP de RikiyaT: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Referencia a Plato's Imprint (Divergent Labs): no disponible como enlace directo en la informacion proporcionada
