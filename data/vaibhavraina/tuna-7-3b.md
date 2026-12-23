# VaibhavRaina/Tuna-7.3B

## Resumen

Tuna 7.3B es un modelo de lenguaje de tipo text-generation desarrollado por DreamTuneLabs (repositorio publicado por el usuario VaibhavRaina) para investigacion sobre escritura y revision. El modelo cuenta con 7.298.011.136 parametros (aproximadamente 7,3B) en precision BF16 y se evaluo con una ventana de contexto de 65.536 tokens. Su arquitectura concreta (transformer denso o MoE) no se detalla en la informacion disponible.

Este repositorio tiene una particularidad importante: **solo publica resultados de evaluacion**, no los pesos. El autor indica explicitamente que los pesos y las respuestas en bruto permanecen privados y que se requiere acceso al modelo para reproducir la generacion. Por tanto, no es un modelo descargable ni utilizable directamente desde Hugging Face, sino una ficha de resultados de evaluacion.

Su relevancia actual es limitada como recurso practico, pero resulta interesante como referencia metodologica: documenta de forma transparente una evaluacion de IFBench (seguimiento de instrucciones) con 300 prompts, dos reglas de puntuacion (laxa y estricta) y condiciones de ejecucion reproducibles (vLLM 0.35.0, una NVIDIA L40S, decodificacion greedy con temperatura 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica si es transformer denso, MoE u otra) |
| Parametros totales | 7.298.011.136 (7,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (usada en la evaluacion) |
| Tipos de cuantizacion | No disponible (solo se menciona BF16 en la evaluacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos son privados y no se publican) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: no se indica si es un transformer denso, un modelo MoE, una arquitectura hibrida o basada en SSM. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares.

El unico dato tecnico de entrenamiento o ejecucion que aparece es el checkpoint evaluado (`92538edb01c5e8593c8d93ee3cfc17980f08d874`), con 7.298.011.136 parametros en BF16, ejecutado con vLLM 0.35.0 sobre una NVIDIA L40S. La evaluacion empleo la plantilla de chat del checkpoint con un mensaje de usuario por prompt y los stop IDs 100265 y 100257. No se documenta ninguna innovacion tecnica destacable (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Seguimiento de instrucciones complejas: evaluado con IFBench (300 prompts de un solo turno, con multiples restricciones por prompt).
- Escritura y revision: el autor describe el modelo como orientado a investigacion sobre escritura y revision.
- Contexto largo: la evaluacion permitio respuestas de hasta 65.536 tokens de contexto (ocho respuestas alcanzaron el limite de longitud).
- Tool calling / function calling: no disponible en la informacion.
- Agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Evaluacion de seguimiento de instrucciones: el modelo sirve como referencia para comparar metodologias de evaluacion de IFBench, ya que publica resultados por prompt y por instruccion individual (archivo `ifbench.csv`) con dos reglas de puntuacion.
- Investigacion sobre escritura y revision: segun el autor, es el proposito declarado del modelo; podria usarse en estudios sobre generacion de texto con restricciones de formato y contenido.
- Reproduccion de experimentos de evaluacion: con acceso al modelo (restringido) y las condiciones documentadas (vLLM 0.35.0, L40S, greedy, stop IDs), un equipo podria replicar la evaluacion y compararla con otros modelos.
- Analisis de robustez ante restricciones: los 300 prompts de IFBench permiten estudiar donde falla el modelo al cumplir instrucciones (por ejemplo, 92/344 instrucciones cumplidas en modo laxo frente a 77/344 en estricto).
- Estudio de comportamiento en contexto largo: el limite de 65.536 tokens y las ocho respuestas truncadas por longitud son un caso de analisis sobre degradacion o truncamiento en ventanas largas.
- Benchmarking interno de modelos propietarios: al no publicar pesos, el repositorio puede servir como plantilla de como documentar resultados de evaluacion de modelos privados con transparencia metodologica.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a IFBench (Allen AI), con 300 prompts de un solo turno, decodificacion greedy (temperatura 0), contexto de 65.536 tokens y el scorer oficial de Allen AI (commit `36e538d6c7fd293a810c662db36f2e359f87855d`).

| Metrica | Scoring laxo | Scoring estricto |
|---|---:|---:|
| Prompts con todas las restricciones cumplidas | 75/300 (25,00 %) | 64/300 (21,33 %) |
| Instrucciones individuales cumplidas | 92/344 | 77/344 |

Notas de la evaluacion: el scoring laxo permite al verificador introducir pequenos cambios de formato; ocho respuestas alcanzaron el limite de longitud y se mantuvieron en las puntuaciones. Los resultados son autoinformados por DreamTuneLabs. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamano, un modelo de 7,3B en BF16 requiere del orden de 14-15 GB solo para pesos, mas memoria para KV cache; en cuantizacion de 8 bits rondaria 8 GB y en 4 bits unos 4-5 GB, aunque el autor no publica guias de cuantizacion.
- GPU recomendadas: la evaluacion se ejecuto en una NVIDIA L40S (48 GB) con vLLM 0.35.0; por tamano, tambien seria viable en A100, H100 o GPUs consumer de gama alta, aunque esto no esta documentado por el autor.
- Cabe en GPU consumer: previsiblemente si en modelos con 16 GB o mas en cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: vLLM 0.35.0 es el unico motor mencionado en la evaluacion. No se indica soporte para llama.cpp, Ollama, TGI u otros.
- Latencia y throughput: no disponibles.
- Acceso: los pesos son privados; se requiere acceso al modelo para ejecutar inferencia.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados por el autor. Como referencia de categoria (modelos de ~7B con evaluacion de seguimiento de instrucciones), se podria comparar con IFBench de otros modelos, pero la informacion proporcionada no incluye resultados de terceros, por lo que la comparativa queda como no disponible.

| Modelo | Parametros | Contexto | IFBench | Licencia | Pesos publicos |
|---|---|---|---|---|---|
| Tuna 7.3B | 7,3B | 65.536 tokens (en evaluacion) | 25,00 % laxo / 21,33 % estricto | No disponible | No (privados) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pesos no publicados: el repositorio solo contiene resultados de evaluacion; no es posible descargar ni ejecutar el modelo sin acceso concedido por el autor.
- Resultados autoinformados: las cifras de IFBench las reporta DreamTuneLabs y no han sido verificadas de forma independiente.
- Dependencia del evaluador y de la decodificacion: el propio autor advierte que puntuaciones obtenidas con otros ajustes de decodificacion o evaluadores pueden diferir.
- Rendimiento bajo en IFBench: solo el 25,00 % de los prompts cumplen todas las restricciones en scoring laxo y el 21,33 % en estricto, lo que indica una capacidad limitada de seguimiento de instrucciones complejas.
- Truncamiento en contexto largo: ocho respuestas alcanzaron el limite de 65.536 tokens, lo que sugiere problemas de finalizacion en ventanas muy largas.
- Licencia no disponible: no se especifican condiciones de uso comercial ni restricciones legales.
- Idiomas no disponibles: se desconoce el soporte multilingue.
- Arquitectura y entrenamiento no documentados: no hay informacion sobre datos de entrenamiento, sesgos conocidos ni riesgo de alucinacion medido.
- Fecha de creacion inusual (2026-12-23): conviene verificar la autenticidad y vigencia del repositorio antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/VaibhavRaina/Tuna-7.3B
- Resultados por item (IFBench): ./ifbench.csv (referenciado en la model card)
- Scorer de IFBench (Allen AI): https://github.com/allenai/IFBench/tree/36e538d6c7fd293a810c662db36f2e359f87855d
- Configuracion de evaluacion de IFBench: https://huggingface.co/datasets/allenai/IFBench_test/blob/main/eval.yaml
