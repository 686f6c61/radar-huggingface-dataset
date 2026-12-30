# SrivatsaOO5/merlin-pico

## Resumen

Merlin Pico es un modelo de lenguaje experimental de pequeno tamaño (51,1 millones de parametros) desarrollado por el usuario SrivatsaOO5 y publicado en Hugging Face bajo licencia Apache 2.0. Su interes tecnico radica en que implementa un diseno de mezcla de expertos (MoE) con enrutado disperso top-1: un router transformer causal decide, para cada token, a cual de los 90 expertos feed-forward identicos se envia la activacion, de modo que solo el router y un unico experto estan activos por paso.

El modelo usa una arquitectura transformer causal con atencion de 5 capas y anchura 128, enrutado top-1 sobre 90 expertos con dimensiones 128 -> 1953 -> 128, y una ventana de contexto de 512 tokens. Fue entrenado sobre texto en ingles procedente del dataset Cosmopedia (streaming de los primeros 4500 MB), con aproximadamente 1.030 millones de tokens en una sola pasada.

Su relevancia es fundamentalmente investigadora y didactica: sirve como implementacion minima y reproducible de enrutado MoE disperso, con codigo propio (modelling.py y train.py) que no carga con la libreria transformers estandar. No esta alineado con instrucciones ni con criterios de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos dispersa (top-1 routing); router de 5 capas (anchura 128, 4 cabezas, RoPE) |
| Parametros totales | 51.157.632 |
| Parametros activos | Router (5.010.048) + un experto de 44.997.120/90 (499.968) + embeddings (1.150.464); activos por token aprox. 6,66 M |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en fp16; no se documentan variantes GGUF ni cuantizacion) |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo separa el calculo en tres componentes: un router causal de 5 capas con anchura 128 y 4 cabezas de atencion con RoPE (5.010.048 parametros), 90 expertos feed-forward identicos con forma 128 -> 1953 -> 128 (44.997.120 parametros en total), y una capa de embeddings de 8.988 tokens compartida con la proyeccion de salida (1.150.464 parametros). Para cada token, el router lee el contexto y enruta la activacion a exactamente un experto; solo ese experto se actualiza en el paso de entrenamiento correspondiente, incluidos weight decay y momentum.

El entrenamiento se realizo sobre los primeros 4500 MB de texto en streaming de `HuggingFaceTB/cosmopedia` (subconjunto `web_samples_v2`), con el tokenizador `flexitok/bpe_ltr_fw_edu_8000_v3`. Se procesaron 1.030.968.923 tokens durante 15.732 pasos en una sola pasada, con AdamW, warmup y cosine decay, learning rate maximo de 0,002, batch de 64 y precision fp16.

## Capacidades

- Generacion de texto autocompletado en ingles a partir de un prompt.
- Enrutado disperso top-1 sobre 90 expertos, activando solo un experto por token.
- Ventana de contexto de 512 tokens para continuar texto.
- Modelo base de preentrenamiento: no esta ajustado para instrucciones ni para dialogos.
- No disponible: tool calling, function calling, uso de agentes, razonamiento multietapa, vision, audio o modo de pensamiento.

## Casos de uso

- Investigacion sobre arquitecturas MoE dispersas: el modelo permite estudiar el impacto del enrutado top-1 y la especializacion de expertos con un coste computacional muy bajo, ya que cabe en una sola GPU.
- Experimentos didacticos de enrutado: al tener 90 expertos identicos y mostrar que los 90 se usan en validacion, sirve para analizar la distribucion de tokens entre expertos y detectar colapsos de enrutado.
- Aprendizaje de implementacion de transformer con codigo propio: los scripts `modelling.py` y `train.py` sirven de plantilla minima para construir y entrenar un modelo MoE desde cero.
- Pruebas de preentrenamiento en corpus pequenos: la opcion `--data` de `train.py` permite entrenar desde cero o continuar pesos con un fichero de texto propio en un unico GPU.
- Evaluacion comparativa de tokenizadores: al depender la perdida del tokenizador, el modelo puede usarse como banco de pruebas para comparar tokenizadores BPE con el mismo flujo de datos.
- Generacion de texto en entornos de recursos limitados: con 51 M de parametros puede ejecutarse en CPU o en GPUs de gama baja para tareas de autocompletado exploratorio en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (entropia cruzada sobre 10.425.010 tokens reservados) | 2,5868 |
| Perplejidad de validacion | 13,29 |
| Perdida de entrenamiento (ultima ventana de registro) | 2,5897 |
| Expertos usados en validacion | 90 / 90 |

El autor advierte de que las perdidas dependen del tokenizador y solo deben compararse con modelos que usen el mismo tokenizador y los mismos datos. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (51 M de parametros, aproximadamente 102 MB de pesos), mas el estado de activaciones para contexto de 512 tokens.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no requiere A100, H100 ni RTX 4090.
- GPU de consumo: cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) y en GPUs integradas con CUDA; tambien funciona en CPU, segun la model card.
- Opciones de despliegue: el modelo usa codigo propio y no carga con `transformers`; el flujo indicado es `pip install torch safetensors "tokenizers<1"` y ejecutar `python modelling.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Carga con transformers | Rendimiento publicado |
|---|---|---|---|---|---|
| Merlin Pico | 51,1 M (MoE top-1) | 512 | Apache 2.0 | No (codigo propio) | Perplejidad 13,29 en validacion |
| Modelos densos de ~50 M de la misma familia experimental | no disponible | no disponible | no disponible | no disponible | no disponible |
| MoE pequenos de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion pequeno entrenado con una cantidad limitada de texto web; las salidas pueden ser incorrectas, incoherentes o contener contenido ofensivo.
- No esta ajustado con instrucciones ni con tecnicas de seguridad (sin instruction tuning ni safety tuning).
- La longitud de contexto esta limitada a 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- El modelo esta orientado al ingles; no se documentan otros idiomas.
- No es compatible con la libreria `transformers` estandar: requiere el codigo del repositorio y versiones especificas de dependencias (`tokenizers<1`).
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento del modelo no lo hace adecuado para tareas de produccion que requieran fiabilidad.
- Las perdidas reportadas no son comparables con las de modelos que usan otro tokenizador o dataset.
- `train.py` es un script compacto para una sola GPU que mantiene los datos en memoria y no reanuda el estado del optimizador.

## Enlaces

- Hugging Face: https://huggingface.co/SrivatsaOO5/merlin-pico
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Tokenizador: https://huggingface.co/flexitok/bpe_ltr_fw_edu_8000_v3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
