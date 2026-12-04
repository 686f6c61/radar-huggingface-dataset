# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal de 52,7 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un experimento de investigación que combina una arquitectura transformer decoder convencional con dinámicas de inteligencia de enjambre: el modelo mantiene un estado interno que condiciona la atención y las capas feed-forward, simulando la colaboración de múltiples agentes cognitivos internos mediante enrutamiento diferenciable, mecanismos de confianza y memoria dual.

El modelo emplea un tokenizador GPT-2 (50.257 tokens), tiene 6 capas, tamaño oculto de 512 y 8 cabezas de atención, con una longitud de contexto de 2048 tokens. Su relevancia es fundamentalmente académica: explora cómo integrar mecanismos simbólicos de planificación y control (estado de enjambre, presupuestos de recursos, motor de curiosidad) dentro de un transformer estándar de forma diferenciable y entrenable de extremo a extremo.

Es importante subrayar que se trata de un modelo en fase temprana de investigación, entrenado únicamente sobre un subconjunto de TinyStories, por lo que su calidad de generación es limitada y no está pensado para aplicaciones en producción. Su interés reside en la propuesta arquitectónica y en servir como banco de pruebas para arquitecturas cognitivas híbridas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con dinamicas de enjambre (Swarm-7 V2.2), RoPE |
| Parametros totales | 52.729.731 |
| Parametros activos | no disponible (no es MoE clasico; usa enrutamiento diferenciable con top-k=5 sobre 20 agentes internos) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32 segun entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAGI combina un transformer decoder de 6 capas con un modulo de dinamicas cognitivas denominado Swarm-7 V2.2. Este modulo procesa observaciones derivadas de los embeddings de tokens y actualiza un estado interno S que condiciona, mediante proyecciones aprendidas, los patrones de atencion y las activaciones feed-forward del transformer. El estado de enjambre se caracteriza por 20 agentes internos maximos, dimension de estado de 64, dimension de tarea de 32, dimension de observacion de 48 y enrutamiento disperso top-5. Ademas incorpora un controlador meta con gating adaptativo y confianza, memoria episodica y semantica con recuperacion entrenable, un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja, un automodelo con rollback para autocorreccion, dinamicas de recursos (compute, memoria y energia con presupuestos de 60, 20 y 25 respectivamente) y monitorizacion de valores alineada con los principios "truth", "safety" y "efficiency".

El entrenamiento se realizo sobre un subconjunto de TinyStories, con optimizador AdamW (lr=3e-4, betas 0.9/0.999, weight decay 0.01), scheduler de cosine annealing, precision FP32 y hardware CPU (compatible con CUDA). No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; la model card no documenta tales etapas. La innovacion principal es el flujo bidireccional entre procesamiento simbolico (tokens) y subsimbolico (dinamicas de enjambre), con hasta 5 iteraciones de pensamiento por paso (K_thought_max=5), tasas de aprendizaje de confianza de 0.07 y EMAs rapida (0.10) y lenta (0.002) para plasticidad y consolidacion.

## Capacidades

- Generacion de texto causal basica en ingles, orientada a narrativa simple por el dominio de TinyStories.
- Razonamiento multi-paso interno mediante hasta 5 iteraciones de pensamiento por token generado (K_thought_max=5).
- Enrutamiento diferenciable tipo mezcla de expertos sobre 20 agentes cognitivos internos con top-k=5.
- Memoria episodica y semantica con recuperacion entrenable, que en teoria permite cierta persistencia de contexto interno.
- Mecanismos de autocorreccion via automodelo y rollback ante deteccion de anomalias.
- Monitorizacion de alineacion a valores y congelacion de plasticidad ante deriva.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes externos y orquestacion multi-paso: no disponible (los "agentes" son internos al modelo, no invocables).
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo de pensamiento interno (iteraciones de enjambre), motor de curiosidad y dinamicas de recursos; no hay vision ni audio.

## Casos de uso

- Investigacion en arquitecturas cognitivas hibridas: el modelo sirve como banco de pruebas reproducible para estudiar como las dinamicas de enjambre condicionan la atencion de un transformer, gracias a su reducido tamano (52,7 M de parametros) y a que cabe en CPU.
- Docencia y divulgacion sobre inteligencia de enjambre aplicada a LLM: permite experimentar con enrutamiento diferenciable, confianza y memoria dual en un entorno de bajo coste computacional.
- Experimentos de alineacion y monitorizacion de valores: el modulo de value monitoring y la congelacion de plasticidad permiten estudiar tecnicas de control de deriva en modelos pequenos.
- Pruebas de mecanismos de autocorreccion: el automodelo con rollback se puede evaluar en tareas de generacion de cuentos cortos donde la coherencia es medible con metricas simples.
- Prototipado de sistemas de memoria episodica/semantica: util para validar disenos de recuperacion entrenable antes de escalarlos a modelos mayores.
- Benchmark de eficiencia de arquitecturas alternativas: comparar el sobrecoste de las dinamicas de enjambre frente a un transformer decoder equivalente de 6 capas y 512 de hidden en tareas de TinyStories.
- Educacion en tecnicas de entrenamiento en CPU: reproducible en hardware modesto con FP32 y AdamW, util para cursos practicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara el modelo "SAGI" con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (52,7 M de parametros, ~211 MB de pesos mas overhead de activaciones y estado de enjambre); en FP16 ~105 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe holgadamente en GPU consumer: GTX 1060 6 GB, RTX 3060, RTX 4090, e incluso en iGPU con suficiente RAM.
- Opciones de despliegue: transformers (via AutoModelForCausalLM), potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado), y vLLM/TGI no estan validados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles; el autor advierte que las dinamicas de enjambre anaden overhead frente a un transformer estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SAGI (reaperdoesntknow) | 52,7 M | 2048 | Apache 2.0 | Hugging Face | Transformer + enjambre, entrenado en TinyStories |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Transformer decoder clasico, referencia de tamano similar |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Modelo pequeno entrenado en 3 T tokens, mucho mas capaz |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face | Modelo pequeno moderno con entrenamiento a gran escala |

La comparacion directa es dificil porque SAGI es un experimento arquitectonico con entrenamiento muy limitado (TinyStories) frente a modelos con billones de tokens. En parametros y contexto es comparable a GPT-2 small, pero su calidad de generacion esta muy por debajo por falta de entrenamiento.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el propio autor lo califica de experimental y no apto para produccion.
- Entrenado solo en un subconjunto de TinyStories: las salidas son simples, de estilo cuento, y pueden ser repetitivas o incoherentes.
- Infraentrenado: calidad de generacion muy por debajo de modelos de tamano similar con entrenamiento a gran escala.
- Solo ingles; sin capacidades multilingues.
- Riesgo elevado de alucinacion y de contenido factual incorrecto; no usar para generar informacion factual.
- No apto para sistemas de seguridad critica.
- No se documentan evaluaciones de sesgo; al entrenar en TinyStories el sesgo es dificil de caracterizar pero el dominio es muy limitado.
- Overhead computacional anadido por las dinamicas de enjambre frente a un transformer equivalente.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y las advertencias del autor desaconsejan cualquier uso en produccion.
- No hay soporte documentado para tool calling, agentes externos ni cuantizacion GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Repositorio de transformers: https://github.com/huggingface/transformers
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
