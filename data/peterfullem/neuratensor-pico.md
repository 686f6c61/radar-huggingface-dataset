# Peterfullem/neuratensor-pico

## Resumen

NeuraTensor pico es un modelo de lenguaje a nivel de byte de 414.436 parametros que combina neuronas spiking de tipo leaky integrate-and-fire (LIF) con una capa de espacio de estados selectivo (selective state-space layer, de la familia Mamba). Su particularidad es que las unicas entradas de la capa SSM son los spikes binarios producidos por las neuronas LIF, lo que lo convierte en una arquitectura hibrida neuromorfica dentro de la investigacion en redes neuronales con spikes.

Lo desarrolla Peter Fulle en el marco del proyecto Neuramorphic, y esta publicado bajo licencia Apache 2.0 en Hugging Face con la libreria propia `neuratensor`. El modelo se entrena sobre el corpus karpathy/tiny_shakespeare modelado byte a byte, con un reparto posicional de 90 % entrenamiento, 5 % validacion y 5 % test, y forma parte del articulo arXiv 2612.36984 sobre el uso de spikes binarios como entrada de una capa SSM selectiva.

Su relevancia es estrictamente de investigacion: demuestra que un modelo con spikes puede competir con un transformer del mismo tamano en bits por byte sobre Tiny Shakespeare (2,393 frente a 2,474 en el articulo), aunque el mismo bloque sin spikes (activacion SiLU) obtiene mejores resultados (2,358). No es un modelo de proposito general y no dispone de datos de contexto, idiomas ni cuantizacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: neuronas spiking LIF seguidas de una capa de espacio de estados selectivo (selective state-space layer, familia Mamba) con spikes binarios como entrada |
| Parametros totales | 415.204 (metadatos del Hub); la model card indica 414.436 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencias de 128 bytes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo byte-level sobre Tiny Shakespeare, sin idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El bloque combina neuronas leaky integrate-and-fire que emiten spikes binarios y una capa de espacio de estados selectivo que recibe exclusivamente esos spikes. Se entrena con un surrogate gradient rectangular de ancho 2,5 y decaimientos iniciales repartidos uniformemente entre 0,05 y 0,95 ("spread decays"), que segun el articulo es la variante que mejor rendimiento obtiene. La model card senala que el mismo bloque sin spikes (con activacion SiLU) supera al modelo con spikes en ambos corpus, por lo que la capa SSM no depende exclusivamente de la representacion binaria.

Los datos son Tiny Shakespeare modelado byte a byte, con 2.000 pasos de entrenamiento, lotes de 32 secuencias de 128 bytes, optimizador AdamW con tasa de aprendizaje 0,01, 100 pasos de calentamiento y decaimiento coseno. El checkpoint publicado corresponde a una unica ejecucion (semilla 0) con NeuraTensor 4.4.0 entrenada en CPU despues del envio del articulo, y no es una de las cinco ejecuciones que aparecen en la tabla del paper. La model card indica que entrenar con estas opciones requiere NeuraTensor 4.4.0, aunque los pesos cargan tambien en 4.3.0. No se menciona RLHF, DPO ni datos adicionales.

## Capacidades

- Generacion de texto a nivel de byte: produce cadenas de bytes y el ejemplo de la model card genera continuaciones de 200 tokens a partir del prompt "ROMEO:".
- Modelado autorregresivo de secuencias con decodificacion por temperatura y top-k (la API `InferenceEngine.generate` acepta `temperature`, `top_k` y `seed`).
- Investigacion en redes neuronales con spikes: sirve como banco de pruebas para surrogate gradients, decaimientos y arquitecturas hibridas SSM + LIF.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados de investigacion: replicar la tabla de bits por byte del articulo 2612.36984 sobre Tiny Shakespeare y enwik8 con la misma receta y comparar semillas, gracias a que el checkpoint expone una ejecucion concreta (semilla 0) y la libreria `neuratensor` implementa el entrenamiento.
- Estudio de surrogate gradients: comparar las opciones de neuronas (surrogate rectangular de ancho 2,5, decaimientos repartidos) frente a las opciones por defecto de la version 4.3.0 y medir el impacto en la lost de test.
- Validacion de arquitecturas hibridas SSM + spiking: usar el bloque como componente de referencia para probar si los spikes binarios preservan la calidad de una capa de espacio de estados selectivo frente a activaciones continuas (SiLU).
- Prototipado de inferencia neuromorfica en CPU: el modelo entrena y ejecuta en CPU con solo 415.204 parametros, lo que permite experimentar con la pipeline `neuratensor` sin GPU.
- Docencia y divulgacion: un modelo de menos de medio millon de parametros con codigo abierto y licencia Apache 2.0 sirve para explicar de forma practica el flujo LIF -> spikes -> capa SSM en un curso de redes neuromorficas.
- Pruebas de integracion de la libreria `neuratensor`: verificar la carga de pesos safetensors, la API `from_pretrained` y el motor de inferencia en entornos de desarrollo antes de escalar a modelos mayores del mismo proyecto.

