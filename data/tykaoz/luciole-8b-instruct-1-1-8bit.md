# TyKaoz/Luciole-8B-Instruct-1.1-8bit

## Resumen

Luciole-8B-Instruct-1.1-8bit es una cuantización en 8 bits del modelo instruct OpenLLM-France/Luciole-8B-Instruct-1.1, publicada por el usuario TyKaoz en formato MLX para su ejecución en Apple Silicon. El modelo base pertenece a la familia Luciole, desarrollada por LINAGORA y el consorcio OpenLLM-France, y está orientada a generación de texto conversacional multilingüe (francés e inglés).

La relevancia de esta ficha concreta radica en que ofrece una versión cuantizada a 8 bits (grupo de 64) que reduce el peso del repositorio a unos 8,6 GB, lo que permite ejecutar el modelo en equipos con memoria unificada de Apple (aproximadamente 8 GB de huella), algo inviable con los pesos originales en precisión completa. Se distribuye bajo licencia Apache 2.0 heredada del modelo base.

La arquitectura declarada en los metadatos es `nemotron_h`, aunque no se proporcionan detalles adicionales sobre capas, atención o datos de entrenamiento en la información disponible. El modelo está pensado para text-generation y conversación, con soporte de tool calling mediante etiquetas `tool_call` en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (según tag de Hugging Face; sin detalles adicionales) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona secuencias de entrenamiento instruct de 16.384 tokens, no la ventana de inferencia) |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx-lm |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base pertenece a la familia Luciole de LINAGORA y OpenLLM-France, con arquitectura etiquetada como `nemotron_h`. No se detallan en la información proporcionada el número de capas, el mecanismo de atención, si emplea mezcla de expertos ni la composición del dataset de preentrenamiento.

Sí se indica que el entrenamiento instruct utilizó secuencias de 16.384 tokens, "casi enteramente en inglés", lo que es relevante para valorar su comportamiento en francés frente a inglés. No se mencionan técnicas de RLHF, DPO ni otras fases de alineación. La cuantización se realizó con `mlx-lm` a 8 bits con grupo de 64 sobre los pesos originales, y se modificó el `tokenizer.json` respecto al original: se reescribió la regla de pre-tokenización `Metaspace` (que en swift-transformers ignora `split: false` y rompe secuencias de espacios en código indentado, listas anidadas o tablas) para evitar ese comportamiento. En modo chat los token ids coinciden con los del original; en completado crudo la primera palabra pierde su prefijo `▁`.

## Capacidades

- Generación de texto conversacional en francés e inglés.
- Soporte de tool calling / function calling: la plantilla de chat original representa las llamadas a herramientas como JSON entre etiquetas `tool_call`.
- Razonamiento multi-turno dentro de una conversación (pipeline text-generation, etiqueta conversational).
- Capacidad multilingüe limitada a los idiomas declarados: fr y en.
- Ejecución nativa en Apple Silicon mediante MLX.
- No se documentan capacidades de visión, audio, modo thinking ni otras modalidades.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede integrarse en un cliente de chat nativo (como el cliente de TyKaoz) y ejecutarse completamente en local en un Mac con Apple Silicon, sin enviar datos a la nube, gracias a su formato MLX de 8 bits y su huella de aproximadamente 8 GB.
- Atención al cliente en francés: el modelo está entrenado para conversación y declara soporte de francés, por lo que puede gestionar diálogos multi-turno en ese idioma en entornos con requisitos de privacidad.
- Automatización con herramientas (tool calling): al emitir llamadas a funciones en JSON entre etiquetas `tool_call`, puede conectarse a APIs internas para consultas de datos, reservas o gestión de tickets en un flujo agéntico sencillo.
- Prototipado y evaluación en investigación: al ser una cuantización ligera de un modelo abierto con licencia Apache 2.0, sirve para probar pipelines de evaluación o experimentos de prompting en portátiles Apple sin infraestructura GPU.
- Generación de código asistida en local: aunque no se declara un entrenamiento específico en código, el soporte de tool calling y la corrección del tokenizador para espacios en código indentado facilitan su uso en asistentes de edición locales.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse con `mlx-lm` de forma local, es adecuado para escenarios offline o con datos sensibles que no pueden salir del dispositivo.
- Base para fine-tuning o destilación en Apple Silicon: al estar en formato MLX y con licencia permisiva, puede servir como punto de partida para ajustes ligeros en hardware de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 8,0 GB para los pesos en 8 bits (group 64); el repositorio ocupa 8,6 GB. La memoria total necesaria será algo superior al incluir el contexto y el runtime de MLX.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX no está pensado para GPUs NVIDIA.
- Cabe en equipos consumer Apple: sí, en Mac con al menos 16 GB de memoria unificada de forma holgada; en equipos de 8 GB el margen es muy ajustado.
- Opciones de despliegue: `mlx-lm` (librería declarada), con comandos como `mlx_lm.generate`; no se indican soportes para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TyKaoz/Luciole-8B-Instruct-1.1-8bit | no disponible (base 8B por nombre) | no disponible | 8-bit MLX, group 64 | Apache 2.0 | Hugging Face, formato MLX |
| OpenLLM-France/Luciole-8B-Instruct-1.1 | no disponible (base 8B por nombre) | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| Alternativas de 8B en Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con modelos alternativos concretos.

## Limitaciones y advertencias

- El entrenamiento instruct se realizó "casi enteramente en inglés", por lo que el rendimiento en francés puede ser inferior al esperado pese a declararse el idioma.
- La cuantización a 8 bits introduce una pérdida de precisión respecto a los pesos originales; no se han publicado evaluaciones del impacto en calidad.
- El tokenizador está modificado respecto al original: en completado crudo la primera palabra pierde su prefijo `▁`, lo que puede afectar a pipelines que dependan de la tokenización exacta del modelo base.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones publicadas en la información disponible.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base (copyright LINAGORA SAS), pero deben respetarse las condiciones de atribución.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a CUDA sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.
- No se dispone de información sobre sesgos, ventana de contexto real ni comportamiento en tareas de razonamiento o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/TyKaoz/Luciole-8B-Instruct-1.1-8bit
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1
- MLX: https://github.com/ml-explore/mlx
- Autor: https://www.tykaoz.bzh
