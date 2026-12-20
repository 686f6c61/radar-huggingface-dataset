# Pavelonia/Llama-3.1-8B-Lexi-Uncensored-V2-OBLITERATED

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-OBLITERATED es un derivado del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, que a su vez parte de la familia Llama 3.1 de Meta con 8.030.261.248 parametros. El autor, Pavelonia, ha aplicado una tecnica de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) mediante la herramienta OBLITERATUS, en su variante `aggressive`, para reducir el comportamiento de negativa a responder del modelo base.

La relevancia de esta ficha es acotada: se trata de un modelo derivado con cero descargas y cero likes en el momento de la consulta, sin licencia declarada en el Hub y sin model card tecnica mas alla de la referencia al metodo de abliteration. No se publican datos de entrenamiento adicionales, benchmarks ni evaluaciones de seguridad. Su interes practico es el de un experimento de investigacion sobre eliminacion de mecanismos de rechazo en modelos de 8B, no el de un modelo listo para produccion.

La arquitectura subyacente corresponde a la de Llama 3.1 8B (transformer decoder-only denso, contexto de 128.000 tokens segun la especificacion original de Meta), aunque la model card no detalla cambios estructurales respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (la familia Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamano del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.1 8B: transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activaciones SwiGLU. Sobre ese base, Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 aplico un finetune orientado a reducir el filtrado de contenido, y Pavelonia aplico posteriormente abliteration con el metodo `aggressive` de OBLITERATUS.

La abliteration es una tecnica de ingenieria de activaciones que identifica la direccion en el espacio residual asociada a las respuestas de rechazo (calculada a partir de pares de prompts maliciosos y benignos) y la proyecta fuera de los pesos o de las activaciones. La variante `aggressive` incrementa la intensidad de esa proyeccion, lo que suele reducir aun mas la tasa de negativas a costa de mayor degradacion de capacidades. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si hubo RLHF o DPO en el base. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, heredada de Llama 3.1 8B.
- Razonamiento, codigo y matematicas basicas propias de un modelo de 8B, sin evaluacion publicada en esta ficha.
- Reduccion del comportamiento de rechazo gracias a la abliteration, objetivo principal del derivado.
- Soporte de tool calling y function calling: no documentado en la model card (Llama 3.1 lo soporta en su version original, pero no hay verificacion de que se conserve tras el finetune y la abliteration).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles declarado.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como caso de estudio para medir cuanto se degrada la utilidad de un 8B tras una abliteration agresiva, comparando respuestas con el base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2.
- Evaluacion de robustez de filtros: permite probar si los clasificadores de contenido de un pipeline detectan respuestas generadas por un modelo sin direccion de rechazo.
- Generacion de datos sinteticos para red teaming: util para producir prompts y respuestas adversarias en un entorno controlado de investigacion.
- Experimentos de interpretabilidad: al estar disponible en safetensors con 8.030.261.248 parametros, permite analizar el espacio de activaciones y localizar direcciones de rechazo residuales.
- Prototipado de asistentes de escritura creativa sin filtros en ingles, en entornos de laboratorio y no expuestos a usuarios finales.
- Benchmarking de metodos de abliteration: comparar la variante `aggressive` de OBLITERATUS con otras tecnicas sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache (el repo ocupa 16,1 GB en safetensors).
- En cuantizacion de 8 bits: en torno a 8-9 GB de VRAM; en 4 bits: en torno a 5-6 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (documentado en la model card), vLLM, TGI, llama.cpp y Ollama siempre que se generen las cuantizaciones correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Pavelonia/Llama-3.1-8B-Lexi-Uncensored-V2-OBLITERATED | 8,03B | No disponible (base: 128k) | No disponible | 0 descargas, 0 likes |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03B | 128k (Llama 3.1) | No disponible en esta ficha | Modelo base del anterior |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | Llama 3.1 Community License | Modelo oficial de Meta |
| Llama-3.1-8B-Instruct abliterado (variantes de la comunidad) | 8,03B | 128k | Variable segun autor | Multiples variantes publicas |

La comparativa se limita a parametros y contexto porque no hay benchmarks publicados para el modelo analizado.

## Limitaciones y advertencias

- La abliteration agresiva suele degradar capacidades: mayor tasa de respuestas incoherentes, repeticiones y perdida de instrucciones complejas.
- Riesgo elevado de alucinacion y de generar contenido danino o ilegal sin filtro; no debe exponerse a usuarios finales sin moderacion externa.
- Sesgos conocidos: no documentados, pero hereda los del base Llama 3.1 y los del finetune sin censura.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Licencia no disponible: no se puede asumir uso comercial permitido; el base Llama 3.1 tiene su propia licencia comunitaria y el finetune intermedio tampoco declara una en esta ficha.
- Sin benchmarks, sin evaluaciones de seguridad y con 0 descargas: no hay evidencia publica de calidad ni de estabilidad en produccion.
- El metodo `aggressive` puede haber eliminado direcciones de rechazo que tambien codifican capacidades utiles, con efectos dificiles de predecir.

## Enlaces

- Hugging Face: https://huggingface.co/Pavelonia/Llama-3.1-8B-Lexi-Uncensored-V2-OBLITERATED
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
