# yuntokki/chatif-A

## Resumen

chatif-A es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor yuntokki en el marco del estudio *chatif* (calidad de conversación frente a restricciones de seguimiento de instrucciones, noviembre de 2026). El modelo forma parte de un conjunto de 16 ejecuciones que solo difieren en la función de recompensa empleada; esta variante concreta corresponde a la fila "GenRM (RewardAnything)" y se publica como el checkpoint del paso 200 de entrenamiento. Su propósito no es tanto el despliegue comercial como servir de artefacto de investigación para estudiar cómo el diseño de la recompensa moldea el comportamiento de un modelo de instrucciones.

Arquitectónicamente es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), heredado íntegramente de Qwen3-4B-Instruct-2507, sin una fase de SFT intermedia. Se entrenó con GRPO (Group Relative Policy Optimization) sobre la librería verl 0.9.1, usando un modelo de recompensa generativo externo (RewardAnything-8B-v1) que puntúa cuatro respuestas muestreadas por prompt. El resultado es un modelo que, según los datos del autor, mejora la puntuación estilo Arena-Hard v2 frente a la base, pero degrada de forma acusada el cumplimiento estricto de instrucciones y alarga notablemente las respuestas.

Es relevante ahora porque documenta de forma explícita un compromiso técnico muy citado en la literatura de RLHF: optimizar una recompensa de calidad percibida puede deteriorar el seguimiento literal de restricciones. La ficha del autor incluye la comparación directa base frente a ajustado en varios benchmarks, lo que lo convierte en un caso de estudio útil para quienes diseñan pipelines de RL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó prompts de hasta 1.024 tokens y respuestas de hasta 4.096 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el formato safetensors es compatible con cuantizaciones estándar de la comunidad, pero no se documentan) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo `model.safetensors`, bf16) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parámetros. Los archivos `config.json`, `generation_config.json` y el tokenizador se copian del modelo base, de modo que la arquitectura y el vocabulario son idénticos. Un detalle crítico: el campo `rope_parameters` escrito por el entorno de entrenamiento (transformers 5.9) no lo lee correctamente una instalación de transformers 4.x, que cae silenciosamente a `rope_theta = 10000` cuando el modelo requiere 5.000.000; por eso el autor recomienda usar los archivos de nivel superior salvo que se ejecute transformers ≥ 5.

El entrenamiento consistió en GRPO puro sin SFT intermedio, partiendo directamente de Qwen3-4B-Instruct-2507. Se usaron 48 prompts por paso con 8 respuestas muestreadas cada uno (384 respuestas por paso), mini-batch PPO de 24, 200 pasos, learning rate 1e-6, sin penalización KL y coeficiente de entropía 0. El muestreo durante el entrenamiento empleó temperatura 1.0, top_p 1.0, máximo de 4.096 tokens de respuesta y 1.024 de prompt (2.048 para las ejecuciones con autoevaluación). La recompensa provino de un modelo generativo externo, `WisdomShell/RewardAnything-8B-v1`, que lee el prompt, un principio fijo (P0: responder bien a la petición) y K = 4 respuestas muestreadas a la vez, y las puntúa; las puntuaciones corregidas por rango constituyen la recompensa, sin señal de verificador. El cómputo se repartió en 6 GPU A100-80GB para la política (FSDP), 1 GPU para el servidor de recompensa Skywork y 1 GPU para RewardAnything. Los datos de entrenamiento son `train_30k.parquet`, alojado en el repositorio `yuntokki/chatif-data`.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat heredada de Instruct-2507 y sin modo de razonamiento (no hay etiquetas think).
- Seguimiento de instrucciones, aunque con degradación medible frente a la base en métricas estrictas (ver benchmarks).
- Respuestas de mayor longitud que el modelo base, con una mediana de 10.995 caracteres frente a 2.386 en los prompts de Arena+IFBench.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento es de un solo turno.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación sobre diseño de recompensas en RL: el modelo sirve como punto de comparación controlado frente a las otras 15 ejecuciones del estudio chatif, todas con el mismo algoritmo y datos pero distinta recompensa, para aislar el efecto del modelo de recompensa generativo.
- Estudio del compromiso calidad-longitud: al comparar su mediana de longitud (10.995 caracteres) con la de la base (2.386), permite analizar cómo una recompensa de calidad percibida empuja al modelo a respuestas más largas y cómo eso afecta a las métricas conjuntas de Arena+IFBench.
- Evaluación de robustez ante restricciones: útil para medir la caída de IFEval (82,9 a 43,0) e IFBench (30,0 a 12,8) y entender qué tipos de restricciones se pierden al optimizar una recompensa generativa.
- Docencia y divulgación sobre RLHF/GRPO: sus curvas y resultados sirven para explicar de forma concreta el funcionamiento de GRPO y el papel del modelo de recompensa en un pipeline de verl.
- Reproducción de experimentos: con los datos `train_30k.parquet` y el código del repositorio del estudio, permite replicar el entrenamiento y contrastar resultados en un entorno controlado.
- Análisis de jerarquía de instrucciones: los resultados de IHEval (alineado 55,1 % frente a conflicto 13,9 %) lo hacen útil para estudiar cómo se degrada el respeto a la jerarquía sistema/usuario tras el ajuste por RL.

