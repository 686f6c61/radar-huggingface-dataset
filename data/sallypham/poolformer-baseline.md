# Sallypham/poolformer-baseline

## Resumen

Poolformer-baseline es un repositorio de código publicado por el usuario Sallypham en Hugging Face que contiene una implementación funcional de la arquitectura Poolformer orientada a tareas de generación, configurada en escala "small". No se trata de un modelo entrenado ni de un checkpoint con pesos ajustados: el archivo `model.safetensors` que incluye el repositorio es explícitamente una inicialización válida para pruebas de humo (smoke tests), no un modelo con rendimiento demostrado. El autor lo declara abiertamente en la model card y omite cualquier afirmación de benchmark.

El interés del repositorio es, por tanto, didáctico y de ingeniería: ofrece código transparente y reproducible para experimentar con Poolformer, una arquitectura que sustituye la atención por operaciones de pooling (token mixing) y que se popularizó como alternativa eficiente a los transformers de visión. Aquí se presenta en una variante para generación con atención dilatada, fusión tensorial, activación swish y normalización RMSNorm.

Conviene subrayar que el dato de parámetros totales registrado en safetensors es de 49.600, un tamaño extremadamente reducido que confirma que se trata de una configuración de juguete o de prueba, no de un modelo de producción. Cualquier evaluación seria requeriría entrenar el modelo con datos reales y documentar los resultados por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Poolformer (token mixing por pooling, atención dilatada) |
| Parametros totales | 49.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura es un Poolformer en escala "small" con atención de tipo dilatado, fusión tensorial, función de activación swish y normalización RMSNorm. Poolformer se caracteriza por reemplazar el mecanismo de self-attention por una operación de pooling que actúa como mezclador de tokens, lo que reduce el coste computacional frente a un transformer clásico. El repositorio incluye un archivo `config.json` con los ajustes de arquitectura generados y un `training_args.json` con la receta de experimento por defecto, que emplea el optimizador LAMB con un schedule exponencial.

No se ha completado ningún entrenamiento: el checkpoint `model.safetensors` es una inicialización para pruebas de humo, según declara el propio autor. No hay información sobre volumen de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. El código principal es `finetune.py`, que contiene el modelo, un ejemplo ejecutable y el punto de entrada de entrenamiento. Al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito.

## Capacidades

- Generación de texto: el repositorio está etiquetado para la tarea de generación, aunque no hay evidencia de calidad tras el entrenamiento.
- Código ejecutable de referencia: incluye `finetune.py` con un bloque `__main__` que sirve como ejemplo de prueba de humo.
- Configuración reproducible: `config.json` y `training_args.json` documentan la arquitectura y la receta de experimento.
- Punto de partida para experimentación: permite inicializar y entrenar variantes de Poolformer para generación.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento declarados.
- No hay información sobre capacidades multilingües.

## Casos de uso

- Investigación sobre arquitecturas eficientes: sirve como base para estudiar el comportamiento de Poolformer en tareas de generación frente a transformers con atención completa, partiendo de una implementación legible.
- Reproducción de experimentos: el par `config.json` + `training_args.json` permite replicar la receta por defecto (LAMB, schedule exponencial) y comparar con líneas base de igual capacidad.
- Pruebas de humo en pipelines de CI: el checkpoint de inicialización permite verificar que el código de carga, forward pass y entrenamiento funciona antes de lanzar runs costosos.
- Docencia y formación: el repositorio es un ejemplo didáctico de cómo estructurar un proyecto de modelo (código, configuración, argumentos de entrenamiento y pesos) de forma transparente.
- Desarrollo de adaptadores de carga: al requerir un adaptador explícito para APIs automáticas, es útil para probar integraciones con frameworks de inferencia personalizados.
- Base para ablaciones de token mixing: permite sustituir o modificar la operación de pooling y medir el impacto en una tarea concreta con un presupuesto de cómputo mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ninguna puntuación de benchmark y que el checkpoint no está entrenado ni auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 49.600 parámetros en fp32 (aproximadamente 0,2 MB de pesos); cualquier GPU consumer es suficiente.
- GPU recomendadas: no aplica para el checkpoint actual; para entrenar variantes a mayor escala se necesitarían GPUs como A100 o H100, sin datos concretos disponibles.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI; al ser una implementación personalizada, requiere el código propio o un adaptador explícito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sallypham/poolformer-baseline | 49.600 | no disponible | sin benchmarks | MIT | Hugging Face |
| PoolFormer (Meta, visión) | 12M–73M (según variante) | no aplica (visión) | benchmarks en ImageNet | Apache 2.0 | Hugging Face / GitHub |
| DeiT (ViT eficiente) | 5M–86M | no aplica (visión) | benchmarks en ImageNet | Apache 2.0 | Hugging Face |
| Modelos de generación pequeños (p. ej. GPT-2 small) | 124M | 1.024 tokens | benchmarks públicos | MIT | Hugging Face |

La comparación es orientativa: Poolformer-baseline no es un modelo entrenado y su escala (49.600 parámetros) es muy inferior a la de cualquier alternativa de generación. Los modelos de la tabla se incluyen como referencia de categoría, no como equivalentes funcionales.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: no produce salidas de calidad y no debe usarse en producción.
- No hay auditoría de robustez, equidad ni transferencia de dominio, según la propia model card.
- Riesgo de alucinación no evaluado, al no existir un modelo entrenado.
- No se declaran idiomas soportados ni longitud de contexto.
- El autor advierte que los resultados de un futuro checkpoint entrenado deben documentarse por separado de los valores por defecto incluidos.
- Al usar datasets externos, deben revisarse por separado los términos de los datos de origen.
- La licencia MIT permite uso comercial, pero la falta de entrenamiento hace inviable cualquier aplicación real sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Sallypham/poolformer-baseline
- PoolFormer (paper original de Meta): https://arxiv.org/abs/2111.11418
- Repositorio oficial de PoolFormer: https://github.com/sail-sg/poolformer
