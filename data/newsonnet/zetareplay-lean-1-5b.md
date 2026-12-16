# NewSonnet/ZetaReplay-Lean-1.5B

## Resumen

ZetaReplay-Lean-1.5B es un adaptador LoRA (no un modelo independiente) publicado por NewSonnet sobre el modelo base Qwen/Qwen2.5-Coder-1.5B. El adaptador se ha entrenado sobre 41 transiciones de tipo goal-to-tactic en Lean 4, extraidas del modulo GridPaths de una formalizacion condensada de la demostracion de Levent Alpoge, durante 20 pasos de optimizacion en una GPU Colab T4 gratuita.

Se trata de un piloto de pipeline mas que de un modelo listo para produccion: el propio autor advierte de que no existe una puntuacion en un conjunto de validacion ni evidencia de mejora en demostracion automatica de teoremas. Su relevancia es metodologica, ya que documenta de forma reproducible el dataset, la revision exacta del modelo base y la configuracion de entrenamiento.

El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los tensores del adaptador en formato safetensors, por lo que requiere cargar el modelo base Qwen2.5-Coder-1.5B para poder utilizarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder-1.5B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B, un transformer decoder-only de 1,5 mil millones de parametros orientado a codigo. La revision concreta del modelo base utilizada es `df3ce67c0e24480f20468b6ef2894622d69eb73b`. El adaptador se distribuye como modulo PEFT en formato safetensors y no incluye los pesos del modelo base.

El entrenamiento se realizo sobre el dataset NewSonnet/ZetaReplay-ProofSteps, fijado en la revision `2915058ff5385bc55d679f6530a17156220e680e`, que contiene 41 transiciones goal-to-tactic de Lean 4 procedentes del modulo GridPaths. Se ejecutaron 20 pasos de optimizacion en una T4 de Colab gratuita. El autor indica que los tensores del adaptador se comprobaron para verificar valores finitos y que la configuracion y las perdidas quedan registradas en `run.json`. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de tacticas Lean 4 a partir de un goal, en el dominio muy acotado del dataset de entrenamiento (transiciones goal-to-tactic del modulo GridPaths).
- Herencia de las capacidades del modelo base Qwen2.5-Coder-1.5B para generacion de codigo y texto, aunque el adaptador no ha sido evaluado en esas tareas.
- No hay evidencia publicada de soporte de tool calling, function calling, uso de agentes o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues especificas del adaptador.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Experimentacion academica en demostracion automatica de teoremas: el adaptador sirve como punto de partida reproducible para estudiar el ajuste fino de modelos de codigo sobre transiciones Lean 4, gracias a que el dataset, la revision del modelo base y la configuracion de entrenamiento estan fijados y documentados.
- Reproduccion de pipelines de bajo coste: permite validar un flujo completo de entrenamiento LoRA en una GPU T4 gratuita, util para equipos que quieran disenar experimentos similares con presupuesto minimo.
- Estudio de provenance y trazabilidad de datos: el repositorio enlaza la revision exacta del dataset y las notas de origen, lo que facilita auditorias de datos en proyectos de formalizacion matematica.
- Prototipado de asistentes para Lean 4 en entornos de investigacion: puede integrarse como componente experimental en herramientas que sugieran tacticas, siempre que se acompanie de verificacion formal y de una evaluacion propia.
- Base para comparativas de metodos de ajuste: al ser un adaptador pequeno y aislado, resulta adecuado para medir el efecto de distintos hiperparametros o tamanos de dataset frente a este punto de referencia.
- Docencia sobre PEFT y LoRA: el repositorio ilustra de forma compacta como se publica un adaptador PEFT con su modelo base, dataset y codigo de entrenamiento asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay puntuacion en un conjunto de validacion ni evidencia de mejora en demostracion de teoremas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el modelo base Qwen2.5-Coder-1.5B en precision completa se situa en torno a 3-4 GB, y en cuantizacion de 4 bits en torno a 1-2 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para el modelo base en cuantizacion; el adaptador anade una huella minima (repositorio de 0,1 GB).
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 3060, RTX 4060 y similares, siempre que se cargue el modelo base en cuantizacion adecuada.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con la libreria `peft` sobre el modelo base; para inferencia cuantizada puede combinarse con llama.cpp u Ollama tras fusionar el adaptador con el modelo base (no documentado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZetaReplay-Lean-1.5B | Adaptador LoRA sobre 1,5B | No disponible | Lean 4 (goal-to-tactic) | Apache 2.0 | Hugging Face (26 descargas) |
| Qwen2.5-Coder-1.5B | 1,5B | No disponible en esta ficha | Codigo general | Apache 2.0 | Hugging Face |
| Adaptadores Lean 4 de la comunidad | No disponible | No disponible | Lean 4 | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el modelo base Qwen2.5-Coder-1.5B no puede ejecutarse.
- Entrenado con solo 41 ejemplos y 20 pasos de optimizacion: el riesgo de sobreajuste y de generalizacion muy limitada es alto.
- El autor declara explicitamente que es un piloto de pipeline y que no hay evidencia de mejora en demostracion de teoremas.
- No hay conjunto de validacion ni metricas publicadas, por lo que no se puede evaluar su calidad real.
- Dominio extremadamente acotado: las transiciones provienen de un unico modulo (GridPaths) de una formalizacion concreta.
- Riesgo de alucinacion en tacticas Lean 4 no validas fuera del dominio de entrenamiento.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion desaconseja su uso en produccion sin validacion propia.
- El numero de descargas (26) y likes (0) indica una adopcion practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewSonnet/ZetaReplay-Lean-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/NewSonnet/ZetaReplay-ProofSteps/tree/2915058ff5385bc55d679f6530a17156220e680e
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Codigo de entrenamiento y evaluacion: https://github.com/EF-Code/zeta-replay
