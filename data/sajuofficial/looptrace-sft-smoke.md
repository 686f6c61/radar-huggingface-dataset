# sajuofficial/looptrace-sft-smoke

## Resumen

`looptrace-sft-smoke` es un ajuste fino (SFT) del modelo de investigación `thinkingmachines/TML-d24-varloop-research`, desarrollado por el usuario sajuofficial para la competición White Circle Halo (pista ft-inkling, "Depth on demand"). El objetivo declarado es el trazado de código sin cadena de pensamiento (no-CoT code tracing), es decir, que el modelo produzca la traza de ejecución de un fragmento de código sin recurrir a razonamiento intermedio explícito. Se trata de un artefacto de tipo "smoke test" (prueba de humo): el nombre sugiere una ejecución de validación del pipeline de entrenamiento más que un modelo destinado a producción.

El modelo se ha entrenado con la librería TRL (versión 1.14.2) sobre Transformers 5.24.1 y PyTorch 2.11.0, y se distribuye en formato safetensors con un tamaño de repositorio de 0,1 GB. La información pública es muy escasa: no se declaran licencia, idiomas, número de parámetros ni longitud de contexto, y el repositorio no registra descargas ni interacciones. Por tanto, esta ficha refleja únicamente lo verificable en la model card y los metadatos de Hugging Face.

Su relevancia es acotada: sirve como referencia de un ajuste SFT sobre un modelo base de investigación orientado a tareas de trazado de ejecución, y como ejemplo de integración con el ecosistema TRL y `hf_jobs`. No debe evaluarse como un modelo generalista listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `thinkingmachines/TML-d24-varloop-research`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la información disponible; se hereda del modelo base `thinkingmachines/TML-d24-varloop-research`, del que no se aportan especificaciones en la model card. El ajuste se realizó mediante SFT (supervised fine-tuning) con TRL 1.14.2, sobre Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. El entrenamiento se ejecutó presumiblemente mediante `hf_jobs`, según las etiquetas del repositorio.

No se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si hubo etapas posteriores de RLHF o DPO. La etiqueta `halo` y la referencia a la competición White Circle Halo indican que el objetivo del ajuste es el trazado de código sin CoT ("Depth on demand"), pero no se documentan hiperparámetros ni curvas de entrenamiento. El sufijo "smoke" y el tamaño reducido del repositorio (0,1 GB) apuntan a una ejecución de prueba del pipeline más que a un entrenamiento completo.

## Capacidades

- Generación de texto condicionada por instrucciones, mediante pipeline de `transformers` con formato de chat (`role: user`).
- Trazado de código sin cadena de pensamiento (no-CoT code tracing), según el objetivo declarado en la model card.
- Ajuste específico sobre el modelo base de investigación `TML-d24-varloop-research`, orientado a tareas de seguimiento de ejecución.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de pipelines SFT: el modelo sirve para validar de extremo a extremo un flujo de entrenamiento con TRL y `hf_jobs` antes de lanzar ejecuciones a mayor escala, dado su carácter de prueba de humo.
- Investigación en trazado de código: permite experimentar con la generación de trazas de ejecución sin razonamiento intermedio explícito sobre fragmentos de código, que es la tarea objetivo de la competición.
- Reproducción de experimentos: al documentarse las versiones exactas de TRL, Transformers, PyTorch, Datasets y Tokenizers, facilita la replicación del ajuste en entornos equivalentes.
- Punto de partida para ajustes posteriores: puede emplearse como checkpoint inicial para iteraciones de SFT con más datos o con datos distintos.
- Docencia y demostración: útil para mostrar cómo se estructura un repositorio de modelo generado con `Trainer` y TRL, incluidas las etiquetas y metadatos.
- Pruebas de integración con `transformers`: el fragmento de inicio rápido de la model card permite verificar la carga del modelo y la generación con `pipeline` en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el número de parámetros del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos publicados; el tamaño del repositorio (0,1 GB) sugiere pesos de pequeño tamaño, pero no permite inferir la arquitectura ni la VRAM necesaria.
- Opciones de despliegue: carga mediante `transformers` con `pipeline` y `device_map="auto"`, tal como indica la model card. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sajuofficial/looptrace-sft-smoke` | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| `thinkingmachines/TML-d24-varloop-research` (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (ajustes SFT para trazado de código sin CoT).

## Limitaciones y advertencias

- Información pública mínima: no se declaran parámetros, contexto, idiomas ni licencia, lo que impide evaluar su idoneidad para uso comercial.
- Carácter de prueba de humo: el nombre "sft-smoke" y el tamaño del repositorio sugieren un entrenamiento de validación, no un modelo final; el rendimiento esperado en tareas reales es incierto.
- Riesgo de alucinación: no evaluado; al ser un ajuste sobre un modelo de investigación sin benchmarks publicados, no hay evidencia de fiabilidad en generación de trazas.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; se desconoce la ventana de contexto efectiva y los idiomas cubiertos.
- Restricciones de licencia: la model card incluye un campo de licencia sin concretar, por lo que no puede asumirse uso comercial permitido.
- El fragmento de inicio rápido de la model card contiene `model="None"`, un marcador de posición que debe sustituirse por el identificador real del modelo.
- Sin descargas ni interacciones registradas: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-smoke
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Repositorio de TRL: https://github.com/huggingface/trl
