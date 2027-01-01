# Xylolabs/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. Se trata de una variante "abliterated" (sin las capas de rechazo del modelo original) y etiquetada como uncensored, orientada a generacion de texto conversacional en coreano e ingles sobre hardware de Apple.

El modelo base, Raon-1-nano de KRAFTON, es un modelo de lenguaje pequeno de la familia Raon-1. Esta variante aplica cuantizacion en 6 bits en formato MLX (safetensors) para ejecucion eficiente en chips Apple Silicon mediante el framework MLX. El repositorio ocupa 2.7 GB y acumula 1039 descargas desde su publicacion el 26 de noviembre de 2026.

Su relevancia actual radica en que ofrece una alternativa sin filtros de contenido para desarrolladores que necesitan un modelo pequeno, ejecutable en local en Mac, con soporte bilingue coreano-ingles. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de KRAFTON/Raon-1-nano; detalles no disponibles) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); la model card tambien incluye la etiqueta 4-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base KRAFTON/Raon-1-nano, segun los metadatos de la ficha (base_model: KRAFTON/Raon-1-nano, base_model:finetune: KRAFTON/Raon-1-nano). La arquitectura subyacente corresponde a la de Raon-1-nano, de la que no se proporcionan detalles tecnicos en la informacion disponible (numero de capas, dimensiones, atencion, etc.).

La variante ha sido sometida a un proceso de "abliteration" (etiqueta abliterated) que elimina o reduce las capas de rechazo del modelo original, dando lugar a un modelo etiquetado como uncensored. Posteriormente se ha cuantizado a 6 bits en formato MLX para su ejecucion en Apple Silicon. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de codigo: no disponible informacion especifica.
- Matematicas: no disponible informacion especifica.
- Vision: no disponible; el pipeline es text-generation.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a coreano e ingles.
- Modo "uncensored": el proceso de abliteration reduce los rechazos del modelo original.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo, al estar cuantizado en MLX a 6 bits, puede ejecutarse en Apple Silicon sin GPU dedicada, ideal para prototipos de chat privado en local.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el efecto de eliminar las capas de rechazo en modelos pequenos.
- Generacion de texto en coreano para aplicaciones de nicho: el soporte bilingue ko/en permite construir herramientas de procesamiento de texto en coreano con un modelo de bajo coste.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de la cuantizacion a 6 bits en MLX frente al modelo base en precision completa.
- Prototipado rapido en entornos macOS: integracion con el framework MLX para experimentos de generacion de texto sin infraestructura cloud.
- Filtrado y generacion de contenido sin restricciones en entornos controlados: para tareas de investigacion donde se requiere que el modelo no aplique rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada (el recuento de parametros no esta confirmado; el repositorio ocupa 2.7 GB en disco, lo que da una cota superior aproximada del espacio de pesos).
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con soporte MLX; no se especifican requisitos de GPU NVIDIA.
- Cabe en consumer GPU: disenado para ejecucion en Apple Silicon; no se proporcionan datos para GPUs consumer NVIDIA.
- Opciones de despliegue: framework MLX (libreria declarada en la ficha); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-MLX-6bit | No disponible | No disponible | No disponible | Apache 2.0 | Gated en HF |
| KRAFTON/Raon-1-nano (base) | No disponible | No disponible | No disponible | No disponible | HF |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- El proceso de abliteration y la etiqueta uncensored implican que el modelo puede generar contenido que el modelo base rechazaria; debe usarse con cautela en produccion.
- Riesgo de alucinacion propio de modelos pequenos; no se han publicado evaluaciones.
- Idiomas limitados a coreano e ingles; no hay soporte declarado para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de aplicaciones con ventanas largas.
- Compatibilidad limitada al ecosistema MLX; no se confirma funcionamiento en otras plataformas.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano (referenciado en la ficha; no verificado en la busqueda)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