## Benchmarks y rendimiento

Resultados del articulo (perdida de test en bits por byte, media de cinco semillas, menor es mejor):

| Modelo | Tiny Shakespeare | enwik8 slice |
|---|---|---|
| NeuraTensor 4.3.0 por defecto | 2,650 ± 0,034 | 2,807 ± 0,021 |
| Surrogate rectangular | 2,446 ± 0,012 | 2,557 ± 0,011 |
| Surrogate rectangular + spread decays | 2,393 ± 0,012 | 2,482 ± 0,006 |
| Mismo bloque sin spikes (SiLU) | 2,358 ± 0,013 | 2,420 ± 0,017 |
| Transformer del mismo tamano | 2,474 ± 0,064 | 2,618 ± 0,028 |

Resultados del checkpoint publicado (una ejecucion, semilla 0):

| | Validacion | Test |
|---|---|---|
| Este checkpoint | 2,178 | 2,372 |
| Articulo, media de cinco semillas | 2,182 ± 0,008 | 2,393 ± 0,012 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision completa, dado que el modelo tiene 415.204 parametros; no se han publicado cifras oficiales de VRAM.
- GPU recomendadas: no se especifican; el checkpoint se entreno en CPU y por tamano cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: unicamente la libreria `neuratensor` (`pip install "neuratensor[hub]"`), con la clase `NeuraTensorModel` y el motor `InferenceEngine`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que un paso de entrenamiento es aproximadamente diez veces mas lento que las lineas base en CPU.
- Nota de privacidad: `InferenceEngine` envia estadisticas de uso anonimas; se desactivan con la variable de entorno `NEURATENSOR_TELEMETRY=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bits/byte, Tiny Shakespeare) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuraTensor pico (checkpoint, semilla 0) | 414.436 | No disponible | 2,372 (test) en este checkpoint | Apache 2.0 | Hugging Face + libreria `neuratensor` |
| NeuraTensor, media del articulo (spread decays) | ~415 k | No disponible | 2,393 ± 0,012 | Apache 2.0 | Articulo + codigo en GitHub |
| Mismo bloque sin spikes (SiLU) | ~415 k | No disponible | 2,358 ± 0,013 | No disponible | Solo como linea base en el articulo |
| Transformer del mismo tamano | ~415 k | No disponible | 2,474 ± 0,064 | No disponible | Solo como linea base en el articulo |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos externos de la misma categoria.

## Limitaciones y advertencias

- La model card indica explicitamente que es un modelo de investigacion pequeno y no un modelo de lenguaje de proposito general.
- El mismo bloque sin spikes (SiLU) obtiene mejores resultados en Tiny Shakespeare (2,358 frente a 2,393) y en enwik8 (2,420 frente a 2,482), por lo que la variante con spikes no es superior a la linea base continua.
- El entrenamiento es aproximadamente diez veces mas lento en CPU que las lineas base, segun la model card.
- El articulo no hace afirmaciones sobre modelos grandes, consumo energetico ni hardware neuromorfico.
- El checkpoint es una unica semilla entrenada tras el envio del articulo; no forma parte de la media de cinco semillas de la tabla.
- Longitud de contexto e idiomas no disponibles: el modelo se entreno con secuencias de 128 bytes sobre un corpus en ingles shakespeariano y no se documenta degradacion ni capacidad fuera de ese dominio.
- Riesgo de alucinacion: no evaluado; a esta escala y con este corpus, las continuaciones son estilisticas y no factuales.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan condiciones adicionales ni atribuciones especificas.
- La inferencia con `InferenceEngine` envia telemetria anonima salvo que se ajuste `NEURATENSOR_TELEMETRY=0`; conviene verificarlo antes de usar el modelo en entornos de produccion.
- El codigo de ejemplo de la model card llama a `from_pretrained("Neuramorphic/neuratensor-pico")` mientras que el ID de este repositorio es `Peterfullem/neuratensor-pico`; hay que usar el identificador correcto.
- No hay soporte documentado para cuantizacion, despliegue con vLLM/llama.cpp/Ollama ni aceleracion por hardware neuromorfico.

## Enlaces

- Hugging Face: https://huggingface.co/Peterfullem/neuratensor-pico
- Paper (arXiv): https://arxiv.org/abs/2612.36984
- Repositorio de codigo: https://github.com/Neuramorphic/neuratensor
- Diagrama de arquitectura: https://raw.githubusercontent.com/Neuramorphic/neuratensor/main/assets/architecture.svg
- Grafica de resultados: https://raw.githubusercontent.com/Neuramorphic/neuratensor/main/assets/spiking-results.svg
- Dataset: https://huggingface.co/datasets/karpathy/tiny_shakespeare