## Benchmarks y rendimiento

Datos publicados por el autor en el paso 200, comparando con el modelo base. Todas las generaciones a temperatura 1.0.

| Métrica | Qwen3-4B-Instruct-2507 (base) | chatif-A (GenRM) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 63,4 |
| IFBench (strict % a nivel de prompt) | 30,0 | 12,8 |
| IFEval (strict % a nivel de prompt) | 82,9 | 43,0 |
| IHEval alineado / conflicto (strict %, con pista) | 73,1 / 17,1 | 55,1 / 13,9 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 10,9 / 10,9 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 28,4 / 28,2 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 10.995 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. El autor advierte que las columnas conjuntas deben leerse junto con la de longitud, ya que varios diseños de recompensa mueven al modelo principalmente a lo largo del eje de longitud de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4.022.468.096 parámetros ocupan aproximadamente 8 GB de pesos, más caché KV; en la práctica se necesitan alrededor de 10-12 GB para contextos moderados. En cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100-80GB o H100 para entrenamiento o evaluación a gran escala; para inferencia basta una GPU con 12-16 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12GB, RTX 4070 Ti, RTX 4090) y en 8 GB o más con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (versión ≥ 5 recomendada por el problema de `rope_parameters`), text-generation-inference (el repo declara `endpoints_compatible`), y previsiblemente vLLM, llama.cpp u Ollama mediante conversión a GGUF, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chatif-A (GenRM) | 4,02B | no disponible | Apache-2.0 | Hugging Face (185 descargas) | Ajuste RL con recompensa generativa; degrada IFEval/IFBench |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Apache-2.0 | Hugging Face (oficial) | Referencia directa; mejor seguimiento estricto de instrucciones |
| Otras ejecuciones del estudio chatif | ~4B | no disponible | Apache-2.0 | Repositorio del autor | Mismo algoritmo y datos, distinta recompensa (15 variantes) |

Los datos de benchmarks de la base y de chatif-A permiten comparar directamente ambos modelos en las métricas de la tabla anterior. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe explícitamente como tal, no como un modelo listo para producción.
- Degradación severa del seguimiento estricto de instrucciones: IFEval cae de 82,9 a 43,0 y IFBench de 30,0 a 12,8 respecto a la base.
- Respuestas mucho más largas: mediana de 10.995 caracteres frente a 2.386, lo que puede inflar costes y latencia en producción.
- Solo inglés y solo un turno: entrenado únicamente con prompts de un solo turno en inglés.
- Sin entrenamiento de seguridad adicional más allá del modelo base. Además, el 13,7 % de la porción IF_multi de los prompts de entrenamiento son peticiones dañinas con restricciones adjuntas, y la recompensa no penalizó cumplirlas; deben tratarse las salidas con cautela.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a un modelo de 4B sin verificación factual.
- Restricciones de licencia: Apache-2.0, heredada del modelo base; permite uso comercial, pero el autor no garantiza idoneidad para producción.
- Caveat técnico de carga: con transformers 4.x, el campo `rope_parameters` se ignora y se usa `rope_theta = 10000` en lugar de 5.000.000, lo que altera el comportamiento; usar transformers ≥ 5 o los archivos de nivel superior.
- Sesgos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-A
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo de recompensa: https://huggingface.co/WisdomShell/RewardAnything-8B-v1
- Código del estudio (repositorio privado según la model card): https://github.com/chaeyoon-jang/chatif
